# mahmoudabdalhamid10/tarjuman-masri-1.7b-gguf

## Resumen

Tarjuman Masri 1.7B es un modelo de traduccion especializado en el par arabe egipcio-ingles, desarrollado por el usuario de Hugging Face mahmoudabdalhamid10. Se trata de un ajuste fino mediante QLoRA (con la libreria Unsloth) sobre el modelo base Qwen/Qwen3-1.7B, un transformer denso de 1.720.574.976 parametros. El modelo resuelve un problema concreto y poco cubierto por los modelos generalistas: la traduccion bidireccional entre ingles y arabe dialectal egipcio, un registro que difiere notablemente del arabe estandar moderno (MSA) en lexico, morfologia y sintaxis.

El modelo se distribuye en dos formatos: un archivo GGUF cuantizado Q4_K_M para llama.cpp y un adaptador LoRA en el directorio `lora/`. El entrenamiento se realizo sobre un subconjunto del corpus paralelo Egyptian-Arabic-English-Parallel-Corpus (licencia CC BY 4.0) alojado en Hugging Face por Mo-Abdalkader. La ventana de contexto heredada del modelo base es de 32.768 tokens, aunque la model card no detalla su uso efectivo para traduccion.

Su relevancia radica en que los modelos multilingues generalistas suelen degradarse al traducir dialectos arabes no estandar, y este ajuste fino demuestra mejoras sustanciales en metricas automaticas (chrF 62.8 frente a 21.9 del base en la direccion EG->EN). Es un modelo pequeno, desplegable en hardware de consumo, lo que lo hace util para prototipos y aplicaciones de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada); adaptador LoRA en safetensors |
| Idiomas soportados | Arabe egipcio (ar) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-1.7B, un transformer denso con atencion por causalidad estandar y sin mezcla de expertos. El ajuste se realizo con QLoRA, una tecnica de cuantizacion de bajo rango que congela los pesos base y entrena adaptadores de baja dimension, lo que reduce drasticamente los requisitos de memoria durante el entrenamiento. La libreria empleada es Unsloth, optimizada para acelerar el ajuste fino de modelos pequenos.

Los datos de entrenamiento provienen de un subconjunto del corpus Egyptian-Arabic-English-Parallel-Corpus, publicado bajo licencia CC BY 4.0. Segun la model card, el corpus esta compuesto en gran parte por frases sinteticas sobre temas de la vida cotidiana, lo que condiciona la cobertura lexica del modelo. No se especifica el numero exacto de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; la model card solo indica el uso de QLoRA. El prompt debe seguir el formato ChatML de Qwen, sin bloque de razonamiento (la model card indica explicitamente "no thinking block", es decir, sin etiquetas think). Existen dos plantillas de prompt: una para EG->EN ("Translate this Egyptian Arabic text into English:") y otra para EN->EG ("Translate this English text into natural Egyptian Arabic:").

## Capacidades

- Traduccion bidireccional entre arabe egipcio e ingles, con prompts especificos por direccion.
- Generacion de texto conversacional en formato ChatML (heredado de Qwen3-1.7B).
- Comprension de arabe dialectal egipcio, incluyendo expresiones coloquiales frecuentes (con limitaciones, ver seccion de limitaciones).
- Traduccion de frases de tematica cotidiana con calidad medida en test retenido.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni otras modalidades.
- El modelo base Qwen3-1.7B dispone de modo de razonamiento (thinking), pero este ajuste lo desactiva deliberadamente para la tarea de traduccion.

## Casos de uso

- Traduccion de contenido de redes sociales y mensajeria: el modelo traduce mensajes coloquiales egipcios a ingles para moderacion, analisis de sentimiento o atencion al cliente en plataformas donde el dialecto es mayoritario.
- Localizacion de interfaces y textos de producto: traduccion de cadenas de UI y textos de marketing del ingles al arabe egipcio natural, adecuado para mercados donde el MSA resulta demasiado formal.
- Subtitulado y transcripcion de videos: integrado en un pipeline ASR + traduccion, convierte transcripciones en arabe egipcio a subtitulos en ingles para creadores de contenido.
- Investigacion en dialectologia y linguistica computacional: generacion de pares paralelos EG-EN para estudios comparativos o para aumentar datasets de bajo recurso.
- Prototipado rapido en entornos con recursos limitados: al caber en GGUF Q4_K_M (aproximadamente 1 GB), puede ejecutarse en portatiles y en CPUs sin GPU dedicada mediante llama.cpp.
- Traduccion asistida en atención al cliente: respuestas en ingles a clientes que escriben en dialecto egipcio, con revision humana posterior dado el tamano reducido del modelo.
- Herramienta educativa para aprendizaje de ingles por parte de hablantes de arabe egipcio, con pares de frases de tematica diaria.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de test retenido de 240 frases, decodificacion greedy:

| Direccion | Metrica | Tarjuman Masri 1.7B | Qwen3-1.7B base |
|---|---|---|---|
| EG -> EN | chrF | 62.8 | 21.9 |
| EG -> EN | BLEU | 42.4 | 2.5 |
| EN -> EG | chrF | 48.2 | no disponible |
| EN -> EG | BLEU | 19.3 | no disponible |

La model card advierte que el modelo base "divagaba en modo thinking", por lo que sus cifras deben interpretarse como un suelo minimo, no como una comparacion limpia. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-1.5 GB con GGUF Q4_K_M; en fp16 el modelo completo requiere unos 3.5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (GTX 1650, RTX 3050 en adelante); el GGUF Q4_K_M funciona incluso en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de 4 GB o mas; tambien en Apple Silicon y en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama (importando el GGUF), vLLM y TGI (con los pesos safetensors del adaptador fusionado con el base), y la libreria transformers con PEFT para cargar el adaptador LoRA.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia baja en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tarjuman Masri 1.7B | 1.72B | 32.768 | Traduccion EG-EN especializada | Apache 2.0 | Hugging Face (GGUF + LoRA) |
| Qwen3-1.7B (base) | 1.72B | 32.768 | Modelo generalista multilingue | Apache 2.0 | Hugging Face |
| Helsinki-NLP opus-mt-ar-en | ~77M | 512 | Traduccion MSA-EN | CC BY 4.0 | Hugging Face |
| NLLB-200-distilled-600M | 600M | 512 | Traduccion multilingue (200 idiomas) | CC BY-NC 4.0 | Hugging Face |

El modelo se diferencia de los traductores neuronales clasicos (opus-mt, NLLB) en que cubre especificamente el dialecto egipcio y no el arabe estandar, y en que su licencia Apache 2.0 permite uso comercial sin las restricciones no comerciales de NLLB. Frente al Qwen3-1.7B base, la mejora en chrF (62.8 frente a 21.9) es sustancial para la direccion EG->EN. No se dispone de comparaciones directas con otros modelos especializados en dialecto egipcio en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo pequeno (1.7B): puede traducir mal palabras poco frecuentes y jerga, segun advierte la propia model card.
- Los datos de entrenamiento son en gran parte frases sinteticas sobre temas de la vida cotidiana, lo que limita la cobertura lexica y de dominios especializados.
- No apto para uso legal ni medico, tal como indica explicitamente la model card.
- Riesgo de alucinacion en terminos o expresiones no vistas durante el entrenamiento; se recomienda revision humana en produccion.
- La direccion EN->EG presenta peor calidad que EG->EN (BLEU 19.3 frente a 42.4), lo que debe tenerse en cuenta al disenar flujos bidireccionales.
- El modelo esta limitado a arabe egipcio e ingles; no cubre otros dialectos arabes ni MSA de forma fiable.
- Requiere seguir estrictamente el formato de prompt ChatML y desactivar el modo de razonamiento; un prompt distinto puede degradar la calidad.
- Licencia Apache 2.0: permite uso comercial, pero el corpus de entrenamiento es CC BY 4.0, por lo que conviene verificar las obligaciones de atribucion del dataset original.
- Solo se publica una cuantizacion GGUF (Q4_K_M); no hay variantes de mayor o menor precision listas para usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahmoudabdalhamid10/tarjuman-masri-1.7b-gguf
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset Egyptian-Arabic-English-Parallel-Corpus: https://huggingface.co/datasets/Mo-Abdalkader/Egyptian-Arabic-English-Parallel-Corpus
- Unsloth (libreria de ajuste fino): https://github.com/unslothai/unsloth
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
