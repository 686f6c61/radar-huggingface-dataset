# alphaedge-ai/mbart-large-50-sin-32768

## Resumen

`alphaedge-ai/mbart-large-50-sin-32768` es una version podada (trimmed) de `facebook/mbart-large-50`, un modelo seq2seq multilingue basado en la arquitectura mBART-50 (transformer encoder-decoder). El autor, alphaedge-ai, ha aplicado la tecnica de trimming de vocabulario para reducir el tokenizador de 250.054 a 32.768 tokens, lo que recorta el numero de parametros de 611.129.542 a 388.411.392 (un 36,44% menos) y reduce el peso en disco del repositorio a 1,6 GB.

El modelo esta optimizado especificamente para sinhala (`si`), idioma para el que se selecciono el vocabulario mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Se conservan los 52 codigos de idioma originales de mBART-50 y el token `<mask>`, manteniendo el formato del tokenizador `[lang_code] X [eos]`.

Es relevante porque demuestra como reducir el coste de memoria de un modelo multilingue grande sin cambiar la arquitectura, a costa de degradar el rendimiento en idiomas distintos del objetivo. La licencia es MIT y los pesos estan en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo) |
| Idiomas soportados | sinhala (`si`) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mBART-50 de `facebook/mbart-large-50`, un transformer encoder-decoder preentrenado de forma multilingue con denoising (objetivo de reconstruccion de texto enmascarado) sobre corpus de 50 idiomas, descrito en el paper arXiv:2008.00401. No se ha realizado un reentrenamiento completo: la modificacion consiste en la poda del vocabulario del tokenizador y la eliminacion de las filas correspondientes de la matriz de embeddings y de la capa de salida, lo que reduce el tamano total un 36,44%.

La seleccion de tokens se hizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientada al sinhala. El vocabulario resultante tiene 32.768 tokens (reduccion del 86,90% frente a los 250.054 originales) e incluye los 52 codigos de idioma y el token `<mask>`. No se dispone de informacion sobre fases de ajuste fino, RLHF o DPO aplicadas tras el trimming.

## Capacidades

- Generacion de texto condicionada a tarea (text2text-generation), heredada de mBART-50.
- Traduccion y generacion multilingue en el formato `[lang_code] X [eos]`; el rendimiento esperado es bueno en sinhala y degradado en el resto de idiomas.
- Uso como modelo encoder-decoder para tareas de reescritura, resumen o parafraseo si se ajusta finamente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento extendido (etiquetas think), vision ni audio.

## Casos de uso

- Traduccion sinhala a otros idiomas y viceversa: el modelo conserva los codigos de idioma de mBART-50, por lo que puede usarse como base para pipelines de traduccion con sinhala como idioma principal, aprovechando el vocabulario reducido para menor consumo de memoria.
- Generacion de texto en sinhala: al estar el tokenizador optimizado para este idioma, es adecuado para tareas de continuacion o reescritura de textos en sinhala con menor huella de memoria que el modelo original.
- Despliegue en entornos con VRAM limitada: con 388 millones de parametros y pesos safetensors de 1,6 GB, cabe en GPUs consumer de gama media (por ejemplo, RTX 3060 de 12 GB) para inferencia en precision reducida.
- Ajuste fino ligero (LoRA/QLoRA) para tareas especificas en sinhala: el menor numero de parametros reduce el coste de entrenamiento frente a mBART-50 completo.
- Servicio de traduccion de bajo coste en produccion: puede servirse con transformers o TGI en una sola GPU para cargas moderadas de sinhala.
- Investigacion sobre poda de vocabulario: sirve como referencia reproducible para estudiar el impacto del trimming en el rendimiento multilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo "deberia rendir de forma similar al original" en sinhala, pero no aporta cifras de BLEU, MMLU ni otros indicadores.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en fp32 (pesos safetensors), alrededor de 0,8 GB en fp16/bf16 y menos de 0,5 GB en cuantizacion de 8 bits; el pico real depende de la longitud de secuencia y del batch.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16; A100, H100 o RTX 4090 no son necesarias pero ofrecen mayor throughput.
- Cabe en GPU consumer: si, por ejemplo RTX 3060, RTX 4060, RTX 3090 o superiores.
- Opciones de despliegue: transformers (biblioteca indicada en la model card), TGI, vLLM (soporte encoder-decoder limitado segun version) y llama.cpp solo si se convierte a GGUF, opcion no documentada por el autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-sin-32768 | 388.411.392 | no disponible | sinhala (objetivo); 52 codigos conservados | MIT | Hugging Face |
| facebook/mbart-large-50 | 611.129.542 | no disponible | 50 idiomas | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | no disponible | no disponible | 50 idiomas | MIT | Hugging Face |

El modelo podado reduce un 36,44% los parametros respecto a `facebook/mbart-large-50`, a cambio de perder cobertura de vocabulario en idiomas distintos del sinhala. Frente a la variante many-to-many-mmt, no se dispone de datos comparativos de rendimiento.

## Limitaciones y advertencias

- El vocabulario reducido elimina tokens poco frecuentes en sinhala, por lo que el rendimiento en otros idiomas puede degradarse de forma significativa.
- Riesgo de alucinacion y de traducciones incorrectas inherente a los modelos seq2seq; no se han publicado evaluaciones que lo cuantifiquen.
- La longitud de contexto no esta documentada en la informacion disponible.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base `facebook/mbart-large-50` (tambien MIT).
- El modelo no ha sido ajustado finamente para tareas concretas; su uso en produccion requiere validacion y, probablemente, fine-tuning.
- El repositorio tiene muy pocas descargas (27) y ningun like, por lo que la validacion comunitaria es escasa.
- No se documentan cuantizaciones oficiales ni conversiones a GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-sin-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART-50: https://arxiv.org/abs/2008.00401
