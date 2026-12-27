# I-am-pakistani/Auden-v1

## Resumen

Auden-v1 es un modelo de lenguaje de aproximadamente 300 millones de parametros entrenado desde cero por el desarrollador independiente Abubakar (publicado bajo el usuario I-am-pakistani) en diciembre de 2026. Se distribuye con pesos en formato PyTorch nativo (`auden_v1_sft.pt`) tras una fase de ajuste supervisado (SFT), junto con el codigo de arquitectura personalizada (`AudenModel` y `AudenConfig`) y una copia del tokenizer de `HuggingFaceTB/cosmo2-tokenizer`.

Su relevancia es limitada pero ilustrativa: es un ejemplo de modelo pequeno entrenado integralmente desde cero fuera de los grandes laboratorios, con soporte para ingles y urdu, lo que lo convierte en un caso interesante para experimentacion con arquitecturas propias y para investigacion en modelos de bajo coste en idiomas poco representados como el urdu.

La informacion publicada es muy escasa: el repositorio apenas ocupa 1,4 GB, no se especifica la longitud de contexto, el numero de tokens de entrenamiento, ni se publican resultados de benchmarks. Cualquier evaluacion en produccion requeriria una validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de arquitectura personalizada (`AudenModel`, tags `custom-architecture`, `auden`); tipo exacto (denso/MoE/hibrida) no disponible |
| Parametros totales | ~300M |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos en PyTorch nativo; no hay GGUF ni safetensors) |
| Idiomas soportados | Ingles (en), urdu (ur) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (`auden_v1_sft.pt`), safetensors no disponible |

## Arquitectura y entrenamiento

Auden-v1 emplea una arquitectura de transformer definida ad-hoc por el autor en el fichero `auden_6h_pretrain.py`, que expone las clases `AudenModel` y `AudenConfig`. No se detalla el numero de capas, dimensiones de atencion, tipo de normalizacion ni si incorpora mecanismos como atencion lineal o decodificacion especulativa. El nombre del script de preentrenamiento sugiere un regimen de entrenamiento del orden de seis horas en hardware de un solo equipo o de gama consumidor, aunque el dato exacto de compute, numero de tokens procesados y composicion del dataset no se publica.

Las versiones disponibles son los pesos tras ajuste supervisado (`auden_v1_sft.pt`), lo que indica que se aplico SFT despues del preentrenamiento. No hay informacion sobre si se uso RLHF, DPO ni datos prefabricados para el SFT. El tokenizer es el de `HuggingFaceTB/cosmo2-tokenizer`, copiado dentro del repositorio, lo que aporta ensamblado multilingue y reduce el trabajo de definir un vocabulario propio. El formato de conversacion esperado es por turnos con delimitadores especiales tipo `<|user|>` y `<|assistant|>`.

## Capacidades

- Generacion de texto conversacional en formato de chat de un solo turno o multi-turno, segun el prompt con delimitadores `<|user|>`/`<|assistant|>`.
- Soporte multilingue limitado a ingles y urdu.
- Ajuste supervisado (SFT) sobre el checkpoint preentrenado, orientado a respuestas a instrucciones.
- Capacidad de codigo, matematicas, razonamiento, tool calling, function calling, agentes y vision: no documentada en la informacion disponible.
- Modo "thinking" o etiquetas internas de razonamiento: no disponible.
- Capacidades multimodales (audio, imagen): no disponibles.

## Casos de uso

- Investigacion en arquitecturas personalizadas: el repositorio incluye `auden_6h_pretrain.py` con las clases `AudenModel` y `AudenConfig`, lo que permite reproducir el entrenamiento y estudiar variantes de diseno en un modelo de ~300M entrenable en horas sobre hardware modesto.
- Experimentacion con urdu en modelos ligeros: siendo uno de los pocos modelos publicados con soporte declarado de urdu a esta escala, es util como base para evaluar calidad en ese idioma y como punto de partida para fine-tuning.
- Aprendizaje y docencia: el codigo completo de train y el tokenizer incluido hacen de este modelo un caso didactico para explicar el flujo completo de preentrenamiento + SFT desde cero.
- Prototipos de chatbots locales: con ~300M parametros puede desplegarse en CPU o en GPU de gama baja para prototipar interfaces conversacionales antes de migrar a modelos mas grandes.
- Generacion de texto de bajo coste en entornos embebidos: la escala reducida permite inferencia en dispositivos con pocos recursos, aunque sin garantias de calidad documentadas.
- Baseline para comparativas academicas: sirve como referencia de un modelo entrenado en regimen de pocas horas para contrastar contra checkpoints mas entrenados en trabajos de ablacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en detalle; con ~300M parametros y pesos en precisión completa (FP32) ocuparian aproximadamente 1,2 GB, y en FP16/BF16 alrededor de 600 MB. El repo de 1,4 GB es consistente con un checkpoint en FP32.
- GPU recomendadas: no hay recomendaciones oficiales; por tamano, cualquier GPU con 2-4 GB de VRAM libre es suficiente (GTX 1650, RTX 3060, RTX 4090, A100, H100). Entrenamiento: una GPU de ~8-16 GB permitiria replicar un preentrenamiento de seis horas en precisión mixta, aunque el dato real depende del batch y la secuencia, no publicados.
- Cabe en GPU de gama consumidor: si, segun el ajuste estimado.
- Opciones de despliegue: no hay integracion documentada con vLLM, TGI, Ollama ni llama.cpp; al publicarse solo en `.pt` con arquitectura propia, requeriria cargar `AudenModel` desde el script o convertir a safetensors/GGUF manualmente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Soporte urdu |
|---|---|---|---|---|---|
| Auden-v1 | ~300M | no disponible | Apache 2.0 | PyTorch `.pt` | Si (declarado) |
| Qwen2.5-0.5B | 0,5B | 32K | Apache 2.0 | safetensors, GGUF | No declarado |
| Gemma-3-270M | 270M | 32K | Gemma Terms | safetensors, GGUF | No declarado |
| SmolLM2-360M | 360M | 8K | Apache 2.0 | safetensors, GGUF | No declarado |

La comparativa de rendimiento no puede realizarse porque Auden-v1 no publica benchmarks. Frente a los modelos de la tabla, carece de cuantizaciones listas para usar y de contexto declarado, y su integracion en ecosistemas (vLLM, llama.cpp) es manual al usar una arquitectura propia.

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre datos y horas de computo no detallados, el control sobre sesgos de genero, religion o nacionalidad (especialmente relevante en urdu) es desconocido.
- Alucinacion: un modelo de ~300M tras pocas horas de preentrenamiento presenta riesgo alto de fabricar hechos; se debe validar salida en cualquier uso no experimental.
- Limitaciones de contexto e idioma: contexto no documentado, lo que impide saber la longitud segura de prompts; solo ingles y urdu.
- Licencia: Apache 2.0 permite uso comercial con obligaciones de atribucion; sin embargo, la ausencia de pesos en safetensors y de documentacion sobre datasets limita la trazabilidad.
- Caveats para produccion: no hay evaluacion independiente, no hay integracion documentada con servidores de inferencia, los pesos requieren codigo propio para cargarse (el `.py` del repo debe revisarse antes de ejecutarlo), y el pipeline (`text-generation` u otro) no esta declarado en Hugging Face. No recomendado para uso en produccion sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/I-am-pakistani/Auden-v1
- Tokenizer base: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- Otros enlaces (paper, blog, demo, repositorio): no disponibles en la informacion proporcionada.
