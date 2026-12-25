# akemold/Anima-3.8B

## Resumen

Anima 3.8B es un modelo de difusion de imagenes desarrollado por el usuario akemold, liberado en su version 1.1 con un "Semantic Connector v2". Se trata de una expansion experimental de Anima 2.9B: las capas del transformer de difusion se ampliaron de 2.9B a 52 bloques, alcanzando aproximadamente 3.800 millones de parametros, de ahi el nombre. El objetivo declarado es mejorar la adherencia al prompt, el binding entre multiples personajes, las interacciones, las instrucciones espaciales y el prompting mixto de lenguaje natural con etiquetas.

El modelo es un diffusion transformer (DiT) de 52 bloques que condiciona el proceso de denoising mediante cross-attention sobre los estados ocultos de dos codificadores de texto separados: Qwen3.5 4B (codificador principal) y Qwen3 0.6B (codificador nativo), ademas de un VAE basado en Qwen Image. La version 1.1 integra el conector semantico en el propio checkpoint de difusion y elimina el adaptador externo de la version preview, simplificando el pipeline de inferencia.

Su relevancia radica en el control fino de composiciones multi-sujeto y en el soporte de prompts estructurados por frases asignadas a cada sujeto con posiciones explicitas, algo poco habitual en modelos DiT de este tamano. El entrenamiento se realizo durante aproximadamente 140 horas en 4 GPU NVIDIA A40.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) de 52 bloques con conector semantico v2 timestep-aware |
| Parametros totales | Aproximadamente 3.8B (solo el modelo de difusion); componentes separados: Qwen3.5 4B y Qwen3 0.6B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`Anima-3.8B-v1.1.safetensors`, `qwen_3_06b_base.safetensors`, `qwen35_4b.safetensors`, `qwen_image_vae.safetensors`) |

Especificaciones adicionales del pipeline recomendado:

| Parametro | Valor |
|---|---|
| Resolucion recomendada | 832x1216 px (o cualquier resolucion de ~1 MP) |
| CFG recomendado | 4-7 |
| Pasos de denoising | 28-50 |
| Sampler/scheduler | res_multistep + Beta (cualquier sampler con Beta) |
| Tamano del repositorio | 21.3 GB |

## Arquitectura y entrenamiento

Anima 3.8B es un diffusion transformer de 52 bloques que sustituye al cuerpo de 2.9B de la version anterior. La condicion textual no entra como embedding plano, sino a traves de un "Semantic Connector v2" timestep-aware: el conector se evalua en cada paso de denoising y permanece integrado en el checkpoint de difusion, de modo que no existe un archivo de adaptador independiente ni un slider de fuerza (la fuerza entrenada es fija en 1.0). Los codificadores de texto son dos modelos Qwen independientes: Qwen3.5 4B, que alimenta los estados ocultos usados por la cross-attention aprendida, y Qwen3 0.6B como codificador nativo cargado a traves del `CLIPLoader` de ComfyUI con tipo `stable_diffusion`. El VAE es el de Qwen Image.

El entrenamiento de la version 1.1 se realizo durante aproximadamente 140 horas sobre 4 GPU NVIDIA A40. La model card no especifica el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, por lo que esos datos no estan disponibles. La innovacion destacable es la separacion entre codificacion de prompt y muestreo: ambos codificadores de texto solo se necesitan durante la codificacion del prompt y pueden liberarse de VRAM antes de la fase de denoising, lo que reduce la huella de memoria en sistemas con poca VRAM. El conector v2 sustituye al antiguo experimento de cross-attention progresiva y se evalua en cada paso, a diferencia de un adaptador externo estatico.

## Capacidades

- Generacion de imagenes de texto a imagen con un modelo de difusion DiT de ~3.8B parametros.
- Adherencia al prompt reforzada, orientada a instrucciones complejas de composicion.
- Binding entre multiples personajes: asignacion explicita de cada sujeto a un nombre y una posicion.
- Instrucciones espaciales: ubicaciones como "arriba a la derecha", "abajo a la izquierda" o "nada en la parte inferior derecha".
- Interacciones entre personajes: acciones conjuntas y conflictos entre dos personajes.
- Prompting mixto de lenguaje natural con etiquetas tipo danbooru, compatible con el formato de Anima/Anima 2.9.
- Tipografia y lettering integrados en la imagen, con control de texto dentro de la composicion.
- Conteo exacto de objetos y binding objeto-atributo.
- Soporte de resoluciones de ~1 MP, con 832x1216 como punto de partida.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo generativo de imagenes, no un modelo de lenguaje conversacional.

## Casos de uso

- Ilustracion de escenas con multiples personajes: gracias al binding por frases ("Miku on top right. Teto on lower left."), el modelo mantiene la identidad y posicion de cada sujeto, algo util para portadas, comics y fan art.
- Generacion de composiciones con instrucciones espaciales: el modelo interpreta indicaciones como "nada en la parte inferior derecha", util para maquetas de producto o diseno grafico con areas reservadas.
- Prototipado de key art y concept art: el soporte de tipografia y lettering permite generar imagenes con texto integrado, util para demos de juegos y promociones.
- Modelado de interacciones y conflictos entre dos personajes: la documentacion incluye ejemplos de interaccion y conflicto con lettering, aplicable a animaciones y storyboards.
- Generacion controlada de conteo de objetos: util para catalogo, escenas de producto y composiciones con un numero exacto de elementos.
- Pipelines artisticos de ComfyUI o Forge Neo: la integracion con extensiones `comfyui-anima-3-8B` y `forge-anima-3.8B` permite automatizar la generacion dentro de flujos de diseno grafico, con offload de los codificadores de texto para sistemas con poca VRAM.
- Escenas con personajes fijos en posiciones fijas: para series de imagenes consistentes, el prompting por frases asignadas reduce las ambiguedades que introduce el uso de pronombres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se proporciona una cifra concreta. El repo pesa 21.3 GB y en el pipeline se cargan simultaneamente el checkpoint de difusion (~3.8B), Qwen3.5 4B, Qwen3 0.6B y el VAE; los codificadores de texto pueden liberarse antes del muestreo para reducir la huella.
- GPU recomendadas: no disponible. El entrenamiento se hizo en 4x NVIDIA A40, pero no se indica una GPU minima recomendada.
- Posibilidad en consumer GPU: la model card menciona "lower-VRAM systems" con offload de codificadores de texto en Forge y ComfyUI, sin especificar modelos de GPU. No se puede confirmar que quepa en RTX 4090 o inferiores sin datos adicionales.
- Opciones de despliegue: ComfyUI (via `comfyui-anima-3-8B`) y Forge Neo (via `forge-anima-3.8B`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un DiT).
- Latencia y throughput: no disponible. El modelo requiere 28-50 pasos de denoising a resolucion ~1MP (832x1216), lo que da una referencia de coste computacional pero sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anima 3.8B (v1.1) | ~3.8B (DiT), + Qwen3.5 4B y Qwen3 0.6B | No disponible | No hay benchmarks publicados | No disponible | Hugging Face, ComfyUI, Forge Neo |
| Anima 2.9B | 2.9B (DiT) | No disponible | No disponible | No disponible | Referenciado en la model card |
| Qwen Image VAE (componente) | No disponible | No disponible | No disponible | No disponible | Usado como VAE del pipeline |
| Otros DiT de ~3.8B | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa disponible es con su predecesor, Anima 2.9B, del que Anima 3.8B hereda el formato de prompt y al que sustituye en el flujo de trabajo. No se dispone de datos de rendimiento ni comparativa numerica con modelos equivalentes de otros autores.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo describe como una expansion experimental de Anima 2.9B, por lo que su comportamiento en produccion debe validarse.
- Licencia no disponible: no se publica informacion sobre la licencia, por lo que no se puede confirmar el uso comercial seguro. Se debe consultar al autor antes de utilizarlo en productos.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion visual: no se publican evaluaciones; como todo modelo generativo de imagenes, puede producir artefactos, atributos erroneos o composiciones incoherentes.
- Ambiguedad con pronombres: la model card recomienda evitar "she/he" en escenas con multiples personajes y usar nombres explicitos; de lo contrario el binding se degrada.
- Limites de idioma: no se especifica que idiomas entiende el condicionamiento textual; el soporte de idiomas distintos del ingles no esta documentado.
- Carga de memoria variable: la huella real depende de la resolucion, el backend de atencion, la precision y la configuracion de offload del frontend; en sistemas con poca VRAM la codificacion del prompt puede elevar temporalmente el uso de memoria mientras Qwen3.5 esta activo.
- Compatibilidad: la version 1.1 cambia el flujo respecto a la preview original; el adaptador v1 antiguo solo se mantiene como fallback en las extensiones asociadas.
- Dependencias del pack: requiere descargar por separado los codificadores `qwen_3_06b_base.safetensors` y `qwen35_4b.safetensors` y el VAE `qwen_image_vae.safetensors`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/akemold/Anima-3.8B
- Workflow de ComfyUI (v1.1): https://huggingface.co/lylogummy/Anima-3.8B/blob/main/workflows/workflow_1.1.json
- Extension ComfyUI: https://github.com/GumGum10/comfyui-anima-3-8B
- Extension Forge Neo: https://github.com/GumGum10/forge-anima-3.8B
