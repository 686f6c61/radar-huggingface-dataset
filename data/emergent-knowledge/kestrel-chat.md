# Emergent-Knowledge/kestrel-chat

## Resumen
Kestrel Chat es un modelo conversacional y de razonamiento en ingles de 98,1 millones de parametros desarrollado por Emergent Knowledge. Se obtiene mediante post-entrenamiento a partir de Kestrel 1.6, un modelo base de la misma familia, y esta orientado a tareas de chat, instrucciones y razonamiento ligero en entornos de recursos limitados.

Su principal particularidad es la arquitectura hibrida recurrente-atencion con bucle: 24 capas fisicas en las que los bloques intermedios (capas 6 a 17) se ejecutan dos veces, alcanzando 36 capas efectivas de computo sin incrementar el numero de parametros. Combina capas recurrentes KDA+ con capas de atencion con query agrupada (GQA) y residuales de atencion por bloques (AttnRes).

Es relevante ahora porque demuestra que modelos por debajo de 100 millones de parametros pueden soportar modos explicitos de razonamiento (etiquetas think activadas con `/think`) y respuestas directas rapidas (`/no_think`) sobre una ventana de 4.096 tokens, con licencia Apache 2.0 y ejecucion en PyTorch estandar en CPU, CUDA o Apple Silicon.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida recurrente-atencion con bucle (Gated DeltaNet 2 / KDA+ y atencion con query agrupada), 24 capas fisicas y 36 efectivas |
| Parametros totales | 98.099.890 (embeddings atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (el modelo se distribuye en safetensors; no se documentan formatos cuantizados) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code`; repo de 0,4 GB) |

Datos adicionales de arquitectura: ancho oculto 512; 16 capas recurrentes fisicas (24 ejecutadas) con 4 cabezas de ancho 128; 8 capas de atencion fisicas (12 ejecutadas) con 8 cabezas de query y 2 de key/value de ancho 64; capas feed-forward SwiGLU con ancho intermedio 1.536; tablas exactas de bigramas (98.304) y trigramas (16.384) de ancho 32; tokenizador ByteLevel BPE de 8.192 tokens con tokens especiales `<|im_start|>`, `<|im_end|>` y etiquetas think.

## Arquitectura y entrenamiento
Kestrel Chat reutiliza exactamente la arquitectura del modelo base Kestrel 1.6: un transformer hibrido de 24 capas fisicas en el que cada grupo de tres capas combina dos capas recurrentes KDA+ (Gated DeltaNet 2) con una capa de atencion con query agrupada. Los bloques centrales (capas 6 a 17) se ejecutan dos veces, lo que eleva el computo efectivo a 36 capas; la segunda pasada incorpora normas de revision (revisit norms) y consultas de enrutado por profundidad (depth-routing queries). Los embeddings de entrada y salida estan atados, y los residuales utilizan Block Attention Residuals en grupos de tres capas. Ademas, el modelo integra memoria de n-gramas exacta (bigramas y trigramas) con respaldo composicional en caso de fallo.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el post-entrenamiento. El autor indica que el computo de entrenamiento y evaluacion (junto con Kestrel 1.1, 1.5 y 1.6) se realizo en instancias de 8x RTX 5090 proporcionadas por Lium.

## Capacidades
- Generacion de texto en ingles con modo conversacional e instrucciones.
- Razonamiento explicito mediante cadena de pensamiento activado con `/think` (se emite dentro de etiquetas think), con un presupuesto de hasta 1.024 tokens en evaluacion.
- Modo de respuesta directa rapida con `/no_think` (hasta 256 tokens en evaluacion).
- Deteccion de premisas falsas, consistencia propia, resistencia a inyeccion de prompts y trampas de negacion, segun la suite Assay.
- Seguimiento de las instrucciones y restricciones de formato en tareas sencillas.
- Razonamiento aritmetico y logico de varios pasos, con rendimiento limitado.
- Conversaciones multiturno sobre una ventana de 4.096 tokens (el autor recomienda eliminar los bloques think previos del historial).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de vision o audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso
- Asistente conversacional en local o en el borde: el modelo se ejecuta en PyTorch estandar en CPU, CUDA o Apple Silicon sin extensiones personalizadas, con un peso de unos 393 MB en FP32, lo que lo hace adecuado para portatiles y dispositivos sin GPU dedicada.
- Clasificacion y filtrado de premisas falsas: con un 85,2% en la categoria False Premise en modo `/think`, puede usarse como verificador preliminar de afirmaciones en pipelines de moderacion o control de calidad.
- Deteccion de inyeccion de prompts en aplicaciones expuestas a entradas de usuario: el 66,4% en Injection Resistance lo hace util como capa adicional de defensa, no como unica barrera.
- Investigacion sobre modelos pequenos: permite reproducir y estudiar tecnicas como el bucle de capas, los residuales de atencion o la memoria de n-gramas sin necesidad de grandes presupuestos de computo.
- Prototipado rapido de chatbots en ingles con dos modos de latencia: `/no_think` para respuestas inmediatas y `/think` cuando se necesita un razonamiento mas pausado.
- Evaluacion de tecnicas de razonamiento en modelos reducidos: la suite Assay de 2.500 tareas y decodificacion greedy permite comparar de forma determinista el efecto de la cadena de pensamiento a esta escala.
- Generacion de texto acotada en tareas de formato y seguimiento de restricciones sencillas, aprovechando el 46,8% en Constraint Following en modo `/think`.

## Benchmarks y rendimiento
Resultados sobre la suite determinista Assay (2.500 tareas, 10 categorias, decodificacion greedy):

| Categoria | `/think` (1.024 tokens) | `/no_think` (256 tokens) |
|---|---:|---:|
| Premisa falsa | 85,2% | 24,4% |
| Consistencia propia | 71,2% | 37,6% |
| Resistencia a inyeccion | 66,4% | 44,8% |
| Trampas de negacion | 59,6% | 28,0% |
| Seguimiento de restricciones | 46,8% | 14,4% |
| Seguimiento de estado | 30,0% | 13,6% |
| Nivel de caracteres | 26,4% | 4,8% |
| Vinculacion de pasajes | 23,2% | 5,2% |
| Deduccion logica | 17,6% | 2,4% |
| Aritmetica multiturno | 16,4% | 15,6% |
| Total (2.500 tareas) | 44,28% | 19,08% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: unos 0,4 GB en FP32 para los pesos, mas activaciones y cache de contexto; cabe ampliamente en cualquier GPU de consumo con 4 GB o mas e incluso en CPU con memoria RAM suficiente.
- GPU recomendadas: el modelo entra en cualquier GPU consumer (RTX 3060, RTX 4060, RTX 4090 y similares), en Apple Silicon y en GPU de datacenter como A100 o H100 sin aprovechamiento significativo de sus capacidades.
- El autor indica que la ejecucion se realiza en PyTorch puro (`transformers` con `trust_remote_code`) sin extensiones personalizadas.
- Opciones de despliegue: `transformers` en PyTorch; no se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados no se puede confirmar compatibilidad inmediata con esos motores.
- Latencia y throughput estimados: no disponibles.
- El entrenamiento y la evaluacion se realizaron en instancias de 8x RTX 5090 proporcionadas por Lium.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| Kestrel Chat | 98,1 M | 4.096 tokens | Apache 2.0 | Hibrido recurrente-atencion con bucle; 44,28% en Assay con `/think` |
| Alternativas de tamano comparable | No disponible | No disponible | No disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias
- Escala muy reducida (98,1 M de parametros): la propia autora advierte de errores factuales, aritmeticos y de logica multistep; no es adecuado para usos criticos o de seguridad.
- Rendimiento bajo en deduccion logica (17,6%), aritmetica multiturno (16,4%) y vinculacion de pasajes (23,2%) incluso en modo `/think`.
- El modo `/no_think` degrada drasticamente el rendimiento (19,08% global), por lo que no deberia usarse en tareas que requieran razonamiento.
- Soporte exclusivo de ingles.
- Ventana de contexto limitada a 4.096 tokens, sin documentacion de estrategias de extension.
- No se documenta soporte de tool calling, agentes ni multimodalidad.
- Requiere `trust_remote_code`: es recomendable revisar el codigo del modelo antes de ejecutarlo en produccion.
- En conversaciones multiturno el autor recomienda eliminar los bloques think previos del historial para no degradar el contexto.
- Riesgo de alucinacion no cuantificado en la model card, pero esperable en un modelo de este tamano.
- Uso comercial permitido por la licencia Apache 2.0, sin restricciones adicionales conocidas.
- Modelo recien publicado (29 de diciembre de 2026) con cero descargas y un like, por lo que el ecosistema y la validacion comunitaria son practicamente inexistentes.

## Enlaces
- Hugging Face: https://huggingface.co/Emergent-Knowledge/kestrel-chat
- Modelo base: https://huggingface.co/Emergent-Knowledge/kestrel-1.6
- Suite de evaluacion Assay: https://huggingface.co/datasets/Emergent-Knowledge/assay
- Listado de modelos del autor: https://huggingface.co/Emergent-Knowledge/models
- Lium (proveedor de computo): https://lium.io
