# 0720xxz/rcv-dengxiaoping-voice-clone

## Resumen

`0720xxz/rcv-dengxiaoping-voice-clone` es un repositorio de clonación de voz publicado en Hugging Face que contiene dos conjuntos de pesos entrenados sobre grabaciones de la voz de Deng Xiaoping en su versión televisiva: un modelo GPT-SoVITS V2ProPlus (TTS de dos etapas) y un modelo RVC v2 (conversión de voz). El autor, 0720xxz, lo distribuye explícitamente como material de investigación defensiva (detección de deepfakes, verificación de identidad de voz, antifraude y seguridad de contenidos), no como herramienta de síntesis de uso general. El repositorio ocupa 5,4 GB e incluye además paquetes de voz `.gsvm` para la aplicación móvil GSV Mobile 3.2.1 en Android, con variantes para CPU y para NPU (QNN).

La relevancia actual del artefacto es doble: por un lado, sirve como muestra realista de audio sintético para entrenar y validar detectores de deepfakes y sistemas de autenticación de hablante; por otro, ilustra el problema regulatorio de la clonación de voz de personas reales, ya que la propia model card impone restricciones de uso (prohibición de suplantación, fraude o fabricación de declaraciones) y exige etiquetado de contenido sintético conforme a la normativa china de servicios de información de síntesis profunda. La licencia declarada es MIT, sin cláusulas adicionales, y el idioma de los datos de entrenamiento es el chino mandarín.

No se dispone de información sobre arquitectura interna más allá de los frameworks empleados (GPT-SoVITS v2 y RVC v2), ni sobre el número de parámetros, la ventana de contexto (concepto no aplicable a un modelo TTS) o los idiomas de salida distintos del chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS V2ProPlus (TTS en dos etapas: GPT autorregresivo + SoVITS) y RVC v2 (conversión de voz) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a un modelo TTS) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino mandarín (`zh`) |
| Licencia | MIT |
| Formato de pesos | `.ckpt` (GPT), `.pth` (SoVITS), `.gsvm` (paquetes GSV Mobile para CPU y NPU/QNN); pesos en Git LFS |
| Frecuencia de muestreo | 32 kHz (GPT-SoVITS), 48 kHz (RVC) |
| Tamano del repositorio | 5,4 GB |
| Entrenamiento (hardware) | RTX 4090D 24 GB (GPT-SoVITS, 5–8 GB de VRAM); A800 80 GB (fase RVC) |
| Entorno de entrenamiento | torch 2.1.2+cu121, transformers 4.49.0, x_transformers 1.38.0, librosa 0.10.2 |
| Datos de entrenamiento | 1909 segmentos (v3) frente a 1517 del grupo de control; VAD + etiquetado automático con funasr paraformer-zh |
| Checkpoints entregados | `drama-e16.ckpt` (16 epochs), `Dplus_e16_s368.pth` (epoch 16, step 368) |
| Similitud de voz medida | coseno Resemblyzer 0,8543 (v1); línea base intra-hablante con grabaciones reales 0,8977 |

## Arquitectura y entrenamiento

El componente principal es un sistema GPT-SoVITS v2 en variante V2ProPlus, que combina un modelo GPT autorregresivo que predice tokens semánticos a partir del texto y una referencia de voz, con un modelo SoVITS que convierte esos tokens en forma de onda a 32 kHz. De forma complementaria se entrega un modelo RVC v2 que opera a 48 kHz y realiza conversión de voz sobre audio de entrada, útil para reencuadrar la identidad del hablante. Los pesos se entrenaron en una única RTX 4090D de 24 GB con un consumo de 5–8 GB durante la fase GPT-SoVITS, y en una A800 de 80 GB en la fase RVC, sobre un entorno con torch 2.1.2+cu121, transformers 4.49.0, x_transformers 1.38.0 y librosa 0.10.2.

Los datos provienen de discursos públicos y grabaciones de ficción (la versión televisiva del personaje), segmentados mediante detección de actividad vocal (VAD) y etiquetados automáticamente con el reconocedor `funasr paraformer-zh`. La partición v3 contiene 1909 segmentos frente a los 1517 del grupo de control de comparación. La model card no documenta el número de tokens de audio, la composición exacta del dataset, ni si se aplicó ajuste por refuerzo o preferencias (RLHF/DPO), por lo que esos datos se consideran no disponibles. La calidad se documenta mediante informes separados de evaluación, entrenamiento y reproducibilidad, con verificación SHA256, y una métrica objetiva de similitud de hablante basada en embeddings Resemblyzer (0,8543 de coseno en la versión v1 frente a 0,8977 de línea base intra-hablante).

