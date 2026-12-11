# eppingt/Valrico-26B-v1.0-GGUF

## Resumen

Valrico-26B-v1.0-GGUF es la colección de cuantizaciones en formato GGUF del modelo Valrico-26B-v1.0, publicado por Timothy Epping (usuario `eppingt`). Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 25.233.142.046 parámetros totales y aproximadamente 4.000 millones de parámetros activos por token, derivado de `google/gemma-4-26B-A4B-it`. La ficha que nos ocupa es el repositorio de cuantizaciones, no el modelo base en precisión completa, que se distribuye por separado.

El repositorio resuelve el problema práctico de ejecutar un modelo MoE multimodal de 26B en hardware de consumo y en servidores sin GPU de gran capacidad, ofreciendo cuantizaciones calibradas con importance matrix (imatrix) en varios niveles de precisión, desde IQ4_XS (13,92 GB) hasta Q8_0 (26,86 GB). Incluye además un proyector multimodal independiente en F16 para entrada de imágenes.

Es relevante porque combina tres características poco frecuentes en un mismo paquete: arquitectura MoE con solo 4B activos (coste de cómputo bajo por token), soporte de visión mediante `mmproj` y licencia Apache-2.0, lo que facilita su uso comercial. El modelo está etiquetado únicamente para inglés y su fecha de creación en el repositorio es de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), base `google/gemma-4-26B-A4B-it` |
| Parametros totales | 25.233.142.046 (≈25,2B) |
| Parametros activos | ≈4B por token |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de `llama.cpp` usan `-c 16384`) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector multimodal en F16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts derivada de Gemma 4 (variante A4B, es decir, 26B totales con 4B activos), con un router que selecciona un subconjunto de expertos por token. Esta configuración reduce el coste computacional por token en comparación con un modelo denso del mismo tamaño, manteniendo una capacidad de representación equiparable a la de un modelo de 26B. El modelo base incorpora un proyector multimodal que permite procesar imágenes junto con texto.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO, ya que la model card del repositorio GGUF no los documenta. Las cuantizaciones IQ4_XS, Q4_K_M, Q5_K_M y Q6_K se han calibrado con una importance matrix multidominio que cubre texto, matemáticas, código y turnos de decisión estructurada, lo que mejora la fidelidad respecto a cuantizaciones estándar en esos dominios. La cuantización Q8_0 se ofrece sin compresión imatrix como referencia de alta fidelidad.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas, con calibración imatrix específica para dominios de matemáticas y código.
- Generación de código y turnos de decisión estructurada (structured-decision turns).
- Procesamiento multimodal de imágenes mediante el proyector `mmproj-Valrico-26B-v1.0-F16.gguf`.
- Modo de razonamiento conmutable (thinking toggle) heredado de Gemma 4, gestionable desde LM Studio.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede mantener diálogos multi-turno en un equipo de sobremesa con GPU de consumo usando la cuantización Q4_K_M (16,80 GB), gracias a que solo activa 4B parámetros por token.
- Análisis de documentos con imágenes: combinando cualquier cuantización con el proyector `mmproj` F16, se pueden procesar capturas, diagramas o documentos escaneados junto con preguntas en texto.
- Generación de código asistida en estación de trabajo: la calibración imatrix incluye código, lo que permite usar Q5_K_M o Q6_K para tareas de autocompletado y refactorización con mayor fidelidad.
- Razonamiento matemático y resolución de problemas: la calibración imatrix cubre matemáticas, lo que hace adecuado el modelo para tutoría o verificación de cálculos en entornos sin conexión.
- Despliegue en servidores sin GPU de gran capacidad: con Q4_K_M o IQ4_XS cabe en GPUs de 16-24 GB o incluso en configuraciones con offload parcial a CPU mediante `llama.cpp`.
- Prototipado rápido con LM Studio u Ollama: el repositorio ofrece comandos directos (`lms get`, `ollama run hf.co/...`) para probar el modelo sin gestionar pesos manualmente.
- Clasificación y extracción de decisiones estructuradas: los turnos de decisión estructurada incluidos en la calibración imatrix sugieren uso en pipelines de extracción de información y enrutamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF remite a los benchmarks públicos "Decision Index" del modelo base `eppingt/Valrico-26B-v1.0`, pero no incluye cifras en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos, sin contar caché KV):
  - IQ4_XS: 13,92 GB.
  - Q4_K_M: 16,80 GB.
  - Q5_K_M: 19,13 GB.
  - Q6_K: 22,64 GB.
  - Q8_0: 26,86 GB.
  - Proyector multimodal F16: 1,19 GB adicionales si se usa visión.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para Q4_K_M; A100 o H100 para Q6_K y Q8_0 con contexto largo. Para IQ4_XS, GPUs de 16 GB como RTX 4080 o RTX 4060 Ti 16 GB.
