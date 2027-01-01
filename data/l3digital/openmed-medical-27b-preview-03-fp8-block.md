# L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block

## Resumen

OpenMed Medical 27B Preview 03 FP8-Block es una conversión cuantizada en FP8 del modelo OpenMed-Medical-27B-Preview-03, un fine-tune del Qwen3.8-27B del equipo Qwen orientado a dominios médicos y publicado por el usuario L3Digital en Hugging Face. El modelo original pertenece a OpenMed y se distribuye explícitamente como una previsualización de investigación experimental, no como herramienta clínica. La conversión reduce las capas lineales grandes a safetensors FP8 con bloques de 128x128 y sin datos de calibración, en formato `compressed-tensors`, pensada para su uso con SGLang.

El modelo está construido sobre una arquitectura Qwen3.8, etiquetada en Hugging Face con el tag `qwen3_5`, e incluye una torre de visión heredada del modelo base. La ventana de contexto alcanza los 262.144 tokens, aunque la validación publicada solo llega a 257.898 tokens en texto. El repositorio pesa 30,9 GB repartidos en 18 shards y declara aproximadamente 27.781 millones de parámetros en los metadatos del Hub. La relevancia actual radica en que ofrece una vía práctica de despliegue de un modelo médico de ~27B en una única GPU profesional de 96 GB, con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.8 (etiquetado como `qwen3_5`), con torre de visión incluida |
| Parámetros totales | 27.781.427.952 (según metadatos del Hub) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens; probado con 257.898 |
| Tipos de cuantización | FP8 con bloques de 128x128, formato `compressed-tensors`, sin calibración |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (18 shards, 30,9 GB) |

## Arquitectura y entrenamiento

El modelo deriva del Qwen3.8-27B de Qwen, adaptado mediante fine-tune por OpenMed para tareas médicas. La conversión de L3Digital no reentrena pesos: sustituye las capas lineales grandes por tensores FP8 en bloques de 128x128 dentro del formato `compressed-tensors`, manteniendo intactos el tokenizador, la plantilla de chat y la configuración de OpenMed, y añadiendo solo el bloque `quantization_config` al `config.json`. El repositorio incluye `SHA256SUMS` con la verificación de integridad de todos los archivos.

No se publican detalles sobre el corpus de entrenamiento, el número de tokens, ni si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se detalla cómo OpenMed construyó el fine-tune médico. En la configuración de despliegue de SGLang aparecen opciones específicas de SSM (`--mamba-ssm-dtype float32`, `--mamba-radix-cache-strategy extra_buffer`), lo que sugiere que el checkpoint integra capas de tipo Mamba/SSM en una arquitectura híbrida, aunque el autor no lo documenta explícitamente. El servidor admite decodificación especulativa con un drafter DFlash 2 (`incoai/Qwen3.8-27B-DFlash2`), opcional y descargable por separado.

## Capacidades

- Generación de texto conversacional en inglés con contexto largo (hasta 262.144 tokens).
- Respuesta a preguntas de dominio médico dentro de un fine-tune experimental.
- Soporte de tool calling y function calling, validado con `--tool-call-parser qwen3_coder` y probado en una única llamada.
- Modo de razonamiento configurable mediante `enable_thinking`; en la práctica, Preview 03 suele omitir el bloque de razonamiento en preguntas médicas y emitir una etiqueta think residual al inicio de la respuesta cuando el modo está activado por defecto.
- Parsing de razonamiento mediante `--reasoning-parser qwen3`.
- Capacidad multimodal declarada por la presencia de la torre de visión, pero no probada ni habilitada en la configuración de referencia (`--disable-multimodal`).
- No se documentan capacidades de audio, agentes multi-paso ni razonamiento aritmético destacado.

## Casos de uso

- Asistencia en triaje y clasificación de consultas médicas: el modelo puede recibir historiales largos y conversaciones multi-turno gracias a su ventana de 262.144 tokens, útil para resumir expedientes extensos antes de derivar a un profesional.
- Soporte a la documentación clínica: generación y estructuración de notas, resúmenes de evolución o extracción de entidades sobre historiales de décadas, aprovechando el contexto amplio y un despliegue local en una GPU de 96 GB que mantiene los datos dentro de la organización.
- Investigación biomédica asistida: elaboración de resúmenes de artículos y borradores de protocolos con el modelo actuando como asistente experimental en entornos aislados, siempre bajo supervisión humana.
- Evaluación de modelos médicos en laboratorio: línea base cuantizada en FP8 para comparar calidad y latencia frente al modelo original en precisión completa dentro de un pipeline de evaluación interna.
- Integración como endpoint de generación de texto en SGLang: expuesto vía API compatible con OpenAI y con los parsers `qwen3` y `qwen3_coder` para tareas de tool calling sencillas, como consultar catálogos de fármacos o bases de códigos.
- Prototipado de asistentes conversacionales con contexto largo: pruebas de recuperación de hechos ocultos en prompts de más de 230.000 tokens, como demuestra el test publicado que localizó dos hechos escondidos en 234.737 tokens.
- Educación médica y simulaciones de casos: generación de escenarios y preguntas de práctica en inglés, con la advertencia de que el modelo no debe usarse como fuente clínica fiable sin revisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente documenta comprobaciones de arranque y configuración: inicio en aproximadamente 47 segundos (unos 100 segundos la primera vez), unos 134 tokens/s por petición con el drafter DFlash 2, y recuperación correcta de dos hechos ocultos en un prompt de 234.737 tokens. El propio autor advierte de que estas métricas no miden la calidad de las respuestas y que no se ha comparado la fidelidad frente al modelo original.

