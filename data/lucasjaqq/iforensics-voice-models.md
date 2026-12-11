# LucasJaqq/iforensics-voice-models

## Resumen

iForensics Voice Models es una colección de modelos de análisis de voz publicada por el usuario LucasJaqq en Hugging Face. No se trata de un unico modelo, sino de un paquete de runs de entrenamiento empaquetados para la libreria `voice_analysis`, que agrupa sistemas de dos tareas: deteccion de deepfakes (anti-spoofing) y verificacion de hablante (speaker verification). El repositorio ocupa 3,8 GB e incluye tanto los modelos de entrega actuales como versiones anteriores conservadas para comparacion.

La propuesta tecnica combina encoders preentrenados congelados (XLS-R de 300M y WavLM Base+) con cabezas de pooling estadistico por atencion y clasificadores lineales o AAM-Softmax. Para la tarea de anti-spoofing se reporta un EER del 4,2 % en el conjunto de test de ASVspoof 5 con el modelo principal basado en XLS-R. Para verificacion de hablante se ofrecen tres variantes con enfoques clasicos (ECAPA-TDNN, x-vector TDNN con PLDA) y una basada en XLS-R.

Es relevante ahora porque empaqueta en un unico artefacto reproducible pipelines de deteccion de voz sintetica y biometria de voz, dos areas con demanda creciente en verificacion de identidad y moderacion de contenido. La informacion disponible es limitada: no hay pipeline declarado, cero descargas y cero likes, y la model card esta mayoritariamente en chino tradicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples: XLS-R 300M congelado + pooling estadistico por atencion; WavLM Base+ congelado + pooling por atencion; ECAPA-TDNN (canal 1024); x-vector TDNN |
| Parametros totales | No disponible (XLS-R 300M como encoder en los modelos principales) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos de audio, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | other (terminos no especificados en la model card) |
| Formato de pesos | No disponible (pesos dentro de carpetas de run; `hf_config/` contiene solo configuracion, sin pesos) |

## Arquitectura y entrenamiento

El repositorio agrupa cinco modelos de entrega y tres modelos anteriores. El detector de deepfakes principal (`g1125-cm03`) usa un encoder XLS-R de 300M congelado, seguido de pooling estadistico por atencion y un clasificador lineal binario; se entreno durante 3 epocas sobre ASVspoof 5 completo y el umbral se calibro en el conjunto de validacion de ASVspoof 5. La variante secundaria de deteccion (`full_data_weaker_aug_freeze_encoder_v3__cal_asvspoof5_full`) sustituye el encoder por WavLM Base+ congelado con la misma cabeza de pooling y recalibra el umbral sobre la validacion completa.

Para verificacion de hablante hay tres variantes de entrega entrenadas con Common Voice en chino de Taiwan: `cv1130-sv05` usa XLS-R 300M congelado con pooling por atencion y AAM-Softmax con puntuacion coseno; `cv1130-sv07` usa fbank de 80 dimensiones con ECAPA-TDNN de 1024 canales y AAM-Softmax; `cv1130-sv09` usa MFCC de 23 dimensiones con x-vector TDNN, pooling estadistico y puntuacion PLDA mediante `backend.npz`. Los modelos anteriores incluyen un ECAPA-TDNN entrenado con CN-Celeb 1+2, un modelo multitarea WavLM Base+ congelado con dos ramas y un `microsoft/wavlm-base-plus-sv` sin entrenamiento adicional. Todos los datos de entrenamiento son corpus publicos (ASVspoof 5, Common Voice, CN-Celeb) y los pesos solo contienen parametros y tablas de identificadores de hablante, sin audio.

## Capacidades

- Deteccion de deepfakes y audio sintetico (anti-spoofing) con EER reportado del 4,2 % en test de ASVspoof 5 para el modelo principal.
- Verificacion de hablante con puntuacion coseno o PLDA segun la variante.
- Extraccion de embeddings de hablante mediante encoders XLS-R, WavLM, ECAPA-TDNN o x-vector.
- Procesamiento de audio en chino e ingles.
- Empaquetado para su descarga automatica con `python -m voice_analysis pull-models`.
- Modelo multitarea (deteccion y verificacion con encoder compartido) disponible en la version anterior `multi_a5full_cnceleb_wavlm`.
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes.

