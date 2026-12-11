# chen2ban/Qwen4-35B-A3B-abliterated-Strata

## Resumen

Qwen4-35B-A3B-abliterated-Strata es una derivación "abliterated" (sin censura) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario chen2ban (con referencias cruzadas al espacio SC117) bajo licencia Apache 2.0. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35B parámetros totales, 3B activos por token, capacidades de visión, multi-token prediction (MTP) y ventana de contexto larga. Sobre esa base se aplica una modificación de pesos orientada a eliminar el comportamiento de rechazo, siguiendo una receta denominada "P3" y un formato propietario de cuantización llamado Strata v1.2.

La particularidad técnica del artefacto es que no se trata de un merge ni de un fine-tuning, sino de un "tensor-transplant": solo se modifican 52 tensores densos (writers) y 6.656 bloques `down_proj` de expertos enrutados en las capas L8–L33, mientras que el resto del tronco (842 de 894 tensores), los 3.584 expertos no objetivo y los ficheros complementarios permanecen idénticos byte a byte al modelo oficial. Los pesos se re-codifican en bloques nativos FWHT-128 (S8_K, S6_K, S5_K, S4_K, S2_E8P, S1.5) con escalas de suavizado WSP por experto.

Es relevante ahora porque combina tres tendencias del ecosistema open source: modelos MoE con contexto muy largo (hasta 1M según la model card), variantes sin censura para red-teaming, y formatos de cuantización emergentes que compiten con GGUF. La model card advierte, sin embargo, de que el formato nativo `.strata` presenta un prefill notablemente más lento que GGUF en algunas plataformas, por lo que el autor recomienda su release paralela en Unsloth Dynamic GGUF para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision, MTP y mecanismo "Loop"; formato de pesos Strata v1.2 |
| Parametros totales | 35B (según model card); 20.480.395.008 en safetensors del repo; 20,5B adicionales en PLE n-gram por capa |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 1M tokens (según la model card; no verificado de forma independiente) |
| Tipos de cuantizacion | Strata nativo: S8_K, S6_K, S5_K, S4_K, S2_E8P, S1.5; release paralela UD-GGUF con 8 niveles (UD-IQ2_XS a UD-Q8_K_XL); GSQ-RCO GGUF (IQ3_XXS, IQ2_S) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Strata nativo (.strata); releases complementarias en GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos, al que se añaden módulos de visión (pipeline image-text-to-text), multi-token prediction (MTP) y un componente denominado "Loop". La model card menciona además 20,5B parámetros en un módulo PLE (probablemente "per-layer embeddings" o n-gram embeddings por capa) que no se contabilizan en el total safetensors del repo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La intervención de abliteration se aplica en dos bloques concretos: 52 tensores densos (writers) y 6.656 bloques `down_proj` de expertos enrutados en las capas L8–L33. El proceso parte de BF16 sin pérdida, aplica la receta bloqueada "P3" y re-codifica los pesos en bloques nativos FWHT-128 con escalas de suavizado WSP por experto preservadas byte a byte. El resto del modelo queda intacto, lo que en teoría minimiza la degradación de capacidades frente a un abliteration completo. No se especifican en la información disponible los detalles del dataset de calibración ni el método exacto de cálculo de la dirección de rechazo.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento (thinking) según los tags del modelo.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con soporte de visión.
- Generación de código y matemáticas (capacidades heredadas del modelo base Qwen4).
- Multi-token prediction (MTP), que permite decodificación especulativa interna.
- Contexto largo de hasta 1M tokens según la model card.
- Comportamiento sin censura ("uncensored"/"abliterated"), orientado a red-teaming y escenarios de investigación.
- Soporte multilingüe limitado a inglés y chino.
- No se confirma en la información disponible soporte explícito de tool calling o function calling, aunque es probable que lo herede del base.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo permite generar respuestas que el base rechazaría, útil para construir suites de pruebas adversarias y medir la robustez de filtros y clasificadores.
- Investigación sobre alineación y abliteration: sirve para estudiar qué capacidades se degradan al eliminar la dirección de rechazo, comparando sus salidas con las del Qwen4-35B-A3B original en tareas controladas.
- Análisis de documentos largos con imágenes: gracias al contexto de hasta 1M tokens y al pipeline image-text-to-text, puede procesar informes extensos con figuras y tablas en una sola pasada.
- Generación de código en pipelines internos: el tamaño activo de 3B y el soporte MTP permiten un throughput razonable en GPUs de gama alta para autocompletado y revisión de código.
- Investigación en chino e inglés: el soporte bilingüe encaja en proyectos de NLP comparado o en la construcción de datasets paralelos.
- Experimentación con formatos de cuantización: el repo sirve como banco de pruebas para comparar el rendimiento del formato Strata nativo frente a GGUF en distintas plataformas.
- Prototipado de asistentes multimodales sin restricciones de contenido para entornos de investigación cerrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparaciones numéricas con el modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un MoE de 35B totales requiere al menos ~20 GB en cuantización de 4 bits para los pesos, más overhead de contexto KV; los niveles GSQ-RCO IQ3_XXS e IQ2_S se anuncian para 12–16 GB de VRAM.
- GPU recomendadas: no especificadas. Por tamaño, cabría esperar A100/H100 para BF16 y RTX 4090/5090 para cuantizaciones de 4 bits, pero no se confirma en la información disponible.
- Cabe en GPU de consumo: probablemente en modelos con 16–24 GB usando las cuantizaciones IQ2_S/IQ3_XXS o UD de baja precisión, según la propia model card.
- Opciones de despliegue: llama.cpp y modo GGUF de Strata (recomendados por el autor por el prefill más rápido); el formato nativo `.strata` tiene limitaciones de motor en algunas plataformas. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. La model card advierte de un prefill notablemente más lento en `.strata` nativo frente a GGUF.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Strata | 35B | 3B | 1M (según card) | Apache 2.0 | Strata, GGUF | Variante sin censura, visión, MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | 1M (según card) | Apache 2.0 | safetensors | Modelo oficial con alineación |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B | 3B | 1M | Apache 2.0 | GGUF (8 niveles) | Misma receta P3, recomendada para producción |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B | 3B | 1M | Apache 2.0 | GGUF (IQ3_XXS, IQ2_S) | Orientada a 12–16 GB VRAM |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated": elimina deliberadamente el comportamiento de rechazo, por lo que puede generar contenido dañino, ilegal o sesgado. No apto para despliegue público sin filtros externos.
- Riesgo elevado de alucinación y de respuestas plausibles pero incorrectas, especialmente en modo razonamiento largo.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- El formato nativo `.strata` presenta prefill más lento y limitaciones de motor en algunas plataformas; el autor recomienda GGUF para producción.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante sin censura puede acarrear riesgos legales y reputacionales según la jurisdicción.
- La cifra de 35B totales de la model card no coincide con los 20,48B de safetensors del repo; conviene verificar el inventario real de pesos antes de planificar el despliegue.
- No hay benchmarks publicados que permitan cuantificar la degradación de capacidades respecto al modelo base.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chen2ban/Qwen4-35B-A3B-abliterated-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo intermedio Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Release UD-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Release GSQ-RCO-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Release Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata/blob/main/README.zh-CN.md
