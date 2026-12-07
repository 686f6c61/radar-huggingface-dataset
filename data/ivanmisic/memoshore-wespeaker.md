# ivanmisic/memoshore-wespeaker

## Resumen

`ivanmisic/memoshore-wespeaker` no es un modelo de lenguaje, sino una copia sin modificaciones del modelo de embeddings de locutor WeSpeaker `en_voxceleb_resnet34_LM` en formato ONNX, tal y como lo publica el proyecto sherpa-onnx (k2-fsa). El autor del repositorio lo aloja para poder descargarlo mediante un commit fijo, lo que garantiza reproducibilidad en pipelines de produccion. El modelo original lo desarrolla el equipo WeSpeaker (wenet-e2e) y se distribuye bajo licencia CC BY 4.0.

El modelo resuelve la tarea de *speaker verification* y *speaker diarization*: convierte un segmento de audio en un vector de embedding (d-vector) que representa la identidad del locutor. Con esos vectores se puede comparar similitud entre segmentos (verificacion 1:1) o agrupar segmentos por locutor (diarizacion). Es relevante porque es un componente ligero y probado que se integra directamente con el ecosistema sherpa-onnx para reconocimiento de voz con separacion de hablantes.

El binario ONNX ocupa 26.530.550 bytes (unos 25,3 MB), lo que corresponde a una red ResNet34 con pooling estadistico (LM, *large margin*) entrenada sobre VoxCeleb. No hay informacion sobre contexto, cuantizacion ni idiomas porque no aplica: es un extractor de embeddings de audio, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet34 con pooling estadistico y perdida *large margin* (WeSpeaker) |
| Parametros totales | no disponible (el binario ONNX pesa 26.530.550 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de embeddings de audio) |
| Tipos de cuantizacion | no disponible (se distribuye en FP32 ONNX) |
| Idiomas soportados | no disponible (independiente del idioma; entrenado en VoxCeleb, mayoritariamente ingles) |
| Licencia | CC BY 4.0 (modelo); Apache 2.0 (toolkit WeSpeaker) |
| Formato de pesos | ONNX (`wespeaker_en_voxceleb_resnet34_LM.onnx`) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet34 adaptada a espectrogramas de audio, con una capa de *statistics pooling* que agrega las activaciones temporales en un vector de dimension fija, y entrenamiento con una funcion de perdida *large margin* (LM). El resultado es un embedding de locutor que se compara mediante similitud coseno. El modelo fue entrenado por el equipo WeSpeaker sobre el dataset VoxCeleb, que su sitio web describe como destinado a fines de investigacion.

La conversion a ONNX la realiza el proyecto sherpa-onnx, que publica el fichero en su release de modelos de reconocimiento de hablante. Este repositorio de ivanmisic no modifica los pesos: solo replica el binario para fijarlo por commit. El SHA-256 documentado es `e9848563da86f263117134dfd7ad63c92355b37de492b55e325400c9d9c39012`, lo que permite verificar integridad en la descarga.

## Capacidades

- Extraccion de embeddings de locutor a partir de audio (d-vectors).
- Verificacion de locutor 1:1 mediante similitud coseno entre embeddings.
- Diarizacion de hablantes (quien habla y cuando) cuando se combina con un sistema de segmentacion.
- Integracion nativa con sherpa-onnx para pipelines de ASR con separacion de hablantes.
- Independencia del contenido linguistico: procesa caracteristicas acusticas, no texto.
- Inferencia ONNX portable en CPU y GPU mediante ONNX Runtime.
- No soporta tool calling, agentes, generacion de texto ni vision.

## Casos de uso

