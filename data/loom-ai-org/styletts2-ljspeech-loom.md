# loom-ai-org/styletts2-ljspeech-loom

## Resumen

StyleTTS2 (LJSpeech) es un checkpoint de síntesis de voz (text-to-speech) desarrollado originalmente por yl4579 y exportado por loom-ai-org al formato GGUF propietario del motor loom.cpp. El modelo parte del repositorio `yl4579/StyleTTS2-LJSpeech` y se distribuye como un único fichero GGUF autocontenido que incluye las topologías de grafo, la tabla de símbolos fonéticos y el script de control necesarios para la inferencia. Con 102.675.853 parámetros, es un modelo compacto orientado a la generación de audio a partir de identificadores de fonemas, no de texto directo.

La relevancia de esta ficha radica en que ilustra un patrón de empaquetado reproducible: el exportador de loom.cpp convierte un checkpoint de investigación en un artefacto portátil, sin modificar los pesos, y delega la conversión de grafemas a fonemas (G2P) en una capa externa. El modelo no incluye su propia frecuencia de muestreo, por lo que el consumidor debe conocerla y pasarla explícitamente (24000 Hz en este caso). Está entrenado exclusivamente en inglés y su licencia es MIT, heredada del repositorio original.

El modelo resuelve el problema de la síntesis de voz de alta calidad con control de estilo en un entorno de inferencia ligero, pero exige que el usuario aporte su propio motor G2P o utilice el léxico incluido (65.119 palabras del inglés británico con marcas de acentuación). Es, por tanto, una pieza de infraestructura más que un producto listo para usar, y su utilidad depende de la calidad del fonemizador que se le conecte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (síntesis de voz neuronal; decodificación de fonemas a audio) |
| Parametros totales | 102.675.853 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (el repo distribuye GGUF; no se detallan variantes de cuantización) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | GGUF (exportado por loom-exporter; pesos originales sin modificar) |
| Frecuencia de muestreo | 24000 Hz (no declarada en el GGUF; debe pasarse explícitamente) |
| Entrada | Identificadores de fonemas (IPA); el texto se convierte mediante G2P externo |
| Librería de inferencia | loom-py-rt (PyPI: `loom-py-rt[hub,phonemes]>=1.0.0`) |
| Tamaño del repo | 3.3 GB |
| Modelo base | yl4579/StyleTTS2-LJSpeech |

## Arquitectura y entrenamiento

StyleTTS2 es una arquitectura de síntesis de voz que combina un codificador de estilo y un decodificador acústico para generar audio a partir de secuencias de fonemas. El checkpoint de LJSpeech está entrenado sobre el corpus LJSpeech, un conjunto de audio de una única hablante en inglés con transcripciones alineadas, lo que explica que el modelo produzca una voz femenina concreta y no un hablante arbitrario. La arquitectura original incorpora mecanismos de difusión para el modelado acústico y un discriminador de estilo que permite controlar la prosodia, aunque la model card del export no detalla el esquema exacto de entrenamiento ni el número de tokens o pasos utilizados.

La innovación principal de esta distribución no está en el modelo en sí, sino en el empaquetado: loom.cpp exporta el grafo completo junto con la tabla de símbolos fonéticos, de modo que el GGUF es autocontenido salvo por el G2P. El autor señala explícitamente que la tabla de símbolos viaja dentro del fichero y que la conversión de grafemas a fonemas se trata como una propiedad del idioma, no del checkpoint, y se resuelve con el extra `phonemes`. Para inglés, el fonemizador incluido es una G2P basada en reglas que, sin léxico de referencia, produce errores graves de pronunciación (el ejemplo citado es "time" como /tɪm/); el repo incluye un léxico del inglés británico derivado de `open-dict-data/ipa-dict` (commit `360a943`, 65.119 palabras con acentuación) para corregirlo.

## Capacidades

- Síntesis de voz a partir de fonemas IPA: el modelo recibe identificadores de fonemas y genera audio a 24000 Hz.
- Conversión de texto a voz mediante G2P externo: acepta texto directo si se configura un fonemizador con léxico de referencia.
- Control de estilo y prosodia: heredado de StyleTTS2, permite variaciones de entonación y ritmo (no documentado en detalle en la model card del export).
- Streaming por frases: la API `stream` genera el audio sentencia a sentencia; `stream.exact` es `False`, por lo que las uniones entre fragmentos difieren de una inferencia sobre el texto completo.
- Soporte de léxico personalizado: acepta ficheros TSV `palabra<TAB>ipa` desde ruta local, URL http(s) o `hf://`.
- Idioma: únicamente inglés.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni visión; es un modelo de audio especializado.

## Casos de uso

