# ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo DeepSeek-R1-Distill-Qwen-1.5B, una destilación de DeepSeek-R1 sobre la base Qwen2 de 1.500 millones de parámetros. Lo publica el usuario ggufvault y ofrece los ficheros en formato GGUF con cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, listas para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El objetivo es hacer accesible un modelo de razonamiento con cadena de pensamiento en hardware de consumo, sin necesidad de GPU de datacenter.

El modelo base emplea la arquitectura Qwen2ForCausalLM con 1.777.088.000 parámetros totales y una ventana de contexto máxima de 131.072 tokens. La plantilla de chat es ChatML heredada del modelo original y está preparada para modo razonamiento (etiquetas think). La licencia es MIT, lo que permite uso comercial sin restricciones relevantes.

Su relevancia actual radica en que combina un tamaño muy reducido (1,78B) con capacidades de razonamiento heredadas de DeepSeek-R1 mediante destilación, y se distribuye en cuantizaciones de 4 a 8 bits que caben en GPUs consumer y en CPU con RAM moderada, lo que lo convierte en una opción práctica para prototipado local y despliegue en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticas); iQuants IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | no disponible (el modelo base está orientado a inglés y chino según el dataset de entrenamiento) |
| Licencia | MIT |
| Formato de pesos | GGUF (generado con llama.cpp); repo base en safetensors |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), compatible con `--jinja` |
| Muestreo por defecto | temperature=0.6, top_p=0.95 |
| Tamano del repositorio | 6,2 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2 (Qwen2ForCausalLM) con 1,78B de parámetros densos. Sobre esa base, DeepSeek aplicó destilación a partir de DeepSeek-R1: el modelo aprende a producir cadenas de razonamiento (etiquetas think) antes de la respuesta final, imitando el comportamiento del modelo profesor. El repositorio de ggufvault no entrena el modelo, solo lo convierte a GGUF mediante cuantización estática K-Quant con llama.cpp.

La calibración de las cuantizaciones usa el corpus `bartowski_v6` en su variante "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Esta mezcla estratificada combina chat multi-turno, llamadas a funciones, razonamiento matemático con cadena de pensamiento y fragmentos de código, lo que busca preservar precisión en esas cuatro áreas tras la cuantización. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO en la destilación.

## Capacidades

- Generación de texto conversacional con plantilla ChatML.
- Razonamiento paso a paso mediante cadena de pensamiento (etiquetas think) heredada de DeepSeek-R1.
- Resolución de problemas matemáticos, especialmente aritmética y problemas de competición de nivel medio (el modelo base reporta resultados en GSM8K y MATH-500).
- Generación de código y explicación de fragmentos de código.
- Soporte de conversaciones multi-turno con contexto largo (hasta 131.072 tokens).
- Capacidad multilingüe limitada: el modelo base está orientado a inglés y chino; no hay confirmación de rendimiento sólido en castellano.
- No se documenta soporte nativo de tool calling o function calling en la model card de este repositorio; la calibración incluye datos de tool calling, pero no se especifica una interfaz formal.
- No dispone de capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistente local de razonamiento en portátil: con la cuantización Q4_K_M (en torno a 1 GB de pesos) el modelo puede ejecutarse en CPU o en GPU integrada, ofreciendo respuestas con cadena de pensamiento para consultas técnicas sin conexión a internet.
- Tutor de matemáticas para niveles de secundaria y bachillerato: el modelo genera pasos intermedios antes de la respuesta final, lo que permite mostrar el desarrollo del problema al estudiante; su ventana de 131K tokens permite adjuntar enunciados largos o varios ejercicios en una misma conversación.
- Generación y revisión de código en entornos sin GPU: integrado en editores como Jan o LM Studio, sirve para autocompletar funciones, explicar errores y proponer refactorizaciones en proyectos pequeños donde no se justifica un modelo mayor.
- Prototipado de agentes conversacionales: la plantilla ChatML y el soporte de contexto largo permiten mantener el historial de una conversación extensa en aplicaciones de chat de atención al cliente o asistentes de documentación interna.
- Clasificación y extracción de información con razonamiento previo: en pipelines de procesamiento de documentos, el modelo puede generar una cadena de razonamiento antes de emitir una etiqueta, útil cuando se requiere trazabilidad de la decisión.
- Evaluación comparativa de cuantizaciones: al ofrecer Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo modelo, el repositorio sirve para medir empíricamente la degradación de calidad frente a tamaño en tareas de razonamiento y código.
- Despliegue en el borde (edge): con llama.cpp o Ollama puede embeberse en dispositivos con 4-8 GB de RAM para tareas de resumen, extracción o generación de texto en aplicaciones industriales o de campo sin conectividad.

