# dawsonvosburg/Libra-TTS-gguf

## Resumen

Libra-TTS-gguf es una conversión al formato GGUF del modelo de síntesis de voz Ekam/Libra-TTS, publicada por dawsonvosburg. El modelo original lo desarrolla Ekam y se emplea como motor de lectura en voz alta del producto Meaning. Esta conversión empaqueta en un único fichero de 566 MB el talker, el predictor de códigos residuales, el decodificador del códec y el tokenizador, con los pesos cuantizados a Q8_0 (salvo el decodificador del códec, que se mantiene en float16). La licencia es Apache 2.0.

El aspecto más relevante para quien vaya a desplegarlo es que no es un modelo compatible con llama.cpp: requiere un runtime específico de Libra, ya que la arquitectura conserva cada proyección como dos factores de bajo rango, ejecuta un predictor de 15 pasos tras cada paso del talker y decodifica el audio con el códec Qwen3-TTS de 12 Hz. Las herramientas GGUF genéricas pueden leer sus tensores y metadatos, pero no ejecutarlo.

La conversión está pensada para inferencia ligera: en un Apple M5 Pro, el runtime ggml de Meaning procesa entre 5 y 10 veces más rápido que el tiempo real, ejecutando el talker y el predictor en CPU y la decodificación de audio en GPU, con un consumo aproximado de 1 GB de memoria. Soporta 16 idiomas y ocho voces predefinidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Libra TTS (talker con proyecciones de bajo rango, predictor de códigos residuales de 15 pasos, códec Qwen3-TTS de 12 Hz) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (talker y predictor); float16 en el decodificador del códec, con tensores fuera de rango en float32; tensores 1D en float32 |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, it, pt, ru, ar, hi, pa, bn, ur, id |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero único `libra-q8_0.gguf`, 566 MB) |

## Arquitectura y entrenamiento

La arquitectura es específica de Libra TTS y no se corresponde con un transformer estándar ejecutable en llama.cpp. Cada proyección se mantiene como dos factores de bajo rango en lugar de multiplicarse de vuelta a una matriz densa, lo que reduce el coste de almacenamiento y cómputo. Tras cada paso del talker se ejecuta un predictor de códigos residuales de 15 pasos, y la señal de audio final se obtiene mediante el códec Qwen3-TTS de 12 Hz. La configuración del modelo se almacena como metadatos `libra.*` con arquitectura declarada `libra-tts`, y el tokenizador original se incrusta como `tokenizer.huggingface.json`.

En cuanto a la conversión, los pesos del talker y del predictor pasan de bfloat16 a Q8_0, manteniendo los factores de bajo rango separados. Dentro de cada capa, los factores derechos de las proyecciones query, key y value se concatenan en un tensor `qkv.V`, y los de gate y up en `gu.V`. El decodificador del códec se guarda íntegramente en float16 (el original mantiene su cabeza en float32), conservando en float32 cualquier tensor cuyos valores excedan el rango de float16. Algunos tensores del códec y de embeddings se transpone o remodelan para el layout de ggml. Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades

- Síntesis de voz multilingüe en 16 idiomas: inglés, chino, japonés, coreano, alemán, francés, español, italiano, portugués, ruso, árabe, hindi, punyabí, bengalí, urdu e indonesio.
- Ocho voces predefinidas: nina, sofia, aliya, maya, omar, jon, bob y sam.
- Estilos de habla configurables según el modelo original.
- Front end de texto propio del modelo original para normalización y preparación de la entrada.
- Decodificación de audio integrada mediante el códec Qwen3-TTS de 12 Hz, sin dependencias externas de vocoder.
- Ejecución en un único fichero GGUF con el talker, el predictor, el decodificador y el tokenizador empaquetados.
- No dispone de tool calling, function calling ni capacidades de agente: es exclusivamente un modelo de texto a voz.
- No se documentan modos de razonamiento, visión ni audio de entrada.

## Casos de uso

