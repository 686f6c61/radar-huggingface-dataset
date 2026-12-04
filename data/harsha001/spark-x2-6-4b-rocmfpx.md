# Harsha001/Spark-X2.6-4B-ROCmFPX

## Resumen

Spark-X2.6-4B-ROCmFPX es una cuantización del modelo base XHToken/Spark-X2.6-4B, un transformer de 4.112.079.360 parámetros (aproximadamente 4,1 mil millones) publicado por el usuario Harsha001. El repositorio no contiene un modelo original, sino dos ficheros GGUF generados con ROCmFPX, un fork de llama.cpp orientado a tipos de peso de baja precisión para GPUs AMD mediante Vulkan y HIP/ROCm. Su relevancia radica en que permite ejecutar el modelo base en hardware AMD de gama consumer, como las APU Strix Halo, con un tamaño reducido de 2,8 GB en 4 bits.

La cuantización se distribuye en dos variantes: Q8_0_ROCMFPX (8 bits, 4,2 GB) y Q4_0_ROCMFP4 (4 bits, 2,8 GB). Ambas emplean una importance matrix calculada sobre 200 fragmentos de WikiText-2 y están pensadas exclusivamente para el fork ROCmFPX; no cargan en llama.cpp estándar, LM Studio ni Ollama. El modelo base está licenciado bajo Apache-2.0 y soporta inglés y chino.

El interés de esta ficha es doble: por un lado, documenta una técnica de cuantización específica para AMD con métricas de calidad publicadas (KLD y same-top frente a BF16); por otro, advierte de que el ecosistema de tipos ROCmFPX es cerrado y requiere compilar el fork. Para desarrolladores que trabajan con GPUs AMD y necesitan desplegar un modelo conversacional de ~4B en local, es una opción a considerar, siempre con las limitaciones de compatibilidad descritas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura `spark2_5` según el fork ROCmFPX; detalles internos del modelo base no disponibles) |
| Parámetros totales | 4.112.079.360 (4,1B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0_ROCMFPX (8 bits), Q4_0_ROCMFP4 (4 bits); tipos propietarios del fork ROCmFPX |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: 4,2 GB y 2,8 GB) |

## Arquitectura y entrenamiento

El repositorio es una cuantización, no un entrenamiento. El modelo base XHToken/Spark-X2.6-4B es un transformer de 4,1B parámetros cuya arquitectura interna no se detalla en la información disponible; el fork ROCmFPX implementa una arquitectura denominada `spark2_5` para cargarlo. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

El proceso de cuantización sí está documentado con precisión. Primero se generó un GGUF en BF16 con el `convert_hf_to_gguf.py` de llama.cpp upstream (commit `f849095`). Después se calculó una importance matrix a partir de los pesos originales sobre 200 fragmentos de WikiText-2 de entrenamiento, ejecutando la matriz y la referencia BF16 sobre una copia en F32 para acelerar el cálculo en CPU. Finalmente se aplicó `llama-quantize --imatrix` del fork ROCmFPX (commit `fb08d7c`), una ejecución por tipo de cuantización. Las métricas de perplejidad y divergencia KL se midieron en backend CPU. La innovación técnica destacable es el uso de tipos de peso de baja precisión específicos para AMD (ROCmFP4 y ROCmFPX) con importance matrix, que en el caso de Q4_0_ROCMFP4 logra un KLD de 0,1267 frente al 0,2104 del Q4_K_M estándar.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Modo de razonamiento (thinking) activado por defecto en la plantilla de chat del modelo; se desactiva con `--chat-template-kwargs '{"enable_thinking": false}'`.
- Formato de chat propio del modelo, cargado con `--jinja`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas en la información disponible.
- No se documenta soporte multilingüe más allá de inglés y chino.

## Casos de uso

