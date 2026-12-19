# mradermacher/DeepSeek-V3-GGUF

## Resumen

`mradermacher/DeepSeek-V3-GGUF` es un repositorio de cuantizaciones estáticas en formato GGUF del modelo `deepseek-ai/DeepSeek-V3`, publicado por el usuario mradermacher el 5 de enero de 2025. No es un modelo entrenado desde cero, sino una conversión del modelo original de DeepSeek a formatos cuantizados de 2 a 4 bits (Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S y Q4_K_M), pensados para su uso con motores de inferencia basados en GGUF como llama.cpp u Ollama.

El repositorio ocupa 4.545 GB y los ficheros están divididos en múltiples partes (de 5 a 9 según la cuantización), lo que refleja el enorme tamaño del modelo base: DeepSeek-V3 es un transformer de arquitectura Mixture-of-Experts (MoE) con 671.000 millones de parámetros totales y 37.000 millones activos por token, con una ventana de contexto de 128.000 tokens. La cuantización permite reducir el peso almacenado hasta unos 244 GB en Q2_K o 380 GB en Q4_K_S, lo que sigue exigiendo infraestructura de servidor y no es viable en GPUs de consumo.

La relevancia de este repositorio radica en que ofrece versiones GGUF listas para usar en pipelines que no soportan safetensors nativos (por ejemplo, llama.cpp), permitiendo ejecutar un modelo de frontera de código abierto en entornos con memoria unificada o múltiples GPUs. No se dispone de información sobre la licencia en la ficha de Hugging Face, aunque el modelo base DeepSeek-V3 se distribuye bajo licencia MIT según la documentación pública de DeepSeek (dato no confirmado en la información proporcionada).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parámetros totales | 671.000 millones (según modelo base DeepSeek-V3) |
| Parámetros activos | 37.000 millones (según modelo base DeepSeek-V3) |
| Longitud de contexto | 128.000 tokens (según modelo base DeepSeek-V3) |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M |
| Idiomas soportados | Inglés (según tags del repo; el modelo base soporta más idiomas) |
| Licencia | No disponible en la ficha del repo (modelo base: MIT según documentación pública de DeepSeek, no confirmado aquí) |
| Formato de pesos | GGUF (multiparte, 5-9 ficheros por cuantización) |

Tamaños de los ficheros por cuantización (según la model card):

| Cuantización | Tamaño (GB) | Notas |
|---|---|---|
| Q2_K | 244,1 | 5 partes |
| Q3_K_S | 289,2 | 6 partes |
| Q3_K_M | 319,3 | 7 partes, calidad inferior |
| Q3_K_L | 347,5 | 8 partes |
| IQ4_XS | 359,6 | 8 partes |
| Q4_K_S | 380,1 | 8 partes, rápida y recomendada |
| Q4_K_M | No disponible (9 partes) | — |

## Arquitectura y entrenamiento

El modelo base `deepseek-ai/DeepSeek-V3` es un transformer de tipo Mixture-of-Experts con 671.000 millones de parámetros totales y 37.000 millones activos por token, entrenado por DeepSeek con una ventana de contexto de 128.000 tokens. La arquitectura MoE permite que, aunque el modelo completo sea enorme, solo una fracción de los parámetros se active en cada paso de inferencia, lo que reduce el coste computacional respecto a un modelo denso de tamaño equivalente. DeepSeek-V3 incorpora innovaciones como Multi-head Latent Attention (MLA) y un esquema de balanceo de carga sin pérdida auxiliar, según la documentación pública del modelo base (no detallada en la información proporcionada).

El repositorio de mradermacher no aporta información sobre el entrenamiento (número de tokens, composición del dataset, RLHF/DPO) porque es una conversión de pesos, no un modelo entrenado. La model card indica que se trata de cuantizaciones estáticas generadas con `quantize_version: 2` y `output_tensor_quantised: 1`, y que existe una variante con cuantizaciones ponderadas/imatrix en `mradermacher/DeepSeek-V3-i1-GGUF`. No se dispone de detalles sobre el proceso de cuantización más allá de los tipos y tamaños listados.

## Capacidades

- Generación de texto en inglés (según los tags del repo; el modelo base DeepSeek-V3 soporta múltiples idiomas, pero la ficha del repo solo declara inglés).
- Razonamiento y matemáticas: el modelo base DeepSeek-V3 está orientado a tareas de razonamiento complejo y competición matemática (capacidad heredada del modelo base, no verificada en la información proporcionada).
- Generación de código: el modelo base está entrenado para programación y soporta lenguajes como Python, C++ y JavaScript (según documentación pública de DeepSeek, no detallada aquí).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: el repo declara solo inglés; el modelo base soporta varios idiomas según su documentación pública.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse mediante APIs compatibles con OpenAI, pero no se detalla.

## Casos de uso

