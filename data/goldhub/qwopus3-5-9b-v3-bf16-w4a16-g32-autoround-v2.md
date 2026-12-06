# goldhub/Qwopus3.5-9B-v3-BF16-W4A16-G32-AutoRound-v2

## Resumen

Qwopus3.5-9B-v3-BF16-W4A16-G32-AutoRound-v2 es una cuantización INT4 selectiva del modelo multimodal Jackrong/Qwopus3.5-9B-v3, que a su vez es un fine-tune de Qwen/Qwen3.5-9B. Lo publica el usuario goldhub, vinculado al proyecto Ruach Studio, y su propósito es ofrecer una versión de 4 bits que preserve la calidad en los componentes sensibles (atención lineal, torre de visión, embeddings y cabeza de predicción multi-token) manteniéndolos en BF16, mientras el resto de pesos se comprimen a W4A16.

La relevancia de esta ficha está en su enfoque de cuantización conservadora: en lugar de comprimir todo el modelo a ~5 GB, el autor mantiene ~11 GB de pesos para no degradar la alineación de las capas de atención lineal ni la percepción visual. Emplea AutoRound 0.15 con group_size=32, simétrico y empaquetado auto_gptq, calibrado con 1000 muestras de 2048 tokens en inglés, ruso, ucraniano, griego y hebreo.

