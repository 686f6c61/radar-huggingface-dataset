# Amazon-FAR/Ora-NVFP4

## Resumen

Ora-NVFP4 es la variante cuantizada en NVFP4/FP8 del modelo Ora-BF16, un modelo vision-language-action (VLA) de 9.000 millones de parametros desarrollado por Amazon-FAR (Amazon Frontier AI & Robotics). El modelo combina razonamiento en lenguaje natural con control motor de dos brazos roboticos a 30 Hz, lo que lo convierte en una politica de robotica de proposito general que integra percepcion visual, planificacion textual y accion motora en un unico modelo.

Esta version concreta aplica cuantizacion mixta NVFP4/FP8 mediante NVIDIA ModelOpt con calibracion AWQ-lite sobre observaciones reales de robot: los pesos MLP del decodificador se empaquetan en NVFP4 y las proyecciones de atencion y atencion lineal se almacenan en FP8 por fila. El resultado es un checkpoint de aproximadamente 10 GB, pensado para ejecutarse en GPU Blackwell con kernels mixtos NVFP4/FP8, reduciendo el coste de inferencia en entornos de robotica donde la latencia de control a 30 Hz es critica.

Su relevancia actual radica en que demuestra la viabilidad de cuantizacion agresiva de 4 bits en modelos VLA de 9B sin perder la capacidad de razonamiento y control en tiempo real, un paso necesario para desplegar politicas roboticas en hardware de borde con aceleracion Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion estandar y atencion lineal (vision-language-action) |
| Parametros totales | 9B (segun model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (MLP del decodificador) y FP8 por fila (proyecciones de atencion y atencion lineal) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 10,0 GB) |

## Arquitectura y entrenamiento

Ora es un modelo vision-language-action de 9B parametros que procesa observaciones de camara y emite tanto razonamiento en texto como comandos de accion para dos brazos roboticos a 30 Hz. La arquitectura combina capas de atencion estandar con capas de atencion lineal, lo que reduce el coste computacional en secuencias largas de observaciones y acciones. El modelo incluye un procesador de camara y tokenizadores separados para texto y para acciones, integrados en el mismo repositorio.

El checkpoint Ora-NVFP4 se obtiene a partir de Ora-BF16 mediante NVIDIA ModelOpt con calibracion AWQ-lite sobre observaciones de robot grabadas. Los pesos MLP del decodificador se empaquetan en NVFP4 y las proyecciones de atencion y atencion lineal se almacenan en FP8 por fila. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que el paper, el codigo de entrenamiento y la infraestructura de RL se publicaran proximamente.

## Capacidades

- Razonamiento en lenguaje natural: el modelo genera trazas de razonamiento textual antes de emitir acciones motoras.
- Control motor de dos brazos roboticos a 30 Hz.
- Percepcion visual mediante procesador de camara integrado.
- Tokenizacion especifica de acciones, ademas de la tokenizacion de texto.
- Modelo vision-language-action (VLA) de proposito general para robotica.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Manipulacion robotica de doble brazo en laboratorio: el modelo recibe imagenes de camara y emite comandos de accion a 30 Hz, adecuado para tareas de pick-and-place, ensamblaje o manipulacion de objetos deformables donde se requiere control coordinado de dos brazos.
- Razonamiento previo a la accion en tareas complejas: al generar trazas de razonamiento en texto antes de actuar, el modelo permite depurar y auditar por que el robot eligio una accion concreta, util en entornos de investigacion.
- Despliegue en hardware Blackwell: la cuantizacion NVFP4/FP8 reduce el checkpoint a unos 10 GB y aprovecha los kernels mixtos de GPU Blackwell, pensado para estaciones de robotica con aceleracion de borde.
- Investigacion en politicas VLA: el checkpoint sirve como referencia cuantizada para comparar el impacto de NVFP4/FP8 frente a Ora-BF16 en tareas de manipulacion.
- Integracion en pipelines de robotica con tokenizacion de acciones: el repositorio incluye el tokenizador de acciones, lo que facilita conectar el modelo a controladores de robot existentes.
- Evaluacion de cuantizacion en modelos de robotica: util para medir la degradacion de rendimiento entre BF16 y NVFP4/FP8 en tareas motoras reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 10,0 GB en safetensors, por lo que se necesita al menos ese espacio en VRAM mas overhead de activaciones y procesador de camara; no se dispone de cifra oficial.
- GPU recomendadas: GPU Blackwell, segun la model card, porque el runtime debe soportar los kernels mixtos NVFP4/FP8 de Ora.
- Compatibilidad con GPU de consumo: no disponible; la model card solo menciona Blackwell.
- Opciones de despliegue: no se especifican (vLLM, llama.cpp, Ollama o TGI no aparecen en la informacion). El modelo se distribuye como safetensors con procesador de camara y tokenizadores incluidos.
- Latencia y throughput: el modelo esta disenado para control a 30 Hz, pero no se publican cifras de latencia ni throughput por GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ora-NVFP4 | 9B | No disponible | Apache 2.0 | safetensors NVFP4/FP8 | Version cuantizada de Ora-BF16, requiere Blackwell |
| Ora-BF16 | 9B | No disponible | Apache 2.0 | safetensors BF16 | Modelo base sin cuantizar del mismo autor |
| Otros VLA de robotica | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias

- Requiere GPU Blackwell y un runtime que soporte los kernels mixtos NVFP4/FP8 de Ora; en otro hardware puede no ejecutarse o hacerlo con degradacion.
- La cuantizacion NVFP4/FP8 puede introducir perdida de precision frente a Ora-BF16; no se publican metricas de degradacion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion en el razonamiento textual.
- No se ha publicado la longitud de contexto, lo que limita la planificacion de despliegues con historiales largos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo esta orientado a robotica y su uso fuera de ese dominio no esta documentado.
- El paper, el codigo de entrenamiento y la infraestructura de RL estan pendientes de publicacion, lo que dificulta la reproducibilidad.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Amazon-FAR/Ora-NVFP4
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Web del proyecto: https://ora-omni.github.io
- GitHub: https://github.com/amazon-far/Ora#usage
- Coleccion de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
