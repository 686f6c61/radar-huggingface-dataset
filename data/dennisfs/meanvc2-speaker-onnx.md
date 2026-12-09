# DennisFs/MeanVC2-speaker-onnx

## Resumen

MeanVC2-speaker-onnx es un codificador de locutor (speaker encoder) exportado a ONNX que forma parte del sistema MeanVC2. Su funcion es convertir una grabacion de referencia de voz en un vector de locutor de 256 dimensiones, que el resto del pipeline MeanVC2 utiliza para preservar la identidad vocal en tareas de conversion de voz. El modelo combina un backbone WavLM-Large con una cabeza ECAPA-TDNN, una arquitectura habitual en verificacion de locutor por su capacidad de capturar caracteristicas paralinguisticas y de timbre.

El repositorio lo publica el usuario DennisFs y deriva de la conversion original de kiarina/MeanVC2-ONNX, tal como se indica en la model card. Se distribuyen dos variantes: un grafo FP32 de 1,3 GB y un grafo INT8 de 387 MB, ambos con entrada de audio mono a 16 kHz y salida de embedding sin normalizacion L2, replicando el comportamiento del script `preprocess/extract_spk_emb.py` del proyecto original.

La relevancia practica del artefacto es acotada pero clara: no es un modelo generativo ni un LLM, sino un componente de inferencia especializado que se puede incrustar en pipelines de conversion de voz o verificacion biomedica sin depender de PyTorch. La cuantizacion INT8 reduce el peso a menos de un tercio y acelera la inferencia aproximadamente 2,4 veces en CPU, con una similitud coseno respecto al original de 0,9992 a 0,9996.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WavLM-Large (backbone) + ECAPA-TDNN (cabeza de embedding) |
| Parametros totales | no disponible (repo de 1,7 GB en dos variantes ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada truncada a los primeros 15 s de audio |
| Tipos de cuantizacion | FP32 y INT8 |
| Idiomas soportados | no disponible (modelo acustico independiente del idioma) |
| Licencia | CC BY-SA 3.0 |
| Formato de pesos | ONNX (`speaker.onnx` FP32, `speaker.int8.onnx` INT8) |

## Arquitectura y entrenamiento

El modelo es un encoder de locutor en dos etapas. El backbone es WavLM-Large, un transformer preentrenado sobre habla que aprende representaciones robustas frente a ruido y variabilidad de canal. Sobre sus representaciones se aplica una cabeza ECAPA-TDNN, que agrega estadisticas de orden superior mediante atencion por canales y produce un embedding de 256 dimensiones. La salida es un vector crudo, sin normalizacion L2, identico al que genera el script de preprocesado del proyecto MeanVC2 original.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o horas de audio, ni sobre si hubo ajuste fino con RLHF o DPO (no aplicable en este tipo de modelo). La model card solo documenta el proceso de conversion a ONNX y la validacion numerica frente a la implementacion PyTorch upstream. El preprocesado requerido es: decodificar el audio, promediar canales a mono, remuestrear a 16 kHz si es necesario y truncar a los primeros 15 segundos. La verificacion de integridad se realiza con `SHA256SUMS`.

## Capacidades

- Extraccion de embeddings de locutor de 256 dimensiones a partir de audio mono a 16 kHz.
- Verificacion e identificacion de locutor mediante comparacion de embeddings (similitud coseno).
- Preservacion de identidad vocal en pipelines de conversion de voz (uso previsto dentro de MeanVC2).
- Inferencia en CPU sin dependencia de PyTorch, gracias al formato ONNX.
- Dos variantes de precision: FP32 para maxima fidelidad e INT8 para despliegue ligero.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de capacidades de vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Conversion de voz con preservacion de identidad: el encoder genera el vector de locutor de la grabacion de referencia que MeanVC2 utiliza para condicionar la sintesis; es su funcion nativa y el motivo por el que se distribuye.
- Verificacion biomedica de locutor en aplicaciones de acceso: se comparan embeddings de dos grabaciones con similitud coseno para autenticar a un usuario, con la ventaja de que el modelo corre en CPU via ONNX Runtime.
- Diarizacion de hablantes: combinado con un clustering sobre los embeddings de 256 dimensiones, permite segmentar reuniones o llamadas por participante sin GPU dedicada.
- Preprocesado por lotes en servidores sin GPU: la variante INT8 de 387 MB cabe en contenedores modestos y procesa audio a 16 kHz con un coste de memoria reducido.
- Integracion en pipelines de conversion de voz existentes: al replicar exactamente la salida del script upstream, se puede sustituir la extraccion en PyTorch por el grafo ONNX sin recalibrar el resto del sistema.
- Prototipado de sistemas de personalizacion de voz (TTS con voz clonada) en entornos de investigacion con recursos limitados, usando la variante FP32 cuando la fidelidad numerica sea critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas de fidelidad frente a la implementacion PyTorch upstream, medidas en CPU:

| Variante | Diferencia absoluta maxima | Similitud coseno | Velocidad relativa |
|---|---|---|---|
| FP32 | ~3e-6 | >= 0,9999998 | referencia |
| INT8 | 0,012 - 0,019 | 0,9992 - 0,9996 | ~2,4x mas rapida |

## Requisitos de hardware

- VRAM estimada: no aplica en el caso de ejecucion en CPU; en GPU, la variante FP32 requiere aproximadamente 1,3 GB de memoria para los pesos y la INT8 unos 387 MB, mas el espacio de activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre para FP32; para INT8, basta una GPU integrada o incluso CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1050 en adelante) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con soporte directo de los grafos `speaker.onnx` y `speaker.int8.onnx`.
- Latencia y throughput: no disponibles de forma absoluta; la model card solo indica que INT8 es aproximadamente 2,4 veces mas rapida que FP32 en CPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Embedding | Contexto de audio | Licencia | Formato |
|---|---|---|---|---|---|
| MeanVC2-speaker-onnx | WavLM-Large + ECAPA-TDNN | 256 dim | 15 s (truncado) | CC BY-SA 3.0 | ONNX |
| SpeechBrain ECAPA-TDNN | ECAPA-TDNN | 192 dim | variable | Apache 2.0 | PyTorch |
| WeSpeaker ResNet | ResNet | 256 dim | variable | Apache 2.0 | PyTorch/ONNX |
| WavLM-Large base | WavLM-Large | 1024 dim (capas) | variable | MIT | PyTorch |