- Inferencia en entornos con memoria unificada o múltiples GPUs: las cuantizaciones Q4_K_S (380 GB) o IQ4_XS (360 GB) permiten cargar DeepSeek-V3 en servidores con 4-8 GPUs de 80 GB o en nodos con memoria unificada grande, usando llama.cpp como motor. Es adecuado porque reduce el peso almacenado respecto a los safetensors originales (varios TB) manteniendo una calidad razonable.
- Despliegue con llama.cpp u Ollama en pipelines de investigación: el formato GGUF multiparte permite usar el modelo en herramientas que no soportan safetensors nativos, facilitando experimentos de evaluación sin infraestructura propietaria.
- Evaluación comparativa de cuantizaciones: al ofrecer siete niveles de cuantización (desde Q2_K hasta Q4_K_M), el repo permite medir la degradación de calidad frente al modelo base en tareas de razonamiento y código, útil para decidir el compromiso tamaño/calidad en producción.
- Generación de código en entornos con requisitos de privacidad: al ejecutarse localmente con llama.cpp, el modelo no envía datos a APIs externas, lo que encaja en escenarios con datos sensibles (siempre que se disponga del hardware necesario).
- Servicio de chat o asistencia técnica en inglés: el modelo base tiene capacidad conversacional y de contexto largo (128.000 tokens), adecuado para atención al cliente multi-turno con historiales extensos, aunque el despliegue requiere infraestructura de servidor.
- Investigación académica sobre modelos MoE cuantizados: el repo proporciona pesos GGUF listos para estudiar el comportamiento de DeepSeek-V3 bajo cuantización de 2-4 bits, sin necesidad de convertir manualmente los safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 244 GB (Q2_K) y 380 GB (Q4_K_S) solo para los pesos; hay que sumar la memoria para el contexto KV (128.000 tokens) y overhead del motor, lo que puede añadir decenas de GB adicionales.
- GPU recomendadas: no es viable en GPUs de consumo. Requiere múltiples GPUs de 80 GB (A100, H100, H200) o nodos con memoria unificada grande (por ejemplo, Apple Silicon con memoria unificada de 512 GB o superior, o servidores con 8×H100).
- ¿Cabe en consumer GPU? No. Ni siquiera la cuantización más pequeña (Q2_K, 244 GB) cabe en una RTX 4090 (24 GB) ni en configuraciones de consumo típicas.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama (si soporta modelos de este tamaño en el hardware disponible), y potencialmente servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este tamaño; para esos motores se usarían los safetensors originales.
- Latencia y throughput estimados: no disponible en la información proporcionada. Con 37.000 millones de parámetros activos por token, el throughput dependerá del ancho de banda de memoria y del número de GPUs; no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V3 (mradermacher GGUF) | 671B / 37B (MoE) | 128.000 tokens | No disponible en el repo (base: MIT según documentación pública) | GGUF (2-4 bits) | Hugging Face, 0 descargas, 14 likes |
| DeepSeek-V3 (original, deepseek-ai) | 671B / 37B (MoE) | 128.000 tokens | MIT (según documentación pública) | safetensors | Hugging Face |
| DeepSeek-V3-i1-GGUF (mradermacher) | 671B / 37B (MoE) | 128.000 tokens | No disponible | GGUF con imatrix | Hugging Face |
| Llama 3.1 405B | 405B denso | 128.000 tokens | Llama 3.1 Community License | safetensors, GGUF (comunidad) | Hugging Face |

La comparativa se limita a modelos de la misma categoría (modelos de frontera de código abierto con cientos de miles de millones de parámetros). No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; el modelo base puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo LLM, puede generar contenido plausible pero incorrecto, y la cuantización agresiva (Q2_K, Q3_K) puede aumentar la degradación de calidad.
- Limitaciones de contexto o idioma: el repo declara solo inglés; aunque el modelo base soporta más idiomas, la ficha del repo no lo garantiza. La ventana de 128.000 tokens exige memoria adicional significativa para el KV cache.
- Restricciones de licencia: la licencia no está indicada en la ficha del repo. El modelo base DeepSeek-V3 se distribuye bajo MIT según la documentación pública de DeepSeek, pero conviene verificar la licencia antes de uso comercial.
- Caveats para producción: el tamaño de 244-380 GB solo para pesos hace inviable el despliegue en hardware de consumo; se requiere infraestructura de servidor. Los ficheros están divididos en 5-9 partes, lo que complica la descarga y el ensamblaje. Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente el rendimiento en tareas de razonamiento y código; la model card recomienda Q4_K_S como opción rápida y Q4_K_M como alternativa de mayor calidad. No se han publicado benchmarks específicos de estas cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/DeepSeek-V3-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V3
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/DeepSeek-V3-i1-GGUF
- Página de resumen del autor: https://hf.tst.eu/model#DeepSeek-V3-GGUF
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
