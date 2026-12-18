# lab260/Spectra-AASIST3

## Resumen

Spectra-AASIST3 es un modelo de clasificación de audio para detección de spoofing y deepfakes de voz, desarrollado por lab260. Su tarea es distinguir voz genuina (bona fide) de voz sintética o manipulada, un problema central para la seguridad de sistemas de verificación biométrica y la autenticación por voz. El modelo combina un front-end wav2vec 2.0 XLS-R de 300M parámetros (fine-tuned de extremo a extremo) con un puente MLP y un back-end AASIST3 que sustituye las proyecciones lineales por capas Kolmogorov-Arnold (KAN) en la atención de grafo y el pooling.

Con 319M parámetros totales (de los cuales solo 3,46M pertenecen al back-end), el modelo se entrenó sobre una mezcla de aproximadamente 26.000 horas procedentes de 42 fuentes en más de 40 idiomas, con aumentación de códec, forma de onda y RawBoost. Es el checkpoint seleccionado de la búsqueda de learning rate y la fila AASIST3 del estudio AASIST4 (arXiv:2612.23279), publicado para reproducir las comparativas del informe; el modelo final más fuerte de ese estudio es AASIST4, con un EER agrupado de 4,05% frente al 7,70% de este checkpoint.

Su relevancia actual radica en la creciente amenaza de audio sintético de alta calidad generado por TTS y clonación de voz: un detector con EER por debajo del 1% en ASVspoof 2019 LA (0,72%) y en In-the-Wild (0,96%) resulta directamente desplegable como filtro previo en sistemas de autenticación de locutor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 XLS-R 300M (front-end) + MLP bridge 1024→128 + back-end AASIST3 con capas KAN |
| Parametros totales | 319.051.189 (319M; 3,46M en el back-end) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; entrenado con recortes de 4,04 s) |
| Tipos de cuantizacion | no disponible (repo con safetensors y ONNX; sin variantes GGUF declaradas) |
| Idiomas soportados | no disponible (entrenado con datos de más de 40 idiomas, según la model card) |
| Licencia | CC BY-NC 4.0 (no comercial) |
| Formato de pesos | safetensors, ONNX, PyTorch |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura en tres etapas. El front-end es wav2vec 2.0 XLS-R 300M de Facebook, fine-tuned de extremo a extremo, del que se extraen las características de la última capa. Un puente MLP de 1024 a 128 dimensiones con activación GELU proyecta esas características al back-end. El back-end es AASIST3: el back-end AASIST clásico con capas Kolmogorov-Arnold (KAN) en lugar de las proyecciones lineales de la atención de grafo y el pooling, con un codificador residual y cuatro ramas de dos capas HS-GAL.

El entrenamiento utiliza la mezcla de datos del estudio AASIST4: aproximadamente 26.000 horas de 42 fuentes en más de 40 idiomas. La receta emplea entropía cruzada, AdamW con learning rate pico de 10⁻⁵, warm-up y decaimiento coseno, recortes de 4,04 segundos con aumentación de códec, forma de onda y RawBoost. El checkpoint liberado corresponde al de menor EER agrupado sobre los nueve conjuntos de desarrollo.

## Capacidades

- Clasificación binaria de audio: distingue voz genuina (bona fide) de voz sintética o manipulada.
- Detección de deepfakes de audio y ataques de spoofing (TTS, voice conversion, replay).
- Procesamiento de audio multilingüe: entrenado con datos de más de 40 idiomas.
- Extracción de características de voz mediante el front-end XLS-R 300M.
- Inferencia en PyTorch y ONNX (el repo incluye pesos en ambos formatos).
- No dispone de generación de texto, razonamiento, tool calling ni capacidades de agente: es un clasificador de audio puro.

## Casos de uso

- Filtro previo en autenticación biométrica por voz: el modelo se coloca delante de un sistema de verificación de locutor (ASV) para descartar audio sintético antes de la comparación de embeddings. Su EER de 0,72% en ASVspoof 2019 LA lo hace adecuado como primera barrera en entornos controlados.
- Detección de llamadas fraudulentas en banca y telecomunicaciones: análisis en tiempo casi real de segmentos de 4 segundos para marcar llamadas con voz clonada antes de autorizar operaciones.
- Moderación de contenido en plataformas de audio: clasificación automática de clips subidos por usuarios para detectar voz generada por IA en podcasts, redes sociales o mensajería de voz.
- Verificación de autenticidad de grabaciones en contextos legales o periodísticos: análisis de audio como prueba para señalar posibles manipulaciones, siempre como indicador complementario y no como veredicto único.
- Investigación en anti-spoofing: reproducción de las comparativas del estudio AASIST4 (secciones 4.2, 4.3.1 y 4.5.2) y establecimiento de líneas base para nuevos back-ends.
- Auditoría de pipelines de datos de voz: filtrado de datasets de entrenamiento para eliminar muestras sintéticas que contaminarían modelos de ASR o TTS.
- Evaluación de sistemas TTS/voice conversion: uso del detector como métrica objetiva de la calidad de naturalidad de un generador de voz propio.

## Benchmarks y rendimiento

Resultados declarados por el autor (EER en %, menor es mejor; no verificados):

| Conjunto de evaluación | EER (%) |
|---|---|
| ASVspoof 2019 LA eval | 0,72 |
| ASVspoof 5 eval | 13,82 |
| In-the-Wild | 0,96 |
| ADD 2022 track 1 eval | 15,19 |
| ADD 2023 round 1 | 6,50 |
| ADD 2023 round 2 | 14,48 |
| VoiceWukong | 7,43 |
| SONAR | 1,47 |

Comparativa del estudio AASIST4 (EER en %, Tabla 7 del informe; este modelo es la columna AASIST3 (KAN)):

| Test set | AASIST | AASIST3 (KAN) | AASIST+ | Conformer | ECAPA-TDNN | AASIST4 |
|---|---:|---:|---:|---:|---:|---:|
| ADD 2022 R1 | 0,94 | 0,73 | 0,86 | 0,94 | 1,58 | 0,54 |
| ADD 2022 R2 | 1,80 | 1,81 | 1,71 | 1,90 | 2,37 | 0,55 |
| ADD 2022 eval | 15,21 | 15,19 | 15,30 | 16,82 | 14,72 | 8,09 |
| ADD 2023 R1 | 6,43 | 6,50 | 6,50 | 6,85 | 6,54 | 0,97 |
| ADD 2023 R2 | 12,97 | 14,48 | 10,35 | 15,01 | 15,15 | 3,96 |
| ASVspoof 2019 LA | 0,16 | 0,72 | 0,13 | 0,12 | 0,18 | 0,05 |
| ASVspoof 5 | 14,06 | 13,82 | 14,01 | 14,48 | 14,43 | 10,3 |

Según el informe, AASIST3 (KAN) ocupa la tercera posición de cinco back-ends en EER agrupado de test. Tiene el menor EER agrupado de desarrollo de los cinco, pero no el menor de test: las capas KAN se ajustan ligeramente mejor a desarrollo y no transfieren; un AASIST de tamaño equivalente sin KAN (AASIST+) es mejor en ambos agregados de test. El EER agrupado sobre 15 conjuntos de test es 7,70% para este modelo frente a 4,05% de AASIST4.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en FP32 (319M parámetros × 4 bytes) más activaciones; alrededor de 0,7 GB en FP16/BF16. El tamaño del repo (2,7 GB) incluye pesos en safetensors y ONNX.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en FP16; RTX 3060/4070 o superiores para procesamiento por lotes; A100/H100 solo si se necesita alto throughput en producción.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer recientes (GTX 1660 6 GB, RTX 2060, RTX 3060, RTX 4090) con margen amplio.
- Opciones de despliegue: PyTorch nativo (librería declarada: pytorch), runtime de ONNX Runtime para los pesos ONNX incluidos; no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de audio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | EER agrupado (15 test sets) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spectra-AASIST3 (este) | 319M | recortes de 4,04 s | 7,70% | CC BY-NC 4.0 | Hugging Face (lab260) |
| AASIST4 | no disponible en la información | no disponible | 4,05% | no disponible | Hugging Face (lab260/AASIST4) |
| AASIST+ (sin KAN, tamaño equivalente) | no disponible | no disponible | mejor que AASIST3 en ambos agregados de test (según el informe) | no disponible | no disponible |
| AASIST (back-end clásico) | no disponible | no disponible | no disponible | no disponible | no disponible |

El propio autor recomienda AASIST4 para el mejor rendimiento del estudio; Spectra-AASIST3 se publica principalmente para reproducir las comparativas del informe.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohíbe el uso comercial. No es apta para productos o servicios comerciales sin licencia adicional.
- EER elevado en varios conjuntos: 13,82% en ASVspoof 5, 15,19% en ADD 2022 eval y 14,48% en ADD 2023 R2, lo que indica degradación significativa ante ataques y condiciones fuera de distribución.
- Las capas KAN sobreajustan ligeramente al desarrollo: el propio informe señala que no transfieren bien y que AASIST+ (sin KAN) es mejor en test.
- Sesgos conocidos: no disponibles en la información proporcionada; la mezcla de entrenamiento cubre más de 40 idiomas, pero no se documentan sesgos por idioma, acento o género.
- Riesgo de falsos positivos y negativos: como clasificador binario, un EER no nulo implica errores; en producción debe combinarse con otras señales (puntuación de ASV, metadatos) y no usarse como veredicto único.
- Limitación de entrada: entrenado con recortes de 4,04 s; el comportamiento con audios mucho más cortos o más largos no está documentado.
- Resultados de benchmarks declarados por el autor y marcados como no verificados en el model-index.
- Modelo de investigación: el autor lo describe como el run seleccionado de un barrido de learning rate, no como el modelo final recomendado del estudio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lab260/Spectra-AASIST3
- Modelo sucesor AASIST4: https://huggingface.co/lab260/AASIST4
- Paper (AASIST4 study): https://arxiv.org/abs/2612.23279
- Código de entrenamiento en GitHub: https://github.com/lab260ai/AASIST4
- Speech Anti-Spoofing Arena (Space de benchmarks): https://huggingface.co/spaces/SpeechAntiSpoofingBenchmarks/SpeechAntiSpoofingArena?system=spectra-aasist3
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
