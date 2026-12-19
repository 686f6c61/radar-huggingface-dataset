# Amazon-FAR/Ora-DFlash2-FP8

## Resumen

Ora-DFlash2-FP8 es la version cuantizada a FP8 (E4M3) del drafter DFlash2 de Ora, un modelo de 9.000 millones de parametros desarrollado por Amazon-FAR que razona en palabras y controla dos brazos roboticos a 30 Hz. El modelo no genera directamente las acciones del robot: propone bloques de tokens que la politica de Ora verifica y convierte en comandos motores, funcionando como un componente de decodificacion especulativa dentro del pipeline de control.

La version FP8 se obtiene cuantizando proyecciones seleccionadas del checkpoint BF16 original (Amazon-FAR/Ora-DFlash2-BF16), incluidas las matrices de atencion y MLP, con una escala por fila de salida. El repositorio ocupa 1,7 GB en formato safetensors. Esta pensada para GPUs y runtimes que aceleran FP8 de forma nativa, como H100 o H200, donde reduce el coste de memoria y latencia del drafter sin salir del ecosistema de inferencia de alto rendimiento.

Su relevancia actual reside en el nicho de control robotico en tiempo real: la combinacion de razonamiento en lenguaje natural con generacion de acciones a 30 Hz exige latencias muy bajas, y el uso de un drafter cuantizado a FP8 es una via directa para cumplir ese presupuesto en hardware de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del repositorio); drafter de decodificacion especulativa |
| Parametros totales | No disponible (la model card indica que Ora es un modelo de 9B, pero no desglosa los parametros del drafter DFlash2) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (E4M3) con una escala por fila de salida, aplicada a proyecciones de atencion y MLP seleccionadas |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa: propone bloques de tokens candidatos que la politica de Ora verifica antes de producir las acciones del robot. Los tags del repositorio lo sitúan en la familia Qwen3, y la cuantizacion FP8 se aplica sobre proyecciones seleccionadas del checkpoint BF16, incluyendo pesos de atencion y MLP, con una escala por fila de salida para limitar la perdida de precision.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales del drafter. La model card indica que el paper, el codigo de entrenamiento y la infraestructura de RL estan pendientes de publicacion.

## Capacidades

- Generacion de bloques de tokens candidatos para decodificacion especulativa, verificados por la politica de Ora.
- Razonamiento en palabras como parte del pipeline de control del modelo Ora completo.
- Control de dos brazos roboticos a 30 Hz a traves de la politica verificadora (no de forma autonoma por parte del drafter).
- Integracion en el ecosistema de inferencia de alto rendimiento con aceleracion FP8 nativa (H100, H200).
- Soporte de tool calling, function calling, agentes, vision, audio o modo de pensamiento: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Control robotico en tiempo real: el drafter propone bloques de tokens que la politica de Ora verifica para emitir acciones a 30 Hz; su cuantizacion FP8 reduce la latencia del bucle de control en GPUs con aceleracion nativa.
- Decodificacion especulativa en produccion: se usa como modelo auxiliar para acelerar la generacion de la politica Ora en despliegues sobre H100 o H200, donde FP8 es el formato de menor precision acelerado de forma nativa.
- Investigacion en robotica con razonamiento en lenguaje: permite reproducir el pipeline Ora (razonamiento verbal mas acciones motoras) con un checkpoint mas ligero en memoria que el BF16.
- Evaluacion de cuantizacion FP8 en drafters: sirve como caso de estudio para medir el impacto de la cuantizacion por fila en la tasa de aceptacion de tokens especulativos.
- Prototipos de manipulacion bimanual: el pipeline Ora completo puede emplearse en tareas de dos brazos simuladas o reales, con el drafter FP8 como componente de generacion.
- Integracion en demos interactivas: la demo publica en Hugging Face Spaces permite probar el sistema Ora sin desplegar infraestructura propia.
- Benchmarking de latencia en inferencia robotica: util para comparar el coste de un drafter FP8 frente a BF16 en presupuestos de 30 Hz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El repositorio pesa 1,7 GB en FP8, pero la model card advierte que el recuento de parametros no esta verificado y no debe inferirse el tamano a partir de el.
- GPU recomendadas: H100 o H200, segun la model card, por ser las GPUs donde FP8 (E4M3) se acelera de forma nativa.
- Compatibilidad con GPU de consumo: no disponible; la model card no menciona RTX 4090 ni otras GPUs consumer.
- Opciones de despliegue: no se especifican en la informacion disponible (vLLM, llama.cpp, Ollama o TGI no aparecen mencionados).
- Latencia y throughput: no disponibles; el unico dato de rendimiento es el objetivo del sistema completo de 30 Hz para el control de los brazos roboticos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ora-DFlash2-FP8 | No disponible (Ora completo: 9B) | No disponible | Apache-2.0 | safetensors (FP8 E4M3) | Drafter cuantizado para el pipeline robotico Ora |
| Ora-DFlash2-BF16 | No disponible (Ora completo: 9B) | No disponible | Apache-2.0 | safetensors (BF16) | Checkpoint base sin cuantizar del que deriva este modelo |
| Otros drafters de decodificacion especulativa | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion sobre modelos alternativos de la misma categoria (drafters para control robotico o decodificacion especulativa) en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo es un drafter: no produce acciones roboticas por si mismo; depende de la politica de Ora para verificar los tokens propuestos.
- La cuantizacion FP8 puede degradar la tasa de aceptacion de tokens especulativos frente al checkpoint BF16; no se han publicado mediciones al respecto.
- La model card recomienda FP8 solo cuando es la menor precision acelerada de forma nativa por la GPU y el runtime; en otro hardware puede no aportar ventaja.
- El recuento de parametros del repositorio no esta verificado, por lo que no deben inferirse requisitos de VRAM a partir de el.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto.
- La licencia Apache-2.0 permite uso comercial, pero no se detallan restricciones adicionales especificas del proyecto.
- El paper, el codigo de entrenamiento y la infraestructura de RL estan pendientes de publicacion, lo que limita la reproducibilidad y la evaluacion independiente.
- El modelo tiene 302 descargas y 0 likes en Hugging Face, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Amazon-FAR/Ora-DFlash2-FP8
- Checkpoint base BF16: https://huggingface.co/Amazon-FAR/Ora-DFlash2-BF16
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Sitio del proyecto: https://ora-omni.github.io
- GitHub: https://github.com/amazon-far/Ora#usage
- Coleccion de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
