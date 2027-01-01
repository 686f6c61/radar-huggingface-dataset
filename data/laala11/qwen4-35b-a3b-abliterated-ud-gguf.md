# laala11/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Laala11/Qwen4-35B-A3B-abliterated-UD-GGUF es una variante "abliterated" (con menor tasa de rechazos) del modelo Qwen4-35B-A3B, distribuida en formato GGUF para su uso con llama.cpp y otros motores compatibles. La publica el usuario laala11, tomando como base unsloth/Qwen4-35B-A3B-GGUF, y aplica una modificacion selectiva de pesos para reducir la negativa del modelo a responder ciertas peticiones manteniendo, segun el autor, la mayor parte de sus capacidades originales.

El modelo pertenece a la familia Qwen4, con arquitectura de mezcla de expertos (MoE) de 35B de parametros totales y 3B activos por token, y conserva el pipeline image-text-to-text (multimodal texto-imagen) del modelo base. La model card anuncia 12 niveles de cuantizacion ("tiers") con tamanos identicos a los de Unsloth y una LoRA P3 asociada, ademas de capacidades de contexto largo y razonamiento. Su relevancia principal es practica: permite ejecutar localmente un MoE multimodal de 35B con cuantizaciones populares (empezando por UD-Q4_K_M) y sin las restricciones de rechazo del modelo base, un caso de uso tipico en red-teaming y experimentacion sobre seguridad.

La licencia declarada es Apache 2.0 y los idiomas soportados, segun los metadatos, son ingles y chino. No obstante, buena parte de las especificaciones (tamano de contexto exacto, cuantizaciones completas, evaluacion del efecto de la ablitarion) no estan detalladas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal texto-imagen |
| Parametros totales | 35B (segun el nombre del modelo; no verificado) |
| Parametros activos | 3B (segun el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible (la model card menciona "long-context" sin cifra) |
| Tipos de cuantizacion | GGUF en 12 niveles ("tiers") de Unsloth Dynamic, con LoRA P3 asociada; Q4_K_M recomendada como punto de partida; resto de niveles no enumerado |
| Idiomas soportados | ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B base: un transformer con mezcla de expertos (MoE) de 35B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste de inferencia respecto a un denso de 35B. El pipeline declarado (image-text-to-text) indica que el modelo acepta entradas de texto e imagen. La model card menciona capacidades de contexto largo y de razonamiento, pero no detalla la ventana de contexto, datos de entrenamiento, numero de tokens ni composicion del dataset.

La modificacion "abliterated" se describe como una alteracion precisa de un subconjunto de pesos para reducir rechazos, con el objetivo de preservar la capacidad original; las etiquetas incluyen "tensor-transplant", "lora", "dynamic" y "unsloth", lo que sugiere el uso de herramientas de Unsloth para la cuantizacion dinamica y posiblemente un trasplante de tensores. No se especifica un proceso de RLHF/DPO propio ni datos de entrenamiento adicionales. Tampoco se proporciona detalle del efecto real de la ablitarion sobre benchmarks.

## Capacidades

- Generacion de texto y razonamiento (etiquetado como "reasoning").
- Capacidades multimodales de texto e imagen (pipeline image-text-to-text).
- Contexto largo, segun etiqueta "long-context", sin cifra concreta.
- Soporte multilingue limitado a ingles y chino segun los metadatos.
- Menor tasa de rechazo que el modelo base, orientado a red-teaming y uso sin restricciones por defecto.
- Pensado para ejecucion local con llama.cpp en formato GGUF.
- No se especifica en la informacion disponible si soporta tool calling, function calling o modo agente multi-paso.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite probar tasas de respuesta ante prompts de ataque sin el filtro de rechazo del modelo base, util en auditorias internas.
- Ejecucion local de un MoE multimodal de 35B: gracias a las cuantizaciones GGUF dinamicas y a solo 3B parametros activos, es viable en estaciones de trabajo con GPU de gama alta.
- Manejadores de entrada mixta texto-imagen: clasificacion, descripcion o razonamiento sobre imagenes en pipelines aunque no se detallen modos concretos.
- Investigacion sobre cuantizacion: los 12 niveles con tamanos equivalentes a Unsloth permiten medir perdida de calidad frente a precision por nivel, incluido Q4_K_M como referencia.
- Desarrollo en entornos sin acceso a API: integracion con llama.cpp en aplicaciones de escritorio o servidor local con licencia Apache 2.0.
- Estudio de idiomas ingles y chino: casos bilingues en esos dos idiomas, que son los declarados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada de inferencia: no disponible con cifras exactas, pero el repo ocupa 338.8 GB, lo que sugiere que contiene todos los niveles GGUF; el archivo Q4_K_M concreto no se cuantifica en la informacion.
- Con 35B totales y 3B activos, una cuantizacion Q4_K_M es la ruta practica recomendada por el propio autor para empezar.
- GPUs recomendadas: no indicadas en la informacion; por la naturaleza MoE de 35B, cabria esperar estar en el rango de GPU de datacenter o consumer de alta gama, pero sin datos es imposible confirmarlo.
- No se indica si cabe en GPU consumer ni en que modelos.
- Opciones de despliegue: formato GGUF y etiqueta llama-cpp; otros motores como vLLM, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| laala11/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales, 3B activos (no verificado) | no disponible | Apache 2.0 | GGUF local |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales, 3B activos (no verificado) | no disponible | Apache 2.0 | GGUF local (variante alternativa) |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B totales, 3B activos (no verificado) | no disponible | Apache 2.0 (segun este modelo) | GGUF local |
| Qwen4-35B-A3B base (original) | 35B totales, 3B activos (no verificado) | no disponible | no disponible | no disponible |

Las alternativas son la variante SC117 con nombre identico (posible confusion de repositorio), el modelo base de Unsloth en GGUF y el Qwen4-35B-A3B original. No hay datos de rendimiento para diferenciar entre ellas en la informacion disponible.

## Limitaciones y advertencias

- La ablitarion puede degradar capacidades: el autor afirma preservar capacidad, pero no hay evaluacion cuantitativa incluida en la informacion.
- Riesgo de alucinacion no evaluado; no hay benchmarks publicados.
- Idiomas limitados a ingles y chino: no hay garantia de calidad en castellano.
- Ventana de contexto exacta desconocida pese a la etiqueta "long-context".
- Hay dos repos con nombre identico (laala11 y SC117); la separacion entre ambos no esta documentada aqui y puede llevar a confusion operativa.
- Licencia Apache 2.0 declarada, pero la responsabilidad sobre uso de contenido generado sin filtros recae en quien despliega.
- No hay soporte confirmado de tool calling, agentes o multi-step reasoning.
- El repo de 338.8 GB requiere espacio en disco considerable si se descargan todos los niveles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laala11/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio similar en la model card: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Strata: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Documento tecnico referenciado en la model card: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/TECHNICAL.md