## Capacidades

- Síntesis de voz (texto a habla) en chino mandarín con la voz clonada, a 32 kHz mediante GPT-SoVITS.
- Conversión de voz de un audio de entrada a la voz objetivo, a 48 kHz mediante RVC v2.
- Control de velocidad de síntesis recomendada en 0,85x; los archivos de escucha incluyen `Dplus_e16-85.wav`.
- Inferencia en Android mediante GSV Mobile 3.2.1, con paquetes `.gsvm` para CPU y para aceleración NPU mediante QNN (`Dplus_e16.qnn.gsvm` más el pipeline compartido `Dplus_e16-pipeline.qnn.gsvm`).
- En modo QNN la síntesis está limitada a factor 1,0 de velocidad.
- No se declaran capacidades de tool calling, razonamiento multi-paso, visión, audio de entrada distinto de la conversión de voz, ni multilingüismo fuera del chino.

## Casos de uso

- Entrenamiento y validación de detectores de deepfake de voz: los audios sintéticos generados con estos pesos sirven como muestras positivas etiquetadas para modelos de detección de habla sintética y para la calibración de umbrales de far y frr en sistemas de verificación de hablante.
- Verificación de identidad de voz en banca y servicios de confianza: el material permite construir conjuntos de prueba adversarios para evaluar si un sistema de autenticación por voz es vulnerable a una suplantación suplantando la voz de una figura conocida.
- Investigación en antifraude telefónico: simulando llamadas fraudulentas con control de velocidad y estilo, se pueden generar corpus etiquetados para entrenar clasificadores de riesgo en flujos de atención telefónica.
- Auditoría de contenido en plataformas: el repositorio permite comprobar si los pipelines de moderación detectan audio sintético de figuras públicas y si aplican correctamente el etiquetado obligatorio de contenido de síntesis profunda.
- Evaluación de sistemas de reconocimiento de hablante (ASV): la métrica de similitud coseno documentada (0,8543) y la línea base intra-hablante (0,8977) dan una referencia cuantitativa para comparar el rendimiento de un sistema ASV frente a una suplantación conocida.
- Estudio de reproducibilidad y trazabilidad de modelos TTS: los informes de evaluación, entrenamiento y reproducibilidad con sumas SHA256 permiten auditar cómo se construyó el modelo, qué datos se usaron y en qué condiciones de hardware, algo relevante para la revisión de riesgos en publicaciones de código abierto.
- Pruebas de despliegue en dispositivo: los paquetes `.gsvm` para CPU y NPU en GSV Mobile 3.2.1 permiten medir latencia y consumo en Android en escenarios de detección a borde, por ejemplo la clasificación de audio sospechoso sin salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en cuanto a MMLU, HumanEval, GSM8K u otros indicadores de modelos de lenguaje. Como única métrica cuantitativa de rendimiento se documenta la similitud de hablante medida con Resemblyzer:

| Metrica | Valor |
|---|---|
| Similitud coseno Resemblyzer (v1) | 0,8543 |
| Linea base intra-hablante con grabaciones reales | 0,8977 |
| Segmentos de entrenamiento v3 | 1909 |
| Segmentos del grupo de control | 1517 |
| Checkpoints | GPT `drama-e16.ckpt` (16 epochs), SoVITS `Dplus_e16_s368.pth` (e16, step 368) |

## Requisitos de hardware

