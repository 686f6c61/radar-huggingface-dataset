# khanhvnv/zils-d3-lite-v1

## Resumen

zils-d3-lite-v1 es un modelo de extraccion de caracteristicas obtenido mediante fine-tuning supervisado del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario khanhvnv en Hugging Face. Su proposito no es la generacion de texto abierta, sino actuar como cuerpo de un modelo de decision (decision-model) dentro del pool de mezcla de modelos (soup pool) denominado d3-lite, vinculado a la subred 127 de Bittensor (SN127 Zils). El identificador interno del artefacto es blend_75v1_25v2, lo que sugiere una mezcla ponderada de dos variantes previas.

El modelo conserva la arquitectura del Qwen3.5-0.8B original, con 852.985.920 parametros totales (aproximadamente 853 millones) y pesos en formato safetensors con codigo personalizado (custom_code), lo que implica que su carga requiere confiar en implementaciones incluidas en el repositorio. La licencia es Apache 2.0, lo que permite uso comercial y modificacion con atribucion.

Su relevancia es acotada: se trata de un artefacto de investigacion orientado a un ecosistema concreto de agentes economicos descentralizados (Bittensor), con 14 descargas y ningun "like" en el momento de la consulta. No dispone de model card detallada ni de datos de entrenamiento, evaluacion o idiomas publicados, por lo que debe tratarse como un componente experimental mas que como un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B; detalles internos no disponibles) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con custom_code en transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 853 millones de parametros. El autor lo describe como un "decision-model body" afinado para el pool d3-lite de la subred Zils, y el nombre del blend (75v1_25v2) apunta a una combinacion de pesos de dos versiones previas con proporciones 75/25. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o preferencias.

Tampoco se documentan innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, modos de razonamiento). El pipeline declarado es feature-extraction, lo que indica que el uso previsto es producir representaciones internas o puntuaciones de decision, no generar secuencias. El repositorio incluye codigo personalizado (custom_code), por lo que la arquitectura efectiva puede diferir del Qwen3.5-0.8B estandar y requiere revision del codigo antes de desplegarlo.

## Capacidades

- Extraccion de caracteristicas: el pipeline declarado es feature-extraction, orientado a producir embeddings o representaciones para un modulo de decision.
- Modelo de decision: disenado como cuerpo para un decision-model dentro del pool d3-lite de Bittensor SN127, presumiblemente para puntuar o seleccionar acciones.
- Generacion de texto: no confirmada; aunque el modelo base la soporta, el fine-tuning y el pipeline declarado no la garantizan.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Participacion en el pool d3-lite de Bittensor SN127: el modelo se usaria como cuerpo de decision dentro del mecanismo de mezcla de modelos de la subred, evaluando o seleccionando candidatos segun la logica del pool. Es su proposito declarado.
- Extraccion de embeddings para clasificacion downstream: al declarar feature-extraction, puede emplearse para obtener representaciones vectoriales de texto y alimentar clasificadores ligeros o sistemas de recuperacion.
- Experimentacion con mezclas de pesos (model soups): el identificador blend_75v1_25v2 lo hace util como referencia para estudiar el efecto de combinar variantes de un modelo pequeno de 853 M de parametros.
- Prototipado de agentes economicos descentralizados: integrable en pipelines que necesiten un modelo compacto de decision con licencia permisiva.
- Investigacion sobre fine-tuning de modelos de menos de 1 B de parametros: sirve como caso de estudio de adaptacion de Qwen3.5-0.8B a una tarea especifica.
- Despliegue en entornos con recursos limitados: con 853 M de parametros y pesos safetensors de aproximadamente 1,7 GB en el repositorio, cabe en GPU de consumo para tareas de inferencia de caracteristicas, siempre que se valide el codigo personalizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por tamano (853 M de parametros), en FP16 requeriria del orden de 1,7 GB de pesos mas overhead de activaciones y codigo personalizado; en cuantizaciones de 8 o 4 bits el peso bajaria aproximadamente a 0,9 GB y 0,45 GB respectivamente, aunque no se publican variantes cuantizadas.
- GPU recomendadas: no disponible; por tamano, una RTX 4090, RTX 3090 o incluso GPU de gama media con 8 GB o mas deberian ser suficientes para inferencia en FP16, sujeto a validacion del custom_code.
- Cabe en GPU de consumo: probablemente si, dado el tamano, pero no confirmado por el autor.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan documentados para este artefacto y su compatibilidad no esta garantizada por el custom_code.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| khanhvnv/zils-d3-lite-v1 | 852.985.920 | no disponible | Apache 2.0 | Hugging Face (14 descargas) | Feature-extraction, custom_code, orientado a Bittensor SN127 |
| Qwen/Qwen3.5-0.8B | ~0,8 B | no disponible en la informacion | no disponible en la informacion | Hugging Face | Modelo base del que deriva |
| Alternativas de ~1 B para feature-extraction | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Ausencia de model card detallada: no se documentan datos de entrenamiento, evaluacion, idiomas ni sesgos conocidos.
- Riesgo de alucinacion: no evaluado; el pipeline de feature-extraction reduce el riesgo de generacion abierta, pero no lo elimina si se usa para texto.
- Limitaciones de contexto e idioma: no disponibles; no se puede garantizar un rendimiento multilingue ni una ventana de contexto concreta.
- Codigo personalizado: el repositorio incluye custom_code, lo que exige auditar el codigo antes de ejecutarlo en produccion por motivos de seguridad y reproducibilidad.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero no cubre posibles restricciones del modelo base Qwen3.5-0.8B ni de los datos de entrenamiento no documentados.
- Madurez: 14 descargas y 0 "like" indican un artefacto experimental sin validacion comunitaria; no se recomienda para produccion sin evaluacion propia.
- Dependencia de ecosistema: su logica de decision esta ligada al pool d3-lite de Bittensor SN127, por lo que fuera de ese contexto su comportamiento puede no ser el esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khanhvnv/zils-d3-lite-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Bittensor: https://bittensor.com
- Subred 127 (Zils): no disponible en la informacion proporcionada
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada
