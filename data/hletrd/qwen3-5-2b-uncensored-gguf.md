# hletrd/Qwen3.5-2B-Uncensored-GGUF

## Resumen

Qwen3.5-2B-Uncensored-GGUF es una version cuantizada en formato GGUF del modelo base Qwen/Qwen3.5-2B, publicada por el usuario hletrd en Hugging Face. Se trata de un derivado "abliterated" y "uncensored": el autor ha aplicado tecnicas de abliteracion (eliminacion de la direccion de rechazo en los pesos) para reducir las negativas del modelo a responder ciertas peticiones, orientado a casos de uso donde el filtrado estandar resulta limitado.

El modelo cuenta con 1.942.653.248 parametros en pesos completos, esta etiquetado para generacion de texto conversacional y se distribuye en multiples ficheros GGUF con cuantizacion asistida por imatrix. El repositorio ocupa 9,9 GB y acumula 22.597 descargas, lo que indica un uso activo en entornos de inferencia local con llama.cpp y herramientas compatibles.

Su relevancia actual radica en que ofrece una alternativa ligera (2B) ejecutable en hardware de consumo, con el formato GGUF como estandar de facto para despliegue local. El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B); detalles internos no disponibles |
| Parametros totales | 1.942.653.248 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (multiples niveles; lista exacta no disponible) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Libreria | gguf |
| Tamano del repositorio | 9,9 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Qwen3.5-2B ni del proceso de entrenamiento: no se especifican numero de tokens, composicion del dataset, ni si se emplearon RLHF, DPO u otras tecnicas de alineamiento. Los tags indican que es un modelo derivado por cuantizacion del checkpoint Qwen/Qwen3.5-2B y que ha sido modificado mediante abliteracion ("abliterated", "uncensored").

La cuantizacion se ha realizado con imatrix (importance matrix), una tecnica que pondera los tensores segun su contribucion a la salida para preservar calidad en niveles bajos de cuantizacion. El resultado se empaqueta en formato GGUF, compatible con llama.cpp y con el ecosistema de herramientas que lo soportan. El pipeline declarado es text-generation y la tarea, conversational.

## Capacidades

- Generacion de texto conversacional en ingles (unico idioma declarado).
- Razonamiento y generacion de codigo y matematicas: no confirmado explicitamente en la informacion disponible, aunque son capacidades esperables del modelo base Qwen3.5-2B.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo "uncensored"/abliterated: reduce los rechazos del modelo ante peticiones consideradas sensibles.
- Etiquetas think: la informacion disponible no menciona si el modelo base emplea etiquetas think para razonamiento; no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: el modelo cabe en GPU de consumo gracias a su tamano de ~2B parametros y su formato GGUF, lo que permite iterar rapidamente en estaciones de trabajo sin infraestructura en la nube.
- Investigacion sobre abliteracion y alineamiento: permite estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento del modelo, comparando con el Qwen3.5-2B original.
- Generacion de contenido sin filtros editoriales: util en escritura creativa o generacion de dialogos donde los filtros estandar limitan la salida, siempre dentro del marco legal aplicable.
- Evaluacion de cuantizaciones con imatrix: los multiples ficheros GGUF sirven para comparar la degradacion de calidad entre niveles de cuantizacion en tareas de generacion de texto.
- Despliegue en entornos con recursos limitados: el modelo corre en llama.cpp, Ollama o servidores compatibles con GGUF, adecuado para pruebas de concepto en portatiles o mini-PCs.
- Experimentacion con fine-tuning o adaptadores: al ser un modelo de 2B y licencia Apache 2.0, es viable como base para ajustes especificos en investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de ~1,94B parametros, las cuantizaciones GGUF de 4 bits rondan ~1,2-1,5 GB de memoria; las de 8 bits, ~2-3 GB. Las cifras exactas dependen del nivel de cuantizacion publicado, que no se detalla en la informacion disponible.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar las cuantizaciones de 4 bits; modelos como RTX 3060, RTX 4060 o superiores son suficientes. GPUs de datacenter (A100, H100) solo serian necesarias para despliegues de alta concurrencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de gama media; tambien es viable en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (endpoints_compatible segun los tags). vLLM y TGI tienen soporte parcial de GGUF, pero no esta confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hletrd/Qwen3.5-2B-Uncensored-GGUF | 1,94B | no disponible | apache-2.0 | Gated en HF |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | no disponible en la informacion | Publico en HF |
| Otras variantes abliterated de modelos pequenos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Al ser un derivado "uncensored"/abliterated, el modelo puede generar contenido inapropiado, ofensivo o inexacto que el original rechazaria; requiere supervision en produccion.
- Riesgo de alucinacion presente por el tamano reducido (~2B parametros) y por el proceso de cuantizacion.
- Solo ingles declarado en los metadatos; el rendimiento en espanol y otros idiomas no esta verificado.
- La cuantizacion GGUF introduce perdida de precision frente al modelo en precision completa; debe validarse la calidad en la tarea concreta.
- La longitud de contexto no esta documentada; no asumir ventanas largas sin verificacion.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede limitar su uso en pipelines automatizados.
- Licencia Apache 2.0 permite uso comercial segun los terminos de la licencia, pero el uso de un modelo abliterated puede entrar en conflicto con politicas internas de contenido de una organizacion.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