- Entrenamiento documentado: RTX 4090D de 24 GB con 5–8 GB ocupados en la fase GPT-SoVITS; A800 de 80 GB en la fase RVC.
- Inferencia con GPT-SoVITS V2ProPlus: no se publican requisitos de VRAM; por comparación con la configuración de entrenamiento, la inferencia en una GPU de consumo de 8–12 GB de VRAM es plausible pero no está verificada en la documentación.
- Inferencia con RVC v2: no disponible.
- Despliegue en escritorio: entorno GPT-SoVITS con torch 2.1.2+cu121, transformers 4.49.0 y x_transformers 1.38.0; requiere instalar el runtime de GPT-SoVITS por separado y cargar los dos pesos por fila.
- Despliegue en Android: GSV Mobile 3.2.1 con paquetes `.gsvm`; modo CPU con `Dplus_e16.gsvm` y modo NPU con `Dplus_e16.qnn.gsvm` más `Dplus_e16-pipeline.qnn.gsvm`.
- Latencia y throughput estimados: no disponible en la información facilitada; la model card solo advierte de que el modo QNN restringe la velocidad de síntesis a 1,0x.
- No se describe compatibilidad con vLLM, llama.cpp, Ollama o TGI, que no aplican a modelos TTS.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano / pesos | Contexto o duracion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `0720xxz/rcv-dengxiaoping-voice-clone` | GPT-SoVITS V2ProPlus + RVC v2 | Repo de 5,4 GB; parametros no disponibles | no disponible | Similitud Resemblyzer 0,8543 | MIT | Hugging Face y GitHub |
| GPT-SoVITS V2ProPlus (modelo base) | TTS en dos etapas GPT + SoVITS | Parametros no disponibles | no disponible | no disponible en esta ficha | MIT | Codigo abierto en GitHub |
| RVC v2 (modelo base) | Conversion de voz | Parametros no disponibles | no disponible | no disponible en esta ficha | MIT | Codigo abierto en GitHub |
| Otros modelos de clonacion de voz zero-shot | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación se limita a los frameworks base porque la información proporcionada no incluye datos de modelos alternativos de clonación de voz con los que contrastar rendimiento y licencia.

## Limitaciones y advertencias

- Se trata de la voz clonada de una persona real a partir de grabaciones de una interpretación televisiva; el repositorio advierte de que sus mantenedores no representan a la persona ni a los titulares de derechos y de que se retirará ante reclamación de los mismos.
- La model card prohíbe expresamente el uso para suplantación, fraude, fabricación de declaraciones o difusión de información falsa, y recuerda que el audio sintético debe etiquetarse conforme a la normativa china de servicios de información de síntesis profunda. Estas restricciones figuran como declaración de uso y no como condiciones adicionales de la licencia MIT.
- La licencia MIT no impone restricciones técnicas de uso: cualquier tercero puede reutilizar los pesos para fines distintos de la investigación defensiva declarada, lo que constituye el principal riesgo de este tipo de publicación.
- Riesgo de alucinación en el sentido de artefactos de síntesis: no se documentan métricas de naturalidad subjetiva (MOS) ni de inteligibilidad, solo similitud de hablante, de modo que no es posible evaluar el riesgo de audio degradado o ininteligible.
- El alcance idiomático se limita al chino mandarín según las etiquetas del repositorio; no hay evidencia de soporte para otros idiomas.
- El modo NPU en Android está limitado a velocidad 1,0x, sin el control de velocidad recomendado de 0,85x.
- La evaluación de similitud de hablante procede de una fase de desarrollo (v1) y queda por debajo de la línea base intra-hablante (0,8543 frente a 0,8977), lo que indica una fidelidad imperfecta de la identidad de voz.
- El repositorio incluye archivos parciales (`Dbase_e16-42.wav.part`) excluidos del conjunto final; conviene verificar el inventario con `SHA256SUMS.txt` antes de usar los pesos en producción o en investigación.
- No se documentan sesgos, limitaciones de contexto (no aplica) ni requisitos de licencia para uso comercial distintos de los de la MIT.

## Enlaces

- Hugging Face: https://huggingface.co/0720xxz/rcv-dengxiaoping-voice-clone
- Repositorio alternativo citado en la model card: https://huggingface.co/0720xxz/Dengxiaoping-RVC-GPT-SoVITS-TTS
- Documentos citados en el repositorio (rutas relativas, sin URL pública verificada): `MODEL_EVALUATION.md`, `TRAINING_REPORT.md`, `EVALUATION_REPORT.md`, `REPRODUCIBILITY.md`, `LICENSE`, `SHA256SUMS.txt`, `GSV-INDEX.md`, `GSV-SPEED.txt`
- Otros enlaces (GitHub, paper, demo): no disponibles en la información proporcionada
