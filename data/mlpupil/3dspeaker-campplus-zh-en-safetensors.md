# mlpupil/3dspeaker-campplus-zh-en-safetensors

## Resumen

3dspeaker-campplus-zh-en-safetensors es una conversion al formato safetensors del modelo de verificacion de hablante CAM++ bilingue (chino e ingles) publicado originalmente por Alibaba Tongyi Lab dentro del proyecto 3D-Speaker, bajo el identificador `iic/speech_campplus_sv_zh_en_16k-common_advanced`. No es un modelo de lenguaje generativo, sino un extractor de embeddings de hablante: recibe audio a 16 kHz y devuelve un vector de 192 dimensiones normalizado en L2 que representa la identidad vocal del locutor. El autor de esta ficha, mlpupil, se limita a reconvertir los pesos originales (`campplus_cn_en_common.pt`) a safetensors para eliminar la dependencia de pickle en Python, sin modificar la arquitectura ni los pesos.

El modelo resuelve tareas de speaker verification (comprobar si dos fragmentos de audio pertenecen al mismo hablante) y sirve como bloque de embeddings para sistemas de diarizacion (segmentar una conversacion por locutor). Es relevante porque CAM++ es una arquitectura compacta y eficiente, pensada para produccion en tiempo real, y porque la conversion a safetensors facilita su integracion en pipelines modernos de inferencia con carga segura de pesos.

La informacion disponible es escasa: el repositorio ocupa 0,0 GB en el momento de la consulta, no registra descargas ni likes, y la model card solo documenta el proceso de conversion. No se han publicado datos de entrenamiento, benchmarks ni requisitos de hardware en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CAM++ (speaker embedding network, 16 kHz) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino e ingles (bilingue, segun el nombre del modelo upstream) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (937 tensores, fichero `campplus_cn_en.safetensors`, 27.831.897 bytes) |

## Arquitectura y entrenamiento

CAM++ es una red neuronal convolucional disenada especificamente para extraccion de embeddings de hablante. La entrada es audio a 16 kHz representado como log-Fbank de 80 dimensiones con normalizacion de media por enunciado (CMN), y la salida es un embedding de 192 dimensiones normalizado en L2. La arquitectura CAM++ introduce bloques convolucionales con atencion contextual y agregacion estadistica para capturar caracteristicas de identidad vocal robustas a variaciones de canal y ruido. El fichero convertido contiene 937 tensores y su SHA-256 es `e9fd6a7ad9a08c7e68b5844f9852fee7d4eeaffdb585174e575302296216bdcb`, lo que permite verificar la integridad de la conversion respecto al original.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset (horas de audio, numero de hablantes, dominios), ni sobre el uso de tecnicas de aumento de datos o funciones de perdida especificas (por ejemplo, AAM-softmax o sub-center ArcFace). Tampoco se documenta si hubo etapas de fine-tuning o calibracion posteriores. La model card unicamente confirma que la conversion es lossless (sin perdida) respecto a los pesos originales de ModelScope.

## Capacidades

- Extraccion de embeddings de hablante de 192 dimensiones a partir de audio a 16 kHz.
- Verificacion de hablante: comparacion de dos embeddings mediante similitud coseno para decidir si pertenecen al mismo locutor.
- Diarizacion de hablantes: uso como extractor de embeddings dentro de pipelines de segmentacion y clustering por locutor.
- Soporte bilingue chino e ingles, segun la denominacion del modelo upstream.
- Entrada basada en log-Fbank de 80 dimensiones con CMN, compatible con pipelines Kaldi y con librerias de audio como torchaudio o kaldi-native-fbank.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; es un modelo puramente discriminativo de audio.

## Casos de uso

