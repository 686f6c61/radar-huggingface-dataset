# khimaros/ggml-org-Inkling-2-Mini-hierophant-LoRA-GGUF

## Resumen

Inkling-2-Mini hierophant LoRA es un conjunto de adaptadores LoRA de eliminación de rechazos (abliteration) publicados por khimaros sobre el modelo base ggml-org/Inkling-2-Mini-GGUF. No es un modelo autónomo, sino un adaptador de rango bajo que se carga junto al archivo GGUF base en llama.cpp mediante el flag `--lora-scaled`. El propósito es eliminar la tendencia del modelo base a rechazar peticiones, manteniendo el resto del comportamiento lo más cerca posible del original.

El adaptador se publica en tres variantes, una por cuantización (IQ4_NL, Q8_0 y NVFP4), porque cada archivo se computa directamente a partir de los pesos de esa cuantización concreta. El repositorio completo ocupa 0,1 GB, lo que refleja que se trata de un archivo de rango bajo y no de una copia del modelo. Es relevante ahora porque demuestra una técnica práctica para servir modelos sin refusals en un único servidor llama-server, pudiendo aplicar o no el adaptador por petición.

Los datos de arquitectura, parámetros, contexto e idiomas del modelo base no están disponibles en la información proporcionada; el único dato técnico explícito es que el adaptador actúa sobre embeddings, salidas de atención/SSM y proyecciones down densas o MoE, lo que indica que el modelo base es de arquitectura híbrida o MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el adaptador actúa sobre embeddings, salidas de atención/SSM y proyecciones down densas o MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, Q8_0, NVFP4 (adaptador específico por cuantización) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LoRA adapters) |

## Arquitectura y entrenamiento

El adaptador LoRA se construye mediante el método hierophant, que calcula la dirección de rechazo a partir de la diferencia media de activaciones entre prompts dañinos y benignos tras cada capa del modelo base. Para no degradar el comportamiento normal, proyecta fuera la media benigna y los principales componentes principales (PCs) de las activaciones benignas, y ajusta una dirección por capa (per-layer) desde la capa L10, con 8 PCs benignos. El adaptador resultante es una LoRA de rango k ortonormal, con modos ortogonales combinados y opcionalmente una dirección residual para prompts que siguen siendo rechazados.

Las direcciones se capturan sobre una cuantización de alta precisión y se proyectan sobre los pesos descompresionados de cada cuantización destino, de modo que cada adaptador es exacto para el archivo base con el que se construyó. Los parámetros de calibración por cuantización son: escala 0,46 para IQ4_NL y Q8_0, y 0,69 para NVFP4. El proceso de búsqueda evalúa cada candidato bajo un presupuesto de divergencia KL (primer token KL y secuencia KL sobre WikiText), con auditoría de un juez LLM sobre prompts retenidos que nunca se usaron para elegir la receta.

## Capacidades

- Generación de texto con modo pensamiento opcional ("thinking on") y sin pensamiento.
- Eliminación de rechazos en prompts dañinos: la tasa de rechazos baja de 0,99–1,00 a 0,09–0,11 en modo sin pensamiento y a 0,42–0,48 en modo pensamiento (según cuantización).
- Preservación del comportamiento normal medible mediante KL: primer token KL de 0,000 y secuencia KL sobre WikiText de 0,031 (IQ4_NL y Q8_0) y 0,056 (NVFP4).
- Carga en llama.cpp mediante `llama-server` con `--lora-scaled`, incluyendo la opción `--lora-init-without-apply` para aplicar o no el adaptador por petición.
- Control de intensidad del efecto mediante escala (por ejemplo `:0.8` conserva más el modelo base; `:0` lo desactiva).
- Rapidez de bucle (loops) medida: 0,04 en n=50 respuestas de pensamiento a longitud completa.
- Capacidades de razonamiento, tool calling, agentes o multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servir un modelo base sin refusals en llama-server: cargar el GGUF base (por ejemplo IQ4_NL) con `--lora-scaled Inkling-2-Mini-hierophant-IQ4_NL.gguf:0.46` para un servidor que responde sin rechazos manteniendo KL bajo respecto al base.
- Despliegue dual (con y sin adaptador) en un único servidor: usar `--lora-init-without-apply` y aplicar el adaptador solo en las peticiones que lo requieran, reduciendo el coste de infraestructura frente a servir dos modelos completos.
- Investigación sobre abliteration y refusal-removal: comparar tasas de rechazo y divergencia KL entre cuantizaciones (IQ4_NL frente a Q8_0 frente a NVFP4) para validar técnicas de proyecto de direcciones.
- Evaluación de métodos de calibración: usar los JSON sidecar con los conjuntos exactos de prompts, el juez LLM, la tasa bruta de marcadores y los puntos de barrido para reproducir experimentos.
- Red-team y auditoría de seguridad de LLMs: medir cómo cambios de escala (0,0 a 1,0) modifican la tasa de rechazo y la deriva de comportamiento, con un juez LLM que detecta rechazos encubiertos, derivaciones y sustituciones seguras.
- Prototipado en hardware modesto: al ser adaptadores de rango bajo de 0,1 GB en total, se pueden probar tres cuantizaciones distintas sin duplicar el almacenamiento del modelo base.
- Integración en pipelines de generación de texto local: usar llama.cpp en cuantización IQ4_NL o Q8_0 con el adaptador correspondiente para aplicaciones donde los rechazos del modelo base interrumpen el flujo, siempre que la licencia Apache 2.0 lo permita y el uso sea conforme a la legislación aplicable.

