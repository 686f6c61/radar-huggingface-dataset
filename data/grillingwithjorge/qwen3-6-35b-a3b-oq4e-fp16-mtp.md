# GrillingWithJorge/Qwen3.6-35B-A3B-oQ4e-fp16-mtp

## Resumen

Qwen3.6-35B-A3B-oQ4e-fp16-mtp es una cuantización mixta del modelo Qwen3.6-35B-A3B, publicada por el usuario GrillingWithJorge en Hugging Face. Se trata de un checkpoint derivado, no de un modelo entrenado desde cero: el autor ha aplicado la herramienta oQ (oMLX v0.8.4) para comprimir los pesos del modelo original de Qwen con precisión mixta, obteniendo un peso medio efectivo de 5,124 bits por parámetro. El resultado ocupa 23,0 GB en disco (21,445 GiB de pesos lógicos) frente a los aproximadamente 72 GB que requeriría el modelo en FP16.

El modelo base pertenece a la familia Qwen3.6, una arquitectura MoE (mixture of experts) con 35.952 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura "35B-A3B". Incluye además un cabezal MTP (multi-token prediction) de 0,845B parámetros y un codificador visual de 0,447B, lo que indica que el modelo base es multimodal. La cuantización está pensada específicamente para MLX, el framework de Apple, por lo que su uso principal es la inferencia local en equipos con chip Apple Silicon.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas cuantizaciones públicas de Qwen3.6-35B-A3B en formato MLX con precisión mixta; por otro, ilustra el ecosistema de derivados comunitarios que aparecen alrededor de los modelos abiertos de Qwen. Cabe advertir que se trata de un artefacto de terceros, sin model card oficial del desarrollador original y con datos de licencia, idiomas y benchmarks no disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen3_5_moe`), con cabezal MTP y codificador visual |
| Parametros totales | 35.951.822.704 (35,952B) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64 (91,838% de los pesos), affine 8-bit grupo 128 (0,359%), affine 8-bit grupo 64 (6,474%), FP16 (0,086%), FP32 (1,242%); media efectiva 5,124 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), librería `mlx` |

Desglose de almacenamiento por componente:

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 34,661B | 20,738 GB / 19,313 GiB |
| Vision | 0,447B | 1,786 GB / 1,664 GiB |
| Cabezal MTP | 0,845B | 0,503 GB / 0,468 GiB |
| Total | 35,952B | 23,027 GB / 21,445 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35,952B parámetros totales y 3B activos, según la información del checkpoint. La presencia de un cabezal MTP (multi-token prediction) sugiere que el modelo base incorpora decodificación especulativa nativa: el cabezal predice varios tokens por paso y el modelo principal los verifica, lo que puede aumentar el throughput de generación. La inclusión de un codificador visual de 0,447B parámetros confirma que el modelo base es multimodal (texto e imagen). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

El proceso de cuantización sí está documentado: el autor aplicó oQ (oMLX v0.8.4) con precisión mixta, manteniendo en 8 bits y FP32/FP16 los tensores más sensibles (0,447B en FP32, 2,457B en 8 bits) y comprimiendo a 4 bits el grueso del modelo (33,018B). Esta estrategia busca preservar la calidad en capas críticas mientras reduce el tamaño global. El checkpoint fue re-cuantizado el 2026-11-29 con oMLX v0.8.4; el autor pide a los usuarios que vuelvan a descargarlo si tenían una copia anterior.

## Capacidades

- Generación de texto y razonamiento: el modelo base Qwen3.6 está orientado a tareas de razonamiento general, aunque no se detallan capacidades específicas en la información disponible.
- Procesamiento de imágenes: la presencia del codificador visual de 0,447B parámetros indica capacidades multimodales de visión.
- Decodificación multi-token: el cabezal MTP de 0,845B parámetros permite predicción de varios tokens por paso, lo que acelera la generación.
- Código y matemáticas: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y el tamaño de 23 GB permiten ejecutar el modelo en equipos con 32 GB o 64 GB de memoria unificada, algo inviable con el checkpoint FP16 original. Es el caso de uso principal de esta cuantización.
- Prototipado de aplicaciones multimodales en local: el codificador visual permite experimentar con tareas de imagen y texto sin depender de APIs externas, útil para investigadores que trabajan con datos sensibles.
- Evaluación comparativa de cuantizaciones: al ser una cuantización mixta documentada bit a bit, sirve para medir la pérdida de calidad frente al modelo original en tareas de razonamiento y generación.
- Desarrollo de asistentes de escritorio offline: con 3B parámetros activos y decodificación MTP, el modelo puede ofrecer latencias razonables en un portátil Apple, adecuado para asistentes que no pueden enviar datos a la nube.
- Generación aumentada por recuperación (RAG) en local: el tamaño contenido permite integrar el modelo en pipelines de RAG sobre documentos privados, siempre que la ventana de contexto (no disponible) sea suficiente.
- Investigación sobre decodificación especulativa: el cabezal MTP hace de este checkpoint un banco de pruebas para estudiar el equilibrio entre velocidad de generación y calidad en entornos MLX.
- Educación y experimentación: al ser un artefacto comunitario de bajo coste de descarga, es útil para quienes quieren explorar modelos MoE multimodales sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 21,445 GiB de pesos más overhead de activaciones y caché KV; se recomienda un mínimo de 32 GB de memoria unificada en Apple Silicon para contexto corto, y 64 GB para contextos largos o uso simultáneo con otras aplicaciones.
- GPU recomendadas: el formato MLX está diseñado para chips Apple M1/M2/M3/M4 (Pro, Max y Ultra). No es directamente compatible con CUDA sin conversión previa.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí: un Mac Studio con M2 Ultra (64 GB o 128 GB) o un MacBook Pro con M4 Max (36 GB o más) pueden ejecutarlo. En GPUs NVIDIA de consumo (RTX 4090 con 24 GB) el tamaño es ajustado y requeriría conversión de formato, no soportada de forma nativa por MLX.
- Opciones de despliegue: MLX (librería nativa), mlx-lm para generación de texto y herramientas compatibles con el ecosistema oMLX. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La presencia del cabezal MTP sugiere una mejora del throughput respecto a la decodificación autoregresiva estándar, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas del modelo base para establecer una comparativa rigurosa. A continuación se comparan únicamente los aspectos documentados:

| Modelo | Parametros totales | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-oQ4e-fp16-mtp (este) | 35,952B | 3B | no disponible | safetensors MLX, 5,124 bits/peso | no disponible | Hugging Face, 35 descargas |
| Qwen3.6-35B-A3B (base, presumiblemente) | 35,952B | 3B | no disponible | safetensors FP16/BF16 | no disponible | no disponible en la información |
| Otras cuantizaciones MLX del mismo base | 35,952B | 3B | no disponible | safetensors MLX | no disponible | no disponible |

No se han identificado en la información proporcionada alternativas comparables con datos verificables de rendimiento, contexto o licencia.

## Limitaciones y advertencias

- Artefacto de terceros: el checkpoint lo publica un usuario comunitario (GrillingWithJorge), no Qwen. No hay garantía de fidelidad respecto al modelo original ni soporte oficial.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. Es imprescindible verificar la licencia del modelo base Qwen3.6-35B-A3B antes de cualquier despliegue en producción.
- Idiomas no documentados: se desconoce el soporte multilingüe real del modelo base en esta cuantización.
- Contexto desconocido: no se ha publicado la longitud de ventana de contexto, lo que impide planificar casos de uso con documentos largos.
- Pérdida de calidad por cuantización: aunque la precisión mixta preserva tensores sensibles, el 91,8% de los pesos está en 4 bits, lo que puede degradar tareas de razonamiento fino, matemáticas o código.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación específica publicada para esta cuantización.
- Sesgos: no documentados; se heredan los del modelo base, que no se detallan.
- Dependencia de MLX: el checkpoint no es portable a CUDA sin conversión, lo que limita su uso a hardware Apple.
- Sin benchmarks: no hay evidencia pública de rendimiento que permita comparar esta cuantización con el modelo original ni con alternativas.
- Fecha de creación futura: el checkpoint aparece creado el 2026-11-29 y actualizado el 2026-12-11, fechas posteriores a la mayoría de referencias del ecosistema; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GrillingWithJorge/Qwen3.6-35B-A3B-oQ4e-fp16-mtp
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios del modelo base ni demos.
