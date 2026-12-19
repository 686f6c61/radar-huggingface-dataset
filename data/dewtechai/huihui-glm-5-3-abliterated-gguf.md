# DewTechAI/Huihui-GLM-5.3-abliterated-GGUF

## Resumen

Huihui-GLM-5.3-abliterated-GGUF es una variante "abliterated" (sin censura) del modelo zai-org/GLM-5.3, publicada por DewTechAI bajo el prefijo huihui y distribuida en formato GGUF para su uso con llama.cpp. El proceso de ablación se ha realizado directamente sobre los pesos cuantizados en GGUF mediante la herramienta cvector-generator de llama.cpp, sin pasar por Transformers, lo que permite aplicar el parche de ablación sobre cuantizaciones concretas de Unsloth (UD-IQ1_S, UD-IQ1_M, UD-IQ2_M y UD-Q2_K_XL).

El modelo base GLM-5.3 es un modelo de generación de texto de zai-org, de arquitectura Mixture-of-Experts (se infiere por la presencia de capas de expertos ffn_down_exps y ffn_down_shexp en el proceso de ablación), con soporte para inglés y chino. El repositorio no distribuye pesos ya ablacionados, sino parches (patch-Q2-1 y patch-Q2-2) que el usuario debe aplicar sobre los GGUF de Unsloth mediante un script en Python, con control fino sobre qué capas y qué pesos se ablacionan.

