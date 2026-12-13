# kimitonatsu/pronunciada

## Resumen

Pronunciada es un sistema de evaluación de pronunciación y detección de errores de pronunciación publicado por el desarrollador independiente kimitonatsu (repositorio moglearn/pronunciada). No es un modelo de lenguaje generativo, sino un pipeline de clasificación de audio que escucha a una persona leer una frase y puntúa cada sonido, cada palabra y la frase completa. Se distribuye como un conjunto de adaptadores y calibradores ONNX que se montan sobre el reconocedor fonético ZIPA (anyspeech/zipa-small-crctc-500k), del que se incluye una copia cuantizada de 52 MB.

El paquete completo ocupa unos 0,3 GB en el repositorio, pero el modelo que se carga por defecto es una copia de ZIPA con pesos en 4 u 8 bits de 52 MB, más unos 26 MB de modelos auxiliares (adaptadores por idioma, calibradores de probabilidad, modelos de prosodia, longitud vocálica y contrastes consonánticos). Está diseñado para ejecutarse en el dispositivo ("on-device"), lo que lo hace adecuado para aplicaciones de aprendizaje de idiomas sin depender de la nube.

Su relevancia actual radica en que cubre 10 idiomas (inglés, chino, japonés, español, francés, alemán, italiano, portugués, ruso y coreano) y, según la model card, supera de forma estadísticamente significativa a Azure Pronunciation Assessment y a otros cuatro sistemas en 119 de 163 comparaciones sobre grabaciones reales de estudiantes, sin perder en ninguna. La licencia es doble (Apache 2.0 y CC BY-SA 4.0), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de reconocimiento fonético (ZIPA, CTC) con adaptadores de salida por idioma, calibradores gradient-boosted y modelos auxiliares ONNX |
| Parametros totales | No disponible (el repositorio ocupa 0,3 GB; la copia por defecto de ZIPA pesa 52 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa una frase leída por utterance) |
| Tipos de cuantizacion | Pesos en 4 u 8 bits en la copia ONNX por defecto; modo `precision="fp32"` con el modelo ZIPA completo |
| Idiomas soportados | en, zh, ja, es, fr, de, it, pt, ru, ko |
| Licencia | Doble: Apache 2.0 y CC BY-SA 4.0 (license_name: apache-2.0-and-cc-by-sa-4.0) |
| Formato de pesos | ONNX (model.q4.onnx y modelos auxiliares ONNX) |

## Arquitectura y entrenamiento

Pronunciada no entrena un modelo acústico desde cero: reutiliza ZIPA (anyspeech/zipa-small-crctc-500k) como reconocedor de fonemas con salida CTC y le añade una capa de modelos pequeños. Sobre ZIPA se montan adaptadores de salida, uno por idioma, que corrigen las confusiones sistemáticas del reconocedor en esa lengua; calibradores basados en gradient boosting que convierten la evidencia acústica en probabilidades de aceptación para fonemas, palabras y frases; y módulos específicos de prosodia (tonos del mandarín y acento léxico), longitud vocálica en japonés y contrastes consonánticos (por ejemplo, consonantes tensas del coreano) que se calculan sobre capas intermedias de ZIPA y alimentan las puntuaciones de palabra.

El repositorio incluye además una carpeta `native/` con variantes nativas aceptadas por idioma, lo que permite distinguir una pronunciación no nativa de una variante regional legítima. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se usó RLHF o DPO; esa información no está disponible. La innovación principal es el enfoque de "modelo pequeño + adaptadores calibrados" que permite ejecutar la evaluación en CPU de portátil a 65 veces más rápido que tiempo real, según el autor.

## Capacidades

- Evaluación de pronunciación a nivel de fonema, palabra y frase completa.
- Detección de errores de pronunciación y de sustituciones de sonidos (por ejemplo, una palabra cambiada por otra a un solo fonema de distancia).
- Puntuación de prosodia: tonos del mandarín y acento léxico.
- Modelado de longitud vocálica en japonés.
- Detección de contrastes consonánticos específicos, como las consonantes tensas del coreano.
- Soporte multilingüe en 10 idiomas.
- Ejecución en dispositivo mediante ONNX, sin dependencia de API en la nube.
- Integración como paquete de Python (`pip install pronunciada`) con API `Scorer` y CLI `pronunciada check`.
- No dispone de tool calling, function calling, razonamiento multi-paso ni generación de texto: es un clasificador de audio, no un LLM.

## Casos de uso

- Aplicaciones de aprendizaje de idiomas: el modelo puntúa cada palabra y fonema de una frase leída, de modo que la app puede señalar exactamente qué sonido falla y ofrecer retroalimentación granular sin llamar a un servicio cloud.
- Corrección de pronunciación en el aula: un profesor o una plataforma educativa puede procesar grabaciones de alumnos y obtener puntuaciones por palabra y por frase comparables a las de un evaluador humano, con la ventaja de que el modelo corre localmente.
- Evaluación de exámenes orales automatizados: al funcionar sobre ONNX y en CPU, permite desplegar la corrección en servidores modestos o incluso en el dispositivo del examinando, reduciendo costes de infraestructura.
- Práctica de idiomas offline: apps móviles o de escritorio que necesitan evaluar pronunciación sin conexión, gracias a la copia de 52 MB y a los 26 MB de modelos auxiliares.
- Detección de sustituciones de sonidos en lectura guiada: el test de "una palabra a un sonido de distancia" permite comprobar si el alumno distingue pares mínimos, útil en logopedia y en enseñanza de segundas lenguas.
- Enseñanza del mandarín y del japonés: los módulos de prosodia y longitud vocálica permiten evaluar tonos y duración de vocales, aspectos que los sistemas genéricos suelen ignorar.
- Investigación en fonética y adquisición de segundas lenguas: el pipeline devuelve probabilidades calibradas por fonema, palabra y frase, lo que facilita el análisis estadístico de errores por idioma y por nivel del hablante.

