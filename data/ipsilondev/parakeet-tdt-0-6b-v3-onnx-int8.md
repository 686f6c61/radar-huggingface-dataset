# ipsilondev/parakeet-tdt-0.6b-v3-onnx-int8

## Resumen

Parakeet TDT 0.6B v3 (ONNX, int8) es una distribucion del modelo de reconocimiento automatico del habla (ASR) Parakeet TDT 0.6B v3 desarrollado originalmente por NVIDIA, empaquetado en formato ONNX con cuantizacion int8 para su ejecucion mediante ONNX Runtime. El repositorio lo publica el usuario ipsilondev como espejo (mirror) de la conversion realizada por istupakov, y se utiliza como asset pack bajo demanda en la aplicacion Android WhoSaidNotes.

Se trata de un modelo de tipo NeMo Conformer con decoder TDT (Token-and-Duration Transducer), con aproximadamente 0,6 mil millones de parametros, orientado a transcripcion de voz a texto. El paquete incluye unicamente el encoder y el decoder-joint en int8, el preprocesador de 128 filtros mel y el vocabulario; los ficheros son copias sin modificar del repositorio de origen.

Su relevancia actual radica en que ofrece un pipeline ASR completo y ligero en ONNX int8, apto para despliegue en dispositivos con recursos limitados (incluido movil) sin necesidad de infraestructura GPU, manteniendo la licencia permisiva CC-BY-4.0 del modelo original de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer con decoder TDT (Token-and-Duration Transducer) |
| Parametros totales | aproximadamente 0,6 mil millones (0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (encoder y decoder-joint) |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (ejecutable con onnxruntime) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NeMo Conformer, un transformer convolucional desarrollado por NVIDIA dentro del framework NeMo, combinado con un decoder de tipo TDT (Token-and-Duration Transducer). El decoder TDT predice conjuntamente tokens y duraciones, lo que permite un alineamiento mas eficiente que los transducers clasicos y reduce el coste computacional en la decodificacion. El preprocesador emplea 128 filtros mel como representacion de entrada.

No se dispone en la informacion proporcionada de detalles sobre el volumen de datos de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o ajuste fino supervisado. La version distribuida en este repositorio es una conversion a ONNX con cuantizacion int8 de los pesos del modelo original de NVIDIA, sin cambios en los ficheros respecto al repositorio intermedio de istupakov.

## Capacidades

- Reconocimiento automatico del habla (voz a texto) mediante arquitectura Conformer-TDT.
- Procesamiento de audio con preprocesador de 128 filtros mel incluido en el paquete.
- Ejecucion en ONNX Runtime, lo que permite despliegue en CPU y en dispositivos moviles (la app Android WhoSaidNotes lo usa como asset pack bajo demanda).
- Modelo ligero (aproximadamente 0,7 GB de repositorio) adecuado para inferencia en entornos con recursos limitados.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento explicito.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de notas de voz en aplicaciones moviles: el modelo se integra como asset pack bajo demanda en una app Android (WhoSaidNotes), permitiendo transcribir grabaciones en el propio dispositivo sin enviar audio a servidores externos.
- Subtitulado automatico de reuniones y entrevistas: al ejecutarse en ONNX Runtime sobre CPU, puede desplegarse en servidores modestos para generar transcripciones de audio de forma economica.
- Procesamiento por lotes de archivos de audio en pipelines de datos: su formato ONNX int8 facilita la integracion en flujos automatizados de transcripcion masiva.
- Sistemas de dictado y accesibilidad: permite convertir voz a texto en aplicaciones de escritorio o web mediante onnxruntime, con latencia contenida por la cuantizacion int8.
- Indexacion y busqueda de contenido hablado: transcripcion de archivos de audio para alimentar motores de busqueda o sistemas de recuperacion de informacion.
- Prototipado rapido de funcionalidades ASR: al ser un paquete ONNX autocontenido (encoder, decoder-joint, preprocesador y vocabulario), reduce el trabajo de integracion frente a frameworks completos como NeMo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo de aproximadamente 0,6B parametros en int8, el peso de los tensores ronda los 0,6-0,7 GB, por lo que la huella de memoria es reducida.
- GPU recomendadas: no disponible; el formato ONNX Runtime permite ejecucion en CPU y en GPU compatibles con los execution providers de ONNX Runtime.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano reducido del modelo en int8, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: ONNX Runtime (libreria declarada del repositorio); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este paquete.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B v3 (ONNX int8, este repo) | aprox. 0,6B | no disponible | ONNX int8 | CC-BY-4.0 | Mirror de istupakov; encoder, decoder-joint, preprocesador y vocabulario |
| nvidia/parakeet-tdt-0.6b-v3 | aprox. 0,6B | no disponible | no disponible | CC-BY-4.0 | Modelo original de NVIDIA en NeMo |
| istupakov/parakeet-tdt-0.6b-v3-onnx | aprox. 0,6B | no disponible | ONNX | CC-BY-4.0 | Conversion ONNX de origen del presente mirror |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un mirror: los ficheros son copias sin modificar del repositorio de istupakov, por lo que cualquier incidencia debe contrastarse con el origen.
- Solo incluye encoder y decoder-joint int8, preprocesador de 128 mel y vocabulario; no incorpora otros componentes o variantes del modelo original.
- No se documentan los idiomas soportados ni el rendimiento por idioma; la cobertura multilingue no puede asumirse.
- Riesgo de errores de transcripcion en audio con ruido, acentos marcados o vocabulario especializado; no se aportan metricas de WER en la informacion disponible.
- La cuantizacion int8 puede introducir una ligera perdida de precision frente a los pesos originales en precision completa.
- Licencia CC-BY-4.0: permite uso comercial y modificacion con atribucion; es necesario citar a NVIDIA y a los autores de la conversion.
- No se documentan sesgos especificos ni evaluaciones de robustez en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ipsilondev/parakeet-tdt-0.6b-v3-onnx-int8
- Conversion ONNX de origen: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
