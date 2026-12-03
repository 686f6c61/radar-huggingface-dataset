# mradermacher/SalgrAI_v3_Ultra_Full-GGUF

## Resumen

SalgrAI_v3_Ultra_Full es un modelo de lenguaje conversacional afinado mediante LoRA sobre una base de la familia Qwen2, desarrollado por el usuario salgr y distribuido en formato GGUF por mradermacher. Con 1.543.714.304 parametros (aproximadamente 1,54 mil millones), se posiciona en la gama de modelos compactos orientados a despliegue en hardware modesto, con soporte nativo para ruso e ingles y capacidades declaradas de chat y generacion de codigo.

La version aqui documentada es una conversion a GGUF del modelo original en safetensors, que ofrece un abanico de cuantizaciones estaticas desde Q2_K (0,8 GB) hasta f16 (3,2 GB). Esta orientada a inferencia local mediante llama.cpp y herramientas compatibles, lo que la hace accesible para equipos consumer sin GPU dedicada de gama alta.

El modelo resulta relevante para quienes necesitan un asistente conversacional bilingue ruso-ingles de baja huella, con licencia Apache 2.0 que permite uso comercial sin restricciones adicionales. No obstante, la informacion publicada sobre arquitectura detallada, datos de entrenamiento y benchmarks es muy limitada, por lo que las evaluaciones practicas deben realizarse de forma empirica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tags) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (original en safetensors) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen2, una arquitectura transformer decoder-only con atencion causal estandar. El modelo original fue afinado mediante LoRA (segun los tags `fine-tuned` y `lora`) sobre una base Qwen2, lo que sugiere un ajuste eficiente en parametros sobre un checkpoint preentrenado. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La informacion disponible no detalla innovaciones tecnicas especificas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. La conversion a GGUF realizada por mradermacher emplea cuantizaciones estaticas (sin variantes ponderadas/imatrix en el momento de la publicacion), lo que implica que las versiones IQ disponibles se limitan a IQ4_XS.

## Capacidades

- Generacion de texto conversacional multi-turno en ruso e ingles.
- Generacion de codigo (segun tag `code`), aunque sin benchmarks publicados que lo respalden.
- Conversacion orientada a chat (tag `conversational`).
- Soporte bilingue ru/en; no se declaran otros idiomas.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta vision, audio ni modo de razonamiento extendido (thinking mode).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integracion con infraestructura de inferencia estandar.

## Casos de uso

- Asistente conversacional local en ruso: el modelo puede desplegarse en un portatil con llama.cpp para mantener conversaciones multi-turno sin conexion, aprovechando su tamano reducido (1,1 GB en Q4_K_M) y su soporte nativo de ruso.
- Generacion de codigo en entornos con recursos limitados: con cuantizacion Q5_K_M (1,2 GB) puede integrarse en editores o scripts CLI para autocompletado y generacion de fragmentos, aunque sin garantias de calidad equiparables a modelos mayores.
- Traduccion informal ru-en: util para preprocesar o resumir contenido bilingue en pipelines de datos donde no se requiere precision profesional.
- Prototipado rapido de chatbots: gracias a la licencia Apache 2.0 y al formato GGUF, se puede montar un prototipo en Ollama o llama.cpp en minutos sin coste de licencia.
- Educacion y experimentacion: adecuado para investigadores que necesitan un modelo pequeno para estudiar comportamiento de fine-tunes LoRA sobre Qwen2 o para pruebas de cuantizacion.
- Filtrado y clasificacion de texto en ruso: puede emplearse para tareas de etiquetado simple o generacion de respuestas cortas en aplicaciones de moderacion o soporte interno, con la cautela de validar la salida por riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): desde ~0,8 GB (Q2_K) hasta ~3,2 GB (f16), mas overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM puede ejecutar las cuantizaciones Q4/Q5; una RTX 3060 de 12 GB permite f16 con contexto amplio. Para despliegues en servidor, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1650 4 GB en adelante) e incluso en CPU gracias a llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM y TGI requeririan conversion a safetensors o el modelo base original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en la practica, un modelo de 1,5B en Q4_K_M sobre CPU moderna suele superar las decenas de tokens por segundo, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SalgrAI_v3_Ultra_Full (este) | 1,54B | no disponible | Apache 2.0 | GGUF, safetensors | Bilingue ru/en, fine-tune LoRA sobre Qwen2 |
| Qwen2-1.5B-Instruct | 1,54B | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 | safetensors, GGUF | Base oficial de Alibaba, multilingue amplio |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (segun documentacion de Qwen) | Apache 2.0 | safetensors, GGUF | Sucesor con mejoras en codigo y matematicas |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens (segun documentacion de Meta) | Llama 3.2 Community License | safetensors, GGUF | Multilingue, licencia con restricciones de uso |

La comparativa con Qwen2 y Qwen2.5 se basa en la documentacion publica de Alibaba, no en datos del modelo aqui documentado; no hay benchmarks que permitan afirmar si el fine-tune mejora o degrada el rendimiento respecto a su base.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad en codigo, matematicas o razonamiento.
- Riesgo elevado de alucinacion, comun en modelos de ~1,5B y agravado por la falta de evaluacion.
- Contexto maximo no documentado: no se puede asumir la ventana de 32K de Qwen2 sin verificacion empirica.
- Cobertura linguistica limitada a ruso e ingles; el rendimiento en castellano no esta garantizado.
- Fine-tune LoRA sin documentacion de datos: posible presencia de sesgos o contaminacion desconocida en el dataset de ajuste.
- Cuantizaciones estaticas sin variantes ponderadas/imatrix (salvo IQ4_XS): las versiones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la coherencia.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene auditar el modelo antes de produccion.
- El tag `endpoints_compatible` no implica soporte oficial de tool calling; no asumir capacidades de agente sin pruebas.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/SalgrAI_v3_Ultra_Full-GGUF
- Modelo base original: https://huggingface.co/salgr/SalgrAI_v3_Ultra_Full
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#SalgrAI_v3_Ultra_Full-GGUF
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
