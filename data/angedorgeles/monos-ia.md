# angedorgeles/monos-ia

## Resumen

Monos IA es un paquete derivado de Qwen/Qwen2.5-Coder-0.5B-Instruct publicado por el usuario angedorgeles en Hugging Face y orientado a un uso privado como asistente de programacion en frances. No es un modelo entrenado desde cero: el autor ha copiado los pesos, el tokenizador y la configuracion del modelo base, los ha renombrado como Monos IA y ha anadido un archivo de identidad (`identite.yaml`) con un system prompt en frances y un script de chat (`discuter.py`). No se ejecuto ningun entrenamiento adicional ni ajuste fino.

Los pesos corresponden a un transformer decoder-only denso de aproximadamente 494 millones de parametros en bf16. Al heredar la configuracion de Qwen2.5-Coder-0.5B-Instruct, el modelo conserva las capacidades base del original: generacion de codigo en contextos cortos, conversacion y soporte multilingue (ingles/frances). Su relevancia actual es limitada desde el punto de vista tecnico y practico: se trata de una personalizacion ligera de bajo coste, util como ejemplo de flujo de reempaquetado de modelos y de identidad local.

El modelo no presenta innovaciones arquitectonicas propias y su utilidad practica depende casi por completo del modelo base. Para tareas reales de asistencia de codigo en produccion, el modelo original de Qwen o variantes mas grandes son opciones mas solventes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base: Qwen2.5-Coder) |
| Parametros totales | 494.032.768 (aprox. 0,5B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredado de Qwen2.5-Coder-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible en el repo; compatible con cuantizacion posterior via llama.cpp/GGUF o transformers + bnb por estar en safetensors bf16 |
| Idiomas soportados | fr, en (franцes impuesto mediante system prompt) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16), tokenizer.json, vocab.json, merges.txt |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen/Qwen2.5-Coder-0.5B-Instruct: un transformer decoder-only denso con atencion en ventana deslizante y rotary positional embeddings, de aproximadamente 494 millones de parametros. No hay cambios estructurales respecto al modelo original: los archivos `config.json`, `tokenizer.json`, `tokenizer_config.json`, `vocab.json`, `merges.txt` y `model.safetensors` son copias renombradas para reflejar la identidad "Monos IA".

No se realizo ningun entrenamiento adicional, ni preentrenamiento, ni SFT, ni RLHF/DPO. No existe dataset nuevo ni especializacion. La unica "personalizacion" tecnica consiste en la creacion de `identite.yaml` (nombre, rol, personalidad, system prompt en frances, parametros de generacion y restricciones de uso) y de `discuter.py`, script de chat que lee ese fichero. Por tanto, las capacidades reales son identicas a las del modelo base de Qwen2.5-Coder-0.5B-Instruct.

## Capacidades

