# K-Ai-Official/Kanata-S2-8B

## Resumen

Kanata S2-8B es un ajuste fino (fine-tuning) del modelo Qwen3-8B desarrollado por K-Ai (Kortex AI), orientado específicamente a tareas de agente: tool calling, resolución de problemas en varios pasos y generación de código. Se trata del segundo intento de esta familia de modelos agénticos, tras el Kanata S1-3B, y esta vez parte de una base mucho más capaz como es Qwen3-8B en su versión post-entrenada, con el objetivo declarado de cubrir tres idiomas: indonesio, japonés e inglés.

El modelo se entrenó mediante QLoRA (cuantización 4-bit NF4, rango 16) sobre las proyecciones de atención y MLP, y posteriormente se fusionó a 16 bits para su publicación. El conjunto de datos de entrenamiento es deliberadamente pequeño y auditado: 2.400 muestras seleccionadas de fuentes como hermes-function-calling-v1, CodeFeedback, Magicoder, dolly-15k-ja y alpaca-gpt4-indonesian, con un sobremuestreo explícito de indonesio y japonés. El entrenamiento se realizó en una única NVIDIA T4 durante 71 minutos.

La relevancia de este modelo radica en su enfoque honesto y acotado: no pretende ser un modelo de propósito general, sino una herramienta especializada en serialización correcta de llamadas a herramientas (formato nativo de Qwen3/Hermes) y en código, con cobertura multilingüe en tres idiomas. Su licencia Apache 2.0 y su tamaño de 8.190 millones de parámetros lo hacen desplegable en hardware de consumo con cuantización adecuada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B, fine-tuning QLoRA) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (entrenado con 1024 tokens; la base Qwen3-8B soporta contexto mayor, no evaluado) |
| Tipos de cuantizacion | El modelo se publica en 16 bits (fusionado desde QLoRA 4-bit NF4); no se listan cuantizaciones GGUF/AWQ/GPTQ oficiales |
| Idiomas soportados | indonesio (id), japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Kanata S2-8B es un fine-tuning del checkpoint post-entrenado de Qwen3-8B, un transformer decoder-only de 8.190 millones de parámetros. El autor justifica el uso del checkpoint post-entrenado (en lugar de Qwen3-8B-Base) porque los tokens especiales de chat y tool-call de la versión Base no estaban entrenados, y un LoRA sobre atención/MLP no lograba que el modelo emitiera llamadas a herramientas de forma fiable. El método empleado es QLoRA con cuantización 4-bit NF4, rango 16, alpha 32, aplicado a todas las proyecciones de atención y MLP, y posteriormente fusionado a 16 bits para la release. El entrenamiento se realizó en una sola NVIDIA T4 (16 GB) en Google Colab, durante 71,1 minutos y 150 pasos de optimizador, con una sola pasada sobre el subconjunto curado.

El dataset de entrenamiento consta de 2.400 muestras seleccionadas mediante un proceso de auditoría: validación de esquema, re-serialización canónica de tool calls a JSON, eliminación de duplicados exactos y cercanos, y asignación de splits por hash del primer prompt de usuario para evitar fugas (0 solapamientos). Las fuentes incluyen hermes-function-calling-v1 (inglés, ~26%), datos sintéticos generados por K-Ai en indonesio, japonés e inglés (~29% combinado), CodeFeedback-Filtered-Instruction (~15%), Magicoder-OSS-Instruct-75K (~7%), dolly-15k-ja (~11,5%) y alpaca-gpt4-indonesian (~11,5%). No se menciona RLHF ni DPO; el ajuste es supervisado sobre datos curados. La longitud de contexto durante el entrenamiento fue de 1024 tokens, y el autor advierte que el comportamiento en contexto largo no se ha ajustado ni evaluado.

## Capacidades

