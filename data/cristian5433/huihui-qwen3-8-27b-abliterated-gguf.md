# cristian5433/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una recopilación de cuantizaciones GGUF de un derivado "abliterated" (sin mecanismos de rechazo) del modelo Qwen/Qwen3.8-27B, publicado por el usuario cristian5433 en Hugging Face y atribuido en la model card a huihui-ai. El pipeline declarado es image-text-to-text, lo que indica que el modelo base es multimodal (texto e imagen), y la licencia declarada es Apache 2.0. El repositorio ocupa 865,3 GB e incluye múltiples series de cuantizaciones derivadas de distintos modelos intermedios (Unsloth, GSQ-RCO, Ternary-Bonsai, Swift, Underdog-Saluki), además de un parche que añade 27 pesos nuevos para compatibilidad con las cuantizaciones de unsloth/Qwen3.8-27B-GGUF.

El interés técnico principal radica en la técnica de abliteración: se eliminan direcciones de activación asociadas a los rechazos del modelo mediante un script de código abierto (remove-refusals-with-transformers), sin emplear TransformerLens. En las versiones más recientes solo se abliteran las capas 17-52 o 22-52 (indexación base 0), dejando intactas las primeras capas, el módulo MTP y la parte visual, con el objetivo de preservar el rendimiento original. La model card menciona además arquitectura de atención híbrida, decodificación especulativa (MTP) y kernels ternarios propios.

El modelo está pensado para despliegue local con llama.cpp/llama-server, con soporte declarado de CUDA y Metal, y con ejemplos de ejecución en BF16 con contexto de 1M tokens mediante escalado YaRN sobre una ventana original de 262.144 tokens. No hay descargas ni likes registrados en el momento de la consulta, y no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (según tags: hybrid-attention) y módulo MTP; multimodal image-text-to-text |
| Parametros totales | 27B (según nombre del modelo y base Qwen/Qwen3.8-27B; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; ampliable a 1.048.576 con YaRN (rope-scale 4) según el ejemplo de la model card |
| Tipos de cuantizacion | BF16, Q8_0, Q8_0_L, Q6_K, Q6_K_L, Q5_K, Q5_K_L, Q4_K, Q4_K_L, Q3_K, Q3_K_L, Q2_K, Q2_K_L, UD-IQ1_S y variantes UD de Unsloth, GSQ-RCO, Ternary (PTQ1 convertido a Q2_K/Q3_K), Swift y Underdog-Saluki |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero mmproj separado para la parte visual) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer multimodal de 27B parámetros con atención híbrida y un módulo MTP (multi-token prediction), presumiblemente empleado para decodificación especulativa. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información corresponde al modelo original de Qwen y no se reproduce aquí. Los tags indican soporte de visión (image-text-to-text) con un proyector multimodal separado (mmproj-model-bf16.gguf).

La modificación principal es la abliteración: en lugar de reentrenar, se identifican y sustraen direcciones de activación responsables de los rechazos. Las versiones iniciales abliteraban todas las capas, pero las actualizaciones 4 a 8 restringen la intervención a las capas 17-52 o 22-52 (base 0), dejando sin tocar las primeras capas, el módulo MTP y la torre visual. Además, para las cuantizaciones inferiores a Q8_0 se reconvirtieron a Q8_0 los tensores objetivo de la abliteración (token_embd, output, ffn_down, ssm_out, attn_output), lo que explica la nomenclatura _L y que algunos ficheros Q2_K_L pesen más que Q3_K o Q4_K. El parche patch-all-5 añade 27 pesos nuevos para poder aplicar la abliteración sobre cualquier cuantización de unsloth/Qwen3.8-27B-GGUF entre UD-IQ1_S y BF16.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 1M tokens con YaRN).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con proyector multimodal en fichero mmproj.
- Razonamiento y matemáticas heredados del modelo base Qwen3.8-27B (sin métricas publicadas en esta ficha).
- Generación de código y soporte de conversación con plantilla Jinja (--jinja en llama-server).
- Decodificación especulativa mediante el módulo MTP del modelo base.
- Comportamiento sin rechazos (uncensored) por la abliteración aplicada.
- Soporte de tool calling y agentes: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponibles (los idiomas del repo no están declarados).

## Casos de uso