Su relevancia radica en que ofrece un mecanismo reproducible y granular para eliminar el filtrado de seguridad del modelo base, con distintos niveles de intensidad de ablación y advertencias, orientado a investigación y entornos controlados. El repositorio ocupa 325,4 GB y la licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (inferida por capas de expertos ffn_down_exps y ffn_down_shexp; no detallada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (valor usado en el ejemplo de llama-cli con -c 262144) |
| Tipos de cuantizacion | GGUF UD-IQ1_S, UD-IQ1_M, UD-IQ2_M, UD-Q2_K_XL (cuantizaciones Unsloth Dynamic) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (parches de ablación en GGUF; pesos base en GGUF de Unsloth) |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-5.3 presenta una arquitectura de tipo Mixture-of-Experts, evidenciada por la estructura de pesos que el proceso de ablación trata de forma diferenciada: attn_output (proyección de salida de atención), ffn_down_shexp (expertos compartidos) y ffn_down_exps (expertos enrutados). El número de capas es de al menos 78, ya que el ejemplo de parcheo usa --start-layer 0 --end-layer 77. No se dispone de datos sobre número de parámetros totales, parámetros activos, tokens de entrenamiento ni composición del dataset.

La innovación técnica principal de esta ficha es el método de ablación: se aplica sobre el modelo GGUF cuantizado usando cvector-generator de llama.cpp, sin Transformers, y se materializa como un parche que el usuario aplica con patch-unsloth-GLM-5.3-all.py. El parche permite elegir el rango de capas (--start-layer, --end-layer) y el nivel de ablación de expertos (--ablate-experts 0, 1 o 2). El parche Q2-1 (6,45 GB) solo ablate attn_output y ffn_down_shexp; el parche Q2-2 (102,23 GB) añade ffn_down_exps, permitiendo el nivel 2 sin advertencias. No se indica si el modelo base ha recibido RLHF, DPO u otras etapas de alineamiento.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y generación de código (capacidades heredadas del modelo base GLM-5.3; no se detallan en la información disponible).
- Contexto largo de hasta 262.144 tokens en inferencia con llama.cpp.
- Ejecución local en GGUF mediante llama.cpp, con cuantizaciones de 1 a 2 bits (UD-IQ1_S, UD-IQ2_M, UD-Q2_K_XL).
- Ablación configurable por capas y por tipo de pesos (atención, expertos compartidos, expertos enrutados).
- Filtrado de seguridad reducido de forma deliberada (uncensored), lo que permite respuestas sin rechazos en temas sensibles.
- No se menciona soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre seguridad y alineamiento: el modelo permite estudiar cómo la ablación de direcciones de rechazo afecta al comportamiento del modelo, comparando niveles de ablación (0, 1, 2) y rangos de capas sobre el mismo modelo base.
- Evaluación de robustez de filtros: útil para probar sistemas de moderación de contenido frente a un modelo deliberadamente sin censura, midiendo la tasa de detección de salidas sensibles.
- Red teaming controlado: permite generar respuestas que un modelo alineado rechazaría, en entornos aislados, para identificar vectores de ataque y mejorar defensas.
- Experimentación con cuantizaciones extremas (1-2 bits): al distribuirse como parche sobre cuantizaciones Unsloth Dynamic, sirve para estudiar la degradación de calidad y la eficacia de la ablación en modelos muy comprimidos.
- Generación de texto en chino e inglés en contexto largo (hasta 262.144 tokens) para tareas de resumen o análisis de documentos extensos en entornos de investigación.
- Reproducibilidad de experimentos: el flujo descargar-parchear-ejecutar con llama.cpp permite replicar exactamente la ablación en distintas máquinas y cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa. El tamaño del repositorio es de 325,4 GB (incluye parches y posiblemente múltiples cuantizaciones). El parche Q2-1 ocupa 6,45 GB y el Q2-2 ocupa 102,23 GB.
- Las cuantizaciones objetivo son UD-IQ1_S, UD-IQ1_M, UD-IQ2_M y UD-Q2_K_XL, pensadas para reducir el espacio en disco y la memoria necesaria frente a pesos en precisión completa.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño de las cuantizaciones de 1-2 bits y el contexto de 262.144 tokens, se requiere hardware con VRAM considerable; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- No se indica si cabe en GPU de consumo; debe comprobarse según la cuantización elegida y la longitud de contexto.
- Opciones de despliegue: llama.cpp (llama-cli con -c 262144), con pesos GGUF. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-GLM-5.3-abliterated-GGUF | no disponible | 262.144 | MIT | GGUF (parche) | Variante abliterated de GLM-5.3, sin censura, distribuida como parche |
| zai-org/GLM-5.3 | no disponible | no disponible | no disponible | no disponible | Modelo base original, con filtrado de seguridad estándar |
| unsloth/GLM-5.3-GGUF | no disponible | no disponible | no disponible | GGUF | Cuantizaciones Unsloth Dynamic del modelo base, sin ablación |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- El filtrado de seguridad está significativamente reducido: puede generar contenido sensible, controvertido o inapropiado.
- No es apto para todas las audiencias: las salidas pueden ser inapropiadas en entornos públicos, para menores o en aplicaciones que exijan alta seguridad.
- Responsabilidad legal y ética del usuario: debe cumplir la legislación local y los estándares éticos; el contenido generado puede conllevar riesgos legales o éticos.
- Uso recomendado para investigación, pruebas o entornos controlados, evitando su uso directo en producción o en aplicaciones comerciales de cara al público.
- Se recomienda monitorización en tiempo real y revisión manual de las salidas.
- No hay garantías de seguridad por defecto: el modelo no ha pasado por optimización de seguridad rigurosa.
- La ablación no es un proceso trivial: requiere ejecutar un script de parcheo con parámetros concretos (capas y expertos), y el resultado depende de la cuantización de entrada.
- Los parches Q2-1 y Q2-2 tienen tamaños muy distintos (6,45 GB frente a 102,23 GB) y soportan niveles de ablación diferentes; elegir mal el parche puede impedir el nivel deseado.
- Idiomas limitados a inglés y chino; no se garantiza un buen rendimiento en castellano.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/DewTechAI/Huihui-GLM-5.3-abliterated-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- GGUF de Unsloth: https://huggingface.co/unsloth/GLM-5.3-GGUF
- Directorio de parches: https://huggingface.co/huihui-ai/Huihui-GLM-5.3-abliterated-GGUF/tree/main/patch-unsloth-Q2
- README de Unsloth (parche): https://huggingface.co/huihui-ai/Huihui-GLM-5.3-abliterated-GGUF/blob/main/patch-unsloth-Q2/README-Unsloth.md
- cvector-generator (llama.cpp): https://github.com/ggml-org/llama.cpp/blob/master/tools/cvector-generator/README.md
- llama.cpp releases: https://github.com/ggml-org/llama.cpp/releases
- Ko-fi del autor: https://ko-fi.com/huihuiai