## Benchmarks y rendimiento

La model card de este repositorio incluye tablas de benchmarks copiadas del modelo base DeepSeek-R1-Distill-Qwen-1.5B, pero la información proporcionada aparece truncada y solo muestra parcialmente la tabla comparativa con modelos como GPT-4o, Claude-3.5-Sonnet, DeepSeek V3, o1-mini y o1-1217. No se han publicado en la información disponible resultados de benchmarks específicos para las cuantizaciones GGUF de este repositorio (no hay mediciones de perplejidad ni de precisión tras cuantización).

Los datos parciales visibles de la tabla del modelo base corresponden a los modelos de referencia (no al 1.5B destilado) y muestran, por ejemplo, AIME 2024 pass@1 de 9,3 para GPT-4o-0513, MATH-500 pass@1 de 74,6 y GPQA Diamond pass@1 de 49,9. No hay cifras atribuibles directamente al DeepSeek-R1-Distill-Qwen-1.5B en el fragmento disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q8_0 en torno a 1,9 GB; Q6_K en torno a 1,5 GB; Q5_K_M en torno a 1,3 GB; Q4_K_M en torno a 1,1 GB. Añadir entre 0,5 y 1 GB adicionales para la caché KV según la longitud de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (RTX 3050, RTX 4060, GTX 1660); en GPUs de datacenter como A100 u H100 el modelo queda infrautilizado y no aporta ventaja.
- Cabe en GPU consumer: sí, en todas las GPU con 4 GB o más; incluso en GPU integradas con memoria compartida usando Q4_K_M.
- Ejecución en CPU: viable con llama.cpp y Ollama; con Q4_K_M se obtienen velocidades interactivas en CPUs modernas de 8 núcleos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también transformers con los pesos originales en safetensors del modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B (GGUF, este repo) | 1,78B | 131.072 | MIT | Hugging Face (GGUF) | Destilado de R1 con cadena de pensamiento |
| DeepSeek-R1-Distill-Qwen-7B | 7B | 131.072 | MIT | Hugging Face | Misma familia, mayor calidad a cambio de más VRAM |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 | Hugging Face | Sin cadena de pensamiento nativa; contexto menor |
| Llama-3.2-1B-Instruct | 1,2B | 131.072 | Llama 3.2 Community | Hugging Face | Licencia con restricciones de uso comercial |

La comparativa se basa en características conocidas de los modelos; no se dispone en la información proporcionada de mediciones comparativas directas entre estas variantes cuantizadas.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de un modelo entrenado principalmente en inglés y chino, puede presentar sesgos culturales y lingüísticos en esas direcciones; el rendimiento en castellano no está documentado.
- Riesgo de alucinación: como todo modelo de 1,78B, la tasa de alucinación es mayor que en modelos de mayor tamaño, especialmente en preguntas factuales y de conocimiento abierto.
- Limitaciones de contexto: aunque la ventana nominal es de 131.072 tokens, el modelo base no garantiza recuperación fiable de información en posiciones muy lejanas; el uso real recomendado suele ser inferior.
- Restricciones de licencia: la licencia MIT permite uso comercial sin restricciones, pero conviene verificar la licencia del modelo base (también MIT según la model card).
- Caveats para producción: las cuantizaciones Q4_K_M y Q5_K_M introducen degradación medible en tareas de razonamiento matemático y código; para producción con requisitos de precisión se recomienda Q8_0 o el modelo base en safetensors.
- El repositorio no documenta evaluación de las cuantizaciones ni métricas de perplejidad, por lo que la calidad tras cuantización no está verificada de forma pública.
- No se documenta soporte formal de tool calling ni de agentes multi-paso; la calibración incluye datos de tool calling, pero no hay garantía de interfaz estable.
- El modelo genera cadenas de razonamiento largas (etiquetas think) que incrementan el consumo de tokens y la latencia; en aplicaciones con presupuesto de tokens ajustado debe considerarse desactivar o limitar el modo razonamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Repositorio de iQuants (separado): https://huggingface.co/ggufvault/DeepSeek-R1-Distill-Qwen-1.5B-i1-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
