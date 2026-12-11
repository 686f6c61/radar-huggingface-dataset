# AIvry/waxal_lusoga_esp2_asr_e_branchformer

## Resumen

El modelo `AIvry/waxal_lusoga_esp2_asr_e_branchformer` es un sistema de reconocimiento automático del habla (ASR) para lusoga (soga), una lengua bantú hablada principalmente en Uganda. Lo desarrolla el usuario AIvry y se ha entrenado desde cero con el toolkit ESPnet3, concretamente con la receta `egs3/waxal_lusoga/esp2_asr` y el sistema `esp2_asr`. El modelo resuelve el problema de la transcripción de voz en un idioma de bajos recursos para el que existen pocos sistemas públicos.

La arquitectura es un E-Branchformer, una variante de transformer que combina atención global con convoluciones locales para capturar dependencias de corto y largo alcance en la señal de audio. El modelo tiene 31.855.080 parámetros (unos 127,42 MB en float32) y se ha entrenado con aproximadamente 39,5 horas de audio del corpus WAXAL Lusoga, distribuido por Google a través de `google/WaxalNLP` y recopilado con datos de la Makerere University.

Su relevancia actual radica en que cubre una lengua con escasa representación tecnológica y publica sus resultados de forma abierta bajo licencia CC BY-SA 4.0. Los resultados muestran un CER del 8,85 % y un WER del 41,52 % en el conjunto de test oficial, una diferencia que el autor atribuye en parte a la variabilidad ortográfica del lusoga (palabras escritas con `n` o con `nh`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E-Branchformer (ESPnet3, sistema `esp2_asr`) |
| Parametros totales | 31.855.080 (todos entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | lusoga (xog) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | no disponible (repositorio ESPnet, 0,1 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura E-Branchformer, que combina mecanismos de atención con ramas convolucionales para modelar la secuencia acústica. Se entrenó desde cero (sin inicialización a partir de un modelo preentrenado) sobre aproximadamente 39,5 horas de audio de lusoga del corpus WAXAL (`google/WaxalNLP`, commit 5f4d8ca, partición v2 tras limpieza). El entrenamiento sigue la receta de ESPnet3 `egs3/waxal_lusoga/esp2_asr`, con la configuración recogida en `conf/training.yaml`.

Un detalle técnico destacable es que se desactivó SpecAugment: según el autor, con el SpecAugment por defecto el entrenamiento sobre este corpus no aprendía. La entrada es audio mono a 16 kHz y la salida es texto normalizado en lusoga (minúsculas, sin puntuación). El modelo tiene 615 módulos (494 hojas) y 20.720 buffers, con pesos en float32.

## Capacidades

- Reconocimiento automático del habla en lusoga (soga) a partir de audio mono a 16 kHz.
- Transcripción con normalización de salida: texto en minúsculas y sin puntuación.
- Funcionamiento como modelo acústico-a-texto puro, sin capacidades de diálogo ni generación libre.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Monolingüe: únicamente lusoga; no cubre otros idiomas.
- No incluye visión, audio generativo ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de entrevistas y testimonios en lusoga: el modelo convierte grabaciones de campo en texto para estudios lingüísticos o proyectos de documentación de lenguas minoritarias, aprovechando que está entrenado específicamente con habla lusoga real.
- Subtitulado y accesibilidad de contenido audiovisual en lusoga: permite generar transcripciones de vídeos o programas de radio dirigidos a hablantes de esta lengua, un nicho sin apenas herramientas comerciales.
- Digitalización de archivos orales: instituciones culturales o universidades pueden transcribir colecciones de audio histórico en lusoga para hacerlas buscables, con la ventaja de que el modelo es ligero (127 MB) y se puede ejecutar en servidores modestos.
- Investigación en ASR de bajos recursos: sirve como línea base reproducible para comparar técnicas de aumento de datos, normalización ortográfica o ajuste fino en lenguas bantúes, dado que la receta y la configuración están publicadas.
- Preservación y enseñanza del idioma: permite crear materiales didácticos con transcripciones automáticas de grabaciones de hablantes nativos, útil para escuelas y programas de revitalización lingüística.
- Análisis de llamadas o encuestas en lusoga: en contextos de atención telefónica o investigación de campo, el modelo puede transcribir respuestas abiertas para su posterior análisis cualitativo, aunque el WER del 41,5 % exige revisión humana.

## Benchmarks y rendimiento

| Dataset | CER (%) | WER (%) |
|---|---|---|
| test_clean | 8,85 | 41,56 |
| test_official | 8,85 | 41,52 |

`test_official` corresponde a la partición de test v2 completa publicada (793 clips, 32 hablantes, ninguno presente en entrenamiento). `test_clean` (782 clips) es la misma partición tras la limpieza de la receta. El autor señala que el WER es muy superior al CER en parte porque muchas palabras se escriben tanto con `n` como con `nh`.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 31,8 millones de parámetros en float32 (unos 127 MB de pesos), cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes o baja latencia, una RTX 4090, A100 o H100 ofrecen margen de sobra, aunque el modelo es tan pequeño que una GPU de gama baja es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060).
- Opciones de despliegue: el uso previsto es mediante `espnet3.publication.InferenceModel`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientadas a modelos de lenguaje y no a este sistema ASR.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER/WER (lusoga) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIvry/waxal_lusoga_esp2_asr_e_branchformer | 31,8 M | no disponible | CER 8,85 / WER 41,52 | CC BY-SA 4.0 | Hugging Face (ESPnet) |
| Alternativas ASR multilingües (p. ej. Whisper) | no disponible | no disponible | no disponible para lusoga | no disponible | no disponible |
| Alternativas ASR específicas para lusoga | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros sistemas ASR para lusoga en la información proporcionada, por lo que la comparación cuantitativa con alternativas no está disponible.

## Limitaciones y advertencias

- WER elevado (41,52 %) pese al CER bajo (8,85 %), en parte por la variabilidad ortográfica del lusoga (`n` frente a `nh`); la salida requiere revisión humana en aplicaciones críticas.
- Modelo monolingüe: solo reconoce lusoga; no admite otros idiomas ni cambio de idioma.
- Entrenado con solo 39,5 horas de audio, un volumen reducido que limita la robustez ante acentos, ruido o dominios no representados.
- El entrenamiento requirió desactivar SpecAugment; con la configuración por defecto no aprendía, lo que sugiere sensibilidad a la configuración y posibles dificultades de reproducción.
- Riesgo de alucinación o transcripciones incorrectas en audio con ruido, solapamiento de hablantes o vocabulario fuera del corpus.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede condicionar productos propietarios.
- El autor documenta lagunas en la documentación de los datos (consentimiento descrito solo en el paper de WAXAL, dudas sobre si los transcriptores corrigieron un borrador automático, discrepancias en las declaraciones de licencia y transcripciones de test públicas en copias de terceros); conviene revisar `src/DATA.md` de la receta antes de un uso en producción.
- No se documentan cuantizaciones ni formatos alternativos de pesos, lo que limita su integración en ecosistemas distintos de ESPnet.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AIvry/waxal_lusoga_esp2_asr_e_branchformer
- Dataset WAXAL: https://huggingface.co/datasets/google/WaxalNLP
- Paper de WAXAL (arXiv:2602.02734): https://arxiv.org/abs/2602.02734
- Paper de ESPnet (Interspeech 2018): https://doi.org/10.21437/Interspeech.2018-1456
- Repositorio de ESPnet: https://github.com/espnet/espnet