- Generacion de texto y conversacion en frances e ingles.
- Asistencia basica de programacion: generacion de fragmentos de codigo, explicacion de codigo, funciones sencillas y correccion puntual de errores.
- Seguimiento de system prompts: la identidad francesa se aplica mediante system prompt en `identite.yaml` y `tokenizer_config.json`.
- Generacion multi-turno en conversaciones cortas.
- Compatible con la libreria `transformers` y con `text-generation-inference` (etiqueta `endpoints_compatible`).
- Soporte multilingue heredado del base (fr/en), sin especializacion adicional.
- No se documentan capacidades de vision, audio, tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente personal de codigo en frances para tareas cortas: el modelo responde sugerencias de funciones o fragmentos pequenos usando el system prompt en frances definido en `identite.yaml`.
- Prototipado rapido de interfaces de chat en frances: `discuter.py` permite lanzar una conversacion desde terminal sin infraestructura adicional, lo que sirve para demos internas o pruebas de concepto.
- Educacion y aprendizaje introductorio: puede explicar conceptos basicos de programacion o generar ejemplos didacticos en frances, siempre con revision humana por la probabilidad de errores en modelo 0.5B.
- Normalizacion de respuestas en frances: el modelo puede reformular fragmentos en frances con un tono configurable, usando la plantilla de system prompt para fijar el estilo.
- Pruebas de prompting y evaluacion comparativa interna: como wrapper sobre Qwen2.5-Coder-0.5B-Instruct, permite validar variantes de system prompt y parametros de generacion (`temperature`, `max_new_tokens`) sin tocar el modelo base.
- Ejemplo didactico de reempaquetado de modelos: sirve para mostrar un flujo reproducible de copiar, renombrar y anadir identidad a un modelo Apache-2.0 manteniendo la licencia original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay evidencia empirica de mejora o regresion frente a Qwen/Qwen2.5-Coder-0.5B-Instruct, ya que los pesos son identicos.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,0 GB en bf16 para los pesos (494 M parametros x 2 bytes), mas overhead de KV cache y activaciones (no disponible de forma exacta).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) puede ejecutar el modelo en bf16 o fp16; en CPU tambien es viable por el tamano.
- Cabe en GPU consumer sin problema, incluso en portatiles con 4-6 GB de VRAM; con cuantizacion a int8/int4 el consumo puede bajar por debajo de 1 GB.
- Opciones de despliegue: `transformers` (soporte nativo por estar en safetensors), `text-generation-inference` (marcado como compatible) y, para cuantizacion, conversion a GGUF via llama.cpp / Ollama (habria que generarla, no esta en el repo).
- Latencia y throughput: no disponibles en la informacion publicada; por el tamano, se espera baja latencia en GPU consumer y ejecucion plausible en CPU, pero no hay medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Monos IA | 494 M | no disponible | Qwen2.5-Coder-0.5B-Instruct | Apache-2.0 | Hugging Face (repo comunitario, 0 descargas) |
| Qwen2.5-Coder-0.5B-Instruct | 494 M | no disponible en la informacion aportada | desarrollado por Qwen | Apache-2.0 | Hugging Face (oficial Qwen) |
| Qwen2.5-Coder-1.5B-Instruct | mayor que el modelo aqui descrito (no disponible en la info) | no disponible | desarrollado por Qwen | Apache-2.0 (segun el proyecto Qwen) | Hugging Face (oficial Qwen) |
| Modelos 0.5B de codigo de la familia Smol/StarCoder u otros | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

Nota: la comparativa frente a otros modelos debe leerse como referencia de categorias; los datos de modelos que no aparecen en la informacion proporcionada no se han verificado y deberian contrastarse con las fichas oficiales.

## Limitaciones y advertencias

- No es un modelo original: es una copia renombrada de Qwen/Qwen2.5-Coder-0.5B-Instruct sin entrenamiento adicional. No debe presentarse como una creacion propia.
- Tamano 0.5B: rendimiento menor que modelos de varios miles de millones de parametros en programacion, razonamiento y conversaciones largas.
- Alto riesgo de alucinacion en codigo no visto en el base y en tareas complejas; conviene revisar manualmente cualquier salida antes de usarla.
- El idioma frances se impone por system prompt; el modelo base tiene sesgo hacia ingles y puede alternar idiomas si el prompt no lo fuerza.
- La licencia Apache-2.0 se mantiene; debe conservarse el archivo `LICENSE` y la atribucion a Qwen / Alibaba Cloud.
- El propio autor lo etiqueta como uso privado (`usage-prive`); no hay garantia de mantenimiento, actualizaciones ni soporte del repositorio.
- El modelo no declara espacio de contexto en la informacion disponible; el comportamiento frente a conversaciones largas depende del modelo base y no esta validado aqui.
- No hay datos publicados sobre cuantizacion, latencias ni benchmarks para este paquete concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/angedorgeles/monos-ia
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct

No se han encontrado otros enlaces (papers, blogs, demos o repositorios adicionales) en la informacion proporcionada.
