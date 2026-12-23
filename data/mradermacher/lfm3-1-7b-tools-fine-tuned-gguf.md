# mradermacher/LFM3-1.7B-Tools-Fine-Tuned-GGUF

## Resumen

LFM3-1.7B-Tools-Fine-Tuned-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Sizzling-Brownie/LFM3-1.7B-Tools-Fine-Tuned, un ajuste fino mediante LoRA sobre el modelo base LFM3-1.7B de LiquidAI, orientado a tool calling y agentes de programacion. La cuantizacion la realiza mradermacher, un autor conocido en el ecosistema de Hugging Face por publicar versiones GGUF de modelos populares para su uso con llama.cpp y Ollama.

El modelo tiene aproximadamente 1.700 millones de parametros (1.7B) y esta etiquetado como "abliterated", lo que indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir las negativas del modelo. Los tags incluyen tool-calling, coding-agent, lora, unsloth y trl, lo que sugiere un entrenamiento con TRL y posiblemente Unsloth para eficiencia en el ajuste. El idioma declarado es unicamente ingles.

La relevancia de esta ficha radica en que ofrece una alternativa compacta (1.7B) y cuantizada para despliegue local de agentes de codigo y llamadas a herramientas, con tamanos que van desde 0.9 GB (Q2_K) hasta 3.6 GB (f16), lo que permite ejecucion en GPUs de consumo e incluso en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basado en LFM3-1.7B de LiquidAI; detalles especificos no disponibles) |
| Parametros totales | 1.7B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | ingles (en) |
| Licencia | lfm-open-license (other) |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo LFM3-1.7B de LiquidAI, un transformer de 1.7B de parametros. El modelo ha sido ajustado mediante LoRA (Low-Rank Adaptation) sobre el modelo base, segun los tags "lora", "unsloth" y "trl". El ajuste se ha orientado a tool calling y agentes de programacion ("tool-calling", "coding-agent"). El tag "abliterated" indica que se ha aplicado una tecnica de ablacion para eliminar o reducir la direccion de rechazo en el espacio de activaciones, lo que modifica el comportamiento de seguridad del modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se utilizaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas mas alla del ajuste LoRA y la ablacion. El autor de las cuantizaciones (mradermacher) indica que las cuantizaciones ponderadas/imatrix no estan disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles.
- Tool calling / function calling, segun los tags del modelo.
- Orientado a agentes de programacion (coding-agent).
- Capacidad de conversacion multi-turno (tag "conversational").
- Comportamiento "abliterated": reduccion de rechazos en las respuestas.
- No se dispone de informacion sobre capacidades de vision, audio, razonamiento matematico avanzado ni modo de pensamiento (thinking mode).

## Casos de uso

- Agentes de programacion locales: el modelo puede integrarse en entornos de desarrollo para sugerir llamadas a herramientas y funciones, aprovechando su ajuste especifico en tool-calling y coding-agent, con un tamano de 1.7B que permite ejecucion en hardware modesto.
- Automatizacion de tareas con function calling: adecuado para pipelines donde el modelo debe decidir que funcion invocar y con que argumentos, gracias a su entrenamiento especifico en tool calling.
- Asistentes conversacionales en ingles: el tag "conversational" y el ajuste LoRA permiten mantener dialogos multi-turno, aunque el contexto maximo no esta documentado.
- Prototipado rapido en local: las cuantizaciones Q4_K_M (1.2 GB) permiten ejecutar el modelo en CPU o GPUs de consumo para pruebas de concepto sin infraestructura cloud.
- Evaluacion de modelos abliterated: util para investigadores que quieran estudiar el efecto de la ablacion en modelos pequenos de tool calling.
- Despliegue en entornos con recursos limitados: la version Q2_K (0.9 GB) permite ejecucion en dispositivos con poca memoria, aunque con menor calidad.
- Generacion de codigo asistida en editores: integrable via llama.cpp u Ollama para autocompletado y sugerencias de llamadas a API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~0.9 GB, Q4_K_M ~1.2 GB, Q8_0 ~1.9 GB, f16 ~3.6 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamano.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna (incluso integradas con suficiente memoria compartida) usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, y potencialmente vLLM o TGI si se usa el modelo base en formato transformers/safetensors (no las cuantizaciones GGUF).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Tools-Fine-Tuned-GGUF | 1.7B | no disponible | lfm-open-license | GGUF | Ajuste LoRA para tool calling, abliterated |
| Modelo base LFM3-1.7B (LiquidAI) | 1.7B | no disponible | lfm-open-license | safetensors | Base sin ajuste de herramientas |
| Sizzling-Brownie/LFM3-1.7B-Tools-Fine-Tuned | 1.7B | no disponible | lfm-open-license | safetensors | Version sin cuantizar del mismo modelo |

No se dispone de datos de rendimiento comparativo ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue documentado.
- El tag "abliterated" implica que se han reducido los mecanismos de rechazo, lo que puede aumentar el riesgo de generar contenido inapropiado o danino; debe evaluarse antes de uso en produccion.
- Riesgo de alucinacion inherente a modelos de 1.7B, especialmente en tareas complejas de razonamiento.
- La longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con ventanas largas.
- La licencia "lfm-open-license" es de tipo "other"; deben revisarse los terminos exactos en el enlace de licencia antes de uso comercial.
- Las cuantizaciones ponderadas/imatrix no estan disponibles; solo hay cuantizaciones estaticas.
- El recuento de parametros no esta verificado y se infiere del nombre del modelo.
- No hay benchmarks publicados que permitan validar el rendimiento real del ajuste.

## Enlaces

- Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/LFM3-1.7B-Tools-Fine-Tuned-GGUF
- Modelo base sin cuantizar: https://huggingface.co/Sizzling-Brownie/LFM3-1.7B-Tools-Fine-Tuned
- Licencia LFM: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Pagina de overview de cuantizaciones: https://hf.tst.eu/model#LFM3-1.7B-Tools-Fine-Tuned-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
