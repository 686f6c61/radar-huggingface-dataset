# fritskarl/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled-text-oQ4e-mtp

## Resumen

Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled-text-oQ4e-mtp es una cuantizacion de 4 bits en formato MLX de un modelo derivado de la familia Qwen3.5, concretamente una variante MoE (mixture of experts) de 35.505.251.456 parametros totales con aproximadamente 3.000 millones de parametros activos por token (el sufijo A3B lo indica). El modelo original fue publicado por el usuario lordx64 y consiste en una destilacion de razonamiento a partir de un modelo de referencia que el autor denomina Claude-4.7-Opus, aplicada sobre una base Qwen3.5 MoE. Esta version concreta la publica fritskarl, centrada en inferencia local sobre hardware Apple Silicon mediante el framework MLX.

El interes practico de esta ficha radica en que ejemplifica el ecosistema de modelos derivados y cuantizados que proliferan en Hugging Face: un modelo base grande se destila, se cuantiza a 4 bits con precision mixta y se empaqueta para un runtime especifico. El resultado es un artefacto de 20,9 GB que puede ejecutarse en equipos con memoria unificada de gama alta (Mac Studio, MacBook Pro con 32-64 GB), algo impensable para el modelo sin cuantizar.

La relevancia es doble: por un lado demuestra el flujo de trabajo de cuantizacion oQ (oMLX v0.5.0.dev3) con tamano de grupo 64; por otro, ilustra los riesgos de trazabilidad de los modelos derivados, ya que la model card no documenta la licencia, los idiomas, la composicion del dataset de destilacion ni los resultados de evaluacion. Se recomienda tratarlo como material experimental y verificar la licencia del modelo base antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo qwen3_5_moe) |
| Parametros totales | 35.505.251.456 (35,5 B) |
| Parametros activos | Aproximadamente 3 B (indicado por el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64, precision mixta (oQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (repo de 20,9 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer con capas de mezcla de expertos (MoE), identificado en los metadatos como `qwen3_5_moe`. La variante A3B implica que, aunque el modelo almacena 35,5 B de parametros, solo activa en torno a 3 B por token, lo que reduce drasticamente el coste computacional por paso de decodificacion frente a un modelo denso del mismo tamano. Esta es la misma estrategia de eficiencia que emplean otras familias MoE de Qwen.

El proceso de entrenamiento original no esta documentado en la informacion disponible. Por el nombre se deduce una destilacion de razonamiento (reasoning distillation) a partir de un modelo profesor denominado Claude-4.7-Opus, sobre una base Qwen3.5. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La version aqui descrita aplica una cuantizacion de 4 bits con precision mixta mediante la herramienta oQ (oMLX v0.5.0.dev3), con tamano de grupo 64, e incluye el componente MTP (multi-token prediction) pero omite el adaptador de vision, por lo que es exclusivamente texto.

## Capacidades

- Generacion de texto y razonamiento multi-paso, presumiblemente con modo de pensamiento heredado de la destilacion (etiquetas think), aunque no se detalla en la model card.
- Razonamiento matematico y logico, segun la orientacion tipica de los modelos destilados de razonamiento.
- Generacion de codigo, esperable en la familia Qwen, aunque sin confirmacion explicita.
- Prediccion multi-token (MTP) incluida en el artefacto, lo que puede acelerar la decodificacion.
- Solo texto: sin capacidades de vision, audio ni multimodalidad en esta version.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamano de 20,9 GB permiten ejecutar el modelo en Mac con memoria unificada de 32 GB o superior, ideal para desarrolladores que quieren un asistente de razonamiento sin depender de la nube.
- Prototipado de pipelines de razonamiento: util para experimentar con tecnicas de destilacion y comparar el comportamiento de un modelo destilado frente a su base, en entornos de investigacion.
- Generacion de codigo asistida en local: si el modelo conserva las capacidades de la familia Qwen, puede integrarse en editores y CLI para autocompletado y explicacion de codigo sin enviar datos a terceros.
- Evaluacion de cuantizacion: sirve como banco de pruebas para medir la perdida de calidad de una cuantizacion 4 bits con group size 64 frente al modelo en mayor precision.
- Educacion y experimentacion: permite estudiar el efecto de la destilacion de razonamiento en un modelo MoE de tamano medio en un equipo de sobremesa.
- Despliegue de bajo coste en estaciones de trabajo: al activar solo unos 3 B de parametros por token, el coste por inferencia es bajo, adecuado para tareas por lotes de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 20,9 GB, por lo que se necesita al menos 24 GB de memoria libre; se recomienda 32 GB o mas para dejar margen al contexto y a los buffers de MLX.
- GPU recomendadas: Apple Silicon con memoria unificada (M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max) por el formato MLX. En GPU NVIDIA no es directamente compatible sin reconvertir los pesos.
- Cabe en GPU de consumo: si, en equipos Apple con 32 GB o mas; en NVIDIA consumer (RTX 4090 de 24 GB) requeriria conversion de formato y ajuste fino de memoria.
- Opciones de despliegue: MLX (mlx-lm) es el runtime nativo; para otros entornos habria que reconvertir a GGUF o safetensors estandar.
- Latencia y throughput: no disponibles; al ser un MoE con ~3 B activos se espera una decodificacion notablemente mas rapida que un denso de 35 B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (oQ4e) | 35,5 B | ~3 B | no disponible | no disponible | MLX safetensors 4 bits |
| Qwen3-30B-A3B (referencia de familia) | 30 B | ~3 B | 32k-128k (segun variante) | Apache 2.0 (tipico) | safetensors/GGUF |
| Modelo base lordx64 (sin cuantizar) | 35,5 B | ~3 B | no disponible | no disponible | safetensors |

La comparacion con Qwen3-30B-A3B es orientativa: comparte el patron MoE de ~3 B activos, pero no se dispone de datos de rendimiento de este derivado para contrastar. No disponible informacion adicional de benchmarks comparativos.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial; hay que verificar la licencia del modelo base y del modelo original de lordx64.
- Trazabilidad limitada: no se documentan datos de entrenamiento, idiomas ni evaluaciones, lo que dificulta validar su calidad.
- Riesgo de alucinacion: inherente a los modelos destilados de razonamiento, especialmente en dominios factuales.
- Solo texto: sin adaptador de vision, no apto para tareas multimodales.
- Cuantizacion agresiva: 4 bits con group size 64 puede degradar tareas sensibles a precision (matematicas complejas, codigo largo).
- Dependencia de MLX: el formato limita el despliegue a hardware Apple o requiere conversion previa.
- Modelo derivado y no oficial: no cuenta con el respaldo del equipo Qwen ni de Anthropic; el nombre "Claude-4.7-Opus" es una etiqueta del autor y no implica afiliacion.
- Contexto e idiomas desconocidos: no se puede garantizar un rendimiento multilingue ni una ventana de contexto concreta.

## Enlaces

- Hugging Face: https://huggingface.co/fritskarl/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled-text-oQ4e-mtp
- Modelo original (lordx64): https://huggingface.co/lordx64/Qwen3.6-35B-A3B-Claude-4.7-Opus-Reasoning-Distilled
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Perfil del autor: https://huggingface.co/fritskarl
- Perfil en X del autor: https://x.com/FritsKarl