## Benchmarks y rendimiento

La model card reporta comparaciones con sistemas de evaluación de pronunciación sobre grabaciones reales de estudiantes, juzgadas por expertos y profesores. La puntuación global de Pronunciada frente a cada sistema, en los tests que ambos ejecutaron:

| Comparado con | Idiomas | Pronunciada | Otro sistema |
|---|---:|---:|---:|
| OpenPronounce | 5 | 0,845 | 0,674 |
| OpenPronounce distilled | 1 | 0,854 | 0,828 |
| Azure | 3 | 0,788 | 0,681 |
| Lingolix | 2 | 0,801 | 0,682 |
| TonePerfect | 3 | 0,788 | 0,693 |
| Chivox | 2 | 0,808 | 0,676 |

Del total de 163 comparaciones, Pronunciada es significativamente mejor en 119, empata en 44 y no pierde en ninguna. Frente a Azure, en 84 tests públicos con las mismas grabaciones y texto, gana de forma significativa en 52 y no pierde en ninguno. En el test de sustitución de una palabra por otra a un sonido de distancia, Pronunciada detecta el desajuste más a menudo que Azure en los 10 idiomas (de 0,914 frente a 0,909 en ruso hasta 0,995 frente a 0,942 en español). No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, ya que el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para CPU y ejecución en dispositivo. La copia por defecto de ZIPA pesa 52 MB y los modelos auxiliares unos 26 MB.
- GPU recomendadas: no disponibles; el diseño prioriza CPU. Cualquier GPU compatible con ONNX Runtime puede acelerar la inferencia, pero la model card no especifica modelos concretos.
- Cabe en cualquier equipo de consumo: el tamaño total del pipeline (52 MB + 26 MB) es compatible con portátiles, móviles y dispositivos embebidos.
- Opciones de despliegue: paquete Python `pronunciada` (PyPI), con API `Scorer` y CLI; modelos en formato ONNX ejecutables con ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: según el autor, 65 veces más rápido que tiempo real en la CPU de un portátil.

## Comparativa con modelos similares

| Sistema | Tipo | Idiomas | Licencia | Disponibilidad | Rendimiento reportado |
|---|---|---|---|---|---|
| Pronunciada | On-device, ONNX | 10 | Apache 2.0 + CC BY-SA 4.0 | Hugging Face, PyPI, GitHub | 0,845 global en 5 idiomas frente a OpenPronounce |
| Azure Pronunciation Assessment | Servicio cloud | No disponible en la información | Propietaria | API REST (región westus en las pruebas) | 0,681 global frente a Pronunciada en 3 idiomas |
| OpenPronounce | Open source | 5 en la comparación | No disponible | No disponible | 0,674 global frente a Pronunciada |
| TonePerfect | No disponible | 3 en la comparación | No disponible | No disponible | 0,693 global frente a Pronunciada |

Los datos de licencia y disponibilidad de los sistemas comparados no se detallan en la información proporcionada; solo se indica que Azure se invocó mediante su API REST en noviembre de 2026 y que no se ajustó en ninguno de los tests.

## Limitaciones y advertencias

- La licencia es doble (Apache 2.0 y CC BY-SA 4.0); el uso comercial debe revisarse en el documento de licencias del repositorio, ya que CC BY-SA 4.0 impone compartir bajo la misma licencia las obras derivadas.
- El modelo evalúa pronunciación contra un texto de referencia; no transcribe audio libre ni genera texto.
- Los benchmarks se basan en grabaciones de estudiantes y en el juicio de expertos; la model card advierte que la página de benchmarks explica qué no muestran los tests.
- No hay información pública sobre sesgos por acento, género, edad o calidad de micrófono.
- El rendimiento en idiomas con pocos tests (coreano, ruso) se apoya en menos comparaciones que el inglés o el mandarín.
- El repositorio tiene 0 descargas y 4 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es aún muy limitada.
- La licencia "other" en los metadatos de Hugging Face remite a un enlace externo; conviene verificar los términos antes de integrarlo en producción.
- No se especifican requisitos de calidad de audio ni límites de duración de las grabaciones.

## Enlaces

- Hugging Face: https://huggingface.co/kimitonatsu/pronunciada
- Modelo base ZIPA: https://huggingface.co/anyspeech/zipa-small-crctc-500k
- Web oficial: https://pronunciada.dev
- Benchmarks: https://pronunciada.dev/benchmarks/
- GitHub: https://github.com/moglearn/pronunciada
- PyPI: https://pypi.org/project/pronunciada/
- Documento de licencias: https://github.com/moglearn/pronunciada/blob/main/docs/LICENSING.md
- Scoreboard de los 84 tests frente a Azure: https://github.com/moglearn/pronunciada/blob/main/results/SCOREBOARD.md
