# AbstractPhil/beatrix-tokenizers

## Resumen

Beatrix tokenizers es un conjunto de adaptadores de superficie (surface arms) para mini-beatrix-3, un modelo de lenguaje byte-level de 376 millones de parámetros desarrollado por AbstractPhil. El problema que resuelve es concreto: los modelos byte-level leen UTF-8 crudo, pero cuando se les alimenta texto tokenizado por un tokenizer BPE convencional (Qwen3, Llama 3, T5, CLIP, BERT), la "ortografía" resultante difiere de los bytes planos y el modelo la interpreta como un texto distinto, con una divergencia que crece con la profundidad de la red.

Cada surface arm es un adaptador desmontable de 13,7 millones de parámetros, un módulo situado después de cada uno de los 32 bloques del trunk, entrenado para que el modelo lea una ortografía tokenizada igual que lee los bytes planos. El mecanismo es de destilación interna: en el byte de cierre de cada token, el estado del modelo sobre la superficie deletreada se aproxima a su propio estado sobre los bytes planos del mismo token, que actúa como profesor, sin intervención de estados de modelos externos.

El repositorio (7,8 GB) contiene los pesos de los adaptadores en formato safetensors, estadísticas de entrenamiento, logs, resultados de lectura y el brazo en cada checkpoint. Es relevante para quienes trabajan con modelos byte-level y necesitan integrarlos en pipelines construidos alrededor de tokenizers estándar sin reentrenar el trunk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de superficie sobre transformer byte-level de 32 bloques (un módulo por bloque) |
| Parametros totales | 13,7 M por adaptador (modelo base mini-beatrix-3: 376 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato anchor amoe; incluye stats.pt, results.json, train.log y readout.md) |

## Arquitectura y entrenamiento

El adaptador se inserta como un módulo adicional tras cada uno de los 32 bloques del trunk byte-level mini-beatrix-3. Se entrena con una pérdida de tipo MSE entre el estado del modelo sobre la superficie deletreada y su propio estado sobre los bytes planos en el byte de cierre de cada token, más un término de regularización que preserva la lectura de bytes planos, texto web y los sujetos de otros brazos. El profesor son los estados del propio modelo en bytes planos, no un modelo externo.

El repositorio cubre cuatro convenciones de tokenización: qwen3 (mapa de bytes de GPT-2, con espacio representado como 'Ġ'), t5 (sentence-piece con '▁' antes de cada palabra), clip (piezas en orden, '</w>' tras cada palabra, minúsculas) y bert (WordPiece con '##' para continuaciones, minúsculas). La convención qwen3 es exacta (reversible al texto original); las otras tres son con pérdida por normalización y reespaciado, y el byte de cierre se deriva del mapeo de offsets del tokenizer. Existen runs con semillas A y B, variantes solo sobre el trunk, controles de emparejamiento aleatorio (que deben fallar) y controles con trunk inicializado aleatoriamente. La evaluación se realiza sobre captions retenidos (512 por sorteo, dos sorteos) mediante alineamiento Procrustes blanqueado entre lecturas.

## Capacidades

- Lectura de texto tokenizado por Qwen3, Qwen2.5, Llama 3, GPT-2 y familiares (mapa de bytes de GPT-2) con la misma geometría interna que la lectura de bytes planos.
- Lectura de texto tokenizado por T5 (sentence-piece), CLIP y BERT (WordPiece) mediante adaptadores específicos por convención.
- Extracción de estados internos en el byte de cierre de cada token, alineados token a token con los ids del tokenizer.
- Conmutación entre lectura deletreada (adaptador activo) y lectura de bytes planos (adaptador desactivado) mediante el contexto `masked`.
- Registro de sitios de lectura (índice de texto, posición de token, id de token) para trazabilidad.
- No soporta generación autónoma, tool calling, agentes ni visión: es un componente de adaptación de representaciones, no un modelo conversacional.

## Casos de uso

- Integración de un modelo byte-level en pipelines existentes: permite alimentar texto tokenizado con Qwen3 o Llama 3 a mini-beatrix-3 sin que la ortografía BPE altere sus representaciones internas, evitando reentrenar el trunk.
- Investigación en interpretabilidad comparada: los estados en el byte de cierre permiten alinear token a token las representaciones de un modelo byte-level con las de un pipeline tokenizado y estudiar dónde diverge la geometría.
- Evaluación de robustez de tokenizers: los controles de emparejamiento aleatorio y de trunk aleatorio permiten cuantificar cuánto de la alineación se debe al entrenamiento y cuánto a la estructura del trunk.
- Análisis de convenciones de tokenización: los cuatro brazos (qwen3, t5, clip, bert) permiten comparar cómo distintas ortografías afectan la lectura interna del mismo modelo sobre el mismo texto.
- Destilación interna reproducible: el esquema profesor-estudiante con el propio modelo como profesor sirve de plantilla para adaptar otros modelos byte-level a tokenizers concretos.
- Extracción de features para clasificación o retrieval: los estados en el byte de cierre, ya alineados con los ids del tokenizer, pueden usarse como entrada a cabezas posteriores sin reentrenar el trunk.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe una métrica propia de alineación (Procrustes blanqueado entre lecturas, de 0 a 1) evaluada sobre captions retenidos antes del entrenamiento y cada mil pasos, con resultados almacenados en `results.json` por run, pero no se proporcionan valores numéricos en la información disponible.

## Requisitos de hardware

- El adaptador pesa 13,7 M de parámetros; el trunk mini-beatrix-3 pesa 376 M. El repositorio completo ocupa 7,8 GB.
- VRAM estimada: no disponible con precisión; el trunk de 376 M en fp16 requiere del orden de 1 GB, y los adaptadores añaden una fracción pequeña, pero no se publican cifras oficiales.
- GPU recomendadas: no disponible. Por tamaño, el trunk cabría en GPUs de consumo, pero no hay confirmación en la información proporcionada.
- Despliegue: la librería es `geolip-alephllm` (rama `feat/qwen-surface-arm`), junto con `amoe-lora`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada adaptadores de superficie comparables para modelos byte-level, ni se ofrecen datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Cada adaptador está ligado a una convención de tokenización concreta, no a un modelo: solo funciona con tokenizers que compartan el mismo mapa de bytes o esquema de piezas.
- Las convenciones t5, clip y bert son con pérdida (minúsculas, reespaciado, normalización), por lo que la alineación no puede ser exacta.
- Los brazos entrenados sobre los ocho brazos de etapa requieren montar primero esos brazos, que residen en otro repositorio (AbstractPhil/alephllm-mini-beatrix-training).
- Los nombres de registro cuyos ficheros aún no están en el repositorio fallan en la descarga.
- El control de trunk no entrenado se monta sobre una copia con inicialización aleatoria (semilla 0), nunca sobre el trunk real.
- La librería necesaria está en una rama de desarrollo no publicada, lo que implica riesgo de cambios de API.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe del adaptador; el modelo base es byte-level y no se documentan idiomas soportados.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero sin garantías del autor.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/beatrix-tokenizers
- Modelo base: https://huggingface.co/AbstractPhil/mini-beatrix-3
- Repositorio de entrenamiento: https://huggingface.co/AbstractPhil/alephllm-mini-beatrix-training
- Librería geolip-alephllm: https://github.com/AbstractEyes/alephllm (rama feat/qwen-surface-arm)
- Librería amoe-lora: https://github.com/AbstractEyes/amoe-lora