- **Locución automatizada de artículos y documentación**: el modelo convierte texto en audio con una voz consistente; se usaría con un G2P de calidad (por ejemplo, un léxico IPA propio) para evitar errores de pronunciación en nombres propios y términos técnicos.
- **Generación de audiolibros con voz fija**: al estar entrenado sobre LJSpeech (una sola hablante), garantiza timbre uniforme a lo largo de horas de audio, lo que simplifica la producción frente a modelos multi-hablante.
- **Sistemas de accesibilidad web**: integración en un servicio que lea contenido de páginas en inglés para usuarios con discapacidad visual, con streaming por frases para reducir la latencia percibida.
- **Prototipado de asistentes de voz**: al ser un GGUF ligero (102 M de parámetros), permite iterar en local sin GPU dedicada y validar la cadena texto → fonemas → audio antes de invertir en un modelo mayor.
- **Generación de avisos y notificaciones habladas**: para paneles de control, sistemas de megafonía o alertas de monitorización en inglés, donde la latencia y el coste por petición importan más que la expresividad.
- **Investigación en G2P y fonética computacional**: el modelo sirve como banco de pruebas para evaluar distintos fonemizadores, ya que la calidad del audio depende directamente de la calidad de los fonemas de entrada y el léxico es intercambiable.
- **Pruebas de motores de inferencia**: útil para validar el rendimiento de loom.cpp frente a otras implementaciones de StyleTTS2, dado que los pesos son idénticos al checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información proporcionada. Con 102,7 M de parámetros, la inferencia en FP32 requeriría del orden de 0,4 GB solo para pesos; en cuantizaciones de 8 o 4 bits sería muy inferior, pero el repo no detalla variantes.
- **GPU recomendadas**: no disponible. Por tamaño, el modelo cabe holgadamente en cualquier GPU consumer moderna, pero no se han publicado mediciones.
- **Consumer GPU**: previsiblemente sí, en tarjetas con 4 GB o más de VRAM; sin confirmación oficial.
- **Opciones de despliegue**: `loom-py` (paquete `loom-py-rt` en PyPI) sobre el motor `loom.cpp`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo TTS con grafo propio no son directamente aplicables.
- **Latencia y throughput**: no disponibles. El streaming por frases es la única indicación de comportamiento en tiempo de ejecución.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| styletts2-ljspeech-loom (este) | 102,7 M | no aplica | en | MIT | GGUF (loom.cpp) | Hugging Face, 237 descargas |
| yl4579/StyleTTS2-LJSpeech (base) | no disponible en la información | no aplica | en | MIT | PyTorch (checkpoint original) | Hugging Face |
| Alternativas TTS de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos competidores en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- **Dependencia crítica del G2P**: el modelo no acepta texto de forma fiable por sí solo; sin un léxico de referencia, el fonemizador basado en reglas produce pronunciaciones incorrectas en inglés (ejemplo documentado: "time" → /tɪm/).
- **Frecuencia de muestreo no declarada**: el GGUF no incluye la tasa de muestreo; si se pasa un valor incorrecto, el audio se reproduce a velocidad distinta sin generar error.
- **Una sola voz**: entrenado sobre LJSpeech, solo genera una hablante femenina en inglés; no hay control de identidad de hablante.
- **Idioma único**: no soporta castellano ni otros idiomas; cualquier texto no inglés requeriría un fonemizador y un modelo distintos.
- **Streaming no exacto**: `stream.exact` es `False`, por lo que concatenar fragmentos no reproduce fielmente una inferencia completa; hay que asumir diferencias en las uniones.
- **Proyecto en desarrollo**: la model card advierte explícitamente que es un trabajo en curso y que el fonemizador incluido es una solución provisional.
- **Riesgo de alucinación acústica**: como todo modelo generativo de audio, puede producir artefactos, prosodia anómala o pronunciaciones inventadas ante secuencias de fonemas atípicas.
- **Licencia**: MIT permite uso comercial, pero conviene verificar la licencia del léxico incluido (`lexicons/LICENSE.ipa-dict`, también MIT) y del corpus LJSpeech original si se redistribuye audio derivado.
- **Ecosistema propietario**: depende de loom.cpp y loom-py; no es portable a otros motores sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/styletts2-ljspeech-loom
- Modelo base: https://huggingface.co/yl4579/StyleTTS2-LJSpeech
- Repositorio loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Exportador loom-exporter: https://github.com/loom-ai-org/loom-exporter
- API loom-py: https://github.com/loom-ai-org/loom-py
- Léxico ipa-dict: https://github.com/open-dict-data/ipa-dict
- Licencia del léxico: https://huggingface.co/loom-ai-org/styletts2-ljspeech-loom/blob/main/lexicons/LICENSE.ipa-dict
- Léxico inglés británico: https://huggingface.co/loom-ai-org/styletts2-ljspeech-loom/resolve/main/lexicons/en_UK.tsv
- Repositorio original de StyleTTS2: https://github.com/yl4579/StyleTTS2
