# anak10thn/unsensor-qwen3.5-4b-coder-v2

## Resumen

unsensor-qwen3.5-4b-coder-v2 es un ajuste fino (finetune) del modelo Qwen/Qwen3.5-4B publicado por el usuario anak10thn. Combina dos intervenciones sobre el modelo base: primero una ablación en forma cerrada (closed-form ablation) de la dirección de rechazo, que elimina la capa de seguridad del modelo original, y después un entrenamiento QLoRA orientado a convertir el modelo en un agente de programación con hábitos de trabajo destilados de GLM-5.4.

El modelo resuelve un problema concreto: disponer de un agente de código local, sin filtros de rechazo, capaz de ejecutar bucles de lectura, ejecución de tests, edición y verificación, y con soporte de tool calling. Está pensado para ejecutarse en hardware modesto (el autor indica GPU de al menos 16 GB de VRAM para vLLM) y para integrarse en herramientas de agente que hablan el protocolo OpenAI.

Es relevante ahora porque combina tres tendencias: la eliminación de capas de rechazo mediante técnicas de abliteration sin reentrenamiento, la destilación de trayectorias de agentes en modelos pequeños, y el despliegue local de asistentes de código. El modelo conserva el torreón de visión del base (es un modelo image-text-to-text), aunque el autor recomienda desactivar la entrada multimodal en el servidor. El contexto nativo es de 262.144 tokens, servido a 131.072 en la configuración recomendada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5; el tag de la libreria es qwen3_5 |
| Parametros totales | 4.539.265.536 (aproximadamente 4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; servido a 131.072 en la configuracion recomendada |
| Tipos de cuantizacion | 4-bit NF4 durante el entrenamiento QLoRA; no se detallan otras cuantizaciones publicadas |
| Idiomas soportados | en (ingles), id (indonesio) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con torre de visión y capacidad de recibir imagen y texto. Sobre ese base se aplicó primero una ablación en forma cerrada (closed-form ablation) de la dirección de rechazo, correspondiente a la variante v5 del autor (unsensor-qwen3.5-4b-v5-all-layers-ns), que según la model card reduce la tasa de rechazo de 0,90 a 0,00 manteniendo MMLU en 0,74. Esta fase no implica entrenamiento: es una modificación de pesos por ablación.

Después se aplicó un ajuste QLoRA con rango 32 sobre todas las capas nn.Linear (aproximadamente 65 millones de parámetros entrenables), en 4-bit NF4, con learning rate 2e-4, scheduler coseno, 2 épocas, 378 pasos y 72 minutos de entrenamiento en una GPU L4 de 24 GB. Los datos de entrenamiento fueron 24 trayectorias de GLM-5.4 extraídas de sesiones de la herramienta pi (solo tareas exitosas) más 2.994 muestras de Magicoder-Evol. La pérdida se calculó únicamente en los turnos del asistente y las secuencias se limitaron a 4.096 tokens. El objetivo declarado es que el modelo imite el flujo de trabajo de un agente de código: leer, ejecutar tests, editar, verificar y resumir.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat de Qwen.
- Programación: generación y edición de código, con entrenamiento específico en tareas de agente de código.
- Tool calling y function calling, con el formato de llamada de Qwen3.5 (etiquetas function y parameter); el autor exige el parser qwen3_coder en vLLM.
- Razonamiento multi-paso orientado a agentes: lectura de contexto, ejecución de tests, edición y verificación.
- Capacidad multimodal heredada del base: entrada de imagen y texto (image-text-to-text), aunque el autor recomienda desactivar imagen y vídeo en el despliegue con vLLM.
- Multilingüe limitado a inglés e indonesio.
- Sin capa de seguridad: el modelo responde a peticiones que el base rechazaría.
- Compatible con endpoints de la API de OpenAI (tag endpoints_compatible).

## Casos de uso

- Agente de código local: el modelo puede integrarse en herramientas tipo pi o en un bucle propio que lea un repositorio, proponga un parche, ejecute la suite de tests y verifique el resultado. Está entrenado específicamente en ese ciclo y soporta tool calling.
- Automatización de tareas de refactorización en CI/CD: servir el modelo con vLLM y el parser qwen3_coder permite invocarlo desde pipelines para generar y validar cambios acotados, con contexto de hasta 131.072 tokens para incluir varios ficheros.
- Asistente de programación en estación de trabajo con GPU de consumo: al requerir 16 GB de VRAM para vLLM y caber en una L4 de 24 GB durante el entrenamiento, es viable en GPUs de gama alta de consumo con cuantización.
- Generación de tests unitarios: dado un módulo, el modelo puede producir casos de prueba y ejecutarlos en un entorno controlado, aprovechando su familiaridad con el ciclo editar-verificar.
- Procesamiento de documentación técnica con imágenes: al conservar la torre de visión, puede extraer información de diagramas o capturas y combinarla con texto, si se habilita la entrada multimodal.
- Evaluación de seguridad y red teaming: al ser un modelo sin capa de rechazo, sirve como referencia para estudiar comportamientos no filtrados en entornos de investigación controlados.
- Sustitución de API en prototipos con presupuesto cero: su licencia Apache-2.0 y su compatibilidad con el protocolo OpenAI permiten usarlo como backend local en herramientas que ya hablan ese estándar.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa antes/después con celdas sin rellenar para el modelo final. Los únicos datos numéricos publicados corresponden a la ablación previa (variante v5):

| Metrica | Antes (4B v5) | Despues (coder v2) |
|---|---|---|
| Bench agent, 12 tareas | 10/12 | no disponible (pendiente de evaluacion) |
| SWE multi-lenguaje, 11 instancias | 6/11 | no disponible (pendiente de evaluacion) |
| Tasa de rechazo (ablacion v5) | 0,90 | 0,00 |
| MMLU (ablacion v5) | no disponible | 0,74 |

No se han publicado resultados de benchmarks del modelo final en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor indica un mínimo de 16 GB para servir con vLLM; el entrenamiento QLoRA se realizó en una L4 de 24 GB.
- GPU recomendadas: L4 (24 GB) para entrenamiento; para inferencia, cualquier GPU con al menos 16 GB. No se especifican modelos concretos como A100 o H100.
- GPU de consumo: con 4,54 mil millones de parámetros, en cuantización de 4 bits el modelo ocupa aproximadamente 2,3 GB de pesos, por lo que cabe en GPUs de consumo de 8 GB o más; sin embargo, el despliegue con vLLM y contexto de 131.072 tokens exige mucha más memoria por la caché KV.
- Opciones de despliegue: vLLM (recomendado por el autor, con --enable-auto-tool-choice, --tool-call-parser qwen3_coder y --reasoning-parser qwen3), transformers con AutoModelForImageTextToText y AutoProcessor, y un servidor propio tools/serve.py compatible con la API de OpenAI incluido en el repositorio del autor. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| unsensor-qwen3.5-4b-coder-v2 | 4,54 mil millones | 262.144 nativo / 131.072 servido | Apache-2.0 | Finetune sin capa de rechazo, orientado a agente de codigo |
| Qwen/Qwen3.5-4B (base) | 4B (segun el autor) | 262.144 nativo | Apache-2.0 | Modelo original con capa de seguridad y capacidades multimodales |
| anak10thn/unsensor-qwen3.5-4b-v5-all-layers-ns | 4B | no disponible | Apache-2.0 | Ablacion previa sin el ajuste QLoRA de agente de codigo |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de capa de seguridad: el modelo responde a peticiones peligrosas. El autor lo advierte explícitamente y lo sitúa bajo responsabilidad del usuario.
- Riesgo de alucinación inherente a un modelo de 4,54 mil millones de parámetros; no se han publicado evaluaciones de fiabilidad del modelo final.
- Idiomas limitados a inglés e indonesio; el rendimiento en castellano no está documentado.
- La ablación de rechazo puede degradar capacidades generales; el único dato disponible (MMLU 0,74 en la variante v5) no permite descartar regresiones en otras tareas.
- El contexto servido se reduce de 262.144 a 131.072 tokens en la configuración recomendada, lo que limita casos de contexto muy largo.
- El entrenamiento se basó en solo 24 trayectorias de agente más 2.994 muestras de código, un volumen reducido que puede limitar la generalización a dominios distintos de los vistos.
- El despliegue con vLLM exige el parser qwen3_coder; usar otro parser (por ejemplo hermes) rompe el formato de tool calling.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías y la responsabilidad legal por el contenido generado recae en el usuario.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-coder-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo de ablación previo: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v5-all-layers-ns
- Repositorio de investigación del autor: https://github.com/pepebot-space/llm-research (directorio agent-distillation/)
