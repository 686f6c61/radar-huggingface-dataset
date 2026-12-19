# d0d0d9/prisjam-models

## Resumen

Prisjam-models es un repositorio de conversiones a ONNX de seis modelos de procesamiento de audio musical que utiliza la aplicación de práctica para músicos Prisjam, un proyecto de código abierto. El autor del repositorio es el usuario de Hugging Face d0d0d9, y el contenido consiste exclusivamente en conversiones de pesos ya entrenados por terceros, sin reentrenamiento ni ajuste fino: los pesos originales pertenecen a Meta AI (Demucs), Music X Lab (reconocimiento de acordes), JKU Linz (Beat This!), la Universidad de Umeå (ADTOF) y los autores listra92 y becruily (Mel-Band RoFormer para guitarra).

El repositorio cubre tres tareas concretas: separación de fuentes musicales (stems), seguimiento de pulso y tonalidad, y transcripción automática de batería, además de reconocimiento de acordes de vocabulario amplio. Los ficheros van desde 2 MB hasta 174 MB, con un tamaño total del repositorio de 0,4 GB, y se distribuyen como grafos ONNX acompañados de ficheros JSON que describen el preprocesado (frecuencia de muestreo, ventana y distribución de bandas). Dos de los modelos de guitarra se distribuyen solo como grafo, sin pesos, que la aplicación descarga en tiempo de ejecución desde el repositorio del autor original.

