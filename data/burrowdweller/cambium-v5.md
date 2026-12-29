# burrowdweller/cambium-v5

## Resumen
cambium-v5 es un conjunto de tres modelos neuronales pequenos y co-alineados que controlan una interfaz web en vivo mediante 33 tokens de diseno continuos, a partir de prompts de texto plano o imagenes arrastradas. Lo desarrolla el autor burrowdweller y se ejecuta localmente en el navegador sobre WebGPU con shaders WGSL escritos a mano, con un fallback en TypeScript puro y sin runtime ONNX/WASM. El peso total del despliegue indicado en la model card es de 18,96 MiB (16,52 MiB en la version v5.3 con el cabezal de flujo compacto).

La arquitectura combina un encoder de texto derivado de sentence-transformers/all-MiniLM-L6-v2 (6 capas, 384 dimensiones) cuantizado a int4 con escalas fp16, un encoder de vision derivado de facebook/deit-tiny-patch16-224 cuantizado a int4, y un cabezal de flujo rectificado (rectified flow) tipo MLP de 4 bloques con pesos fp16. En vez de pedir a un LLM que regenere HTML/CSS, cambium mapea la intencion del usuario a un genoma de diseno continuo de 33 dimensiones que se resuelve en custom properties CSS compatibles con WCAG y transforma la pagina en tiempo real.

