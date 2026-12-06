# mradermacher/Qwen4-35B-A3B-OBLITERATED-i1-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-i1-GGUF es una cuantizacion en formato GGUF de un modelo derivado de la familia Qwen, publicada por el usuario mradermacher. El modelo base referenciado es `OBLITERATUS/Qwen4-35B-A3B-OBLITERATED`, un ajuste o variante no oficial del modelo Qwen4 con arquitectura de mezcla de expertos (MoE), segun indica el sufijo A3B (aproximadamente 3 mil millones de parametros activos sobre un total nominal de 35B). El repositorio contiene unicamente pesos cuantizados generados con la herramienta de cuantizacion de llama.cpp usando imatrix ponderada.

La relevancia de esta publicacion es limitada y practica: ofrece una version comprimida y ejecutable localmente de un modelo grande en un rango de tamanos que va desde cuantizaciones de 1 bit hasta Q6_K, lo que permite desplegarlo en hardware de consumo. No obstante, se trata de un artefacto de terceros, sin model card tecnica propia, sin licencia declarada y sin datos de evaluacion, por lo que debe tratarse con cautela en entornos de produccion.

El dato de parametros totales reportado en safetensors (55.518.065.792, es decir, unos 55,5 mil millones) no coincide con el nombre del modelo (35B), lo que sugiere una discrepancia entre la nomenclatura comercial y el conteo real de tensores, o bien que el modelo base incorpora parametros adicionales no contabilizados en el nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun nomenclatura A3B del nombre; detalles no disponibles |
| Parametros totales | 55.518.065.792 (reportado en safetensors); el nombre indica 35B |
| Parametros activos | Aproximadamente 3B (segun sufijo A3B del nombre); no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, Q4_1, IQ3_XS, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. El nombre Qwen4-35B-A3B sugiere una arquitectura de mezcla de expertos con aproximadamente 35 mil millones de parametros totales y unos 3 mil millones activos por token, siguiendo el patron de nomenclatura habitual en modelos MoE eficientes. El conteo real de parametros en safetensors (55,5 mil millones) es superior al indicado en el nombre, lo que impide confirmar esta interpretacion.

Respecto al entrenamiento, no se dispone de datos sobre volumen de tokens, composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. El sufijo OBLITERATED sugiere que el modelo base es un ajuste no oficial, posiblemente un fine-tuning o una modificacion de pesos, pero no hay documentacion que lo confirme. Las cuantizaciones i1 se han generado con imatrix ponderada, una tecnica que mejora la calidad de cuantizaciones de baja precision mediante una matriz de importancia calculada sobre datos de calibracion.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base Qwen4, sin verificar en esta variante.
- Codigo y matematicas: presumiblemente soportadas por la familia Qwen, aunque no hay evaluacion publicada para esta cuantizacion.
- Tool calling y function calling: no confirmado para esta variante.
- Razonamiento multi-paso y uso como agente: no confirmado.
- Capacidades multilingues: no disponibles; el modelo base Qwen suele ser multilingue, pero no hay datos para esta version.
- Modo thinking: no disponible.
- Vision o audio: no disponible; el tag `skip_mmproj` en la model card sugiere que no se incluye proyector multimodal en estos GGUF.

## Casos de uso

- Inferencia local en hardware de consumo: las cuantizaciones Q2_K a Q4_K permiten ejecutar el modelo en GPUs con 8-24 GB de VRAM mediante llama.cpp u Ollama, util para prototipado y pruebas sin infraestructura en la nube.
- Experimentacion con cuantizacion extrema: las variantes IQ1 e IQ2 permiten estudiar el impacto de la compresion agresiva en la calidad de salida sobre un modelo MoE grande, como caso de investigacion en eficiencia.
- Despliegue en entornos con memoria limitada: la version Q4_K_M o Q5_K_M puede servir para tareas de generacion de texto en servidores con una sola GPU de gama media.
- Evaluacion comparativa de cuantizaciones: al ofrecer 24 variantes, el repositorio es util para medir degradacion de calidad entre niveles de bits sobre el mismo modelo base.
- Pruebas de integracion con llama.cpp y servidores compatibles con la API de OpenAI (tag `endpoints_compatible`), para validar pipelines de inferencia.
- Analisis de modelos derivados no oficiales: util para investigadores que estudian la cadena de derivacion y modificaciones de pesos en la comunidad open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. Para Q2_K, en torno a 13-18 GB; para Q4_K_M, en torno a 22-32 GB; para Q6_K, en torno a 35-45 GB. Estas cifras son estimaciones basadas en el tamano del repo (53,4 GB) y el conteo de parametros, no datos confirmados.
- GPU recomendadas: A100 40/80 GB o H100 para cuantizaciones altas; RTX 4090 (24 GB) para Q3_K_M o Q4_K_S; GPUs de 8-12 GB solo para IQ1/IQ2.
- Cabe en GPU de consumo: si, en cuantizaciones IQ1, IQ2, Q2_K y Q3 en GPUs de 12-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, servidores compatibles con la API de OpenAI (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-i1-GGUF | 55,5B reportados (3B activos segun nombre) | no disponible | no disponible | GGUF en Hugging Face |
| Modelo base OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B segun nombre | no disponible | no disponible | Hugging Face |
| Otras cuantizaciones GGUF de Qwen4 | variable | variable | segun modelo base | Hugging Face |

No se dispone de datos de rendimiento para comparar con alternativas.

## Limitaciones y advertencias

- Licencia no declarada: no se puede garantizar el uso comercial ni la redistribucion; verificar la licencia del modelo base antes de cualquier uso en produccion.
- Modelo derivado no oficial: el sufijo OBLITERATED indica una modificacion de pesos sin documentacion; el comportamiento puede diferir del Qwen4 original.
- Discrepancia en el conteo de parametros: 55,5B reportados frente a 35B en el nombre, lo que genera incertidumbre sobre la arquitectura real.
- Sin benchmarks ni evaluacion: no hay evidencia de calidad, sesgos o alucinacion para esta variante.
- Cuantizaciones de muy baja precision (IQ1, IQ2) con degradacion esperable de calidad y coherencia.
- Idiomas no declarados: no se puede asumir soporte multilingue sin verificar.
- Sin model card tecnica: ausencia de informacion sobre contexto, entrenamiento y limitaciones.
- Riesgo de alucinacion y sesgos heredados del modelo base, no evaluados en esta version.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-OBLITERATED-i1-GGUF
- Modelo base referenciado: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