- Despliegue local en estación de trabajo con dos GPU de 48 GB: el ejemplo de la model card ejecuta la versión BF16 con llama-server en 2× RTX 6000 Pro, con --mmproj para entrada de imagen y contexto de 1M tokens mediante YaRN, adecuado para análisis de documentos largos o conversaciones extensas.
- Investigación sobre seguridad y alineación: el modelo permite estudiar cómo la abliteración selectiva por capas (17-52 o 22-52) afecta a la tasa de rechazos frente a la retención de capacidades, comparando las distintas series publicadas (UD, GSQ-RCO, Ternary, Swift, Underdog-Saluki).
- Evaluación de cuantizaciones extremas: las variantes UD-IQ1_S, Q2_K_L y Ternary permiten medir la degradación de calidad en dispositivos con poca memoria, con la advertencia de que las ternarias requieren el fork PrismML-Eng/llama.cpp.
- Procesamiento de imágenes en local: al incluir mmproj, puede usarse para descripción de imágenes, extracción de texto de capturas o preguntas visuales sin depender de una API externa.
- Generación de código en entornos aislados: la ventana de contexto ampliada y el soporte de plantilla Jinja permiten integrarlo en asistentes de programación locales mediante llama.cpp.
- Prototipado de agentes conversacionales sin restricciones de contenido: útil para pruebas internas de robustez frente a prompts adversarios, siempre que se asuma el riesgo de salidas no filtradas.
- Validación de pipelines de cuantización: el parche patch-unsloth permite aplicar la abliteración sobre cuantizaciones ya existentes de Unsloth, lo que sirve para comparar calidad entre cuantizaciones sin duplicar almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de comparación con el modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo de 27B en BF16 requiere del orden de 54 GB solo para pesos, lo que encaja con el ejemplo de 2× RTX 6000 Pro (48 GB cada una) de la model card. Las cuantizaciones Q4_K rondarían los 15-16 GB y las Q2_K/IQ1_S por debajo de 10 GB, aunque estos valores no están confirmados en la documentación.
- GPU recomendadas: según el ejemplo del autor, 2× RTX 6000 Pro para BF16 con 1M de contexto. Para cuantizaciones bajas, GPU consumer con 16-24 GB (RTX 4090, RTX 3090) serían suficientes en principio, sin datos verificados.
- Cabe en GPU consumer: probablemente en cuantizaciones Q4_K o inferiores, no confirmado.
- Opciones de despliegue: llama.cpp / llama-server (ejemplo oficial con -ngl 99, -fa on, --rope-scaling yarn, --cache-type-k/v bf16, --jinja); el tag llama-cpp y los backends cuda y metal están declarados. Las variantes Ternary requieren el fork PrismML-Eng/llama.cpp y no funcionan con llama.cpp estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-GGUF (este) | 27B | 262K nativos, 1M con YaRN | Apache 2.0 | GGUF + mmproj | Abliterado, multimodal, múltiples series de cuantización |
| Qwen/Qwen3.8-27B | 27B | No disponible en la información | No disponible | No disponible | Modelo base original, con rechazos intactos |
| unsloth/Qwen3.8-27B-GGUF | 27B | No disponible | No disponible | GGUF (UD-IQ1_S a BF16) | Cuantizaciones dinámicas de Unsloth; compatible con el parche patch-unsloth |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B | No disponible | No disponible | GGUF ternario | Requiere fork PrismML-Eng/llama.cpp |

## Limitaciones y advertencias

- La abliteración es un método tosco y de prueba de concepto según el propio autor; puede degradar la coherencia, el razonamiento y la adherencia a instrucciones respecto al modelo base.
- Al eliminar los rechazos, el modelo puede generar contenido dañino, ilegal o sesgado sin filtros; no es apto para producción orientada al público sin moderación externa.
- Las series Swift, Underdog-Saluki, Ternary y GSQ-RCO solo abliteran las capas 22-52 y son experimentales ("test/validation"), con posibles avisos de descargo en las respuestas.
- Las cuantizaciones _L no son estándar: algunos tensores se reconvirtieron a Q8_0 o BF16, por lo que el tamaño de fichero no sigue la progresión habitual y Q2_K_L puede pesar más que Q3_K.
- Las variantes ternarias no se ejecutan en llama.cpp estándar; requieren el fork PrismML-Eng/llama.cpp.
- El contexto de 1M tokens depende de YaRN con rope-scale 4 y de flags específicos de llama-server; sin ellos el límite efectivo es 262.144 tokens.
- No hay información sobre idiomas soportados ni sobre sesgos específicos del modelo abliterado.
- El repositorio no tiene descargas ni likes, y el recuento de parámetros no está verificado; la calidad de las cuantizaciones extremas (IQ1_S, Q2_K) no está medida.
- Licencia Apache 2.0 declarada, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cristian5433/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Script de abliteración: https://github.com/Sumandora/remove-refusals-with-transformers
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Ternary-Bonsai-2: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork de llama.cpp para kernels ternarios: https://github.com/PrismML-Eng/llama.cpp
- Swift-1.5: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Underdog-Saluki: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
- Instrucciones del parche: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF/tree/main/patch-unsloth