- Verificacion de identidad en autenticacion por voz: el sistema compara el embedding del audio entrante con el embedding de referencia del usuario registrado y aplica un umbral de similitud coseno para aceptar o rechazar el acceso.
- Diarizacion de reuniones y transcripciones: se segmenta el audio por turnos de palabra y se agrupan los embeddings con clustering (por ejemplo, spectral clustering) para etiquetar cada intervencion con su locutor.
- Moderacion y analisis de centros de llamadas: permite separar la voz del agente y la del cliente en grabaciones y calcular metricas de tiempo de habla o cambios de turno.
- Indexacion y busqueda por voz en archivos multimedia: se generan embeddings por segmento y se buscan similitudes para localizar intervenciones de un hablante concreto en una videoteca.
- Deteccion de suplantacion en pipelines antifraude: combinado con un modulo anti-spoofing, el embedding de hablante aporta la senal de identidad vocal para contrastar con el perfil registrado.
- Preprocesado para transcripcion multihablante: se usa como paso previo a modelos ASR para asignar etiquetas de locutor a cada fragmento de transcripcion en actas o subtitulado.
- Investigacion en biometria de voz: al ser una conversion lossless a safetensors, sirve como checkpoint reproducible para experimentos de comparacion de arquitecturas de embedding de hablante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el fichero de pesos ocupa aproximadamente 27,8 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos cientos de MB de VRAM libre; tarjetas como RTX 3060, RTX 4090 o A100 son mas que suficientes. Tambien puede ejecutarse en CPU para cargas moderadas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en dispositivos de borde con recursos limitados.
- Opciones de despliegue: al ser un modelo de audio, no se despliega con vLLM, llama.cpp ni Ollama; se integra mediante PyTorch, ONNX Runtime o como parte de pipelines 3D-Speaker/SenseVoice. La carga en safetensors requiere `safetensors` o `transformers` como dependencia de lectura.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo (decenas de MB), se espera una latencia de milisegundos por utterance en GPU, pero este dato no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3dspeaker-campplus-zh-en-safetensors | no disponible (fichero de 27,8 MB) | no aplica | Speaker verification / diarization | Apache-2.0 | Hugging Face |
| iic/speech_campplus_sv_zh_en_16k-common_advanced (upstream) | no disponible | no aplica | Speaker verification / diarization | Apache-2.0 | ModelScope |
| ECAPA-TDNN (SpeechBrain) | no disponible | no aplica | Speaker verification | Apache-2.0 | Hugging Face / GitHub |
| WeSpeaker ResNet (variantes) | no disponible | no aplica | Speaker verification | Apache-2.0 (segun variante) | GitHub |

La comparativa se limita a la categoria de modelos de embedding de hablante; no se dispone de datos de rendimiento comparativo (EER, minDCF) en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo entrenado con datos de habla, puede presentar sesgos de acento, genero, edad o canal que afecten a la tasa de error.
- Riesgo de que la verificacion falle en condiciones de ruido, reverberacion o canales distintos a los del entrenamiento; no se dispone de informacion sobre la robustez evaluada.
- El modelo esta disenado para chino e ingles; su rendimiento en otros idiomas no esta documentado y no deberia asumirse.
- No es un modelo generativo, por lo que no aplica el riesgo de alucinacion de texto, pero si el riesgo de falsos positivos o negativos en la decision de verificacion.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo upstream en ModelScope y del proyecto 3D-Speaker para confirmar compatibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es 0,0 GB; conviene verificar la integridad del fichero con el SHA-256 documentado antes de usarlo en produccion.
- La conversion a safetensors no incluye codigo de inferencia ni preprocesado; el usuario debe implementar la extraccion de log-Fbank y la normalizacion CMN por su cuenta.

## Enlaces

- Hugging Face: https://huggingface.co/mlpupil/3dspeaker-campplus-zh-en-safetensors
- Modelo upstream en ModelScope: https://modelscope.cn/models/iic/speech_campplus_sv_zh_en_16k-common_advanced
- Proyecto 3D-Speaker (Alibaba Tongyi Lab): https://github.com/modelscope/3D-Speaker
- Repositorio safetensors: https://github.com/huggingface/safetensors