## Requisitos de hardware

- VRAM medida en el autor: 28,5 GB de pesos en la tarjeta tras el arranque en el entorno de referencia.
- GPU probada: una RTX PRO 6000 de 96 GB; el autor indica que otras GPU y otros motores no están probados.
- Una GPU consumer como la RTX 4090 (24 GB) no permite cargar los 28,5 GB de pesos en memoria; no se documenta ninguna opción de cuantización más agresiva que la FP8 de bloques publicada.
- Despliegue de referencia: SGLang 0.5.24.dev1 con `--tp 1`, `--dtype bfloat16`, `--kv-cache-dtype bf16`, `--attention-backend flashinfer`, `--mem-fraction-static 0.85` y `--chunked-prefill-size 2048`.
- Latencia y throughput: 134 tokens/s por petición con el drafter DFlash 2; arranque de ~47 s. No se publican mediciones sin drafter, con concurrencia ni comparativas frente a FP16.
- Compatibilidad con llama.cpp, Ollama, vLLM o TGI no está indicada en la información disponible; solo SGLang está soportado y probado por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Idiomas | Licencia | Disponibilidad documentada |
|---|---|---|---|---|---|---|
| L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block | ~27,8B | 262.144 | FP8 bloques 128x128 | Inglés | Apache 2.0 | SGLang probado, 156 descargas |
| OpenMed/OpenMed-Medical-27B-Preview-03 (base) | ~27,8B | 262.144 | No disponible | Inglés | Apache 2.0 | Modelo original, sin benchmarks publicados |
| L3Digital/OpenMed-Medical-27B-Preview-02-FP8-Block | No disponible | No disponible | FP8 bloques | Inglés | Apache 2.0 | Alternativa recomendada por el autor |
| Qwen3.8-27B (base) | ~27B | No disponible | No disponible | Multilingüe | No disponible | No hay datos en la información proporcionada |

No se dispone de datos de calidad (MMLU, HumanEval, GSM8K ni benchmarks clínicos) para ninguno de estos modelos, por lo que la comparativa se limita a parámetros, contexto, licencia y disponibilidad técnica.

## Limitaciones y advertencias

- Es una previsualización experimental de investigación publicada para pruebas y feedback, no para comparativas con leaderboards ni para uso clínico. El propio autor lo señala en la model card.
- Calidad de razonamiento inestable: en Preview 03, con el modo de pensamiento activado por defecto, el modelo tiende a omitir el bloque de razonamiento en preguntas médicas y coloca una etiqueta think residual al inicio de la respuesta; la probabilidad de cerrar ese bloque como primer token era cercana a 1,0 en las pruebas citadas, frente a 0,33 en una pregunta aritmética. El autor descarta que un error del 2,6% en los pesos sea la causa, pero no se ejecutó el modelo original para confirmarlo. La recomendación documentada es desactivar el modo de pensamiento, limpiar la etiqueta o pedir razonamiento paso a paso en el prompt.
- La cuantización a FP8 atenúa la precisión del modelo original; no se mide la degradación frente a la versión oficial.
- El modelo está entrenado y validado solo en inglés; no hay evidencia de funcionamiento en castellano u otros idiomas.
- La torre de visión está incluida pero no se ha probado con imágenes; la configuración de referencia la desactiva con `--disable-multimodal`.
- Riesgo de alucinación propio de un modelo de lenguaje médico sin verificación externa; toda salida debe revisarse por profesionales antes de usarse en un contexto sanitario.
- Solo se validó con SGLang 0.5.24.dev1 en una RTX PRO 6000 de 96 GB; el resto de combinaciones de hardware y motores de inferencia está sin probar.
- Aunque la licencia es Apache 2.0, las restricciones derivadas del modelo base y del fine-tune (Qwen3.8 y OpenMed) no se detallan en la información disponible y conviene verificarlas en las fichas originales.

## Enlaces

- Ficha de Hugging Face del modelo cuantizado: https://huggingface.co/L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block
- Modelo base (OpenMed): https://huggingface.co/OpenMed/OpenMed-Medical-27B-Preview-03
- Cuantización equivalente de Preview 02: https://huggingface.co/L3Digital/OpenMed-Medical-27B-Preview-02-FP8-Block
- Registro de pruebas y comandos de ejecución (TESTS.md): https://huggingface.co/L3Digital/OpenMed-Medical-27B-Preview-03-FP8-Block/blob/main/TESTS.md
- Drafter DFlash 2 para decodificación especulativa: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Sin resultados relevantes en la búsqueda web; los enlaces devueltos correspondían a calculadoras de minería de criptomonedas ajenas a este modelo.