La comparativa se limita a caracteristicas estructurales; no se dispone de resultados de benchmarks de este artefacto frente a las alternativas, por lo que no es posible comparar rendimiento de verificacion (EER, minDCF).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de WavLM, puede heredar sesgos de dominio, acento y canal del corpus de preentrenamiento.
- Riesgo de alucinacion: no aplica como modelo generativo, pero la calidad del embedding puede degradarse con audio ruidoso, musica de fondo o locutores fuera de dominio.
- Limitaciones de contexto: el audio se trunca a los primeros 15 segundos, por lo que grabaciones mas largas pierden informacion de la parte final.
- Limitaciones de idioma: no se declara cobertura idiomatica; al ser un encoder acustico, el rendimiento depende del dominio de audio mas que del idioma, pero no hay garantias documentadas.
- Restricciones de licencia: CC BY-SA 3.0 exige atribucion y compartir bajo la misma licencia las obras derivadas; conviene revisar `NOTICE` y `licenses/` antes de uso comercial.
- Caveat de produccion: la salida es un embedding crudo sin normalizacion L2; cualquier comparacion debe normalizarse explicitamente o usar la metrica adecuada.
- El repositorio no incluye pipeline declarado, no tiene descargas ni likes y su fecha de creacion es futura respecto a la redaccion de esta ficha, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DennisFs/MeanVC2-speaker-onnx
- Conversion original referenciada: https://huggingface.co/kiarina/MeanVC2-ONNX
