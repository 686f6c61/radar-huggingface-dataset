# ihainan/Qwen3-ASR-1.7B-Hainanese

## Resumen

Qwen3-ASR-1.7B-Hainanese es un modelo de reconocimiento automático del habla (ASR) especializado en hainanés (min de Hainan, acentos de Wenchang y Haikou), desarrollado por ihainan como ajuste fino completo de Qwen/Qwen3-ASR-1.7B. El modelo transcribe audio en hainanés y lo devuelve en texto en mandarín simplificado, ya que el hainanés carece de forma escrita estándar: para discurso tipo informativo produce una representación casi palabra por palabra, y para habla coloquial una traducción libre al mandarín. El audio en mandarín se transcribe tal cual.

El modelo tiene 2.038.052.480 parámetros (aproximadamente 2,04 mil millones) y un repositorio de 8,2 GB en formato safetensors. Se entrenó en tres fases sobre una GPU A100 de 40 GB, combinando 50 horas de datos con subtítulos extraídos por OCR y 182 horas de pseudoetiquetas generadas a partir de 1.100 episodios informativos de la televisión de Wenchang, para un total de 234 horas. Su relevancia radica en que cubre una variante dialectal con muy pocos recursos y lo hace con una licencia Apache-2.0 y un CER del 12,4 % en su conjunto de prueba de noticias, frente al 66,7 % de una alternativa comercial de transcripción rápida.