- Cabe en GPU de consumo: sí, IQ4_XS y Q4_K_M en GPUs de 16-24 GB; Q5_K_M y Q6_K en GPUs de 24 GB con contexto moderado.
- Opciones de despliegue: `llama.cpp` (`llama-server`, `llama-cli`), LM Studio, Ollama (con limitaciones para visión), y `vLLM`/`transformers` con el modelo base en BF16.
- Latencia y throughput: no disponible en la información proporcionada. Los ejemplos de `llama.cpp` usan `-fa on` (flash attention) y caché KV cuantizada en q8_0 con contexto de 16384 tokens.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Valrico-26B-v1.0 (este) | 25,2B | ≈4B | no disponible | Apache-2.0 | GGUF, safetensors |
| google/gemma-4-26B-A4B-it | 26B (A4B) | ≈4B | no disponible | no disponible en la informacion | safetensors |
| Modelos MoE densos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La alternativa más directa es el modelo base `google/gemma-4-26B-A4B-it`, del que Valrico deriva; las diferencias de rendimiento entre ambos no están documentadas en la información disponible. No se dispone de datos de benchmarks para comparar con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Idioma: el repositorio solo declara soporte de inglés (`en`); el rendimiento en castellano no está garantizado.
- Contexto: la longitud de contexto del modelo no se documenta en la model card; los ejemplos usan 16384 tokens, pero no se confirma el máximo soportado.
- Visión en Ollama: el cargador GGUF de Ollama tiene soporte limitado para proyectores `mmproj` separados de Gemma 4; puede ser necesario usar LM Studio o `llama.cpp` para entrada multimodal.
- Cuantizaciones de baja precisión: IQ4_XS y Q4_K_M pueden degradar tareas sensibles a precisión numérica; para esas tareas se recomienda Q6_K o Q8_0.
- Riesgo de alucinación: no documentado específicamente para este modelo; aplicable el riesgo general de los modelos generativos.
- Sesgos: no documentados en la información proporcionada.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-26B-A4B-it`, cuyos términos no se detallan en esta ficha.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria documentada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/eppingt/Valrico-26B-v1.0-GGUF
- Modelo base en precisión completa: https://huggingface.co/eppingt/Valrico-26B-v1.0
- Modelo original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Cuantización IQ4_XS: https://huggingface.co/eppingt/Valrico-26B-v1.0-GGUF/resolve/main/Valrico-26B-v1.0-IQ4_XS.gguf
- Cuantización Q4_K_M: https://huggingface.co/eppingt/Valrico-26B-v1.0-GGUF/resolve/main/Valrico-26B-v1.0-Q4_K_M.gguf
- Cuantización Q5_K_M: https://huggingface.co/eppingt/Valrico-26B-v1.0-GGUF/resolve/main/Valrico-26B-v1.0-Q5_K_M.gguf
- Cuantización Q6_K: https://huggingface.co/eppingt/Valrico-26B-v1.0-GGUF/resolve/main/Valrico-26B-v1.0-Q6_K.gguf
- Cuantización Q8_0: https://huggingface.co/eppingt/Valrico-26B-v1.0-GGUF/resolve/main/Valrico-26B-v1.0-Q8_0.gguf
- Proyector multimodal F16: https://huggingface.co/eppingt/Valrico-26B-v1.0-GGUF/resolve/main/mmproj-Valrico-26B-v1.0-F16.gguf