La relevancia de este repositorio es de infraestructura: permite ejecutar modelos de análisis musical de forma local y ligera en una aplicación de escritorio o móvil, sin depender de servicios en la nube. No es un modelo de lenguaje ni un modelo generativo, sino un conjunto de herramientas de inferencia de audio con licencias heterogéneas que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un único modelo: híbrido transformer-convolucional (HTDemucs), RoFormer con bandas Mel (guitarra), redes recurrentes/CNN para transcripción de batería (ADTOF Frame_RNN) y red de reconocimiento de acordes de vocabulario amplio; todo exportado a ONNX |
| Parametros totales | No disponible (no se publican recuentos de parámetros; los tamaños de fichero van de 2 MB a 174 MB) |
| Parametros activos | No disponible (no son modelos MoE) |
| Longitud de contexto | No disponible (modelos de audio; la ventana de análisis se define en cada fichero JSON) |
| Tipos de cuantizacion | No disponible (se distribuyen en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (no aplica: procesamiento de audio musical, no texto) |
| Licencia | MIT para el repositorio y para la mayoría de ficheros; excepciones: `adtof.onnx` y `adtof.json` bajo CC BY-NC-SA 4.0 (no comercial); los pesos de `guitar_becruily` y `guitar_lead` se rigen por los términos de sus autores (no comercial / OpenRAIL++) |
| Formato de pesos | ONNX (`.onnx`) más ficheros `.json` de configuración de entrada; los modelos de guitarra son solo grafo y los pesos se descargan aparte en un fichero `.weights` local |

## Arquitectura y entrenamiento

El repositorio no entrena nada: agrupa conversiones a ONNX de modelos ya publicados. `htdemucs_6s.onnx` (115 MB) y `htdemucs_ft_bass.onnx` (174 MB) proceden de Hybrid Transformer Demucs de Meta AI (Rouard, Massa y Défossez, ICASSP 2023), una arquitectura que combina un encoder/decoder convolucional en el dominio de la forma de onda con un transformer que modela dependencias de largo alcance; la variante de 6 stems separa voz, batería, bajo, guitarra, piano y resto, y la variante `ft_bass` está especializada en bajo para reducir el sangrado de otros instrumentos. `beat_this.onnx` (88 MB) proviene de Beat This! (Foscarin, Schlüter y Widmer, ISMIR 2024), un modelo de seguimiento de pulso que evita el postprocesado con redes bayesianas dinámicas y devuelve pulsos, compases, tempo y tonalidad. `chords_lvc.onnx` (9 MB) corresponde al reconocimiento de acordes de vocabulario amplio de Music X Lab (ISMIR 2019), con cinco redes promediadas en un único fichero y el diccionario de acordes de los autores en el JSON. `adtof.onnx` (2 MB) es el modelo Frame_RNN de ADTOF para transcripción automática de batería, convertido a PyTorch por Xavier Riley y después a ONNX. Los dos modelos de guitarra (`guitar_lead.onnx`, 2 MB, y `guitar_becruily.onnx`, 6 MB) son grafos Mel-Band RoFormer sin pesos entrenados.

No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o ajuste por preferencias, porque no se ha realizado ningún entrenamiento en este repositorio. La innovación técnica aquí es de empaquetado y reproducibilidad: cada JSON fija frecuencia de muestreo, ventana y diseño de bandas, y la aplicación verifica cada fichero con un SHA-256. Para los modelos de guitarra, la aplicación lee los tensores del checkpoint del autor sin ejecutar código serializado con pickle y los escribe en un fichero `.weights` local, lo que evita distribuir pesos con licencias más restrictivas.

## Capacidades

- Separación de fuentes musicales en 6 stems (voz, batería, bajo, guitarra, piano y resto) mediante `htdemucs_6s.onnx`.
- Separación de bajo de mayor calidad con `htdemucs_ft_bass.onnx`, que reduce el sangrado de otros instrumentos en la pista de bajo.
- Detección de pulsos, compases, tempo y tonalidad con `beat_this.onnx`, útil para numeración de compases, bucles y cuenta atrás.
- Reconocimiento de acordes con vocabulario amplio, incluyendo séptimas, acordes suspendidos e inversiones, con `chords_lvc.onnx`.
- Transcripción automática de batería en bombo, caja, toms, hi-hat y platillos con `adtof.onnx`.
- Separación de guitarra en partes solista y rítmica con `guitar_lead.onnx` (solo grafo; pesos descargados aparte).
- Separación de guitarra con un modelo especializado en guitarra con `guitar_becruily.onnx` (solo grafo; pesos descargados aparte).
- Inferencia local en formato ONNX, sin dependencia de servicios en la nube.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni multilingüismo: es un conjunto de modelos de audio.

## Casos de uso

- Aplicación de práctica para músicos: Prisjam descarga estos modelos en el primer uso y los ejecuta en local para separar una canción en stems, de modo que el usuario pueda practicar sobre la pista de bajo, guitarra o batería aislada sin subir audio a un servidor.
- Aislamiento de la pista de bajo para estudio: `htdemucs_ft_bass.onnx` se usa cuando la separación general de 6 stems deja demasiado sangrado en el bajo; el modelo especializado vuelve a procesar esa pista con menor contaminación de otros instrumentos.
- Metrónomo y bucles sincronizados: `beat_this.onnx` proporciona pulsos, compases y tempo, lo que permite numerar compases, generar cuentas atrás y construir bucles ajustados al compás de la canción.
- Análisis armónico para práctica de acordes: `chords_lvc.onnx` transcribe acordes con séptimas, suspendidos e inversiones, adecuado para mostrar la progresión al músico mientras toca.
- Transcripción de batería para estudio o educación: `adtof.onnx` escribe la pista de batería en bombo, caja, toms, hi-hat y platillos, útil para generar partituras o patrones de referencia a partir de una grabación.
- Separación de guitarra solista y rítmica en grabaciones de rock o pop: `guitar_lead.onnx` divide la guitarra en lead y ritmo, lo que facilita estudiar una de las dos partes por separado.
- Mejora de la pista de guitarra en mezclas densas: `guitar_becruily.onnx` reprocesa la guitarra con un modelo entrenado solo con guitarra cuando la separación general de 6 stems no es suficientemente limpia.
- Integración en herramientas de análisis musical de terceros: al ser ONNX con JSON de configuración, los ficheros pueden cargarse desde cualquier runtime compatible con ONNX (onnxruntime, etc.) en pipelines de análisis de audio offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas objetivas (SDR, F1 de transcripción, precisión de acordes) para las conversiones ONNX, y no se han inventado cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño de fichero, los modelos van de 2 MB (`adtof.onnx`) a 174 MB (`htdemucs_ft_bass.onnx`), por lo que el consumo de memoria es moderado y cabe en GPUs de gama media y en CPU.
- GPU recomendadas: no se especifican; por el tamaño de los grafos, cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) es suficiente, y los modelos pequeños pueden ejecutarse en CPU.
- Cabe en GPU de consumo: sí, todos los ficheros son inferiores a 200 MB; los de 2 a 9 MB (`adtof`, `chords_lvc`, grafos de guitarra) son aptos incluso para dispositivos con poca memoria.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración directa en la aplicación Prisjam; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de audio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| `htdemucs_6s.onnx` (este repo) | Separación en 6 stems | 115 MB | MIT | Hugging Face (conversión ONNX) |
| Demucs original (Meta AI) | Separación en 4 o 6 stems | Pesos PyTorch | MIT | GitHub facebookresearch/demucs |
| `beat_this.onnx` (este repo) | Pulso, compases, tempo y tonalidad | 88 MB | MIT | Hugging Face (conversión ONNX) |
| Beat This! original (JKU Linz) | Pulso y compases | Pesos PyTorch | MIT | GitHub CPJKU/beat_this |
| `chords_lvc.onnx` (este repo) | Reconocimiento de acordes | 9 MB | MIT | Hugging Face (conversión ONNX) |
| `adtof.onnx` (este repo) | Transcripción de batería | 2 MB | CC BY-NC-SA 4.0 | Hugging Face (conversión ONNX) |
| ADTOF original (Umeå) | Transcripción de batería | Pesos PyTorch | CC BY-NC-SA 4.0 | GitHub MZehren/ADTOF |

No se dispone de datos de rendimiento comparativo entre las versiones ONNX y los originales en PyTorch, por lo que la comparativa se limita a tarea, tamaño, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencias heterogéneas: aunque el repositorio se declara MIT, `adtof.onnx` y `adtof.json` están bajo CC BY-NC-SA 4.0 y no pueden usarse comercialmente; los pesos de `guitar_becruily` son de uso no comercial según su autor y los de `guitar_lead` están bajo OpenRAIL++, por lo que un uso comercial del conjunto requiere revisar cada componente.
- Los dos modelos de guitarra no incluyen pesos: solo contienen el grafo y las constantes fijas; los pesos se descargan del repositorio del autor en tiempo de ejecución y se rigen por los términos de ese autor, no por la licencia del repositorio.
- Son conversiones sin reentrenamiento: cualquier sesgo o limitación de los modelos originales (por ejemplo, dominio de entrenamiento limitado a música occidental, posible degradación en grabaciones con mezclas muy densas o instrumentación atípica) se hereda sin cambios.
- No hay métricas publicadas para las versiones ONNX, de modo que no se puede garantizar que la conversión mantenga exactamente el rendimiento de los checkpoints originales.
- No se documentan idiomas ni contexto porque no aplica: son modelos de audio, no de texto; no deben evaluarse con criterios de modelos de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el pipeline no está definido; se trata de un artefacto de soporte de una aplicación concreta más que de un modelo listo para uso general.
- La aplicación verifica cada fichero con SHA-256, pero el usuario que descargue los ficheros manualmente debe comprobar la integridad por su cuenta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/d0d0d9/prisjam-models
- Demucs (Meta AI): https://github.com/facebookresearch/demucs
- Beat This! (JKU Linz): https://github.com/CPJKU/beat_this
- ADTOF (Umeå): https://github.com/MZehren/ADTOF
- Conversión a PyTorch de ADTOF: https://github.com/xavriley/ADTOF-pytorch
- Reconocimiento de acordes de vocabulario amplio (Music X Lab): https://github.com/music-x-lab/ISMIR2019-Large-Vocabulary-Chord-Recognition
- Pesos de guitarra de becruily: https://huggingface.co/becruily/mel-band-roformer-guitar
- Discusión sobre términos de uso de becruily: https://huggingface.co/becruily/mel-band-roformer-guitar/discussions/9
- Pesos de guitarra de listra92: https://huggingface.co/listra92/MyModels
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