Es relevante ahora porque propone una via alternativa para interfaces adaptativas: modelos de menos de 20 MiB que corren en el cliente sin servidor, con inferencia en Chrome WebGPU estimada en 13-32 ms, y un mecanismo opcional de memoria de pesos rapidos en el navegador (46,5 KB) para ajustar el estilo personal del usuario sin retropropagacion. Es un modelo base experimental, no un LLM de proposito general: el pipeline declarado es `other` y el unico idioma soportado es el ingles.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de tres redes: encoder de texto tipo transformer (MiniLM-L6-v2), encoder de vision tipo ViT/DeiT-tiny y cabezal MLP de rectified flow de 4 bloques con compuertas por token |
| Parametros totales | No disponible como cifra unica. Componentes citados en la model card: cabezal de flujo compacto con 386K pesos; readout de atencion con 286K pesos; memoria de pesos rapidos de 31 x 384 (46,5 KB). El resto de conteos no esta desglosado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 con escalas y agrupacion g32 (encoder de texto, 12,20 MiB; encoder de vision, 3,66 MiB), int8 (cabezal de flujo compacto, 0,39 MiB; readout de atencion, 0,28 MiB) y fp16 (cabezal de flujo clasico, 3,10 MiB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | Binarios propios `.bin` consumidos por shaders WGSL (`webgpu/cambium_flow_int8.bin`, `webgpu/cambium_flow_f16.bin`, `webgpu/cambium_readout_int8.bin`, `webgpu/minilm_int4.bin`, `webgpu/cambium_vision_int4.bin`). No safetensors ni GGUF |

## Arquitectura y entrenamiento
El sistema parte de dos modelos base publicos: `sentence-transformers/all-MiniLM-L6-v2` como encoder de texto y `facebook/deit-tiny-patch16-224` como encoder de vision, ambos afinados por el autor. El texto se empaqueta en enteros de 4 bits con signo en el rango [-7, 7] mas escalas fp16, con agrupacion de tamano 32; la model card indica que se aplico minimos cuadrados uniformes sobre `word_embeddings` y escalas estratificadas con amortiguacion ponderadas por activacion en las capas del transformer. La imagen pasa por el encoder de vision cuantizado a int4 y se anade un ancla de color OKLCH de 5 ms. Ambos encoders convergen en un espacio compartido de 384 dimensiones.

Ese vector semantico se introduce, junto con el genoma actual `x_start` y el paso de tiempo `t`, en el cabezal de flujo rectificado: un MLP de 4 bloques con `cond_dim=280`, `flow_dim=384` y `genome_dim=33`, que produce tanto actualizaciones por token como compuertas de actualizacion por token, de modo que ajustes con estado (por ejemplo, peticiones del tipo "quita esto en lugar de aquello") se apliquen de forma selectiva. La inferencia usa 12 pasos con classifier-free guidance (w=1.6). La model card menciona un optimizador `MP-2S + WSD` en la version v5.1 del cabezal compacto, entrenado contra el encoder de texto v5 existente. No se detalla el volumen de tokens, la composicion del dataset ni el uso de RLHF o DPO; la informacion disponible no indica nada al respecto. La version v5.2 anade un readout de atencion (attention pooling) sobre el encoder congelado para mejorar la interpretacion de prompts negativos.

## Capacidades
- Mapeo de prompts de texto en ingles a un genoma de 33 tokens de diseno continuos (paleta y polaridad OKLCH, ejes de fuente variable `Fraunces`, `Archivo` y `Recursive`, estructura de layout `single`/`split`/`broadsheet`, material de tarjeta `flush`/`tonal`/`placard`, textura de superficie, espaciado, esquinas y tempo de animacion).
- Inferencia a partir de imagenes arrastradas: el encoder de vision derive de DeiT-tiny extrae la intencion estilistica junto con un ancla de color OKLCH.
- Manejo de prompts negativos y del tipo "en lugar de": el readout de atencion v5.2 eleva los giros estrictos en un conjunto de 96 pares conversacionales de 6/96 a 34/96 con el flujo clasico y de 10/96 a 44/96 con el flujo compacto.
- Memoria de pesos rapidos personal: matriz Gated Delta-Rule de 31 x 384 (46,5 KB) que aprende ajustes de estilo personales en menos de 1 ms sin retropropagacion y se exporta como URL o JSON.
- Ejecucion local en navegador sobre WebGPU con shaders WGSL, con fallback CPU en TypeScript puro.
- No incluye generacion de texto libre, razonamiento general, codigo, matematicas ni tool calling: no es un LLM y la ficha del repositorio lo declara con pipeline `other`.

## Casos de uso
- Personalizacion de interfaz sin backend: un sitio puede cargar los binarios (~16,5-19 MiB) y aplicar cambios de tema y estilo derivados de un prompt escrito por el usuario, sin enviar peticiones a un servidor y sin exponer la intencion del usuario a terceros.
- Tematizacion a partir de marca o referencia visual: arrastrar una captura de un diseno (por ejemplo, una referencia Bauhaus en bermellon) para que el encoder de vision y el ancla OKLCH generen la paleta y los ejes tipograficos, manteniendo contraste compatible con WCAG.
- Prototipado rapido de variantes de UI: un disenador itera prompts como "midnight Tokyo jazz bar" y observa la mutacion en vivo de 33 tokens en 12 pasos de flujo rectificado, con latencias de 13-32 ms en Chrome WebGPU.
- Accesibilidad y preferencias del usuario en el navegador: el modelo puede aplicar estados de polaridad, espaciado y tempo de animacion derivados de preferencias expresadas en lenguaje natural, manteniendo la resolucion a custom properties CSS.
- Widgets y paginas embebidas con presupuesto de peso minimo: el cabezal compacto de 0,39 MiB hace viable incluir el control de estilo en paginas ligeras o extensiones de navegador sin runtime WASM.
- Investigacion en modelos de control de interfaz: la memoria de pesos rapidos Gated Delta-Rule (46,5 KB) sirve como banco de pruebas para adaptacion en el cliente sin retropropagacion y para estudiar transferencia de estilo entre prompts cercanos.
- Demostraciones educativas de inferencia WebGPU: los shaders WGSL y el fallback en TypeScript permiten comparar ejecucion en GPU del navegador frente a CPU con los mismos pesos cuantizados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible en el sentido habitual (MMLU, HumanEval, GSM8K u otros). La model card solo reporta metricas internas del sistema:

| Metrica | Valor reportado |
|---|---|
| Precision de giro de prompt en conjunto conversacional sellado (96 pares), flujo compacto v5.3 | 44/96 |
| Precision de giro en holdout (37 casos) | 34/37 |
| Precision de giro en conjunto de 96 pares, flujo clasico v5.2 | 34/96 (desde 6/96) |
| Precision de giro en conjunto de 96 pares, flujo compacto v5.2 | 44/96 (desde 10/96) |
| Fidelidad de estado de animo por imagen (MAE) | 0,1511 (compacto v5.1) frente a 0,1588 |
| Inferencia en Chrome WebGPU | 13-32 ms (mejora de 2x a 3,6x en v5.3) |
| Huella total de pesos | 16,52 MiB en v5.3; 18,96-19,24 MiB en versiones previas |

## Requisitos de hardware
- VRAM: no disponible como cifra explicita. Por la huella de pesos (0,39 MiB a 12,20 MiB por componente, 16,52 MiB en total en v5.3), el conjunto cabe holgadamente en cualquier GPU con unos pocos cientos de MiB libres.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (Chrome). La model card cita explicitamente Chrome WebGPU como entorno de referencia; no especifica modelos concretos de GPU.
- Consumer GPU: si, el conjunto esta disenado para ejecutarse en el navegador del cliente. Existe ademas un fallback CPU en TypeScript puro para entornos sin WebGPU.
- Opciones de despliegue: runtime propio de cambium (WebGPU/WGSL y fallback TypeScript), publicado en GitHub. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, y los pesos no estan en formatos estandar (safetensors o GGUF).
- Latencia y throughput: inferencia de ~13-32 ms en Chrome WebGPU para el cabezal de flujo compacto; 12 pasos de flujo rectificado con CFG w=1.6; actualizacion de la memoria de pesos rapidos en menos de 1 ms; ancla de color OKLCH en 5 ms. No se reporta throughput en tokens por segundo porque el modelo no genera texto.

## Comparativa con modelos similares
No hay modelos comparables directos en la informacion disponible: cambium-v5 no es un LLM ni un modelo de generacion de imagen, sino un controlador de interfaz basado en encoders pequenos y un cabezal de flujo. Como referencia de los modelos base utilizados:

| Modelo | Parametros | Contexto | Uso en cambium | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cambium-v5 | No disponible (cabezal compacto 386K; readout 286K) | No disponible | Sistema completo | apache-2.0 | Hugging Face y GitHub, demo en Cloudflare Workers |
| sentence-transformers/all-MiniLM-L6-v2 | No disponible en la informacion | No disponible | Encoder de texto de partida, cuantizado a int4 (12,20 MiB) | No disponible en la informacion | Hugging Face |
| facebook/deit-tiny-patch16-224 | No disponible en la informacion | No disponible | Encoder de vision de partida, cuantizado a int4 (3,66 MiB) | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias
- Idioma: solo ingles (`en`). Los prompts en castellano u otros idiomas no estan soportados de forma declarada.
- Alcance: el modelo no genera texto, codigo ni razonamiento; su salida es un genoma de 33 tokens de diseno. No debe evaluarse con benchmarks de LLM.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, con fecha de actualizacion 2026-12-27 y creacion 2026-12-13. Es un proyecto experimental de un autor individual.
- Tamanos y metricas dependen de la version: la model card reporta cifras distintas para v5, v5.1, v5.2 y v5.3 (16,52 MiB frente a 19,24 MiB; precisiones de giro variables). Hay que fijar version de runtime y de binarios para reproducir resultados.
- Compatibilidad: la v5.1 requiere el runtime de cambium v5.1 en el navegador; los pesos de texto y vision de v5 se mantienen sin cambios, pero el cabezal de flujo tiene variantes y manifiestos distintos.
- Dependencia de WebGPU: el rendimiento de 13-32 ms se mide en Chrome WebGPU; en el fallback CPU en TypeScript la latencia no esta reportada y previsiblemente sera mayor.
- Licencia apache-2.0: permite uso comercial con atribucion y aviso de cambios, pero conviene revisar las licencias de los modelos base citados, que no se detallan en la informacion disponible.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni evaluaciones de accesibilidad mas alla de la afirmacion de que el genoma resuelve a custom properties compatibles con WCAG.

## Enlaces
- Hugging Face: https://huggingface.co/burrowdweller/cambium-v5
- Demo en vivo: https://cambium.junisbuilding.workers.dev
- Repositorio y shaders: https://github.com/junisbuilding/cambium
- Release v5.1 del runtime: https://github.com/junisbuilding/cambium/releases/tag/v5.1
- Video de demostracion: https://huggingface.co/burrowdweller/cambium-v5/resolve/main/assets/cambium-v5-demo.mp4
- Modelo base de texto: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Modelo base de vision: https://huggingface.co/facebook/deit-tiny-patch16-224
