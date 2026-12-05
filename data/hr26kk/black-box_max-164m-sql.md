# HR26kk/BLACK-BOX_max-164M-SQL

## Resumen

BLACK-BOX_max-164M-SQL es un checkpoint especializado en generación de consultas SQL a partir de lenguaje natural (text-to-SQL), construido mediante ajuste fino sobre el modelo base HR26kk/BLACK-BOX_max-164M. Lo desarrolla Kunal Kumar (usuario HR26kk en Hugging Face) y está orientado a un esquema relacional concreto, CampusPulse, que modela la gestión de tickets de soporte universitario con tablas de departamentos, estudiantes, tickets, registros de emoción, respuestas, alertas de escalado y auditoría de estados.

El modelo es un transformer decoder-only de 163,6 millones de parámetros únicos (201,3 millones contando embeddings atados según el recuento de safetensors), con 20 capas, dimensión oculta de 768 y atención con GQA en proporción 3:1. Emplea normalización Pre-RMSNorm más QK-RMSNorm, activación SwiGLU y codificación posicional RoPE con contexto nativo de 2048 tokens. Su tokenizador es el de SmolLM2-360M, con vocabulario de 49.152 entradas y embeddings atados.

Su relevancia radica en ser un modelo pequeño y ligero (repo de 0,8 GB) pensado para desplegarse en entornos con recursos limitados y ejecutar tareas de conversión texto-a-SQL sobre un esquema fijo, lo que permite inferencia en CPU o GPU de gama baja. La licencia Apache 2.0 facilita su uso comercial, aunque su alcance queda restringido al dominio y al esquema para el que fue ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BlackBoxMaxForCausalLM (transformer decoder-only) |
| Parametros totales | 201.360.640 (recuento safetensors); 163.611.904 únicos según model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens nativos (RoPE theta=500000.0) |
| Tipos de cuantizacion | no disponible (pesos almacenados en float32) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only denominada BlackBoxMaxForCausalLM, con 20 capas, dimensión oculta de 768 y capa MLP SwiGLU de dimensión intermedia 2048. La atención usa 12 cabezas de consulta y 4 cabezas de clave/valor (GQA 3:1) con head_dim de 64. Incorpora Pre-RMSNorm combinada con QK-RMSNorm (eps=1e-6) y codificación posicional RoPE con theta de 500000.0 para un contexto nativo de 2048 tokens. El tokenizador es Byte-Level BPE de SmolLM2-360M con vocabulario de 49.152 y embeddings atados.

El preentrenamiento del modelo base consumió 3.486.515.200 tokens según la model card, usando el corpus HuggingFaceTB/smollm-corpus como fuente de datos. Sobre esa base se aplicó un ajuste fino específico para text-to-SQL orientado al esquema CampusPulse. La model card no detalla la composición exacta del dataset de ajuste fino, el número de ejemplos SQL empleados ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del uso de QK-Norm y GQA.

## Capacidades

- Generación de consultas SQL a partir de descripciones en lenguaje natural, orientada al esquema CampusPulse (tablas departments, students, tickets, emotion_logs, responses, escalation_alerts, status_audit_log y vistas v_department_risk_metrics y v_active_ticket_board).
- Generación de texto autoregresiva estándar mediante el pipeline text-generation.
- Comprensión de esquemas relacionales incluidos en el prompt (definiciones de tablas y columnas).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma declarada.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Asistente interno de consultas para el sistema CampusPulse: el modelo traduce preguntas de operadores en lenguaje natural a SQL sobre las tablas de tickets y departamentos, aprovechando el ajuste específico al esquema para reducir errores de nombres de columna.
- Generación de informes de riesgo por departamento: convierte peticiones como listar métricas de riesgo en consultas sobre la vista v_department_risk_metrics, útil para paneles de gestión.
- Automatización de consultas de auditoría: genera SQL para recuperar cambios de estado de tickets desde status_audit_log, adecuado para tareas de trazabilidad internas.
- Filtrado de tickets por emoción y prioridad: produce consultas que combinan emotion_logs y tickets para identificar casos críticos, gracias a que el modelo conoce las columnas de emoción y prioridad del esquema.
- Prototipado rápido en entornos con pocos recursos: al ocupar menos de 1 GB en float32, puede desplegarse en CPU o en GPU de gama baja para pruebas de concepto de text-to-SQL sin infraestructura dedicada.
- Generación de borradores de consultas para revisión humana: el modelo puede proponer SQL que un analista valide antes de ejecutarlo, apropiado por su tamaño reducido y su coste de inferencia bajo.
- Educación y demostraciones: sirve como ejemplo didáctico de ajuste fino de un SLM para una tarea de dominio concreto con un esquema fijo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en float32 (pesos de 201 millones de parámetros); en float16 o bfloat16 se reduciría a unos 0,4 GB, aunque no se documentan conversiones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe en tarjetas consumer como RTX 3050, RTX 4060 o superiores, e incluso en CPU.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer actuales por su reducido tamaño.
- Opciones de despliegue: transformers con trust_remote_code=True (requerido por los módulos configuration_blackbox.py y modeling_blackbox.py). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al requerir código remoto personalizado, la integración en estos motores no está garantizada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BLACK-BOX_max-164M-SQL | 163,6M únicos (201,3M en safetensors) | 2048 | Text-to-SQL (esquema CampusPulse) | Apache 2.0 | Hugging Face |
| SmolLM2-360M | 360M | 2048 | Texto general, multilingüe | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135M | 2048 | Texto general | Apache 2.0 | Hugging Face |

La comparación con SmolLM2 se justifica porque BLACK-BOX_max-164M-SQL reutiliza el tokenizador de SmolLM2-360M y se sitúa en un rango de tamaño similar. Frente a los modelos generalistas de SmolLM2, este checkpoint sacrifica cobertura general y multilingüismo a cambio de especialización en un esquema SQL concreto. No se dispone de datos de rendimiento comparativo entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste fino está orientado al esquema CampusPulse, por lo que su rendimiento fuera de ese esquema no está garantizado y probablemente sea deficiente.
- Idioma: solo declara soporte de inglés; el uso en castellano u otros idiomas no está soportado.
- Contexto limitado a 2048 tokens, lo que restringe la inclusión de esquemas grandes o conversaciones multi-turno extensas.
- Riesgo de alucinación: como modelo generativo pequeño, puede inventar tablas, columnas o sintaxis SQL inválida; se recomienda validación automática de las consultas generadas.
- Requiere trust_remote_code=True, lo que implica ejecutar código personalizado del autor; conviene auditar configuration_blackbox.py y modeling_blackbox.py antes de usarlo en producción.
- Pesos almacenados en float32, lo que duplica el espacio frente a una versión en float16; no se ofrecen cuantizaciones oficiales.
- No se documentan evaluaciones de sesgo ni de robustez; al entrenarse sobre smollm-corpus, puede heredar sesgos presentes en esos datos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de documentación sobre el ajuste fino limita la confianza para despliegues críticos.
- No se documenta compatibilidad con motores de inferencia optimizados, lo que puede complicar el despliegue a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HR26kk/BLACK-BOX_max-164M-SQL
- Modelo base: https://huggingface.co/HR26kk/BLACK-BOX_max-164M
- Perfil del autor: https://huggingface.co/HR26kk
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Tokenizador de referencia (SmolLM2-360M): https://huggingface.co/HuggingFaceTB/SmolLM2-360M
