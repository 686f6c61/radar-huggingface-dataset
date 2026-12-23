# ananjaemin/SilentKo

## Resumen

SilentKo v0.1 es un prototipo de investigación de reconocimiento visual del habla (lectura de labios) en coreano, publicado por el usuario ananjaemin en Hugging Face. El modelo toma vídeo RGB de la zona de la boca y genera candidatos de frases en coreano sin utilizar entrada de audio; su objetivo a largo plazo es permitir dictar frases pronunciadas en silencio y usarlas como prompt.

La publicación es una release centrada en código: incluye un decodificador híbrido CTC/atención con caché, utilidades de entrenamiento y resultados agregados, pero no incluye los pesos del modelo base. Para la inferencia es necesario obtener por separado el checkpoint de vídeo-solo del proyecto OLKAVS (Park et al., ICASSP 2024) y respetar sus condiciones de uso, distintas de la licencia MIT del código propio.

Su relevancia actual es acotada pero informativa: documenta de forma explícita resultados negativos y limitaciones (CER de 39,25 % en vídeo con habla audible y solo 72,99 % tras personalización en un test silencioso de un único hablante), lo que lo convierte en un caso de estudio sobre evaluación honesta en lectura de labios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida CTC/atención sobre codificador de vídeo (checkpoint OLKAVS "multiview_lip") |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; entrada de 1 a 300 fotogramas a 30 fps (hasta 10 s de vídeo) |
| Tipos de cuantizacion | No disponible (checkpoint en PyTorch `.pt`) |
| Idiomas soportados | Coreano (ko) |
| Licencia | MIT para el código propio; los datos y pesos del upstream OLKAVS tienen condiciones separadas |
| Formato de pesos | PyTorch (`.pt`), no incluidos en el repositorio; se espera `weights/multiview_lip.pt` |

## Arquitectura y entrenamiento

SilentKo se apoya en el modelo de reconocimiento visual del habla de OLKAVS, un codificador de vídeo que procesa secuencias de fotogramas de la boca y las decodifica mediante un esquema híbrido CTC más atención. La release añade una capa de decodificación con caché: los resultados de atención ya calculados se reutilizan, las frases terminadas se almacenan aparte para que el último token no se sustituya por el siguiente candidato, y se devuelven hasta cinco hipótesis ordenadas por puntuación. La puntuación no representa una probabilidad calibrada de acierto.

En cuanto a entrenamiento, el autor no publica el entrenamiento del modelo base. Sí documenta dos experimentos de ajuste fino con 10 000 segmentos cada uno y un experimento de personalización con 80 frases de un único hablante (60 de entrenamiento, 20 de validación). El ajuste fino de capas de salida y de LoRA sobre los dos últimos bloques del codificador (rank 4 en query y value) no mejoró el CER greedy CTC en hablantes nuevos (46,97 % original frente a 47,69 % y 48,26 % en las variantes de capa de salida; 48,55 % frente a 49,16 % en LoRA), aunque las muestras de evaluación no son idénticas entre experimentos.

## Capacidades

- Reconocimiento visual del habla en coreano a partir de vídeo RGB de la zona de la boca, sin audio.
- Decodificación híbrida CTC/atención con búsqueda por haz configurable (`--beam 1` o `--beam 5`) y peso CTC ajustable (`--ctc-rate`).
- Generación de hasta cinco candidatos de frase con puntuación, ordenados de mayor a menor.
- Manejo de frases terminadas para evitar que el último token cambie en hipótesis posteriores.
- Personalización por hablante mediante ajuste de la capa CTC o LoRA en el codificador.
- Ejecución en CPU por defecto y en Apple Silicon con `--device mps`; entrenamiento en CUDA.
- No soporta tool calling, agentes, visión general, audio ni razonamiento multimodal fuera del dominio de lectura de labios.

## Casos de uso

- Investigación en lectura de labios: base reproducible para comparar estrategias de decodificación (haz, peso CTC, caché de atención) sobre el mismo checkpoint OLKAVS y el mismo protocolo de evaluación.
- Dictado silencioso asistido en entornos ruidosos o con restricciones de privacidad acústica: el modelo propone candidatos que el usuario confirma manualmente, dado que el CER en habla silenciosa es alto (72,99 % tras personalizar en un solo hablante).
- Personalización por usuario: con 60 frases grabadas por el propio hablante se puede ajustar la capa CTC para reducir errores; útil para prototipos de accesibilidad donde el usuario acepta entrenar su propio modelo.
- Evaluación de robustez de sistemas ASR visuales: el repositorio incluye utilidades de partición por hablante y sesión que impiden fugas entre train/val/test, adecuadas para auditorías metodológicas.
- Integración en aplicaciones de grabación: el proyecto enlaza una app de grabación y herramientas de personalización en GitHub que consumen el JSON de salida (`text` y `candidates`).
- Línea base para comparativas: sirve como referencia pública de CER en coreano con datos de AI Hub y OLKAVS para nuevos desarrollos de lectura de labios.

## Benchmarks y rendimiento

Evaluación en AI Hub (vídeo con habla audible, audio excluido), conjunto de validación de 150 frases de 3 hablantes, 5 799 caracteres de referencia con espacios incluidos:

| Configuración | CER | Frases exactas |
|---|---:|---:|
| Reproducción del comportamiento de búsqueda original | 41,94 % | 2 |
| Fin de frase y corrección de blank, haz 1 | 41,58 % | 2 |
| Haz 5, peso CTC 0,4, primer candidato | 39,25 % | 4 |

Test silencioso de un único hablante (20 frases, 385 caracteres), haz 5 y peso CTC 0,4, primer candidato:

| Configuración | CER | Frases exactas |
|---|---:|---:|
| Modelo base | 80,00 % | 1 |
| Personalización de la capa CTC | 72,99 % | 1 |

Experimentos de ajuste fino con 10 000 segmentos (CER greedy CTC en hablantes nuevos):

| Experimento | Original | Variante |
|---|---:|---:|
| Capa de salida lineal | 46,97 % | 47,69 % |
| Adaptador temporal | 46,97 % | 48,26 % |
| LoRA (rank 4) | 48,55 % | 49,16 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint no se distribuye y el autor no publica el tamaño del modelo.
- GPU recomendadas: no disponibles. La configuración por defecto es CPU; se admite `--device mps` en Apple Silicon y `--device cuda` para entrenamiento.
- Encaje en GPU de consumo: no confirmado por el autor; el entrenamiento LoRA está pensado para CUDA, lo que sugiere que cabe en GPU de gama media, pero no hay cifras publicadas.
- Despliegue: inferencia con `python lipread.py` sobre arrays NumPy `[T, 96, 96, 3]` a 30 fps; entrenamiento con `train.py` (`--method heads` o `--method lora`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Idioma | Pesos | Licencia | CER publicado |
|---|---|---|---|---|---|
| SilentKo v0.1 | Lectura de labios con decodificador híbrido CTC/atención sobre OLKAVS | Coreano | No incluidos; requiere checkpoint OLKAVS | MIT (código) | 39,25 % (habla audible, 150 frases); 72,99 % (silencio, 1 hablante) |
| OLKAVS (modelo base) | Reconocimiento de habla audiovisual coreano | Coreano | Checkpoint de vídeo-solo disponible bajo condiciones del proyecto | Condiciones propias del proyecto | No disponible en la información proporcionada |
| Modelos de lectura de labios en inglés (p. ej. releases basadas en LipNet o AV-HuBERT) | CTC o codificadores auto-supervisados audiovisuales | Inglés | Variables | Variables | No disponible en la información proporcionada |

La comparación directa con alternativas coreanas no es posible con los datos disponibles: SilentKo no publica pesos propios y sus cifras dependen del checkpoint OLKAVS y del conjunto de evaluación de AI Hub.

## Limitaciones y advertencias

- Los benchmarks principales se obtuvieron con vídeos de habla audible a los que se eliminó el audio; no establecen precisión en habla realmente silenciosa.
- En el único test silencioso (20 frases, un hablante) el CER es del 72,99 % tras personalizar, y el número de épocas se eligió sobre ese mismo conjunto, por lo que el rendimiento en frases nuevas puede ser peor.
- El ajuste fino con 10 000 segmentos empeoró el CER en hablantes nuevos en todas las variantes probadas.
- El resultado de personalización es de un solo hablante y no se puede generalizar a otros usuarios; las grabaciones y los pesos personalizados no se publican.
- El aumento del haz de 1 a 5 incrementó de 24 a 25 las frases con discrepancias en expresiones numéricas según una comprobación de patrones simple.
- Las puntuaciones de los candidatos no son probabilidades calibradas; el autor recomienda no ejecutar ni enviar la salida sin revisión humana.
- No se ha evaluado el rendimiento en entornos nuevos, con iluminación o ángulos distintos, ni con dialectos coreanos.
- No se puede verificar qué muestras vio el modelo base durante su entrenamiento previo.
- La licencia MIT cubre solo el código propio; los datos de AI Hub y los pesos de OLKAVS tienen condiciones independientes y este repositorio no concede derechos de redistribución sobre ellos.
- La entrada debe ser vídeo RGB frontal de la boca recortado a 96×96 y 30 fps; no se aceptan vídeos completos de la cara ni archivos MP4 directamente.
- Repositorio con 0 descargas y 1 like en Hugging Face: no hay evidencia de uso en producción ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/ananjaemin/SilentKo
- Repositorio GitHub (app de grabación, herramientas de personalización y código actual): https://github.com/ananjaemin/SilentKo
- Licencia MIT del código: https://github.com/ananjaemin/SilentKo/blob/main/LICENSE
- Repositorio upstream OLKAVS (commit referenciado): https://github.com/IIP-Sogang/olkavs-avspeech/tree/af2feda3e3ac91ff3fef2454fcee662366ce9f4b
- Checkpoint de vídeo-solo de OLKAVS (acceso sujeto a condiciones del autor original): https://drive.google.com/file/d/1nFLZHVwKgYrds-JJbFDJPlu5DJ1jeubC/view
- Artículo OLKAVS (ICASSP 2024): https://doi.org/10.1109/ICASSP48485.2024.10446901
- Conjunto de datos de lectura de labios de AI Hub: https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=538
- Política de uso de datos de AI Hub: https://www.aihub.or.kr/intrcn/guid/usagepolicy.do