El modelo resultante es multimodal (image-text-to-text), con arquitectura híbrida que combina atención lineal Gated DeltaNet con atención estándar, e incluye una cabeza MTP (multi-token prediction). Su licencia Apache-2.0 y su tamaño lo hacen desplegable en GPUs de consumo con 16-24 GB de VRAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal Gated DeltaNet + atención estándar, torre de visión y cabeza MTP |
| Parámetros totales | 4.619.132.144 (según safetensors del repo cuantizado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 65.536 tokens (configurado en el ejemplo de vLLM con `--max-model-len 65536`) |
| Tipos de cuantización | W4A16, group_size=32, simétrico, empaquetado auto_gptq; capas selectivas en BF16 |
| Idiomas soportados | en, ru, uk, el, he |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF Q4_0 y variante compacta en goldhub/Ruach_Studio_Models_v2 |

## Arquitectura y entrenamiento

El modelo base Qwopus3.5-9B-v3 deriva de Qwen3.5-9B y conserva su arquitectura híbrida: capas de atención lineal Gated DeltaNet (con proyecciones `in_proj_qkv`, `in_proj_z`, conv1d, `A_log`, `dt_bias` y normas) combinadas con atención estándar, más una torre visual (`model.visual.*`) que habilita la entrada de imágenes y una cabeza de predicción multi-token (`mtp.*`). El autor del cuantizado no documenta el volumen de tokens de entrenamiento ni la composición del dataset original de Qwen3.5-9B ni del fine-tune de Jackrong; esa información no está disponible en la model card.

La innovación técnica de esta publicación es la receta de cuantización: AutoRound 0.15 en modo W4A16 con group_size=32, simétrico y empaquetado auto_gptq, con 2500 iteraciones de calibración sobre 1000 muestras de 2048 tokens mezclando razonamiento, código, escritura de formato largo y textos propios en ruso, ucraniano, griego y hebreo. Se mantienen en BF16 las proyecciones de atención lineal (incluida la fusión `in_proj_qkvz` que exige vLLM), la torre de visión, `embed_tokens`, `lm_head` y la cabeza MTP, porque cuantizarlas degrada más la alineación de lo que ahorra en memoria. El resultado pesa ~11 GB frente a los ~5 GB de un INT4 ingenuo.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat incluida en `chat_template.jinja`.
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias a la torre visual preservada en BF16.
- Razonamiento y aritmética: el autor verifica aritmética y hechos correctos en el repack GGUF con thinking desactivado.
- Generación de código y salida estructurada: validado con un brief de canción emitido como JSON válido con sus secciones.
- Escritura creativa multilingüe: letras de canciones en ruso e inglés verificadas.
- Predicción multi-token (MTP) para decodificación especulativa, siempre que se use el repo safetensors completo (el GGUF la elimina).
- Soporte multilingüe en inglés, ruso, ucraniano, griego y hebreo.
- Tool calling y function calling: no documentado explícitamente en la model card; no disponible.
- Capacidades de agente multi-paso: no documentadas; no disponible.

## Casos de uso

- Asistente conversacional multilingüe para Europa del Este y Mediterráneo oriental: el modelo cubre ruso, ucraniano, griego y hebreo además del inglés, lo que permite atender usuarios en su idioma con un único despliegue en vLLM con contexto de hasta 65.536 tokens.
- Análisis de documentos con imágenes: al conservar la torre visual en BF16, puede procesar capturas, diagramas o formularios escaneados junto a texto largo, útil para extracción de datos en back office.
- Generación de código en pipelines de CI/CD: el modelo produce código y salidas estructuradas (JSON validado por el autor), adecuado para tareas de generación de tests, parches o configuración dentro de herramientas de desarrollo.
- Escritura creativa y localización de contenido: la model card verifica letras de canciones en ruso e inglés y briefs en JSON, lo que lo hace apto para generar material editorial estructurado en varios idiomas.
- Despliegue en hardware de consumo para prototipado: con 16 GB de VRAM para los pesos y 24 GB para contexto largo en vLLM, o la variante GGUF compacta de 5,5 GB para tarjetas de 8 GB, permite iterar localmente sin infraestructura cloud.
- Razonamiento y resolución de problemas con contexto extenso: la ventana de 65.536 tokens y la atención lineal Gated DeltaNet reducen el coste de memoria en conversaciones o documentos largos, útil para análisis de contratos o informes extensos.
- Integración en aplicaciones de escritorio o estudio creativo: el proyecto Ruach Studio usa estos pesos como "Writer", por lo que sirve como referencia para integrar el modelo en herramientas de autor con inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no ha medido velocidad en GPU para esta ficha y que no declara cifras de rendimiento. Las únicas validaciones cualitativas reportadas son aritmética y hechos correctos, brief en JSON válido y letras en ruso e inglés sobre el repack GGUF con llama.cpp y thinking desactivado.

## Requisitos de hardware

- VRAM para pesos: ~11 GB en BF16/W4A16 mixto; 16 GB es suficiente para cargar los pesos en vLLM.
- Contexto largo: 24 GB de VRAM permiten una ventana amplia con `--max-model-len 65536 --gpu-memory-utilization 0.9`.
- GPUs recomendadas: A100, H100 o L40S para producción con contexto completo; RTX 4090 (24 GB) para contexto largo en una sola tarjeta; RTX 4080/4070 Ti Super (16 GB) para pesos sin contexto máximo.
- Consumer GPU: sí, cabe en tarjetas de 16 GB (vLLM con pesos) y en 8 GB usando la variante GGUF compacta de 5,5 GB.
- Opciones de despliegue: vLLM (recomendado, soporta la fusión `in_proj_qkvz`); llama.cpp con los GGUF de goldhub/Ruach_Studio_Models_v2 (solo texto, sin visión ni MTP); Ollama y TGI no están documentados para este repo.
- Latencia y throughput: no disponibles; el autor no ha medido velocidad en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwopus3.5-9B-v3-BF16-W4A16-G32-AutoRound-v2 (este) | 4,62 B en safetensors cuantizado | 65.536 | Texto + imagen | Apache-2.0 | Hugging Face, safetensors y GGUF |
| Jackrong/Qwopus3.5-9B-v3 (base sin cuantizar) | no disponible en la información | no disponible | Texto + imagen | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (modelo original) | no disponible en la información | no disponible | Texto + imagen | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos base en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El autor no ha medido velocidad ni throughput en GPU; no hay garantías de latencia para producción.
- Los GGUF publicados son solo texto: pierden la torre de visión y la cabeza MTP, por lo que no sirven para tareas multimodales ni para decodificación especulativa.
- Solo se soportan cinco idiomas (en, ru, uk, el, he); el rendimiento en castellano no está verificado ni documentado.
- Riesgo de alucinación inherente a los modelos generativos; el autor solo valida aritmética y hechos en pruebas cualitativas, no con benchmarks formales.
- La cuantización W4A16 puede introducir degradación sutil frente al BF16 original, especialmente en razonamiento complejo y matemáticas, aunque las capas críticas se preservan.
- El autor declara que no responde por copias, re-subidas, merges ni re-cuantizaciones de terceros (GGUF de otros tamaños, EXL2, AWQ, MLX); solo los ficheros con SHA-256 coincidente con SHA256SUMS son auténticos.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B y del fine-tune de Jackrong.
- El número de parámetros reportado por safetensors (4,62 B) difiere del "9B" del nombre, probablemente por la mezcla de pesos BF16 y cuantizados en el repo; conviene verificar el conteo real antes de dimensionar infraestructura.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/goldhub/Qwopus3.5-9B-v3-BF16-W4A16-G32-AutoRound-v2
- Modelo base del fine-tune: https://huggingface.co/Jackrong/Qwopus3.5-9B-v3
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- GGUF y repacks: https://huggingface.co/goldhub/Ruach_Studio_Models_v2/tree/main/checkpoints/Qwopus3.5-9B-GGUF
- Repositorio Ruach Studio: https://github.com/igrbible/Ruach_Studio
- Lista Awesome YUE2: https://github.com/igrbible/Awesome-YUE2
- AutoRound de Intel: https://github.com/intel/auto-round