- Diarizacion en transcripciones de reuniones: combinado con un ASR como Whisper o sherpa-onnx, se asignan etiquetas de locutor a cada segmento para producir actas con intervenciones separadas.
- Verificacion de identidad por voz en autenticacion telefonica: se compara el embedding de una frase de desafio con el vector de referencia del usuario mediante umbral de similitud coseno.
- Indexacion y busqueda de archivos de audio: se generan embeddings por segmento y se buscan coincidencias de locutor en un archivo historico de grabaciones.
- Control de calidad en centros de llamadas: se verifica que el agente que atiende coincide con el locutor registrado y se detectan suplantaciones.
- Etiquetado de datasets de audio: se agrupan segmentos por locutor para construir corpus anotados de forma semiautomatica antes de entrenar otros modelos.
- Moderacion y analisis forense de audio: se comparan muestras para determinar si dos grabaciones pertenecen a la misma persona, con la cautela de que no es prueba pericial.
- Preprocesado en sistemas de subtitulado en directo: se identifica el cambio de hablante para segmentar y colorear subtitulos en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas EER (equal error rate) ni tasas de diarizacion para este binario concreto; habria que consultar la documentacion de WeSpeaker y sherpa-onnx para obtener cifras de referencia sobre VoxCeleb.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32; el modelo ONNX pesa unos 25 MB y las activaciones para segmentos cortos son pequenas.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (RTX 3060 en adelante); para lotes grandes, A100 o H100 no aportan ventaja significativa por el tamano reducido.
- Cabe en cualquier GPU de consumo e incluso en CPU: es viable en Raspberry Pi y dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime, sherpa-onnx (C++, Python, Android, iOS), y envoltorios propios en Python.
- Latencia y throughput: no disponibles en la informacion proporcionada; en CPU moderna se espera procesamiento en tiempo real o mas rapido para segmentos de pocos segundos, pero no hay cifras oficiales en la ficha.

## Comparativa con modelos similares

| Modelo | Arquitectura | Embedding | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| WeSpeaker ResNet34-LM (este repo) | ResNet34 + LM | no disponible | CC BY 4.0 | ONNX | Hugging Face / GitHub sherpa-onnx |
| WeSpeaker ResNet34 (sin LM) | ResNet34 | no disponible | CC BY 4.0 | PyTorch / ONNX | GitHub WeSpeaker |
| ECAPA-TDNN (SpeechBrain) | ECAPA-TDNN | 192 | Apache 2.0 | PyTorch | Hugging Face |
| pyannote/embedding | ResNet (segun version) | 512 | MIT (segun version) | PyTorch | Hugging Face |

La comparacion cuantitativa de EER no esta disponible en la informacion proporcionada; las alternativas se listan por categoria y licencia, no por rendimiento verificado.

## Limitaciones y advertencias

- El modelo esta entrenado sobre VoxCeleb, mayoritariamente en ingles y con condiciones de grabacion de YouTube; el rendimiento puede degradarse en otros idiomas, acentos o canales telefonicos.
- No es un sistema de identificacion biometrica certificado: los embeddings pueden verse afectados por ruido, codecs y duracion del segmento, y no deben usarse como unica prueba en decisiones de seguridad.
- Riesgo de falsos positivos en voces similares (gemelos, familiares) y de falsos negativos con cambios de canal o estados de animo.
- La licencia CC BY 4.0 exige atribucion al equipo WeSpeaker y a sherpa-onnx; el uso comercial esta permitido con atribucion, pero los datos de entrenamiento (VoxCeleb) se describen como de investigacion, lo que conviene revisar antes de un despliegue comercial.
- El repositorio no incluye la model card completa ni los ficheros de licencia del upstream; hay que consultar el release original de sherpa-onnx.
- No dispone de soporte para texto, contexto ni generacion: cualquier expectativa de LLM es incorrecta.
- El autor del repositorio no respalda ni garantiza el modelo; es una copia de conveniencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ivanmisic/memoshore-wespeaker
- Fichero ONNX upstream: https://github.com/k2-fsa/sherpa-onnx/releases/download/speaker-recongition-models/wespeaker_en_voxceleb_resnet34_LM.onnx
- Proyecto WeSpeaker: https://github.com/wenet-e2e/wespeaker
- Proyecto sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Dataset VoxCeleb: https://www.robots.ox.ac.uk/~vgg/data/voxceleb/
