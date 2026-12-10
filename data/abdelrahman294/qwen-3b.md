# abdelrahman294/Qwen-3B

## Resumen

Qwen-3B es un ajuste fino (fine-tune) del modelo Qwen2.5-3B-Instruct de Alibaba Cloud, publicado por el usuario abdelrahman294 en Hugging Face. Se trata de un modelo causal de lenguaje de 3.085.938.688 parámetros (3,09B), derivado directamente del checkpoint instructivo oficial de Qwen, con arquitectura transformer densa que incorpora RoPE, SwiGLU, RMSNorm, atención con sesgo QKV y embeddings de palabras atados. El repositorio no documenta qué tipo de ajuste se ha aplicado sobre el modelo base ni aporta datos propios de entrenamiento.

El modelo hereda las capacidades del Qwen2.5-3B-Instruct original: ventana de contexto de 32.768 tokens, generación de hasta 8.192 tokens, soporte declarado de más de 29 idiomas y mejoras en código, matemáticas, seguimiento de instrucciones y generación de JSON estructurado. Sin embargo, la model card del repositorio es prácticamente una copia de la del modelo base, por lo que no hay evidencia publicada de que el ajuste fino aporte mejoras medibles ni de qué datos se usaron.

Es relevante ahora por su tamaño compacto (3B), que permite desplegarlo en GPUs de consumo con cuantización, y por su compatibilidad con el ecosistema transformers y text-generation-inference. No obstante, al tener 0 descargas y 0 likes en el momento de la consulta y carecer de benchmarks propios, debe tratarse como un experimento de la comunidad y no como un modelo validado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con RoPE, SwiGLU, RMSNorm, atención QKV con sesgo y embeddings atados (GQA: 16 cabezas Q, 2 KV) |
| Parametros totales | 3.085.938.688 (3,09B); 2,77B sin embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens; generación de hasta 8.192 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada (el modelo base admite cuantizaciones estándar GGUF/AWQ/GPTQ en el ecosistema, pero no se documentan en este repo) |
| Idiomas soportados | La model card declara más de 29 idiomas (chino, inglés, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, vietnamita, tailandés, árabe, etc.); el tag del repo solo indica `en` |
| Licencia | qwen-research (etiquetada como `other` en la model card) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 36 capas con 3,09B de parámetros totales (2,77B excluyendo embeddings). Emplea Grouped Query Attention con 16 cabezas de consulta y 2 de clave-valor, RoPE para codificación posicional, activación SwiGLU, normalización RMSNorm y embeddings de palabras atados. El contexto nativo es de 32.768 tokens con capacidad de generar hasta 8.192 tokens.

La información disponible no detalla el proceso de ajuste fino aplicado por abdelrahman294: no se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otra técnica de alineación adicional sobre el modelo base. El modelo base Qwen2.5-3B-Instruct sí fue entrenado por Alibaba con preentrenamiento y post-entrenamiento, e incorpora modelos expertos especializados en código y matemáticas según la model card heredada, pero esos detalles corresponden al modelo original y no al ajuste publicado en este repositorio.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat (`apply_chat_template`).
- Razonamiento, código y matemáticas heredados del Qwen2.5-3B-Instruct original.
- Generación de textos largos (más de 8K tokens) y comprensión de datos estructurados como tablas.
- Generación de salidas estructuradas, especialmente JSON.
- Mayor robustez frente a diversidad de system prompts, útil para role-play y condicionamiento de chatbots.
- Capacidades multilingües declaradas para más de 29 idiomas, aunque el tag del repositorio solo marca inglés.
- Soporte de tool calling / function calling: no documentado explícitamente en este repositorio.
- Soporte de agentes y razonamiento multi-paso: no documentado en este repositorio.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistente conversacional ligero: puede gestionar diálogos multi-turno con hasta 32.768 tokens de contexto, adecuado para chatbots de soporte en entornos con recursos limitados.
- Generación de JSON estructurado: útil para extracción de datos, rellenado de formularios o integración con APIs que requieran salidas parseables.
- Prototipado rápido de aplicaciones de IA: su tamaño de 3B permite iterar en una sola GPU de consumo con cuantización, reduciendo costes de experimentación.
- Resumen y procesamiento de documentos largos: la ventana de 32K tokens permite condensar informes, actas o artículos sin truncar en exceso.
- Generación de código asistida en local: hereda las mejoras en programación del Qwen2.5 original, útil para autocompletado o explicación de fragmentos en entornos de desarrollo con privacidad.
- Traducción y asistencia multilingüe: la model card declara soporte de más de 29 idiomas, aunque conviene validar el rendimiento real en cada idioma antes de usarlo en producción.
- Fines educativos y de investigación: sirve como base para estudiar técnicas de ajuste fino sobre modelos pequeños, dado que el checkpoint base es público.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog de Qwen2.5 para los resultados del modelo base, pero no aporta métricas propias del ajuste fino publicado en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 8-10 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 3,5-4 GB; en 4 bits: en torno a 2-2,5 GB (estimaciones para el tamaño de 3B, no confirmadas en el repositorio).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para uso en FP16 con holgura.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 8/4 bits; en FP16 requiere al menos 8 GB y preferiblemente 12 GB.
- Opciones de despliegue: transformers (recomendado por el autor), text-generation-inference (tag `text-generation-inference`), y previsiblemente llama.cpp, Ollama o vLLM mediante conversión, aunque no se documentan en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada. La model card remite a la página de benchmarks de velocidad de Qwen para el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen-3B (este repo) | 3,09B | 32.768 | qwen-research | Hugging Face, 0 descargas | Ajuste fino de la comunidad sin benchmarks propios |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | qwen-research | Hugging Face, oficial | Modelo base con benchmarks publicados por Alibaba |
| Llama 3.2 3B Instruct | 3,21B | 128.000 | Llama 3.2 Community License | Hugging Face, oficial | Mayor contexto, licencia con restricciones de uso |
| Phi-3.5-mini | 3,8B | 128.000 | MIT | Hugging Face, oficial | Licencia permisiva, orientado a razonamiento |

No se dispone de datos de rendimiento del ajuste fino para comparar métricas con estas alternativas.

## Limitaciones y advertencias

- La model card del repositorio replica la del modelo base y no documenta el proceso de ajuste fino, los datos utilizados ni las mejoras esperadas; no hay evidencia de que el fine-tune aporte valor sobre Qwen2.5-3B-Instruct.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Riesgo de alucinación inherente a los modelos de 3B, especialmente en tareas de conocimiento factual y razonamiento complejo.
- El tag del repositorio solo declara inglés, aunque la model card heredada menciona más de 29 idiomas; el rendimiento multilingüe real no está verificado para este ajuste.
- Licencia qwen-research: restringe el uso comercial en determinados supuestos; es imprescindible revisar los términos del modelo base antes de un despliegue en producción.
- No se documentan capacidades de tool calling ni de agentes para este ajuste concreto.
- Al ser un fine-tune no auditado, puede haber degradado capacidades del modelo base (olvido catastrófico) o introducido sesgos de los datos de ajuste no declarados.
- No se han publicado benchmarks propios; cualquier decisión de producción debería basarse en una evaluación independiente sobre el caso de uso concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abdelrahman294/Qwen-3B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Modelo base instructivo: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks de velocidad de Qwen: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Paper Qwen2: https://arxiv.org/abs/2407.10671