- Generación de texto conversacional en indonesio, japonés e inglés.
- Tool calling y function calling con el formato nativo de Qwen3/Hermes (etiquetas tool_call), incluyendo selección de herramienta entre distractores, generación de argumentos JSON válidos, solicitud de argumentos requeridos faltantes, respuesta directa cuando no se necesita herramienta, interpretación de resultados de herramientas y recuperación ante errores de herramienta.
- Razonamiento multi-paso orientado a agentes.
- Generación de código (entrenado con CodeFeedback y Magicoder).
- Capacidades multilingües limitadas a los tres idiomas declarados.
- Modo thinking desactivable mediante el parámetro enable_thinking del chat template (según el ejemplo de la model card).
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Agente de atención al cliente en indonesio o japonés: el modelo puede gestionar conversaciones multi-turno y emitir llamadas a herramientas (consultar pedidos, verificar stock) con argumentos JSON válidos, integrándose en un runtime que ejecute las herramientas y devuelva resultados.
- Automatización de flujos de trabajo con APIs: dado que solo genera tool calls y no las ejecuta, encaja como planificador en pipelines donde un orquestador externo interpreta las llamadas y gestiona el estado.
- Asistente de código en producción: entrenado con CodeFeedback y Magicoder, puede generar fragmentos de código y sugerencias en inglés, integrándose en editores o pipelines de CI/CD mediante tool calling para consultar documentación o ejecutar tests.
- Enrutamiento de consultas con selección de herramienta: el entrenamiento explícito en selección entre distractores lo hace adecuado para decidir qué API o función invocar ante una consulta del usuario.
- Soporte multilingüe para mercados del sudeste asiático y Japón: cubre indonesio, japonés e inglés en un mismo modelo, útil para productos con audiencias mixtas en esas regiones.
- Recuperación ante errores de herramientas: puede interpretar respuestas de error de una API y reformular la llamada o pedir aclaración al usuario, adecuado para agentes robustos en entornos con APIs poco fiables.
- Generación de datos sintéticos de tool calling en indonesio y japonés: el propio autor generó datos sintéticos con este enfoque, por lo que el modelo puede emplearse para aumentar datasets de entrenamiento en esos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una "comprobación de regresión en benchmarks públicos" y una suite interna de tool calling, pero no se proporcionan cifras concretas en la información facilitada. El autor indica que la comparación honesta entre el modelo ajustado y la base se discute en la sección de benchmarks de la model card original, cuyos valores no están disponibles aquí.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits (pesos publicados): aproximadamente 16,4 GB, lo que requiere una GPU con al menos 24 GB (RTX 3090/4090, A10, L4) para cargar sin cuantizar.
- Con cuantización a 8 bits: aproximadamente 8-9 GB, cabe en GPUs de 12 GB (RTX 3060 12GB, RTX 4070).
- Con cuantización a 4 bits (si se genera GGUF/AWQ): aproximadamente 5-6 GB, cabe en GPUs de 8 GB (RTX 3070, RTX 4060).
- GPU recomendadas: A100, H100 para despliegue en producción con contexto largo; RTX 4090 para inferencia local en 16 bits; T4 (16 GB) fue suficiente para el entrenamiento QLoRA, por lo que también sirve para inferencia cuantizada.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag text-generation-inference), endpoints compatibles; llama.cpp/Ollama/vLLM requerirían conversión a GGUF u otros formatos no publicados oficialmente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanata S2-8B | 8,19B | no disponible (entrenado a 1024) | Agente + código, id/ja/en | Apache 2.0 | Hugging Face |
| Qwen3-8B (base) | 8,19B | contexto nativo de Qwen3-8B (no detallado aquí) | Propósito general | Apache 2.0 | Hugging Face |
| Kanata S1-3B | ~3B | no disponible | Primer experimento agéntico | no disponible en la informacion | Hugging Face |

La comparación directa con Qwen3-8B es la más relevante, ya que Kanata S2-8B es un fine-tuning del mismo. El autor advierte que no está claro que el ajuste mejore a la base en todos los aspectos, y que S2 no es un modelo de propósito general. Frente a Kanata S1-3B, S2 usa una base más capaz, formato nativo de tool call y un dataset auditado, corrigiendo el problema de validez de formato en japonés que S1 presentaba (0% en la comprobación preliminar del autor).

## Limitaciones y advertencias

- El modelo no es de propósito general; el autor recomienda usar K-Oss-9-Mini para asistencia general.
- El entrenamiento usó solo 1024 tokens de contexto; el comportamiento en contexto largo no se ha ajustado ni evaluado, por lo que no debe asumirse que herede el contexto nativo de Qwen3-8B sin pruebas.
- Dataset de entrenamiento muy pequeño (2.400 muestras), lo que limita la generalización y aumenta el riesgo de sobreajuste a los formatos vistos.
- Riesgo de alucinación inherente a los modelos de 8B, especialmente en tool calling con APIs no vistas durante el entrenamiento.
- Cobertura limitada a indonesio, japonés e inglés; otros idiomas no están soportados de forma fiable.
- El modelo solo genera llamadas a herramientas; no las ejecuta. Un runtime externo debe validar y ejecutar las tool calls, con el riesgo de seguridad que ello implica.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al derivar de Qwen3-8B, puede heredar sesgos de su base y de los datasets empleados (hermes, CodeFeedback, dolly, alpaca).
- Licencia Apache 2.0 permite uso comercial, pero los datasets de origen tienen licencias diversas (cc-by-sa-3.0 en dolly-15k-ja, mit en Magicoder, etc.), lo que conviene revisar para producción.
- El autor reconoce honestamente que la mejora sobre la base no está garantizada y que la evaluación es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/K-Ai-Official/Kanata-S2-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Modelo predecesor: https://huggingface.co/K-Ai-Official/Kanata-S1-3B
- Adaptador LoRA: https://huggingface.co/Keanualfahd/Kanata-S2-8B-LoRA
- Dataset hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Dataset dolly-15k-ja: https://huggingface.co/datasets/kunishou/databricks-dolly-15k-ja
- Dataset alpaca-gpt4-indonesian: https://huggingface.co/datasets/FreedomIntelligence/alpaca-gpt4-indonesian