- Asistente conversacional local en equipos con GPU AMD: el fichero Q4_0_ROCMFP4 de 2,8 GB permite ejecutar un chat multi-turno en una APU Strix Halo o GPU AMD consumer usando ROCmFPX con `llama-server`, sin depender de servicios en la nube.
- Prototipado de aplicaciones en chino e inglés: el modelo cubre ambos idiomas, útil para productos bilingües que necesiten un modelo pequeño desplegado en local.
- Evaluación de técnicas de cuantización para AMD: el repositorio publica KLD y same-top frente a BF16, lo que lo convierte en un banco de pruebas para comparar tipos ROCmFP4/ROCmFPX con los tipos estándar de llama.cpp en hardware AMD.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con llama-server, los datos no salen del equipo, adecuado para prototipos con información sensible.
- Integración en pipelines de generación de texto por lotes: el formato GGUF y la compatibilidad con endpoints permiten servir el modelo mediante llama-server y consumirlo por API HTTP en tareas de resumen o clasificación simple.
- Experimentación con modos de razonamiento: la plantilla permite activar o desactivar el thinking por defecto, útil para comparar calidad y latencia en tareas de razonamiento ligero.
- Base para fine-tuning posterior: al ser Apache-2.0 y derivar de un modelo base abierto, puede servir como punto de partida, aunque la cuantización en GGUF no es el formato adecuado para entrenar; habría que partir del modelo base original.

## Benchmarks y rendimiento

Métricas de calidad de la cuantización publicadas por el autor, medidas sobre WikiText-2 test (100 fragmentos de 512 tokens, backend CPU). KLD es la divergencia KL media de la distribución de tokens respecto a BF16 (menor es mejor); same-top es la frecuencia con la que la cuantización elige el mismo siguiente token que BF16.

| Modelo | PPL | KLD | Same top |
|---|---:|---:|---:|
| BF16 (original) | 23,0696 | 0 | 100% |
| Q8_0_ROCMFPX | 22,6619 | 0,0208 | 93,49% |
| Q4_0_ROCMFP4 | 22,4672 | 0,1267 | 84,72% |
| Q8_0 (stock, solo comparación) | 23,2565 | 0,0049 | 97,01% |
| Q4_K_M (stock, solo comparación) | 28,5549 | 0,2104 | 80,13% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,2 GB para Q8_0_ROCMFPX y 2,8 GB para Q4_0_ROCMFP4, más el overhead del contexto y del runtime de llama.cpp.
- GPU recomendadas: GPUs AMD con soporte ROCm o Vulkan; el autor menciona explícitamente Strix Halo (objetivo `gfx1151`). No se documentan requisitos para NVIDIA.
- Cabe en GPU consumer AMD y en APUs con memoria unificada; el fichero de 4 bits de 2,8 GB es apto para equipos con 8 GB de VRAM o memoria compartida.
- Opciones de despliegue: exclusivamente el fork ROCmFPX de llama.cpp, compilado con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`, y servido con `llama-server`. No es compatible con llama.cpp estándar, LM Studio ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-ROCmFPX (Q4_0_ROCMFP4) | 4,1B | no disponible | GGUF ROCmFP4 | Apache-2.0 | Solo fork ROCmFPX |
| Spark-X2.6-4B (base, BF16) | 4,1B | no disponible | safetensors/BF16 | Apache-2.0 | Ecosistema Hugging Face estándar |
| Cuantizaciones GGUF estándar del mismo base (Q4_K_M, Q8_0) | 4,1B | no disponible | GGUF estándar | Apache-2.0 | llama.cpp, LM Studio, Ollama |

La comparación con modelos de otros autores no está disponible en la información proporcionada. La diferencia clave frente a las cuantizaciones estándar es la calidad medida: Q4_0_ROCMFP4 obtiene KLD 0,1267 frente a 0,2104 de Q4_K_M estándar, a costa de perder compatibilidad con el ecosistema llama.cpp general.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros solo cargan en el fork ROCmFPX; llama.cpp estándar, LM Studio y Ollama no reconocen estos tipos.
- El conversor propio del fork no soporta aún la arquitectura `spark2_5`; se depende del GGUF BF16 generado por el conversor upstream.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con ventanas largas.
- Riesgo de alucinación inherente a un modelo de 4B parámetros; no se han publicado evaluaciones de fiabilidad.
- Sesgos conocidos: no documentados en la información disponible.
- Las métricas de calidad se midieron en CPU y sobre WikiText-2; no reflejan el rendimiento en tareas conversacionales reales ni en GPU.
- La perplejidad ligeramente inferior a la del original no implica mejor calidad; el autor lo advierte explícitamente y recomienda guiarse por KLD y same-top.
- Licencia Apache-2.0 permite uso comercial, pero el crédito del modelo corresponde a XHToken; la cuantización es un trabajo derivado de Harsha001.
- El repositorio tiene pocas descargas (356) y un solo like, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/Spark-X2.6-4B-ROCmFPX
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
