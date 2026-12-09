# kurbads/Gemma-2-9B-ifable-LV-GGUF

## Resumen

Gemma-2-9B-ifable-LV-GGUF es una cuantizacion en formato GGUF del modelo ifable/gemma-2-Ifable-9B, publicada por el usuario kurbads en Hugging Face. Se trata de un derivado de Gemma 2, la familia de modelos abiertos de Google DeepMind, afinado por el proyecto ifable y posteriormente convertido a GGUF mediante llama.cpp para permitir su ejecucion en hardware de consumo. El repositorio incluye una unica cuantizacion Q3_K_M de aproximadamente 4,9 GB, orientada a dispositivos con recursos limitados como telefonos moviles.

El modelo hereda la arquitectura transformer decoder-only de Gemma 2 con 9.241.705.984 parametros totales (unos 9,2 mil millones), disenada con atencion alternada entre local y global, y una ventana de contexto nativa de 8.192 tokens. Al ser una cuantizacion de terceros, la model card es minima: no documenta el proceso de afinado del modelo base, los datos de entrenamiento ni los resultados de evaluacion.

La relevancia de esta ficha es limitada pero practica: ofrece un punto de entrada para ejecutar un modelo de ~9B en equipos modestos mediante llama.cpp, Ollama o LM Studio. No obstante, la cuantizacion Q3_K_M implica una perdida de calidad sustancial y el autor la recomienda solo para moviles, no para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2, atencion alternada local/global) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredado de Gemma 2; no confirmado en la model card) |
| Tipos de cuantizacion | Q3_K_M (unica disponible en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Tamano del repo | 10,0 GB |
| Tamano del archivo Q3_K_M | 4,9 GB |
| Modelo base | ifable/gemma-2-Ifable-9B |
| Herramienta de cuantizacion | llama.cpp |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 2 de Google, un transformer decoder-only con 9,2 mil millones de parametros que emplea atencion alternada entre capas locales (ventana deslizante de 4.096 tokens) y capas globales, ademas de normalizacion RMSNorm con pre y post-normalizacion y activacion GeGLU. Gemma 2 aplica tambien atencion con logit soft-capping para estabilizar el entrenamiento. El modelo fue entrenado originalmente sobre billones de tokens de texto e incluye un proceso de alineacion con RLHF.

El afinado especifico del proyecto ifable no esta documentado en la informacion disponible: se desconoce el dataset, el numero de tokens de ajuste, si se empleo SFT, DPO o RLHF, y que objetivo persigue la variante "Ifable". La cuantizacion Q3_K_M fue generada con llama.cpp, que aplica cuantizacion de bloques k-quant de 3 bits con escalas mixtas; es una de las cuantizaciones mas agresivas y con mayor degradacion respecto al modelo en precision completa.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de la alineacion de Gemma 2.
- Razonamiento basico y respuesta a instrucciones, sujeto a la degradacion de la cuantizacion Q3_K_M.
- Generacion de codigo y matematicas a nivel de modelo de 9B, aunque sin datos de evaluacion que lo confirmen.
- Soporte multilingue heredado de Gemma 2 (mas de 140 idiomas en el modelo original), no verificado en esta variante.
- Compatibilidad con runtimes GGUF: llama.cpp, Ollama, LM Studio, KoboldCpp y text-generation-webui.
- Soporte de tool calling y function calling: no disponible (no documentado).
- Capacidades de agente y razonamiento multi-paso: no disponible (no documentado).
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Prototipado en movil: la cuantizacion Q3_K_M de 4,9 GB permite ejecutar un modelo de 9B en telefonos de gama alta con 8 GB de RAM, util para demos y pruebas de concepto sin conexion.
- Asistente personal offline en portatil: con LM Studio u Ollama se puede desplegar un chatbot local en equipos con 8 GB de VRAM o 16 GB de RAM unificada, sin enviar datos a la nube.
- Generacion de texto creativo y narrativa: KoboldCpp esta especialmente orientado a escritura asistida y el modelo conserva la fluidez conversacional de Gemma 2, aunque con menor coherencia por la cuantizacion de 3 bits.
- Educacion y experimentacion: sirve para comparar el comportamiento de un modelo de 9B en distintas cuantizaciones y medir el impacto de Q3_K_M frente a Q4 o Q5 en tareas concretas.
- Procesamiento de documentos cortos: con 8.192 tokens de contexto puede resumir articulos, correos o informes de pocas paginas en local.
- Base para fine-tuning ligero o pruebas de integracion: al ser GGUF, se puede usar como referencia para validar pipelines de inferencia antes de migrar a pesos safetensors o a una cuantizacion superior.
- Traduccion y asistencia multilingue en local: si se confirma el soporte multilingue heredado, puede emplearse para traducciones informales sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q3_K_M ocupa 4,9 GB; se recomienda al menos 6 GB de memoria disponible para inferencia con contexto moderado, y 8 GB para comodidad.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070). En GPUs de 24 GB (RTX 4090, A100) se puede cargar por completo con amplio margen y contexto largo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 8 GB o mas; tambien en Apple Silicon con memoria unificada de 8 GB o superior.
- Despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp, text-generation-webui. No es compatible directamente con vLLM ni TGI en formato GGUF sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran del hardware y del numero de capas descargadas a GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-2-9B-ifable-LV-GGUF (este) | 9,2B | 8.192 (heredado) | Q3_K_M | no disponible | GGUF en HF |
| ifable/gemma-2-Ifable-9B (base) | 9,2B | 8.192 | safetensors (precision completa) | no disponible | HF |
| google/gemma-2-9b-it | 9,2B | 8.192 | safetensors, GGUF de terceros | Gemma Terms of Use | HF, Vertex AI |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32.768 | safetensors, GGUF | Apache 2.0 | HF, multiples runtimes |

La comparativa se limita a datos estructurales: no hay resultados de benchmarks para esta variante que permitan contrastar calidad frente a las alternativas.

## Limitaciones y advertencias

- La cuantizacion Q3_K_M introduce una perdida de calidad sustancial; el propio autor la recomienda solo para moviles y no para usos que requieran fidelidad.
- La model card no documenta el proceso de afinado del modelo base (ifable/gemma-2-Ifable-9B), por lo que se desconoce que sesgos o comportamientos especificos puede haber introducido.
- Licencia no declarada en el repositorio: no se puede asumir uso comercial sin verificar los terminos del modelo base y de Gemma 2 (Gemma Terms of Use).
- Riesgo de alucinacion inherente a los modelos de ~9B, agravado por la cuantizacion de 3 bits.
- Idiomas soportados no confirmados; el soporte multilingue de Gemma 2 no esta verificado en esta variante.
- Contexto de 8.192 tokens heredado, no confirmado explicitamente en la model card.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad ni garantias de mantenimiento.
- No hay informacion sobre tool calling, function calling ni capacidades de agente.
- Para produccion se recomienda una cuantizacion superior (Q4_K_M o Q5_K_M) o los pesos originales en safetensors.

## Enlaces

- Repositorio GGUF: https://huggingface.co/kurbads/Gemma-2-9B-ifable-LV-GGUF
- Modelo base: https://huggingface.co/ifable/gemma-2-Ifable-9B
- Archivo Q3_K_M: https://huggingface.co/kurbads/Gemma-2-9B-ifable-LV-GGUF/blob/main/Gemma-2-9B-ifable-LV-Q3_K_M.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://github.com/ollama/ollama
- LM Studio: https://lmstudio.ai/
- KoboldCpp: https://github.com/LostRuins/koboldcpp
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- Gemma 2 (Google DeepMind): https://huggingface.co/google/gemma-2-9b-it
