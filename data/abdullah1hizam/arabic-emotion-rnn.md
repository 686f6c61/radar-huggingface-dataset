# Abdullah1Hizam/arabic-emotion-rnn

## Resumen

`arabic-emotion-rnn` es un clasificador de emociones para texto en arabe desarrollado por el usuario Abdullah1Hizam y publicado en Hugging Face. El modelo recibe una frase corta (tipicamente un tuit) y asigna una de ocho etiquetas: anger, fear, joy, love, none, sadness, surprise o sympathy. Se entrenó sobre el corpus Emotional Tone in Arabic de Al-Khatib y El-Beltagy, formado por unas 10.000 publicaciones de Twitter.

Técnicamente es una red recurrente (RNN) implementada en Keras sobre embeddings FastText `cc.ar.300` congelados (300 dimensiones). La arquitectura consta de una capa de embedding, dos capas recurrentes y una capa Dense con softmax de ocho clases. No es un modelo generativo: se limita a etiquetar texto, por lo que su relevancia no esta en la generacion sino en pipelines ligeros de analisis de sentimiento o emociones en arabe.

El autor lo describe explicitamente como un proyecto educativo y reporta una accuracy de test del 46,30 %, lo que refleja las limitaciones del conjunto de datos y de la tarea (ocho clases, tweets cortos en dialectos mezclados). El repositorio ocupa aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN (Keras): embedding + dos capas recurrentes + Dense softmax |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (modelo Keras, inferencia en float) |
| Idiomas soportados | arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | `model.keras` (Keras nativo); `config.json`, `vocab.json`, `weights.json` y `embeddings.bin` para la demo web |

## Arquitectura y entrenamiento

El modelo es una RNN clasica de tres bloques: entrada transformada mediante embeddings FastText `cc.ar.300` (preentrenados y congelados, licencia CC BY-SA 3.0), dos capas recurrentes y una capa Dense con activacion softmax sobre ocho clases de emocion. El pipeline declarado en Hugging Face es `text-classification`.

El entrenamiento se realizo sobre el dataset Emotional Tone in Arabic (Al-Khatib y El-Beltagy), con aproximadamente 10.000 tuits en arabe y dialectos mezclados. No se indica en la model card el uso de RLHF, DPO ni tecnicas de refinamiento adicionales, ni el numero exacto de tokens de entrenamiento. El autor no documenta detalles como tipo concreto de celda recurrente (LSTM o GRU), dimension oculta, dropout ni hiperparametros de optimizacion.

## Capacidades

- Clasificacion de emociones en texto corto en arabe con ocho etiquetas: anger, fear, joy, love, none, sadness, surprise y sympathy.
- Salida de una unica etiqueta por fragmento de texto (no multi-etiqueta documentada).
- Funciona sobre frases cortas similares a tuits, tipo de dato con el que se entreno.
- Soporte multilingue: no, unicamente arabe.
- Tool calling, function calling, agentes y razonamiento multi-paso: no soportado (modelo de clasificacion).
- Capacidades de vision, audio, thinking mode o generacion de texto: no disponibles.

## Casos de uso

- Monitorizacion de redes sociales en arabe: etiquetar automaticamente tuits o comentarios con la emocion dominante para construir paneles de opinion publica. Es adecuado por su ligeraza y el dominio de entrenamiento (tuits).
- Moderacion de comunidades: detectar rapidamente mensajes con carga de anger o fear para priorizar revision humana, aprovechando que el modelo es barato en inferencia.
- Analisis de encuestas abiertas: procesar respuestas en texto libre de cuestionarios en arabe y agregar resultados por categoria emocional.
- Investigacion academica sobre emociones en arabe: usar el modelo como linea base reproducible en estudis comparativos del dataset Emotional Tone in Arabic.
- Enrutamiento de atencion al cliente: clasificar quejas de usuarios araboparlantes en funcion de la emocion detectada para dirigirlas a equipos especializados (por ejemplo, anger a escalado).
- Procesamiento por lotes en pipelines de analitica: integrar el modelo en scripts de Python/Keras para etiquetar grandes volumenes de texto con baja huella de memoria.
- Demo interactiva o pruebas de concepto: el repositorio incluye ficheros de soporte y una Space publica de demostracion, utiles para validar rapidamente el comportamiento antes de integrarlo.

## Benchmarks y rendimiento

El unico dato reportado por el autor en la model card es la accuracy en el conjunto de test del dataset Emotional Tone in Arabic:

| Metrica | Valor |
|---|---|
| Accuracy (test) | 46,30 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa ~0,1 GB y los embeddings FastText cc.ar.300 son 300 dimensiones, por lo que la inferencia cabe holgadamente en CPU y en cualquier GPU consumer con menos de 1 GB de VRAM.
- GPU recomendadas: no requiere GPU; una CPU moderna es suficiente para inferencia en tiempo razonable sobre lotes pequenos.
- Cabida en GPU consumer: si, en cualquier GPU (incluso integradas) y en CPU.
- Opciones de despliegue: Keras/TensorFlow directamente en Python; la Space sirve como referencia usando los ficheros `config.json`, `vocab.json`, `weights.json` y `embeddings.bin`. No hay versiones GGUF ni soporte documentado en vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles; por el tamano reducido del modelo se espera baja latencia en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No hay modelos comparables identificados en la informacion proporcionada. Alternativas potenciales en clasificacion de emociones en arabe (por ejemplo, modelos basados en BERT multiligue o AraBERT) no aparecen en los datos de la ficha, por lo que no se dispone de una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arabic-emotion-rnn | no disponible | no disponible | accuracy 46,30 % en test | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el conjunto de entrenamiento son tuits en dialectos arabes mezclados, con la distribucion y sesgos propios de esa fuente.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si puede etiquetar erroneamente por sarcasmo o ironia, tal y como advierte el autor.
- Limitaciones de contexto o idioma: solo arabe; entrenado con frases cortas, no es fiable con textos largos o estructura diferente.
- Restricciones de licencia: la licencia del modelo no esta indicada en la ficha. Los embeddings FastText cc.ar.300 son CC BY-SA 3.0, lo que introduce obligaciones de atribucion y comparticion si se emplean derivados.
- Caveat de produccion: el autor lo declara como proyecto educativo; la accuracy del 46,30 % sobre ocho clases es baja para uso productivo sin validacion adicional ni ajuste fino.
- No hay informacion sobre evaluacion por clase, matriz de confusion, calibracion ni pruebas con datos externos al dataset de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abdullah1Hizam/arabic-emotion-rnn
- Demo (Space): https://huggingface.co/spaces/Abdullah1Hizam/arabic-emotion-detector