## Casos de uso

- Moderacion de contenido de audio: el detector `g1125-cm03` puede clasificar clips entrantes como reales o sinteticos antes de su publicacion, usando el umbral calibrado en ASVspoof 5.
- Verificacion de identidad por voz en aplicaciones de atencion telefonica: `cv1130-sv05` genera embeddings con XLS-R y compara con puntuacion coseno contra la plantilla del usuario registrado.
- Deteccion de fraude en llamadas (voice cloning): combinar el detector de deepfakes con la verificacion de hablante permite marcar llamadas donde la voz no coincide con el titular o suena sintetica.
- Autenticacion biometrica en dispositivos con recursos limitados: la variante `cv1130-sv09` con MFCC de 23 dimensiones y x-vector TDNN es la mas ligera del paquete y usa PLDA para la decision.
- Analisis forense de grabaciones: el paquete permite procesar audio con dos encoders distintos (XLS-R y WavLM) y contrastar sus veredictos como control cruzado.
- Investigacion en anti-spoofing: los runs empaquetados y las configuraciones en `hf_config/` permiten reproducir la inferencia sin conexion a los repositorios de los modelos base.
- Integracion en pipelines de `voice_analysis`: la descarga automatizada al arrancar la consola simplifica el despliegue en entornos con la libreria instalada.

## Benchmarks y rendimiento

| Modelo | Tarea | Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|---|---|
| `g1125-cm03` | Deteccion de deepfakes | ASVspoof 5 test | EER | 4,2 % |
| `full_data_weaker_aug_freeze_encoder_v3__cal_asvspoof5_full` | Deteccion de deepfakes | ASVspoof 5 test | EER | 5,5 % |

No se han publicado resultados de benchmarks de verificacion de hablante (EER, minDCF) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo completo ocupa 3,8 GB y el encoder principal es XLS-R de 300M, por lo que la inferencia cabe en GPUs de consumo con holgura en precision FP32.
- GPU recomendadas: no especificadas por el autor; por tamano de encoder, una RTX 3060 de 12 GB o superior es suficiente para los modelos basados en XLS-R y WavLM.
- Cabe en GPU de consumo: si, dado el tamano de los encoders (300M y Base+).
- Opciones de despliegue: la libreria `voice_analysis` con `pull-models`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| iForensics `g1125-cm03` | Anti-spoofing | XLS-R 300M congelado | No aplica | EER 4,2 % en ASVspoof 5 test | other |
| iForensics `cv1130-sv07` | Speaker verification | ECAPA-TDNN 1024 canales | No aplica | No disponible | other |
| `microsoft/wavlm-base-plus-sv` | Speaker verification | WavLM Base+ | No aplica | No disponible en esta ficha | MIT (modelo base referenciado) |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La licencia es "other" y no se detallan los terminos; es necesario contactar con el autor antes de un uso comercial.
- Solo se declaran chino e ingles como idiomas; el rendimiento en otros idiomas no esta documentado.
- Los EER reportados (4,2 % y 5,5 %) proceden de ASVspoof 5 y no se han validado en dominios externos, por lo que puede haber degradacion en audio real de telefonia o entornos ruidosos.
- El umbral de decision esta calibrado sobre ASVspoof 5; en produccion conviene recalibrarlo con datos propios.
- No hay resultados publicados de verificacion de hablante, lo que impide estimar su precision real.
- El repositorio tiene cero descargas y cero likes, sin pipeline declarado; el soporte y mantenimiento no estan garantizados.
- Los pesos no incluyen audio, pero las tablas de identificadores de hablante pueden ser sensible respecto a la privacidad.
- No se documentan sesgos demograficos ni de acento de los corpus de entrenamiento (Common Voice Taiwan, CN-Celeb).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LucasJaqq/iforensics-voice-models
- Modelo base referenciado: https://huggingface.co/microsoft/wavlm-base-plus-sv
- Corpus ASVspoof 5: no disponible en la informacion proporcionada
- Corpus Common Voice: no disponible en la informacion proporcionada
- Corpus CN-Celeb: no disponible en la informacion proporcionada
