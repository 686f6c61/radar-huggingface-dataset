# jakitliang/Echo-LFM2.5-1.2B-NPU

## Resumen

Echo-LFM2.5-1.2B-NPU es un export del modelo LFM2.5-1.2B-Instruct de Liquid AI en formato OpenVINO IR cuantizado a INT4, orientado a la ejecución en Intel NPU (redes neuronales integradas en procesadores Intel). Lo publica el usuario jakitliang en Hugging Face como parte del proyecto Echo, un software de inferencia local alojado en GitHub. No se trata de un export oficial de Liquid AI.

El modelo original es un modelo de generación de texto de 1,2 mil millones de parámetros con arquitectura propietaria de Liquid AI (familia LFM2.5), orientado a un uso dual como modelo instruct y para despliegue ligero. El export está pensado para entornos de inferencia en CPU/NPU acelerada por Intel, con un peso total del repositorio de aproximadamente 0,7 GB, lo que permite ejecutarlo en equipos con NPU Intel (Core Ultra y similares) sin necesidad de GPU dedicada.

Su relevancia radica en que ilustra la ruta de despliegue de un modelo fundación de 1,2B en formato OpenVINO INT4 para hardware Intel, un nicho con escasa oferta de modelos convertidos y validados. El repositorio incluye instrucciones de despliegue específicas para Echo, con el comando `echo_server.exe serve lfm2.5-1.2b-npu`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5 de Liquid AI; la model card de este export no detalla la arquitectura interna) |
| Parametros totales | 1.2B (según el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (export OpenVINO IR) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 en metadata de Hugging Face, pero la model card especifica LFM Open License v1.0 con limitación de uso comercial |
| Formato de pesos | OpenVINO IR (INT4), tokenizer y detokenizer también exportados a OpenVINO IR |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del export (más allá de ser un export OpenVINO IR del modelo base LFM2.5-1.2B-Instruct) ni sobre los datos de entrenamiento del modelo original. La model card del export no detalla el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO.

Lo que sí documenta la model card es el proceso de conversión: los pesos y el grafo del modelo base se convirtieron y cuantizaron a INT4, y el tokenizer y el detokenizer se exportaron a OpenVINO IR. El resultado es un conjunto de ficheros que se integran en la biblioteca de modelos de Echo bajo la ruta `models/lfm2.5-1.2b-npu`. La model card advierte explícitamente de que no es un export oficial de Liquid AI.

## Capacidades

- Generación de texto en modo instruct, heredadas del modelo base LFM2.5-1.2B-Instruct.
- Ejecución en Intel NPU mediante OpenVINO IR con cuantización INT4.
- Integración con el servidor de inferencia Echo (`echo_server.exe serve lfm2.5-1.2b-npu`).
- Capacidades adicionales del modelo base (tool calling, razonamiento, multilingüismo, etc.) no disponibles en la model card del export.

## Casos de uso

- Asistentes de texto locales en portátiles con NPU Intel: el modelo puede ejecutarse en equipos con procesadores Intel Core Ultra aprovechando la NPU, sin GPU dedicada, gracias al formato OpenVINO IR INT4 de 0,7 GB.
- Prototipado de aplicaciones con el ecosistema Echo: desarrolladores que ya usan el servidor Echo pueden probar un modelo de 1,2B cuantizado como base para experimentos de generación de texto en local.
- Validación de pipelines de cuantización OpenVINO: el repositorio sirve como referencia para equipos que quieran replicar el proceso de conversión de un modelo LFM2.5 a INT4 para NPU.
- Inferencia de bajo consumo en dispositivos de borde con NPU Intel: el tamaño reducido y la cuantización INT4 lo hacen adecuado para entornos con restricciones de memoria y energía.
- Generación de texto asistida en aplicaciones de escritorio: mediante el servidor Echo, se puede exponer un endpoint local para completar o redactar texto desde herramientas de escritorio.
- Evaluación comparativa de cuantización INT4 en NPU: permite medir latencia y calidad frente al modelo base en FP16/BF16 en el mismo hardware, como referencia para decidir cuantizaciones en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ocupación de memoria: el repositorio ocupa 0,7 GB en disco; el consumo en memoria en inferencia no está documentado, pero la cuantización INT4 y el tamaño de 1,2B sugieren una huella de aproximadamente 1 GB o inferior.
- Hardware destinatario: Intel NPU (por ejemplo, procesadores Intel Core Ultra); no se documentan GPU dedicadas como requisito.
- GPU consumer: no aplica según la model card; el export está orientado a NPU Intel, no a CUDA.
- Despliegue: servidor Echo; no se documentan otras opciones como vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Echo-LFM2.5-1.2B-NPU | 1.2B | no disponible | OpenVINO IR INT4 | LFM Open License v1.0 (con limitación comercial) | Hugging Face (jakitliang/Echo-LFM2.5-1.2B-NPU) |
| LiquidAI/LFM2.5-1.2B-Instruct | 1.2B | no disponible | safetensors (formato original) | LFM Open License v1.0 | Hugging Face (modelo base) |
| Otros modelos OpenVINO INT4 de ~1B-2B | variable | variable | OpenVINO IR INT4 | variable | no disponible en la información proporcionada |

No se dispone de datos de rendimiento comparativo ni de otros exports OpenVINO similares en la información proporcionada.

## Limitaciones y advertencias

- Licencia: la metadata de Hugging Face indica Apache-2.0, pero la model card especifica que los ficheros se rigen por la LFM Open License v1.0, que incluye limitaciones de uso comercial. La licencia del software Echo no se aplica a los ficheros del modelo. Hay que revisar la LFM Open License antes de cualquier uso comercial.
- Export no oficial: no está producido ni validado por Liquid AI; la calidad y fidelidad del modelo frente al original no están garantizadas por el autor del modelo base.
- Sin datos de benchmarks: no hay métricas publicadas de calidad, latencia ni throughput para este export.
- Ausencia de datos de idioma: no se documentan los idiomas soportados.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo de 1,2B, cabe esperar errores factuales en tareas de conocimiento.
- Integración limitada: las instrucciones de uso están ligadas al servidor Echo y no se documentan otras rutas de despliegue.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin evidencia de uso o validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jakitliang/Echo-LFM2.5-1.2B-NPU
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Proyecto Echo: https://github.com/jakitliang/echo
