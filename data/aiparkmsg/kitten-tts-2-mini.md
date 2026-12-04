# aiparkmsg/kitten-tts-2-mini

## Resumen

Kitten TTS 2 Mini es un modelo de síntesis de voz (text-to-speech) de 82 millones de parámetros que genera audio a 24 kHz en 16 idiomas con 118 voces distintas. El modelo original lo desarrolla KittenML, y esta ficha corresponde al paquete ONNX publicado por el usuario aiparkmsg bajo el identificador `aiparkmsg/kitten-tts-2-mini`, empaquetado específicamente para ejecución local en Android.

El paquete incluye los pesos en formato ONNX con cuantización int8 (82,7 MB) e int4 (47,5 MB), los voice packs por idioma en formato NPZ, recursos de grafema-a-fonema (G2P) basados en el diccionario CMU y BART G2P para inglés, y metadatos de integridad con sumas SHA-256. Su relevancia radica en que ofrece TTS multilingüe de calidad razonable en un tamaño lo bastante reducido como para ejecutarse en dispositivos móviles sin conexión.

La licencia es Apache 2.0 tanto para los pesos como para los voice packs y los recursos G2P, lo que permite uso comercial sin restricciones adicionales. El repositorio ocupa 0,2 GB en total y el conjunto completo con todos los idiomas ronda los 190 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS neuronal; detalles del backbone no especificados en la model card) |
| Parametros totales | 82 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por `input_ids` de longitud variable en tokens) |
| Tipos de cuantizacion | int8 (82,7 MB) e int4 (47,5 MB) |
| Idiomas soportados | en, de, es, it, pt, ru, hi, da, fi, fr, ja, ko, nl, sv, sw, tr (16 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8 e int4), voice packs en NPZ, G2P en ficheros auxiliares |
| Frecuencia de muestreo | 24 kHz |
| Numero de voces | 118 |
| Interfaz de entrada | `input_ids` int64 [1, tokens], `style` float32 [1, 256], `speed` float32 [1] |
| Interfaz de salida | `waveform` float32 [samples] a 24 kHz, `durations` int64 [tokens] |
| Libreria | ONNX Runtime |
| Tamano del repositorio | 0,2 GB (conjunto completo ~190 MB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo más allá de indicar que es un sistema TTS neuronal con 82 M de parámetros. La interfaz ONNX revela un diseño condicionado por embeddings de estilo (`style` de dimensión 256) y control de velocidad (`speed`), que produce directamente una forma de onda a 24 kHz junto con las duraciones por token. Esta estructura sugiere un modelo de tipo acústico con predictor de duraciones, pero no se especifica si emplea difusión, autoregresión, normalizing flows o una arquitectura híbrida.

Tampoco se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste fino supervisado. El paquete incluye recursos de G2P (diccionario CMU y BART G2P para inglés) que realizan la conversión de texto a fonemas antes de la inferencia, lo que implica un pipeline de dos etapas: G2P y luego síntesis acústica. No se describe ninguna innovación técnica adicional como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz multilingüe en 16 idiomas: inglés, alemán, español, italiano, portugués, ruso, hindi, danés, finés, francés, japonés, coreano, neerlandés, sueco, suajili y turco.
- Generación de audio a 24 kHz con 118 voces distintas, seleccionables mediante los voice packs por idioma.
- Control de velocidad de habla mediante el parámetro `speed` de la interfaz ONNX.
- Condicionamiento de estilo mediante un vector `style` de 256 dimensiones, lo que permite variar el timbre o la expresividad.
- Predicción de duraciones por token, útil para alineamiento temporal y sincronización.
- Conversión de texto a fonemas mediante G2P incluido (CMU y BART G2P para inglés).
- Ejecución local sin conexión en dispositivos Android mediante ONNX Runtime.
- Dos variantes de cuantización con interfaz idéntica, lo que permite intercambiarlas según las restricciones de memoria del dispositivo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura por voz en aplicaciones Android: el paquete está empaquetado específicamente para ejecución local en Android con ONNX Runtime, de modo que una app puede sintetizar texto sin conexión usando la variante int4 (47,5 MB) en dispositivos con poca memoria.
- Asistentes de accesibilidad: personas con discapacidad visual pueden escuchar contenido de pantalla en cualquiera de los 16 idiomas soportados, con control de velocidad para adaptar la cadencia a sus preferencias.
- Audiolibros y contenido largo en dispositivos móviles: el modelo puede narrar textos extensos por fragmentos, seleccionando la voz adecuada por idioma desde los voice packs y ajustando la velocidad según el género del contenido.
- Aprendizaje de idiomas: la disponibilidad de 118 voces en 16 idiomas permite generar pronunciaciones de ejemplo con distintos timbres, útil para aplicaciones de práctica de escucha y repetición.
- Sistemas de navegación y avisos por voz: la latencia baja esperable de un modelo de 82 M en ONNX y su funcionamiento offline lo hacen adecuado para instrucciones de conducción o notificaciones en entornos sin conectividad.
- Localización de contenido multimedia: un pipeline puede sintetizar la misma locución en varios de los idiomas soportados reutilizando el mismo texto traducido, con voice packs específicos por locale.
- Prototipado de interfaces conversacionales: desarrolladores que necesitan un TTS ligero para pruebas de usabilidad o demos pueden integrar el modelo en un servicio con ONNX Runtime sin depender de APIs en la nube.
- Síntesis en dispositivos embebidos: la variante int4 de 47,5 MB cabe en sistemas con memoria limitada, lo que permite incorporar voz a dispositivos del hogar o wearables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que para evaluar la calidad es necesario ejecutar el modelo sobre texto real a través del G2P y escuchar el resultado; no se proporcionan métricas objetivas como MOS, WER ni comparaciones numéricas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los pesos, la variante int8 (82,7 MB) requiere del orden de 100-200 MB de memoria en tiempo de ejecución, y la int4 (47,5 MB) aproximadamente la mitad, incluyendo buffers intermedios.
- GPU recomendadas: no se especifican; el destino declarado es Android con ONNX Runtime, por lo que la ejecución en CPU es el escenario principal.
- Cabe en GPU de consumo: sí, con amplio margen, en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), aunque el modelo está pensado para CPU móvil.
- Opciones de despliegue: ONNX Runtime (principal), con posibilidad de integración en aplicaciones Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del dispositivo y de la variante int8 o int4 elegida.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa numérica fiable. Como referencia cualitativa, el modelo se posiciona en la categoría de TTS ligero multilingüe para ejecución local, con 82 M de parámetros, 16 idiomas, 118 voces, licencia Apache 2.0 y formato ONNX cuantizado, pero no se aportan métricas que permitan contrastarlo con alternativas de la misma categoría.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; al ser un sistema TTS, puede heredar sesgos de pronunciación o prosodia de los datos de entrenamiento, que no se detallan.
- Riesgo de alucinación no aplica en el sentido habitual de generación de texto, pero sí existe riesgo de pronunciaciones incorrectas o artefactos acústicos, especialmente en idiomas con G2P menos maduro que el inglés.
- La calidad del habla depende del pipeline G2P; el paquete solo incluye recursos G2P completos para inglés (CMU y BART G2P), por lo que otros idiomas pueden requerir recursos adicionales no incluidos.
- El modelo está empaquetado para Android y ONNX Runtime; su integración en otros entornos requiere adaptar el runtime y los voice packs.
- No se especifican límites de longitud de texto por inferencia; textos largos probablemente deban fragmentarse.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de atribución a KittenML indicado en el fichero NOTICE.
- El paquete tiene 0 descargas y 0 likes en el momento de la ficha, y fue creado en diciembre de 2026; se recomienda verificar la integridad con `sha256sum -c SHA256SUMS` antes de usarlo en producción.
- No se proporcionan métricas objetivas de calidad (MOS, WER) ni comparativas, lo que dificulta evaluar su idoneidad frente a alternativas sin una prueba auditiva propia.

## Enlaces

- Repositorio del paquete ONNX: https://huggingface.co/aiparkmsg/kitten-tts-2-mini
- Modelo original de KittenML: https://huggingface.co/KittenML/kitten-tts-2-mini
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
