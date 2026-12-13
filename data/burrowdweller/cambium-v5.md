# burrowdweller/cambium-v5

## Resumen

cambium-v5 es un paquete de tres modelos neuronales pequenos y coalineados que controlan una interfaz web en vivo a traves de 33 tokens de diseno continuos, a partir de prompts de texto plano o imagenes arrastradas. Lo desarrolla el autor independiente burrowdweller y se ejecuta localmente en el navegador mediante shaders WebGPU escritos a mano en WGSL, con un fallback en TypeScript puro sobre CPU, sin runtime ONNX ni WASM. El paquete completo pesa 18,96 MiB.

El sistema no genera HTML ni CSS de forma libre: mapea la intencion del usuario a un genoma de diseno de 33 dimensiones (paleta OKLCH y polaridad, ejes de fuentes variables, estructura de layout, material de tarjetas, textura de superficie, espaciado, esquinas y tempo de animacion) que despues se resuelve en custom properties CSS seguras para WCAG y transforma la pagina en tiempo real.

La relevancia actual esta en el enfoque de inferencia completamente en cliente: cuantizacion int4 con grupo 32, un cabezal de flujo rectificado de 12 pasos con classifier-free guidance y un encoder de vision destilado de SigLIP, todo empaquetado en binarios personalizados con paridad verificada superior a 0,99999 de coseno entre PyTorch, CPU y WebGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres componentes: encoder de texto MiniLM (6 capas, 384-d), cabezal MLP de flujo rectificado de 4 bloques y encoder de vision DeiT-Tiny (12 capas) |
| Parametros totales | No disponible (el autor solo publica el peso de los binarios: 18,96 MiB en total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el encoder de texto usa vocabulario WordPiece de 30.522 tokens) |
| Tipos de cuantizacion | int4 con grupo 32 (rango [-7, 7] mas escalas fp16) en texto y vision; fp16 en el cabezal de flujo |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios personalizados `.bin` (i4_g32 + f16, f16_w) con manifiestos JSON; no es un checkpoint de Transformers |

## Arquitectura y entrenamiento

El sistema se compone de tres redes coalineadas en un espacio semantico compartido de 384 dimensiones. El encoder de texto es un `all-MiniLM-L6-v2` afinado (6 capas, 384-d) empaquetado con enteros con signo de 4 bits y grupo 32, usando minimos cuadrados uniformes sobre `word_embeddings` y escalas estratificadas con amortiguacion ponderada por activacion en las capas del transformer. El cabezal de flujo es un MLP de flujo rectificado de 4 bloques (`cond_dim=280`, `flow_dim=384`, `genome_dim=33`, pesos fp16) condicionado por el genoma actual, el tiempo `t` y el vector semantico de 384-d; produce compuertas de actualizacion por token (para que instrucciones como "warmer, keep dark mode" preserven los ejes no mencionados) y velocidades con guiado sin clasificador de 12 pasos y peso 1,6.

El encoder de vision es un DeiT-Tiny a 128x128 (65 tokens) con backbone int4_g32 y un puente alineado fp16 de 384x384, destilado offline desde SigLIP al mismo espacio `minilm_tuned`; se carga de forma perezosa solo cuando el usuario aporta una imagen. En ese caso, su prediccion semantica gobierna tipografia, layout, material y geometria, mientras un extractor de pixeles OKLCH rapido (menos de 15 ms) ancla los tonos base y de acento. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Mapeo de prompts de texto plano a 33 tokens de diseno continuos (paleta OKLCH, polaridad, estructura de layout, material, textura, espaciado, esquinas, motion).
- Control de interfaz web en tiempo real con resolucion a custom properties CSS seguras para WCAG.
- Edicion compuesta multi-eje: 40/40 ediciones planificadas con preservacion de ejes no mencionados.
- Manejo de negacion y preservacion de estado (286 Apply y 281 Reroll sobre 320 casos).
- Steering por imagen: codificacion de imagenes arrastradas, pegadas o seleccionadas a un vector semantico de 384-d.
- Extraccion de anclas de color OKLCH a partir de pixeles en menos de 15 ms.
- Inferencia local en navegador con WebGPU (WGSL) y fallback en CPU con TypeScript puro.
- No soporta tool calling, function calling ni razonamiento multi-paso generico: es un modelo de control de UI, no un LLM conversacional.

## Casos de uso

