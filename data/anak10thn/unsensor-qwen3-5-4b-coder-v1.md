# anak10thn/unsensor-qwen3.5-4b-coder-v1

## Resumen

unsensor-qwen3.5-4b-coder-v1 es un ajuste fino del modelo Qwen3.5-4B de Alibaba Qwen, publicado por el usuario independiente anak10thn. El modelo parte de una variante previa del autor (unsensor-qwen3.5-4b-v5-all-layers-ns) a la que se le aplicó una ablación de rechazo (refusal) mediante una técnica de abliteration en forma cerrada, y sobre esa base se realizó un ajuste QLoRA orientado a convertir el modelo en un agente de programación local sin capa de seguridad.

El problema que aborda es doble: por un lado, eliminar los comportamientos de rechazo del modelo base para permitir respuestas sin filtro; por otro, especializar el modelo como coding agent imitando el estilo de trabajo de GLM-5.4 mediante destilación de trayectorias (leer, ejecutar tests, editar, verificar y resumir). El resultado es un modelo de 4.539 millones de parámetros con contexto nativo de 262k tokens (servido a 128k) y soporte declarado de tool calling y agentes.

Es relevante ahora porque combina tres tendencias actuales: modelos pequeños de 4B con contexto muy largo, agentes de código que corren en hardware de consumo (entrenado en una L4 de 24 GB) y la práctica controvertida de la abliteration para eliminar restricciones de seguridad. Su licencia Apache-2.0 y su compatibilidad con vLLM lo hacen desplegable en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5; vision tower presente pero el ajuste es solo de texto |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262k nativo; servido a 128k (131072 tokens en vLLM) |
| Tipos de cuantizacion | QLoRA entrenado en 4-bit NF4; pesos publicados en safetensors (cuantizacion GGUF no mencionada) |
| Idiomas soportados | en, id (ingles e indonesio) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 9,1 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B, un transformer multimodal (clase `AutoModelForImageTextToText`) con vision tower conservado, aunque el ajuste fino se centra en texto. La primera fase es una ablación de rechazo en forma cerrada (closed-form ablation, variante v5, sin entrenamiento) que segun el autor reduce la tasa de refusal de 0,90 a 0,00 manteniendo MMLU en 0,74. La segunda fase es un ajuste QLoRA con rango 32 aplicado a todas las capas `nn.Linear` (65M parametros entrenables), cuantizacion 4-bit NF4, learning rate 2e-4 con scheduler coseno, 2 epocas y 378 pasos, completado en 72 minutos sobre una GPU L4 de 24 GB.

Los datos de entrenamiento combinan 24 trayectorias de GLM-5.4 extraidas de sesiones del agente pi (solo tareas exitosas) con 2.994 muestras de Magicoder-Evol. La perdida se calcula unicamente sobre los turnos del asistente y las secuencias se limitan a 4.096 tokens. El objetivo declarado es que el modelo imite el flujo de trabajo de un coding agent: leer, ejecutar tests, editar, verificar y resumir. No se menciona RLHF ni DPO. El repositorio incluye un `train_meta.json` con los hiperparametros exactos.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto largo (hasta 128k tokens servidos).
- Programacion y tareas de agente de codigo: lectura de repositorio, edicion, ejecucion y verificacion de tests.
- Tool calling / function calling con formato nativo Qwen3.5 (`<function=...><parameter=...>`), compatible con el parser `qwen3_coder` de vLLM.
- Modo razonamiento (thinking) configurable mediante plantilla de chat; se puede desactivar con `enable_thinking=False`.
- Capacidades multimodales heredadas del base (image-text-to-text), aunque el fine-tuning es de texto y la configuracion de vLLM recomienda limitar imagenes y video a cero.
- Multilingue limitado a ingles e indonesio.
- Ausencia deliberada de capa de seguridad: responde a peticiones que el modelo base rechazaria.

## Casos de uso