La revisión predeterminada es v2.1 (etiqueta `v2.1`). Existe una versión posterior, `v3.1`, entrenada con 368 horas que alcanza un 10,0 % de CER en noticias pero rinde peor en habla conversacional cotidiana, por lo que no es la predeterminada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR, tipo `qwen3_asr`; detalles internos no especificados en la información disponible) |
| Parámetros totales | 2.038.052.480 (aproximadamente 2,04 mil millones) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (segmentos de audio de hasta unos 20 segundos funcionan mejor) |
| Tipos de cuantización | no disponible (la model card solo menciona bfloat16) |
| Idiomas soportados | zh (hainanés, min de Hainan, acentos de Wenchang y Haikou; salida en mandarín simplificado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | automatic-speech-recognition |
| Modelo base | Qwen/Qwen3-ASR-1.7B |
| Tamaño del repositorio | 8,2 GB |
| Entrada de audio | 16 kHz mono |
| Revisión predeterminada | v2.1 (etiqueta `v2.1`); disponible `v3.1` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3-ASR-1.7B (número de capas, mecanismo de atención, encoder de audio, etc.); solo se indica que el modelo pertenece al tipo `qwen3_asr` y que se ha realizado un ajuste fino completo sobre él. El entrenamiento se llevó a cabo en una única GPU A100 de 40 GB en tres pasos:

1. **Modelo etiquetador**: ajuste fino sobre 50 horas de datos con subtítulos, es decir, vídeos en hainanés con subtítulos en mandarín incrustados (canales de enseñanza, dramas dialectales, vlogs), con los subtítulos extraídos por OCR y alineados a segmentos de actividad de voz.
2. **Entrenamiento principal**: 1.100 episodios de noticias en hainanés de la televisión de Wenchang fueron transcritos por el modelo del paso 1. Se conservaron los segmentos con una log-probabilidad media por token de al menos -0,3 (en el conjunto de prueba este umbral retiene segmentos con un CER del 8,8 %); los segmentos detectados como habla en mandarín se etiquetaron con el modelo base. Los datos con subtítulos más 182 horas de estas pseudoetiquetas (234 horas en total) se entrenaron desde el modelo base durante 2 épocas (tasa de aprendizaje 2e-5, tamaño de lote 32).
3. **Reequilibrado**: una época adicional desde el paso 2 sobre los datos con subtítulos más un número igual de horas de noticias pseudoetiquetadas (tasa de aprendizaje 1e-5), que recupera parte de la precisión en habla no informativa.

Los episodios de prueba y sus resubidas se excluyeron de todos los datos de entrenamiento. No se utilizó salida de Gemini ni de otros LLM externos como etiqueta de entrenamiento. Los metadatos a nivel de segmento de todos los datos de entrenamiento están publicados en el conjunto `ihainan/hainanese-speech-metadata`, y los scripts de cada paso están en el repositorio `ihainan/Hainanese-Speech`.

## Capacidades

- Reconocimiento automático del habla en hainanés (min de Hainan, acentos de Wenchang y Haikou) con salida en mandarín simplificado.
- Transcripción directa de audio en mandarín sin traducción.
- Representación casi palabra por palabra para discurso tipo informativo y traducción libre para habla coloquial.
- Procesamiento de segmentos de audio de 16 kHz mono, con un rendimiento óptimo en segmentos de hasta unos 20 segundos.
- Soporte de transcripción por lotes mediante la API `transcribe(audio=[...], language="Chinese")` de la librería `qwen-asr`.
- Ejecución en GPU (bfloat16, `device_map="cuda:0"`) y en CPU (bfloat16, `device_map="cpu"`, unos 4 GB de memoria).
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- **Transcripción de archivo de noticias en hainanés**: el modelo convierte episodios informativos de la televisión de Wenchang en texto en mandarín con un CER del 12,4 % en el conjunto de prueba, lo que lo hace adecuado para digitalizar y hacer buscable el archivo audiovisual de medios locales.
- **Subtitulado automático de vídeos dialectales**: para canales de enseñanza, dramas y vlogs en hainanés, el modelo genera subtítulos en mandarín que pueden revisarse posteriormente; en el conjunto de desarrollo de dominio mixto el CER es del 51,7 %, por lo que conviene una revisión humana.
- **Preservación y documentación lingüística**: al no existir forma escrita estándar del hainanés, el modelo produce una representación en mandarín que facilita el análisis y la catalogación de grabaciones dialectales.
- **Atención al ciudadano y servicios públicos locales**: integrado en un sistema de transcripción por lotes, permite procesar grabaciones de llamadas o declaraciones en hainanés y obtener texto en mandarín para su tramitación.
- **Investigación en ASR de bajos recursos**: el pipeline completo (etiquetado con OCR, pseudoetiquetado con umbral de log-probabilidad, reequilibrado) y los metadatos publicados sirven como referencia reproducible para adaptar modelos ASR a dialectos sin escritura.
- **Búsqueda y análisis de contenido audiovisual**: la transcripción a mandarín permite indexar y buscar por texto dentro de grabaciones en hainanés, por ejemplo en archivos de radio o televisión regional.
- **Evaluación comparativa de dialectos**: el modelo puede usarse como línea base para medir el rendimiento de otros sistemas ASR en hainanés frente a los resultados publicados (CER del 12,4 % en noticias).

## Benchmarks y rendimiento

CER (tasa de error de caracteres) en un conjunto de prueba reservado de 219 segmentos con subtítulos humanos de dos episodios informativos de la televisión de Wenchang (unos 15 minutos de habla; texto normalizado, CER a nivel de corpus):

| Modelo | Global | Segmentos en hainanés (165) | Segmentos en mandarín (54) |
|---|---|---|---|
| Qwen3-ASR-1.7B, zero-shot | — | 104,6 % | — |
| iFlytek fast transcription (detección automática de dialecto) | 66,7 % | 71,7 % | 51,8 % |
| Ajuste fino solo con datos subtitulados (50 h) | 17,1 % | 19,5 % | 10,1 % |
| **Este modelo (v2.1)** | **12,4 %** | **14,0 %** | **7,8 %** |

En un conjunto de desarrollo de dominio mixto (2.438 segmentos de vídeos de enseñanza, dramas dialectales y vlogs, con referencias ruidosas derivadas de OCR) el CER es del 51,7 %. La precisión fuera del dominio informativo es considerablemente inferior a la del dominio de noticias.

La versión `v3.1`, entrenada con 368 horas (mayoritariamente noticias pseudoetiquetadas), alcanza un 10,0 % de CER en el conjunto de prueba de noticias (11,4 % en segmentos en hainanés, 6,1 % en segmentos en mandarín), pero transcribe peor el habla conversacional cotidiana que v2.1.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no se proporciona una cifra explícita para GPU; en CPU con bfloat16 se indica un consumo de unos 4 GB de memoria. Con 2,04 mil millones de parámetros en bfloat16, el peso del modelo ronda los 4 GB.
- **GPU recomendadas**: el entrenamiento se realizó en una A100 de 40 GB. Para inferencia no se especifican GPU concretas en la información disponible.
- **GPU de consumo**: no se indica compatibilidad con GPU de consumo en la información disponible; el modelo puede ejecutarse en CPU con bfloat16 y unos 4 GB de memoria.
- **Opciones de despliegue**: la model card documenta la librería `qwen-asr` (`Qwen3ASRModel.from_pretrained`), con `device_map="cuda:0"` o `"cpu"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles en la información proporcionada.
- **Requisito de entrada**: audio de 16 kHz mono; para grabaciones largas se recomienda segmentar primero por actividad de voz.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER en noticias (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-Hainanese (este modelo) | 2,04 mil millones | no disponible | 12,4 % | Apache-2.0 | Hugging Face (ihainan/Qwen3-ASR-1.7B-Hainanese) |
| Qwen3-ASR-1.7B (zero-shot) | no disponible | no disponible | 104,6 % solo en segmentos en hainanés (global no disponible) | no disponible en la información | Hugging Face (Qwen/Qwen3-ASR-1.7B) |
| iFlytek fast transcription (detección automática de dialecto) | no disponible (servicio comercial) | no disponible | 66,7 % | no disponible (comercial) | Servicio de iFlytek |
| Ajuste fino solo con datos subtitulados (50 h) | no disponible | no disponible | 17,1 % | no disponible | no disponible (modelo intermedio del autor) |

## Limitaciones y advertencias

- Ajustado para el acento de Wenchang/Haikou; el hainanés de Malasia y Singapur solo está cubierto parcialmente.
- Los nombres propios (personas, lugares, organizaciones) y el vocabulario escrito formal son las principales fuentes de error.
- El habla coloquial se devuelve como traducción libre al mandarín, por lo que la redacción puede diferir de una traducción humana aunque se preserve el significado.
- Repeticiones ocasionales en entradas muy cortas o ruidosas; conviene limitar `max_new_tokens` en segmentos cortos.
- Emite ocasionalmente caracteres cantonés heredados del modelo base (por ejemplo, 嘅 en lugar de 的).
- Las referencias de evaluación aún no han sido revisadas por hablantes nativos.
- La precisión fuera del dominio informativo es notablemente inferior: CER del 51,7 % en el conjunto de desarrollo de dominio mixto.
- La identificación automática de idioma no es fiable para el hainanés; hay que pasar `language="Chinese"` explícitamente.
- Licencia Apache-2.0, siguiendo al modelo base; el audio de entrenamiento pertenece a sus creadores originales y no se distribuye.
- La versión `v3.1` mejora el CER en noticias pero empeora el habla conversacional cotidiana respecto a v2.1, que es la predeterminada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ihainan/Qwen3-ASR-1.7B-Hainanese
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Código de entrenamiento, pipeline de datos y demo web: https://github.com/ihainan/Hainanese-Speech
- Conjunto de metadatos de entrenamiento: https://huggingface.co/datasets/ihainan/hainanese-speech-metadata