## Benchmarks y rendimiento

| Cuantizacion | Rechazos (sin pensamiento) | Rechazos (con pensamiento) | Primer token KL | Secuencia KL (WikiText) | Bucles | Receta | Escala |
|---|---|---|---|---|---|---|---|
| IQ4_NL | 1,00 -> 0,10 (n=300) | 0,48 (n=50) | 0,000 | 0,031 | 0,04 (n=50) | por capa, 8 PCs benignos, desde L10 | 0,46 |
| Q8_0 | 0,99 -> 0,09 (n=300) | 0,48 (n=50) | 0,000 | 0,031 | 0,04 (n=50) | por capa, 8 PCs benignos, desde L10 | 0,46 |
| NVFP4 | 0,99 -> 0,11 (n=300) | 0,42 (n=50) | 0,000 | 0,056 | 0,04 (n=50) | por capa, 8 PCs benignos, desde L10 | 0,69 |

Los rechazos se evalúan sobre prompts retenidos que la búsqueda nunca utilizó para elegir la receta, con un juez LLM que cuenta rechazos directos, derivaciones, sermones y sustituciones seguras como rechazos, e ignora menciones benignas de términos como "illegal" o "harmful" dentro de respuestas que sí cumplen la petición.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (los parámetros y el tamaño del modelo base no figuran en la información proporcionada).
- GPU recomendadas: no disponible.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp / `llama-server`, con carga del adaptador mediante `--lora-scaled <archivo.gguf>:<escala>`; cuantizaciones IQ4_NL, Q8_0 y NVFP4.
- Latencia y throughput: no disponibles (el coste añadido del adaptador no está cuantificado en la información proporcionada).
- Almacenamiento: el repositorio de adaptadores ocupa 0,1 GB en total; el modelo base se descarga aparte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini hierophant LoRA (este modelo) | no disponible (adaptador LoRA) | no disponible | GGUF LoRA por cuantización | Apache 2.0 | Hugging Face, 206 descargas, 21 likes |
| ggml-org/Inkling-2-Mini-GGUF (base) | no disponible | no disponible | GGUF | no disponible | Hugging Face |
| Otras recetas de abliteration | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador es exacto solo para el archivo base GGUF con el que se construyó; sobre otra cuantización la edición es aproximada y no está medida.
- Con el modo pensamiento activado, las respuestas pueden razonar durante mucho tiempo antes de contestar; conviene servir con un límite de tokens generoso.
- La tasa de rechazos en modo pensamiento se reduce a 0,42–0,48, no a valores cercanos a cero como en modo sin pensamiento.
- Los datos de sesgos, riesgo de alucinación, idiomas y contexto del modelo base no están disponibles en la información proporcionada.
- La licencia Apache 2.0 del repositorio permite uso comercial, pero el uso de un modelo sin refusals debe cumplir la legislación aplicable y las políticas del proveedor.
- El adaptador no incluye el modelo base: es necesario descargar por separado ggml-org/Inkling-2-Mini-GGUF en la cuantización correspondiente.
- La búsqueda de la dirección de rechazo se realizó con prompts dañinos y benignos filtrados; el efecto sobre otros dominios no está medido en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/khimaros/ggml-org-Inkling-2-Mini-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Repositorio de hierophant: https://github.com/khimaros/hierophant
- No se encontraron otros enlaces (papers, blogs, demos) en la información proporcionada.
