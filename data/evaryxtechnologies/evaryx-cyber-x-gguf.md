# EvaryxTechnologies/Evaryx-Cyber-X-GGUF

## Resumen
Evaryx-Cyber-X-GGUF es la version cuantizada en formato GGUF de un modelo de lenguaje de la familia Qwen2, publicada por EvaryxTechnologies. El repositorio contiene un unico archivo de pesos en cuantizacion Q4_K_M, generado con Unsloth a partir de un ajuste fino (finetune) del modelo base. Con aproximadamente 7.610 millones de parametros, se posiciona en la categoria de modelos de ~7B, adecuados para inferencia local en GPU de consumo o en CPU mediante llama.cpp.

La relevancia practica del modelo radica en su formato de despliegue: al estar en GGUF y ser compatible con llama.cpp, puede ejecutarse en estaciones de trabajo sin GPU dedicada de gama alta, lo que facilita prototipado y experimentacion. La model card es minima y no documenta el dataset de entrenamiento, la licencia ni los idiomas soportados, por lo que la evaluacion debe considerar estas carencias.

El modelo se presenta como conversacional y con soporte de plantillas Jinja, lo que permite integrarlo en pipelines de chat mediante `llama-cli --jinja`. No obstante, la ausencia de benchmarks y de detalles de entrenamiento limita la confianza para uso en produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen2 (inferida de los tags del Hub) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
Los metadatos del Hub etiquetan el modelo como `qwen2`, lo que indica que se basa en la arquitectura transformer decoder-only de Qwen2, con atencion por grupos (GQA) y normalizacion RMSNorm, habitual en esta familia. El numero de parametros (~7,6B) coincide con el tamano tipico de Qwen2-7B, aunque no se confirma explicitamente el modelo base exacto.

El proceso de entrenamiento documentado se limita a un ajuste fino (finetune) seguido de conversion a GGUF mediante Unsloth, que el autor declara como "2x faster". No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card menciona el uso de `llama-mtmd-cli` para modelos multimodales, pero no confirma que este modelo tenga capacidades de vision.

## Capacidades
- Generacion de texto conversacional en formato chat, con soporte de plantillas Jinja mediante la bandera `--jinja` de llama.cpp.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen2, aunque no verificadas con benchmarks en la informacion disponible.
- Soporte de tool calling / function calling: no documentado en la model card; depende de la plantilla Jinja incluida.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; los idiomas no estan listados en los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no documentadas. La model card incluye una referencia generica a `llama-mtmd-cli` para modelos multimodales, pero no confirma que este modelo lo sea.

## Casos de uso
- Prototipado local de asistentes conversacionales: el formato GGUF Q4_K_M permite ejecutar el modelo con `llama-cli -hf EvaryxTechnologies/Evaryx-Cyber-X-GGUF --jinja` en una estacion de trabajo, sin necesidad de infraestructura cloud, para validar flujos de chat antes de escalar.
- Inferencia en CPU o GPU de gama media: al ocupar aproximadamente 4,7 GB en disco, el modelo cabe en GPUs de consumo con 8 GB de VRAM o menos, lo que lo hace util para entornos de desarrollo con recursos limitados.
- Integracion en pipelines de llama.cpp: al ser compatible con llama-cpp y con el tag `endpoints_compatible`, puede exponerse mediante servidores compatibles con la API de endpoints para pruebas internas.
- Generacion de texto y resumen en aplicaciones de escritorio: la cuantizacion Q4_K_M reduce el footprint de memoria, permitiendo incrustar el modelo en herramientas de escritorio o notebooks para tareas de resumen y redaccion.
- Experimentacion con plantillas Jinja: el soporte de `--jinja` facilita probar plantillas de chat personalizadas y evaluar el comportamiento conversacional del finetune.
- Evaluacion comparativa de finetunes: al ser un finetune de Qwen2 en GGUF, sirve como punto de partida para comparar el efecto del ajuste fino frente al modelo base en tareas concretas, siempre que se realice una evaluacion propia dado que no hay benchmarks publicados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 4,5-5,5 GB con la cuantizacion Q4_K_M publicada (tamano del repo: 4,7 GB), mas overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; GPUs de datacenter como A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en GPUs con 8 GB de VRAM o mas; con 6 GB puede requerir reducir la longitud de contexto o usar offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (mediante importacion del GGUF), y servidores compatibles con endpoints; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput estimados: no disponibles; dependen del hardware y de la longitud de contexto, no documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Evaryx-Cyber-X-GGUF | ~7,6B | no disponible | sin benchmarks publicados | no disponible | GGUF en Hugging Face |
| Qwen2-7B-Instruct | ~7,6B | 131.072 tokens (segun documentacion oficial de Qwen2) | benchmarks publicados por el autor original | Apache 2.0 (segun documentacion oficial) | safetensors y GGUF en Hugging Face |
| Llama 3.1 8B Instruct | ~8B | 131.072 tokens | benchmarks publicados por Meta | Llama 3.1 Community License | safetensors y GGUF |
| Mistral 7B Instruct | ~7,3B | 32.768 tokens | benchmarks publicados por Mistral | Apache 2.0 | safetensors y GGUF |

Nota: los datos de los modelos comparables provienen de documentacion publica general y no de la informacion proporcionada en esta ficha; se incluyen como referencia de categoria. El rendimiento real de Evaryx-Cyber-X no puede compararse sin benchmarks propios.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; al ser un finetune de Qwen2 sin dataset publicado, no es posible evaluar sesgos introducidos por el ajuste.
- Riesgo de alucinacion: no evaluado; la ausencia de benchmarks impide estimar la fiabilidad en tareas factuales.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados, lo que impide garantizar su comportamiento en contextos largos o en castellano.
- Restricciones de licencia para uso comercial: la licencia no esta disponible en los metadatos ni en la model card; no debe asumirse uso comercial permitido sin consultar al autor.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en el mismo dia, lo que sugiere un modelo sin validacion comunitaria. La model card no documenta el modelo base exacto, el dataset ni el proceso de evaluacion. Se recomienda realizar una evaluacion propia antes de cualquier uso en produccion.
- Unico archivo publicado: solo existe Q4_K_M, por lo que no hay opciones de mayor precision (Q8, FP16) en este repositorio.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/EvaryxTechnologies/Evaryx-Cyber-X-GGUF
- Unsloth (herramienta de finetune y conversion): https://github.com/unslothai/unsloth
- llama.cpp (motor de inferencia GGUF): https://github.com/ggml-org/llama.cpp
