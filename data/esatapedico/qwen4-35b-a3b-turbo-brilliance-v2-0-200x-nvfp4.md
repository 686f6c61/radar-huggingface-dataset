# esatapedico/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NVFP4

## Resumen
Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NVFP4 es una cuantización NVFP4A16 de solo pesos del checkpoint Qwen4-35B-A3B, publicada por el usuario esatapedico sobre el paquete DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x. El modelo original es un transformer MoE de Qwen (Alibaba) con 35B de parámetros totales y 3B activos, orientado a generación de texto conversacional y multimodal (pipeline image-text-to-text). Esta variante convierte las 40 pilas de expertos enrutados (30.720 lineales) a FP4 E2M1 con escalas FP8-E4M3 por bloque de 16 y escala global, manteniendo el resto de pesos en BF16.

La relevancia de esta ficha radica en que es un artefacto de cuantización para hardware Blackwell, con el objetivo de reducir la huella de memoria de los expertos sin recalibrar y sin tocar el resto de la arquitectura (GDN, QSA, SSM, hyper-connections, tabla PLE y cabeza MTP). El repositorio ocupa 67,4 GB en tres shards safetensors más la cabeza MTP, y no se ha entrenado ni ajustado nada: es una conversión puramente de pesos con la plantilla de razonamiento Turbo-Brilliance de DavidAU incorporada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (transformers, `qwen4_moe`; `Qwen4MoeForConditionalGeneration`); incluye GDN, QSA, SSM, hyper-connections, tabla PLE y cabeza MTP |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | 3B (según nomenclatura del modelo base; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4A16: expertos enrutados en NVFP4 (FP4 E2M1 + escalas FP8-E4M3 por bloque de 16 + escala global); resto en BF16; tags indican 8-bit y compressed-tensors |
| Idiomas soportados | Inglés y multilingüe (según tags `en`, `multilingual`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards + `model_mtp.safetensors` BF16); plantilla `chat_template.jinja`; configs de tokenizer y generación |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) con 35B de parámetros totales y 3B activos, que integra capas GDN y QSA en la atención, componentes SSM, hyper-connections, una tabla PLE de n-gramas y una cabeza MTP (multi-token prediction). Esta variante no entrena ni ajusta nada: aplica una cuantización weight-only NVFP4A16 secuencial sin calibración sobre los módulos `Linear` de los expertos enrutados, dejando en BF16 embeddings, normas, routers, atención, SSM, hyper-connections, tabla PLE y cabeza MTP. Se cuantizaron 30.720 lineales de expertos, que se expanden a triples empaquetados/escala por experto.

La validación se hizo mediante compuertas de igualdad byte a byte: censo de nombres frente al mapa de pesos fuente, PLE 128/128 shards y MTP 31/31 tensores idénticos al original. La plantilla Turbo-Brilliance V2.0-200x de DavidAU sustituye a la plantilla original y activa modos de razonamiento mediante etiquetas `{REASON:<modo>}` al inicio del primer mensaje de un chat nuevo (`{REASON:help}` muestra el menú). No se ha realizado una ejecución de perplejidad sobre este checkpoint concreto; las cifras de perplejidad citadas (4,03–4,54) corresponden a los niveles GGUF derivados del repositorio hermano.

## Capacidades
- Generación de texto conversacional y multilingüe (inglés y multilingüe según tags).
- Entrada imagen-texto a texto según el pipeline declarado (`image-text-to-text`); no se detallan capacidades de visión en la model card.
- Modos de razonamiento e instruct mediante la plantilla Turbo-Brilliance, activados con etiquetas `{REASON:<modo>}` (por ejemplo `{REASON:omni}`).
- Predicción multi-token (cabeza MTP incluida en `model_mtp.safetensors`).
- Compatibilidad con `transformers>=5.26` y `trust_remote_code=True`; conversión a GGUF con llama.cpp de arquitectura `qwen4exp`.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.

## Casos de uso
- Inferencia local en GPU Blackwell: el formato NVFP4 reduce la huella de los expertos enrutados y permite cargar el checkpoint en estaciones con memoria limitada frente a la versión BF16 completa.
- Servicio de chat multilingüe: el modelo soporta conversación multi-turno en inglés y otros idiomas, con la plantilla Turbo-Brilliance gestionando los modos de razonamiento por chat.
- Generación de texto con modo razonamiento: activando `{REASON:omni}` o el modo correspondiente al inicio de la conversación se obtienen respuestas con traza de razonamiento para tareas de análisis.
- Integración en pipelines de `transformers`: al ser un safetensors estándar con `Qwen4MoeForConditionalGeneration`, se puede cargar directamente en scripts de evaluación o servicios propios.
- Conversión a GGUF para despliegue con llama.cpp: el repositorio es el artefacto padre de la familia GGUF del repositorio hermano `-NVFP4-MTP-GGUF`, útil para entornos con llama.cpp y arquitectura `qwen4exp`.
- Evaluación de cuantización: sirve como referencia para medir el impacto de NVFP4A16 en los expertos enrutados frente al modelo base BF16, con compuertas de igualdad byte a byte ya verificadas.
- Flujos con predicción multi-token: la cabeza MTP byte-idéntica al original permite usar decodificación especulativa en los motores que la soporten.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica que la cuantización se validó con compuertas de igualdad byte a byte y no con una ejecución de perplejidad propia; las cifras de perplejidad de 4,03 a 4,54 corresponden a los niveles GGUF del repositorio hermano, no a este checkpoint.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 67,4 GB en disco (tres shards safetensors más 1,7 GB de cabeza MTP), por lo que la carga completa en memoria requiere del orden de esa cifra más overhead.
- GPU recomendadas: hardware Blackwell, según los tags `blackwell` y el formato NVFP4; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `transformers>=5.26` con `trust_remote_code=True`; conversión a GGUF con llama.cpp (`qwen4exp`); el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NVFP4 (este) | 35B totales / 3B activos | no disponible | safetensors NVFP4A16 | Apache-2.0 | Expertos en NVFP4, resto BF16; plantilla Turbo-Brilliance |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache-2.0 | Modelo base original de Alibaba/Qwen |
| DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x | 35B totales / 3B activos | no disponible | safetensors | Apache-2.0 | Paquete intermedio con plantilla Turbo-Brilliance; pesos sin cuantizar NVFP4 |
| Repositorio hermano `-NVFP4-MTP-GGUF` | 35B totales / 3B activos | no disponible | GGUF | Apache-2.0 | Derivado GGUF de este checkpoint; perplejidad 4,03–4,54 |

## Limitaciones y advertencias
- Es una cuantización de solo pesos sin calibración: el impacto en calidad no se ha medido con perplejidad sobre este checkpoint; solo hay compuertas de igualdad byte a byte.
- El formato NVFP4 está orientado a Blackwell; en GPUs sin soporte nativo puede requerir emulación o no funcionar.
- La plantilla Turbo-Brilliance es de DavidAU y no forma parte del modelo base; su uso está sujeto al aviso de atribución de su release.
- El autor advierte que la model card fue redactada por un asistente de IA y puede contener errores; conviene verificar hashes, tamaños y comandos contra los ficheros.
- No se dispone de datos de sesgos, riesgo de alucinación ni evaluación multilingüe en la información proporcionada.
- El recuento de parámetros no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Licencia Apache-2.0 en los pesos, igual que el modelo base; "Qwen" es marca de Alibaba y este repositorio no está afiliado ni respaldado por Alibaba.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en conversaciones largas sin consultar la configuración del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/esatapedico/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete intermedio con plantilla Turbo-Brilliance: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x
- Sitio del autor: https://www.esatapedico.com