- Personalizacion de temas en aplicaciones web: el usuario escribe "midnight Tokyo jazz bar" y el modelo ajusta paleta, fuentes y material en tiempo real sin recargar la pagina, gracias a los 33 tokens continuos y a las compuertas de actualizacion por token.
- Sistemas de diseno adaptativos: integracion del cabezal de flujo en un editor de temas para que los cambios de marca se propaguen a todos los ejes (tipografia, layout, espaciado) preservando los que el usuario fijo.
- Herramientas de diseno por imagen de referencia: el usuario arrastra una captura y el encoder DeiT-Tiny extrae la semantica mientras el extractor OKLCH ancla los colores, util para generar variantes de una landing page a partir de un mockup.
- Demos interactivas y prototipado rapido en el navegador: al ejecutarse localmente en WebGPU con 18,96 MiB de pesos, permite prototipar interfaces sin backend ni coste de inferencia en servidor.
- Accesibilidad visual automatizada: la resolucion a custom properties WCAG-safe permite generar combinaciones de contraste valido a partir de instrucciones de texto, reduciendo el trabajo manual de auditoria de contraste.
- Edicion conversacional de UI en productos SaaS: instrucciones compuestas como "warmer, keep dark mode" se resuelven con el 100% de planificacion en el conjunto de 40 ediciones compuestas, adecuado para asistentes de configuracion de paneles.
- Investigacion en interfaces generativas: el paquete incluye fixtures de paridad golden y un informe de evaluacion auditable, util para reproducir y comparar metodos de control continuo de UI.

## Benchmarks y rendimiento

Resultados medidos sobre los binarios cuantizados reales enviados (12 pasos ODE, CFG 1,6), con paridad de coseno superior a 0,99999 entre PyTorch, CPU TypeScript y shaders WebGPU de Chrome:

| Benchmark | Resultado (v5) | Notas |
|---|---|---|
| Prompts de desarrollo (185) | 172 Apply, 168 Reroll | Supera todas las compuertas de desarrollo; 0/27 regresiones de familias no relacionadas |
| Holdout bloqueado (185) | 163 Apply, 160 Reroll | Evaluacion de una sola pasada, sin ajuste |
| Ediciones compuestas (40) | 40/40 planificadas (28/40 en crudo) | Ediciones multi-eje con preservacion de ejes |
| Negacion y preservacion (320) | 286 Apply, 281 Reroll | Frente a 271/269 de la linea base previa (86/320 en v4) |
| Bugs historicos de fuente y wash (10) | 10/10 reparados | Recuperacion total de regresiones previas |
| Suite ciega nueva de 60 prompts (1.200 sorteos) | 872 Apply, 866 Reroll | Frente a 830/818 de la linea base previa |
| Vision val (616 casos) | No disponible (informacion truncada) | La model card corta el dato |

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 18,96 MiB de pesos, por lo que cabe holgadamente en cualquier GPU integrada o dedicada con soporte WebGPU.
- GPU recomendadas: cualquier GPU con WebGPU habilitado en navegador (Chrome); no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en graficos integrados, al ser inferencia en navegador.
- Opciones de despliegue: WebGPU con shaders WGSL propios y fallback en CPU con TypeScript puro; no usa vLLM, llama.cpp, Ollama ni TGI porque no es un checkpoint de Transformers.
- Latencia y throughput: el extractor OKLCH tarda menos de 15 ms; el resto de latencias no esta disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cambium-v5 | No disponible (18,96 MiB de pesos) | No disponible | Control de UI por texto e imagen en navegador | Apache 2.0 | Hugging Face y demo web |
| all-MiniLM-L6-v2 | 22,7 M | 256 tokens | Embeddings de frases | Apache 2.0 | Hugging Face |
| DeiT-Tiny | 5,7 M | No aplica (vision) | Clasificacion de imagenes | Apache 2.0 | Hugging Face |

No se dispone de comparativas directas con otros sistemas de control generativo de UI en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles: la model card declara `language: en`, sin capacidades multilingues.
- No es un LLM: no genera texto libre, codigo ni razonamiento; su salida son 33 tokens de diseno, por lo que no sirve para tareas conversacionales.
- Riesgo de alucinacion en el sentido de predicciones de diseno fuera de distribucion: el holdout bloqueado baja a 163 Apply y 160 Reroll frente a 172 y 168 en desarrollo.
- Las ediciones compuestas en crudo alcanzan 28/40, aunque la planificacion las eleva a 40/40; conviene validar en produccion.
- Depende de WebGPU en el navegador: el fallback en CPU existe pero su rendimiento no se detalla.
- El repo tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (13 de diciembre de 2026), lo que indica ausencia de validacion externa.
- Los pesos son binarios personalizados con manifiestos propios, no checkpoints estandar, lo que complica la integracion en pipelines habituales.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/burrowdweller/cambium-v5
- Demo en vivo: https://cambium.junisbuilding.workers.dev
- Codigo y shaders: https://github.com/junisbuilding/cambium
- Modelo base de texto: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Modelo base de vision: https://huggingface.co/facebook/deit-tiny-patch16-224
