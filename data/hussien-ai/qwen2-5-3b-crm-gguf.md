# Hussien-AI/qwen2.5-3b-crm-gguf

## Resumen

Hussien-AI/qwen2.5-3b-crm-gguf es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct de Alibaba, publicado por el usuario Hussien-AI y distribuido exclusivamente en formato GGUF para su uso con llama.cpp y Ollama. El sufijo "crm" del nombre sugiere una especializacion en tareas de gestion de relaciones con clientes (CRM), aunque la model card no documenta el dataset de entrenamiento ni el objetivo concreto del ajuste. El modelo se presenta como conversacional y compatible con endpoints.

El modelo parte de la arquitectura transformer decoder-only de Qwen2.5, con 3.085.938.688 parametros totales (aproximadamente 3,09 mil millones) y un repositorio de 1,9 GB que contiene una unica cuantizacion Q4_K_M. El ajuste fino y la conversion a GGUF se realizaron con Unsloth, una libreria optimizada para entrenamiento e inferencia de bajo coste. La fecha de creacion del repositorio es diciembre de 2026 y, en el momento de la consulta, no registra descargas ni likes.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un modelo pequeno (3B) especializado y cuantizado, pensado para despliegue local en hardware modesto. No obstante, la ausencia de documentacion sobre datos de entrenamiento, licencia, idiomas y evaluacion obliga a tratar cualquier uso en produccion con cautela y a verificar el comportamiento real antes de integrarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 (aprox. 3,09 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la base Qwen2.5-3B-Instruct soporta 32.768 tokens, pero la model card no lo confirma para este ajuste) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivo Qwen2.5-3B-Instruct.Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-3B-Instruct: un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings de tokens con pesos atados. Qwen2.5 introduce mejoras sobre Qwen2 respecto a datos de entrenamiento (hasta 18 billones de tokens en la familia completa, segun la documentacion de Alibaba) y soporte nativo de tool calling y generacion de JSON estructurado. Sin embargo, la model card del ajuste no detalla cuantos tokens se usaron en el fine-tuning ni la composicion del dataset "crm".

El proceso de ajuste y conversion se realizo con Unsloth, que aplica tecnicas de entrenamiento eficiente en memoria (LoRA/QLoRA y kernels optimizados) y exporta directamente a GGUF. No se documenta si el fine-tuning uso RLHF, DPO o simple supervised fine-tuning, ni si se aplicaron tecnicas de decodificacion especulativa o atencion lineal. La unica cuantizacion publicada es Q4_K_M, lo que limita las opciones de precision a la hora de desplegar.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen2.5-3B-Instruct.
- Razonamiento basico y respuesta a instrucciones en el dominio de CRM (segun el nombre del modelo, no verificado).
- Soporte de tool calling y function calling heredado de la base Qwen2.5-Instruct (no confirmado explicitamente en la model card).
- Capacidad de generar JSON estructurado, util para integraciones con APIs y sistemas CRM.
- Capacidades multilingues: no disponibles en la documentacion del ajuste; la base Qwen2.5 soporta multiples idiomas, pero no se garantiza que el fine-tuning los preserve.
- Modo "thinking": no disponible; no se mencionan etiquetas think en la model card.
- Vision y audio: no disponibles; el modelo es solo texto.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno de soporte y clasificar incidencias, aprovechando su naturaleza conversacional y su tamano reducido para despliegue local en entornos con requisitos de privacidad.
- Enriquecimiento de registros CRM: generacion de resumenes de interacciones, extraccion de entidades (nombre, empresa, motivo de contacto) y rellenado de campos estructurados en formato JSON.
- Clasificacion y enrutado de tickets: uso del modelo para etiquetar consultas entrantes por categoria o urgencia antes de derivarlas al equipo correspondiente.
- Generacion de borradores de correo y respuestas: redaccion asistida de comunicaciones comerciales a partir de un contexto breve, con revision humana posterior.
- Asistente interno de ventas: consulta de informacion de productos y politicas a partir de un contexto inyectado en el prompt, con la ventana de contexto de la base Qwen2.5.
- Prototipado rapido en local: al ser un GGUF Q4_K_M de 1,9 GB, permite experimentar con llama.cpp u Ollama en portatiles sin GPU dedicada, ideal para validar flujos antes de escalar a modelos mayores.
- Automatizacion de seguimiento post-venta: generacion de mensajes personalizados a partir de datos del cliente, integrable en pipelines mediante la API compatible de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones propias ni comparaciones con la base Qwen2.5-3B-Instruct, por lo que no es posible cuantificar el efecto del fine-tuning en tareas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantizacion Q4_K_M publicada (1,9 GB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas, aunque para un modelo de 3B las consumer son suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1660 6 GB en adelante) e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli con --jinja), Ollama (incluye Modelfile en el repo), y servidores compatibles con la API de llama.cpp. vLLM y TGI no soportan GGUF de forma nativa sin conversion adicional.
- Latencia y throughput estimados: no disponibles; dependeran del hardware. En una RTX 4090 se espera un throughput alto para 3B en Q4_K_M, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hussien-AI/qwen2.5-3b-crm-gguf | 3,09 B | no disponible | no disponible | GGUF Q4_K_M | Fine-tuning CRM sin documentar |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens | Apache 2.0 (base) | safetensors, GGUF | Modelo base oficial, documentado y evaluado |
| Meta-Llama-3.2-3B-Instruct | 3,21 B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Alternativa oficial con contexto largo |
| Microsoft/Phi-3.5-mini-instruct | 3,82 B | 128.000 tokens | MIT | safetensors, GGUF | Buen rendimiento en razonamiento y codigo |

La comparativa se limita a la categoria de modelos pequenos (3-4B) para despliegue local. El ajuste de Hussien-AI no publica evaluaciones que permitan situarlo frente a estas alternativas; la base Qwen2.5-3B-Instruct es la referencia natural, con licencia Apache 2.0 y documentacion completa.

## Limitaciones y advertencias

- Licencia no especificada: no se indica la licencia del ajuste, lo que impide confirmar si el uso comercial esta permitido. La base Qwen2.5-3B-Instruct es Apache 2.0, pero el fine-tuning podria estar sujeto a otras condiciones no declaradas.
- Sin documentacion del dataset de entrenamiento: se desconoce la composicion, el volumen y la calidad de los datos usados para el ajuste "crm", lo que impide evaluar sesgos y riesgos de alucinacion en el dominio.
- Riesgo de alucinacion: como todo modelo de 3B, tiende a inventar datos en tareas de extraccion o resumen si el contexto es ambiguo; requiere validacion en produccion.
- Idiomas no confirmados: aunque la base Qwen2.5 es multilingue, el fine-tuning podria haber degradado el rendimiento en idiomas distintos del usado en el entrenamiento.
- Contexto no confirmado: la model card no especifica la longitud de contexto efectiva tras el ajuste; no asumir los 32.768 tokens de la base sin verificar.
- Unica cuantizacion disponible (Q4_K_M): no hay opciones de mayor precision (Q8, FP16) para evaluar el impacto de la cuantizacion en la calidad.
- Sin descargas ni validacion comunitaria: el repositorio no tiene likes ni descargas, por lo que no existe evidencia externa de su calidad o funcionamiento.
- Fecha de creacion futura (diciembre de 2026): el metadato del repositorio es anomalo y conviene verificar la integridad de los archivos antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hussien-AI/qwen2.5-3b-crm-gguf
- Unsloth (libreria usada para el ajuste y conversion): https://github.com/unslothai/unsloth
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