- Lectura en voz alta de documentos y artículos: el modelo es el motor que Meaning emplea para su función Read aloud, por lo que está optimizado para convertir texto largo en audio inteligible con voces consistentes.
- Aplicaciones de accesibilidad: integración en lectores de pantalla o herramientas para personas con discapacidad visual, aprovechando el bajo consumo de memoria (aproximadamente 1 GB) para ejecutarse en equipos de sobremesa.
- Asistentes de voz locales: al caber en un fichero de 566 MB y ejecutarse en CPU con decodificación en GPU, es viable en estaciones de trabajo sin aceleradores dedicados de gran tamaño.
- Generación de audiolibros y pódcast: las ocho voces y los estilos de habla permiten producir narraciones con variedad de timbres y mantener una voz coherente a lo largo de un proyecto.
- Localización de contenido multimedia: la cobertura de 16 idiomas, incluidos árabe, hindi, urdu y bengalí, facilita doblajes y versiones regionales de material ya producido.
- Sistemas de anuncios y notificaciones: la velocidad de 5 a 10 veces el tiempo real en un Apple M5 Pro permite sintetizar mensajes cortos con latencia reducida en servicios de atención telefónica o alertas.
- Prototipado de interfaces conversacionales: al ser un GGUF único con metadatos legibles, se puede inspeccionar y validar la integración antes de pasar a un despliegue con el runtime de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado es la velocidad de inferencia en un Apple M5 Pro, donde el runtime ggml de Meaning procesa entre 5 y 10 veces más rápido que el tiempo real con un consumo aproximado de 1 GB de memoria.

## Requisitos de hardware

- Memoria estimada: aproximadamente 1 GB en el escenario medido (Apple M5 Pro con el runtime de Meaning).
- Tamaño en disco: 566 MB para el fichero `libra-q8_0.gguf`.
- GPU: no se especifican modelos concretos; el runtime descrito ejecuta el talker y el predictor en CPU y la decodificación de audio en GPU.
- GPU de consumo: no hay datos publicados sobre compatibilidad con RTX 4090, RTX 3090 u otras tarjetas de consumo.
- Aceleradores profesionales (A100, H100): no disponible.
- Despliegue: requiere un runtime específico de Libra con su propio grafo ggml. No funciona en llama.cpp, Ollama, vLLM ni TGI; estas herramientas pueden leer los tensores y metadatos, pero no ejecutar el modelo.
- Latencia y throughput: entre 5 y 10 veces el tiempo real en Apple M5 Pro según el autor de la conversión; sin datos para otras plataformas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de texto a voz que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El fichero no es ejecutable con llama.cpp ni con herramientas GGUF de propósito general; sin el runtime específico de Libra, el modelo es inutilizable.
- La cuantización a Q8_0 afecta al talker y al predictor; el decodificador del códec se mantiene en float16 y algunos tensores en float32, por lo que el perfil de memoria no es homogéneo.
- No se documentan sesgos conocidos del modelo original, pero al ser un sistema de síntesis de voz multilingüe puede heredar sesgos de pronunciación, prosodia o representación de voces según idioma y variedad dialectal.
- Riesgo de alucinación acústica: en TTS se traduce en pronunciaciones incorrectas, omisiones o artefactos en textos con nombres propios, siglas o mezclas de idiomas.
- La cobertura de 16 idiomas no implica la misma calidad en todos ellos; no hay datos publicados de calidad por idioma.
- La licencia Apache 2.0 permite uso comercial, pero esta conversión es una versión modificada del modelo de Ekam y debe conservarse el aviso de licencia y la atribución correspondiente.
- El repositorio tiene un volumen de descargas muy bajo (6 descargas, 1 like en el momento de la consulta), lo que reduce la validación comunitaria disponible.
- No se especifican requisitos de contexto ni límites de longitud de texto de entrada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dawsonvosburg/Libra-TTS-gguf
- Modelo original: https://huggingface.co/Ekam/Libra-TTS
- Producto Meaning: https://meaning.work
- Revisión del modelo base citada: commit `a29b9e64155bffd08966f180502ca412cb358c92` de Ekam/Libra-TTS