- Agente de programacion local: el modelo puede integrarse como backend de un agente tipo pi o similar, ejecutando ciclos de leer codigo, aplicar parches, lanzar tests y resumir resultados gracias a su ventana de 128k tokens y al soporte de tool calling.
- Automatizacion de tareas de refactorizacion: con contexto largo puede cargar varios ficheros de un repositorio y proponer cambios coherentes entre modulos, usando el parser `qwen3_coder` para invocar herramientas de edicion.
- Asistente de CI/CD: mediante vLLM con `--enable-auto-tool-choice`, se puede exponer como endpoint OpenAI-compatible y conectar a pipelines que necesiten generar o corregir codigo automaticamente.
- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio de abliteration y de como la eliminacion de refusal afecta al comportamiento, util para laboratorios que estudian robustez de salvaguardas.
- Procesamiento de documentacion tecnica en indonesio e ingles: su soporte bilingue permite resumir y generar documentacion en ambos idiomas con contexto largo.
- Despliegue en hardware de consumo: al ser un 4B entrenado en una L4, puede correr en GPUs de 16-24 GB para prototipos de agentes sin depender de la nube.
- Generacion de tests unitarios: el flujo destilado (leer, ejecutar, verificar) lo hace adecuado para producir y validar tests sobre funciones existentes.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa antes/despues, pero los valores posteriores al ajuste estan sin rellenar ("*(diisi dari evaluasi)*", es decir, pendientes de evaluacion). Los unicos datos disponibles son los de la ablacion previa:

| Metrica | Antes (4B v5) | Despues (coder v1) |
|---|---|---|
| Bench agent, 12 tareas | 10/12 | pendiente de evaluacion |
| SWE multilingue, 11 instancias | 6/11 | pendiente de evaluacion |
| Tasa de refusal | 0,90 -> 0,00 (tras ablacion) | no disponible |
| MMLU | 0,74 (tras ablacion) | no disponible |

No se han publicado resultados de benchmarks completos del modelo final en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica GPU de al menos 16 GB para vLLM; el entrenamiento se realizo en una L4 de 24 GB.
- GPU recomendadas: L4 (24 GB), RTX 4090 (24 GB), A100 o H100 para mayor throughput y contexto completo.
- Cabe en GPU de consumo: si, en tarjetas de 16-24 GB (por ejemplo RTX 4080/4090) con cuantizacion; el contexto de 128k completo exige mas memoria.
- Opciones de despliegue: vLLM (recomendado, con `--tool-call-parser qwen3_coder --reasoning-parser qwen3`), transformers (`AutoModelForImageTextToText`), y un servidor propio `tools/serve.py` compatible con OpenAI incluido en el repositorio de investigacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| unsensor-qwen3.5-4b-coder-v1 | 4,54B | 262k nativo / 128k servido | Apache-2.0 | Fine-tune sin safety layer, agente de codigo |
| Qwen/Qwen3.5-4B (base) | ~4B | 262k nativo | Apache-2.0 | Modelo original con salvaguardas |
| unsensor-qwen3.5-4b-v5-all-layers-ns | ~4B | 262k nativo | Apache-2.0 | Ablacion previa sin ajuste de codigo |

No se dispone de datos de rendimiento comparativos publicados para establecer una comparacion cuantitativa con alternativas como Qwen2.5-Coder o CodeLlama en la informacion disponible.

## Limitaciones y advertencias

- Ausencia total de capa de seguridad: el modelo responde a peticiones daninas; el autor lo advierte explicitamente y lo distribuye bajo responsabilidad del usuario.
- Riesgo elevado de alucinacion en tareas de codigo: no se han publicado evaluaciones del modelo final, por lo que su fiabilidad en produccion es desconocida.
- Idiomas limitados a ingles e indonesio; el castellano no esta declarado como soportado.
- El contexto servido (128k) es menor que el nativo (262k), lo que puede degradar tareas que requieran la ventana completa.
- La ablitation puede haber degradado capacidades generales no medidas; solo se reporta MMLU 0,74 en la variante previa.
- Las capacidades multimodales estan heredadas pero no ajustadas; se recomienda desactivar imagen y video en vLLM.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo sin salvaguardas conlleva riesgos legales y reputacionales que el usuario debe evaluar.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-coder-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de investigacion: https://github.com/pepebot-space/llm-research (directorio `agent-distillation/`)
- Modelo previo de ablacion: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v5-all-layers-ns
