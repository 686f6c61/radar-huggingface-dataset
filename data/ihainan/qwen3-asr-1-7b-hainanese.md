# ihainan/Qwen3-ASR-1.7B-Hainanese

## Resumen

Qwen3-ASR-1.7B-Hainanese es un ajuste fino del modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-1.7B, desarrollado por el usuario ihainan, especializado en la transcripción de hainanés (min de Hainan, acentos de Wenchang y Haikou). El modelo resuelve un problema concreto: el hainanés carece de forma escrita estandarizada, por lo que el sistema no transcribe fonética dialectal, sino que genera texto en mandarín simplificado, con una correspondencia casi palabra por palabra para el habla de estilo informativo y una traducción libre para el habla coloquial.

El modelo parte de una arquitectura de reconocimiento del habla de aproximadamente 2.038 millones de parámetros (2,04 mil millones) y se distribuye en formato safetensors con licencia Apache-2.0. Su relevancia radica en que demuestra que un ajuste fino dirigido, con datos pseudo-etiquetados y control de calidad por umbral de log-probabilidad, puede reducir el error de un sistema genérico de forma drástica en un dialecto de bajos recursos: pasa de un CER del 104,6 % en zero-shot a un 12,4 % en el conjunto de prueba de noticias.

La versión por defecto es la v2.1. Existe una revisión posterior, la v3.1, entrenada con 368 horas de datos (mayoritariamente noticias pseudo-etiquetadas), que alcanza un 10,0 % de CER en noticias pero rinde peor en habla conversacional cotidiana, por lo que no se establece como revisión principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (reconocimiento automático del habla, ajuste fino del modelo base Qwen/Qwen3-ASR-1.7B) |
| Parametros totales | 2.038.052.480 (aproximadamente 2,04 mil millones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (segmentos de audio de hasta unos 20 segundos funcionan mejor) |
| Tipos de cuantizacion | no disponible (la model card solo menciona carga en bfloat16) |
| Idiomas soportados | zh (hainanés, con salida en mandarín simplificado; también transcribe mandarín tal cual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tuning) del modelo base Qwen3-ASR-1.7B, un sistema de reconocimiento automático del habla de unos 2,04 mil millones de parámetros. El entrenamiento se realizó en una única GPU A100 de 40 GB en tres etapas. En la primera se ajustó un modelo etiquetador sobre 50 horas de datos con subtítulos incrustados (vídeos de hainanés con subtítulos en mandarín extraídos por OCR y alineados con segmentos de actividad de voz). En la segunda, ese modelo etiquetador transcribió 1.100 episodios de informativos de la televisión de Wenchang; se conservaron los segmentos con log-probabilidad media por token de al menos -0,3 (umbral que en el conjunto de prueba retiene segmentos con un CER del 8,8 %) y los segmentos detectados como mandarín se etiquetaron con el modelo base. Con los datos subtitulados más 182 horas de pseudo-etiquetas (234 horas en total) se entrenó desde el modelo base durante 2 épocas, con tasa de aprendizaje 2e-5 y tamaño de lote 32. La tercera etapa fue un reequilibrado de una época adicional sobre los datos subtitulados más un número equivalente de horas de noticias pseudo-etiquetadas, con tasa de aprendizaje 1e-5, que recupera parte de la precisión en habla no periodística.

Los episodios de prueba y sus resubidas se excluyeron de todos los datos de entrenamiento. No se utilizó salida de Gemini ni de ningún otro LLM externo como etiqueta de entrenamiento. Los metadatos a nivel de segmento de todos los datos de entrenamiento están publicados en el dataset ihainan/hainanese-speech-metadata. La innovación técnica destacable es el uso de pseudo-etiquetado con filtrado por umbral de confianza para ampliar un corpus dialectal de bajos recursos sin depender de modelos externos.

## Capacidades

- Reconocimiento automático del habla de hainanés (acentos de Wenchang y Haikou) con salida en mandarín simplificado.
- Transcripción directa de habla en mandarín cuando la entrada es mandarín.
- Renderización casi palabra por palabra para habla de estilo informativo y traducción libre para habla coloquial.
- Procesamiento de audio de 16 kHz mono; funcionamiento óptimo con segmentos de hasta unos 20 segundos.
- Ejecución en CPU (con bfloat16 y device_map="cpu", aproximadamente 4 GB de memoria) además de GPU.
- Soporte de segmentación previa por actividad de voz para grabaciones largas.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio más allá de la transcripción.
- No se documentan capacidades multilingües más allá del hainanés y el mandarín.

## Casos de uso

- Transcripción de archivos audiovisuales de informativos locales: el modelo está entrenado específicamente con 1.100 episodios de la televisión de Wenchang y logra un CER del 12,4 % en ese dominio, por lo que es adecuado para digitalizar y subtitular fondos de noticias en hainanés.
- Subtitulado automático de contenido de creadores dialectales: para vídeos de enseñanza, dramas dialectales y vlogs, el modelo genera texto mandarín que puede revisarse y publicarse como subtítulos, aunque con un CER del 51,7 % en dominio mixto que exige revisión humana.
- Investigación lingüística y documentación del hainanés: permite generar transcripciones en mandarín de grabaciones de campo para su posterior análisis, aprovechando que el hainanés no tiene forma escrita estandarizada.
- Preservación de patrimonio oral: digitalización de entrevistas y grabaciones históricas en hainanés, con segmentación previa por actividad de voz para grabaciones largas.
- Sistemas de accesibilidad para hablantes de hainanés: conversión de audio a texto mandarín para personas con dificultades auditivas o para comunicación entre generaciones.
- Prototipado en local sin GPU: al poder cargarse en CPU con unos 4 GB de memoria, sirve para pruebas de concepto y pipelines de bajo coste antes de desplegar en GPU.
- Análisis de contenido audiovisual a escala: integración en pipelines que segmentan por voz y transcriben por lotes para indexar o buscar dentro de archivos de vídeo en hainanés.

## Benchmarks y rendimiento

Tasa de error de caracteres (CER) sobre un conjunto de prueba retenido de 219 segmentos con subtítulos humanos de dos episodios de informativos de la televisión de Wenchang (unos 15 minutos de habla; texto normalizado, CER a nivel de corpus):

| Modelo | Global | Segmentos en hainanés (165) | Segmentos en mandarín (54) |
|---|---|---|---|
| Qwen3-ASR-1.7B, zero-shot | — | 104,6 % | — |
| Transcripción rápida de iFlytek (detección automática de dialecto) | 66,7 % | 71,7 % | 51,8 % |
| Ajuste fino solo con datos subtitulados (50 h) | 17,1 % | 19,5 % | 10,1 % |
| Este modelo (v2.1) | 12,4 % | 14,0 % | 7,8 % |

En un conjunto de desarrollo de dominio mixto (2.438 segmentos de vídeos de enseñanza, dramas dialectales y vlogs, con referencias ruidosas derivadas de OCR) el CER es del 51,7 %. La precisión fuera del dominio de noticias es considerablemente inferior.

La revisión v3.1 alcanza un 10,0 % de CER en el conjunto de noticias (segmentos en hainanés 11,4 %, segmentos en mandarín 6,1 %), pero transcribe peor el habla conversacional cotidiana que la v2.1.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: no disponible de forma explícita; con 2,04 mil millones de parámetros en bfloat16 se requiere del orden de 4-5 GB de memoria, aunque la model card no lo cuantifica.
- Memoria en CPU: aproximadamente 4 GB con dtype bfloat16 y device_map="cpu".
- GPU recomendadas: el entrenamiento se realizó en una A100 de 40 GB; para inferencia basta una GPU consumer con al menos 6-8 GB de VRAM, aunque no se documentan modelos concretos.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 8 GB o más, aunque no se especifica en la documentación.
- Opciones de despliegue: paquete qwen-asr (Qwen3ASRModel) con PyTorch; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER en noticias de Wenchang | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-Hainanese (este modelo) | 2,04 mil millones | no disponible | 12,4 % global | Apache-2.0 | Hugging Face |
| Qwen3-ASR-1.7B (base, zero-shot) | 2,04 mil millones | no disponible | 104,6 % en segmentos en hainanés | no disponible en la informacion | Hugging Face (Qwen) |
| Transcripción rápida de iFlytek | no disponible | no disponible | 66,7 % global | propietaria | servicio comercial |

## Limitaciones y advertencias

- Ajustado para los acentos de Wenchang y Haikou; el hainanés de Malasia y Singapur solo está cubierto parcialmente.
- Los nombres propios (personas, lugares, organizaciones) y el vocabulario formal escrito son las principales fuentes de error.
- El habla coloquial se renderiza como traducción libre al mandarín, por lo que la salida puede diferir en redacción de una traducción humana aunque preserve el significado.
- Repeticiones ocasionales en entradas muy cortas o ruidosas; se recomienda limitar max_new_tokens en segmentos cortos.
- Emite ocasionalmente caracteres cantonés heredados del modelo base (por ejemplo 嘅 en lugar de 的).
- Las referencias de evaluación aún no han sido verificadas por hablantes nativos.
- La identificación automática de idioma no es fiable para el hainanés; es necesario pasar language="Chinese" explícitamente.
- Rendimiento considerablemente inferior fuera del dominio de noticias (CER del 51,7 % en dominio mixto).
- Licencia Apache-2.0, que permite uso comercial; el audio de entrenamiento pertenece a sus creadores originales y no se distribuye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ihainan/Qwen3-ASR-1.7B-Hainanese
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Dataset de metadatos de entrenamiento: https://huggingface.co/datasets/ihainan/hainanese-speech-metadata
