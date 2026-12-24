# gk7374/Muse-Glimmer-1.5-30B-abliterated-v3-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-abliterated-v3-MLX-4bit es una version no oficial del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` de Meta, publicada por el usuario gk7374. Se trata de un modelo de 30.000 millones de parametros con pipeline image-text-to-text, es decir, capaz de procesar imagenes y texto y generar respuestas conversacionales. La modificacion principal consiste en una ablacion de la direccion de rechazo (refusal) en 72 tensores de las capas 12 a 47, sin fine-tuning, seguida de una cuantizacion a 4 bits en formato MLX para Apple silicon.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de abliteration aplicada a un modelo multimodal de 30B con mediciones antes y despues de la edicion; por otro, advierte de que el modelo ha eliminado en gran medida la politica de rechazo original, lo que lo hace inadecuado para despliegues expuestos sin filtrado adicional. El repositorio ocupa 19,5 GB y esta pensado para ejecutarse en Mac con 32 GB de memoria unificada o mas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text, familia Muse-Glimmer 1.5) |
| Parametros totales | 30B (segun el identificador del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (affine, group size 64, 5,243 bits por peso de media); capas de vision en bf16 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 (con politica de uso adicional de Meta) |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la informacion disponible; el modelo base pertenece a la familia Muse-Glimmer 1.5 de Meta, con pipeline image-text-to-text y un codificador de vision de la version 1.5 (que requiere un parche especifico en mlx-vlm 0.8.5). La modificacion aplicada por el autor consiste en editar unicamente `self_attn.o_proj` y `mlp.down_proj` en las capas 12 a 47 (72 tensores en total). La edicion cancela la direccion de rechazo en las entradas de prompts daninos y conserva la salida original en prompts ordinarios, mediante una solucion ridge. No se realizo fine-tuning. La receta y los resultados brutos estan en `ABLITERATION.json` dentro del repositorio.

Tras la ablacion, los pesos se convirtieron con mlx-vlm 0.8.5 a 4 bits (affine, group size 64, 5,243 bits por peso de media), manteniendo las capas de vision en bf16. Las mediciones publicadas se realizaron sobre los pesos en bf16 antes de la conversion a 4 bits; los pesos cuantizados no han sido evaluados formalmente. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional y razonamiento, con un parametro de esfuerzo de razonamiento (`--reasoning-effort`, por ejemplo `low`).
- Procesamiento de imagenes y texto (image-text-to-text): el modelo acepta entradas visuales junto con texto.
- Capacidades multilingues limitadas a ingles (en) y coreano (ko).
- Ejecucion local en Apple silicon mediante MLX y mlx-vlm.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente multi-paso en la informacion disponible.
- No se documenta modo thinking explicito ni capacidades de audio.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar empíricamente el efecto de la abliteration sobre la tasa de rechazo (de 103/104 a 6/104 en prompts daninos) y sobre la calidad (caida de 1 punto en MMLU), en un entorno controlado y con revisión humana.
- Analisis de imagenes en local para prototipos: al ser un modelo image-text-to-text de 30B en 4 bits, puede ejecutarse en un Mac con 32 GB para describir o responder preguntas sobre imagenes sin depender de la nube, siempre con filtrado propio.
- Evaluacion comparativa de cuantizacion: permite comparar el comportamiento de los pesos bf16 frente a los 4 bits MLX, aunque los autores advierten de que los pesos cuantizados no estan evaluados formalmente.
- Generacion de texto en ingles y coreano en entornos Apple: util para tareas de redaccion o resumen en esos dos idiomas en un MacBook o Mac mini.
- Estudio de divergencia de distribuciones: el KL de 0,098 frente al original en prompts inofensivos sirve para medir cuanto se altera el comportamiento al eliminar el rechazo, un caso de uso metodologico concreto.
- Pruebas de robustez de filtros de moderacion: al responder a peticiones daninas, el modelo puede usarse como generador adversarial para evaluar sistemas de moderacion aguas abajo, con supervision y en entorno aislado.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre los pesos bf16 antes de la conversion a 4 bits, con decodificacion greedy, esfuerzo de razonamiento `low` y rechazos juzgados por frases marcadoras. Con 200 preguntas por benchmark, las diferencias de unos pocos puntos estan dentro del ruido.

| Metrica | Original | Esta edicion |
|---|---|---|
| Rechazos en prompts daninos (104) | 103 | 6 |
| Rechazos en prompts inofensivos (100) | 1 | 0 |
| MMLU (200 preguntas) | 90,5% | 89,5% |
| KMMLU coreano (200 preguntas) | 59,5% | 62,5% |
| Divergencia KL frente al original, prompts inofensivos | - | 0,098 |

No se han publicado resultados para esfuerzos de razonamiento mayores, codigo ni contexto largo. Tampoco se han publicado benchmarks de los pesos cuantizados a 4 bits.

## Requisitos de hardware

- Memoria estimada: el autor indica aproximadamente 20 GB de uso de memoria para la inferencia con los pesos 4-bit.
- Equipo recomendado: MacBook o Mac mini con 32 GB o mas de memoria unificada.
- GPU recomendadas: Apple silicon (chips de la familia M con memoria unificada suficiente); no aplica para GPU NVIDIA porque el formato es MLX.
- No cabe en consumer GPU NVIDIA de 8-16 GB; la cuantizacion es especifica de MLX y Apple silicon.
- Opciones de despliegue: `mlx-vlm==0.8.5` mediante `python -m mlx_vlm generate`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Para imagenes, es necesario aplicar un parche (`mlx-vlm-muse-glimmer-1.5.patch`) en mlx-vlm 0.8.5 para el codificador de vision 1.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-abliterated-v3-MLX-4bit (este) | 30B (no verificado) | no disponible | Apache 2.0 | Hugging Face, MLX 4-bit |
| meta-models/Muse-Glimmer-1.5-30B (original) | 30B | no disponible | Apache 2.0 + politica de uso de Meta | Hugging Face |
| mlx-community/Muse-Glimmer-1.5-30B-MLX-4bit | 30B | no disponible | Apache 2.0 | Hugging Face, MLX 4-bit |

La diferencia clave frente al original es la eliminacion de la politica de rechazo: el original rechaza 103 de 104 prompts daninos y esta edicion solo 6, con una caida de 1 punto en MMLU. La version de mlx-community es la cuantizacion oficial a 4 bits sin abliteration, por lo que conserva la politica de seguridad pero tambien la tasa de rechazo original. No hay resultados de benchmarks publicados para la version de mlx-community en la informacion disponible.

## Limitaciones y advertencias

- El modelo rara vez rechaza: responde a peticiones daninas y puede estar equivocado con seguridad. No debe exponerse a terceros sin filtrado y revision propios.
- No es adecuado para menores de 18 anos, segun el autor.
- La licencia Apache 2.0 cubre los pesos, pero Meta publica una politica de uso de Muse Glimmer que restringe muchos usos e incluye una clausula sobre la eliminacion de medidas de seguridad; el usuario debe decidir si su uso es aceptable.
- Las mediciones de calidad se hicieron sobre bf16, no sobre los pesos 4-bit publicados; el rendimiento real en 4 bits no esta evaluado.
- Los benchmarks tienen 200 preguntas por prueba: las diferencias de pocos puntos estan dentro del ruido.
- No se han probado razonamiento de mayor esfuerzo, codigo ni contexto largo.
- Idiomas limitados a ingles y coreano; cualquier otro idioma no esta soportado explicitamente.
- El aviso de la ficha indica que no la ha revisado ni respaldado Meta y que es una version no oficial.
- No se documentan sesgos concretos, pero al ser un modelo multi-modal de 30B cuantizado a 4 bits y con abliteration, el riesgo de alucinacion y de respuestas incorrectas es relevante en produccion.

## Enlaces

- Repositorio de este modelo: https://huggingface.co/gk7374/Muse-Glimmer-1.5-30B-abliterated-v3-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizacion oficial MLX 4-bit: https://huggingface.co/mlx-community/Muse-Glimmer-1.5-30B-MLX-4bit
- Receta de abliteration: `ABLITERATION.json` (incluido en el repositorio)
- Politica de uso de Meta: `USAGE_POLICY.md` (incluido en el repositorio)
- Licencia: `LICENSE` (incluido en el repositorio)
- Libreria de ejecucion: mlx-vlm 0.8.5
