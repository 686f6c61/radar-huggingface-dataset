# jrvr16f84/onb-cad-copilot-qwen2.5-1.5b-instruct

## Resumen

El modelo `jrvr16f84/onb-cad-copilot-qwen2.5-1.5b-instruct` es un ajuste fino (fine-tune) derivado de Qwen2.5-1.5B-Instruct, publicado por el usuario jrvr16f84 en Hugging Face. Por su nombre, el ajuste está orientado a un asistente ("copilot") para tareas de diseño asistido por ordenador (CAD), aunque la model card no documenta el procedimiento de entrenamiento ni el conjunto de datos empleado.

Se trata de un modelo pequeño (1.500 millones de parámetros) con licencia Apache 2.0, lo que facilita su uso comercial y su despliegue en hardware modesto. La relevancia de este tipo de modelos radica en su capacidad para ejecutarse en GPUs de consumo o incluso en CPU con cuantización, permitiendo integrar asistentes especializados en flujos de trabajo locales sin depender de servicios en la nube.

La información disponible es muy limitada: la model card solo contiene la etiqueta de licencia, sin descripción de arquitectura, datos de entrenamiento, benchmarks ni instrucciones de uso. La ficha se completa con los datos conocidos del modelo base Qwen2.5-1.5B-Instruct y se marca explícitamente como "no disponible" todo lo que no consta en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct; no documentada en la model card) |
| Parametros totales | 1.500 millones (1.5B, según el nombre del modelo y el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (el modelo base admite cuantizaciones GGUF, AWQ, GPTQ en el ecosistema) |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 soporta más de 29 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se especifica en la model card; presumiblemente safetensors) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura ni el proceso de entrenamiento del ajuste. Por el identificador del repositorio, el modelo deriva de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros desarrollado por Alibaba Cloud. El modelo base fue preentrenado con aproximadamente 18 billones de tokens y posteriormente ajustado con instrucciones y preferencias humanas (RLHF/DPO, según la documentación pública de Qwen2.5).

El nombre del repositorio ("onb-cad-copilot") sugiere un ajuste orientado a asistencia en CAD, pero no se proporciona información sobre el conjunto de datos, el número de pasos de entrenamiento, la técnica utilizada (LoRA, QLoRA, full fine-tuning) ni si se aplicó RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del ajuste.

## Capacidades

- Generación de texto e instrucciones en el marco del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y resolución de problemas de complejidad moderada, limitado por el tamaño de 1.5B parámetros.
- Generación de código y matemáticas a nivel básico-intermedio (heredado del modelo base).
- Soporte de tool calling / function calling (heredado del modelo base Qwen2.5).
- Capacidad multilingüe heredada del modelo base (más de 29 idiomas según Qwen2.5).
- Especialización presumible en tareas de CAD según el nombre del repositorio, aunque no documentada.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistencia a la programación de macros CAD: el modelo puede generar fragmentos de código (AutoLISP, Python para FreeCAD, scripts para AutoCAD) a partir de descripciones en lenguaje natural, aprovechando su herencia de Qwen2.5 en generación de código.
- Documentación técnica de piezas y planos: generación de descripciones, fichas técnicas y resúmenes de especificaciones a partir de datos estructurados, con un coste computacional bajo.
- Chatbot de soporte para usuarios de software CAD: atención en conversaciones multi-turno sobre comandos, atajos y flujos de trabajo, desplegable en local con cuantización.
- Automatización de pipelines de validación: integración vía tool calling para invocar funciones que comprueben parámetros de diseño o generen informes.
- Prototipado rápido en entornos con recursos limitados: ejecución en GPU de consumo o CPU para pruebas de concepto de asistentes especializados antes de escalar a modelos mayores.
- Generación de consultas y expresiones para bases de datos de componentes: conversión de peticiones en lenguaje natural a consultas estructuradas o filtros de catálogo.
- Educación y formación: asistente local para explicar conceptos de CAD y resolver dudas de estudiantes sin conexión a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en FP16/BF16 para 1.5B parámetros; alrededor de 1-2 GB con cuantización de 4 bits (GGUF Q4).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4090, A100, H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 4 GB o más de VRAM; también es viable en CPU con cuantización.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers de Hugging Face (si los pesos están en formato compatible; no se especifica en la model card).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jrvr16f84/onb-cad-copilot-qwen2.5-1.5b-instruct | 1.5B | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Llama 3.2 1B Instruct | 1.2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| Gemma 2 2B Instruct | 2.6B | 8.192 tokens | Gemma License | Hugging Face |

El modelo comparado más directo es Qwen2.5-1.5B-Instruct, del que deriva; la diferencia principal es el ajuste específico para CAD, no documentado. Frente a Llama 3.2 1B y Gemma 2 2B, el modelo base Qwen2.5-1.5B-Instruct ofrece licencia Apache 2.0 más permisiva y soporte multilingüe amplio, aunque con contexto menor que Llama 3.2.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; hereda los sesgos del modelo base Qwen2.5-1.5B-Instruct.
- Riesgo de alucinación: elevado en un modelo de 1.5B parámetros, especialmente en dominios técnicos especializados como CAD si el ajuste no está bien documentado.
- Limitaciones de contexto o idioma: no documentadas en la model card; el contexto efectivo depende del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales.
- Caveats para producción: la model card no incluye instrucciones de uso, plantilla de prompt ni datos de evaluación; el modelo tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad. Se recomienda evaluar exhaustivamente antes de usarlo en producción y verificar la integridad de los pesos.
- El nombre del repositorio sugiere especialización en CAD, pero no hay evidencia documentada de que el ajuste funcione mejor que el modelo base en esa tarea.

## Enlaces

- Hugging Face: https://huggingface.co/jrvr16f84/onb-cad-copilot-qwen2.5-1.5b-instruct
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio Qwen2.5: https://github.com/QwenLM/Qwen2.5
