# junafinity/Qwen4-35B-A3B-Uncensored-MLX-MXFP4

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-MXFP4 es una conversión cuantizada a formato MLX MXFP4 del modelo Qwen4-35B-A3B en su variante "abliterated" (eliminación de rechazos) publicada por OpenUncensored. El modelo original, desarrollado por Qwen (Alibaba), es un transformer de tipo mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos por token, diseñado para tareas multimodales de imagen-texto y razonamiento. Esta versión concreta la publica junafinity bajo la marca VeriSafe.Live y está pensada exclusivamente para ejecución en Apple Silicon mediante la librería oMLX.

El interés de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE híbrida con capas Gated DeltaNet y atención completa, una ventana de contexto de 1.048.576 tokens y una torre de visión preservada. Todo ello empaquetado en unos 36,5 GB de pesos safetensors cuantizados a 4 bits (MXFP4, grupo de 32), lo que permite su despliegue en equipos con 64 GB de memoria unificada.

La relevancia actual es doble. Por un lado, demuestra la viabilidad de servir modelos MoE multimodales de gran contexto en hardware de consumo Apple. Por otro, al tratarse de una build sin alineamiento de seguridad, sirve como material de estudio para investigación en mecanismos de rechazo, red-teaming y evaluación de robustez, siempre con las salvaguardas externas adecuadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (40 capas: 3 Gated DeltaNet : 1 full attention), 256 expertos enrutados (8 activos) + experto compartido, hyper-connections, n-gram embedding |
| Parametros totales | 56.823.261.843 (según safetensors); ~35B nominales |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (4 bits, grupo de 32), ~5,1 bits por peso de media; torre de visión en BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 8 shards, 36,52 GB (34,01 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas que alternan en proporción 3:1 entre capas Gated DeltaNet (atención lineal con estado recurrente) y capas de atención completa. Dispone de 256 expertos enrutados de los que se activan 8 por token, más un experto compartido, lo que resulta en unos 3B parámetros activos sobre un total de 35B. Incorpora además hyper-connections, n-gram embedding y una torre de visión de 27 capas ViT con parches de 16 píxeles. El checkpoint incluye una cabeza MTP (multi-token prediction) de 1 capa.

Esta conversión concreta no parte del checkpoint oficial de Qwen, sino de la build BF16 abliterated de OpenUncensored, de la que se transmitieron todos los pesos con oMLX 0.8.2 en un Apple M4 Max de 128 GB en 34 segundos, sin calibración. La cuantización aplica MXFP4 con grupo de 32 a la mayoría de tensores, manteniendo la torre de visión (333 tensores) en BF16 y preservando la cabeza MTP (32 tensores fuente, 66 contando escalas y sesgos). El resultado son 2945 tensores en total. No se dispone de información sobre el dataset de entrenamiento original ni sobre las fases de RLHF o DPO aplicadas por Qwen.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo modo de razonamiento (thinking mode) heredado del modelo base.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text) gracias a la torre ViT preservada.
- Generación de código y resolución de problemas matemáticos.
- Soporte de tool calling y function calling.
- Capacidad de operar como agente con razonamiento multi-turno y contexto muy largo (hasta 1M tokens).
- Decodificación especulativa nativa mediante la cabeza MTP (Lightning MTP en oMLX).
- Multilingüe limitado: la model card declara únicamente inglés.
- Sin alineamiento de seguridad: responde a peticiones que el modelo original rechazaría.

## Casos de uso

- Investigación en seguridad de IA: estudiar qué mecanismos internos implementan el rechazo comparando las activaciones de esta build abliterated con las del Qwen4-35B-A3B original, aprovechando que ambos comparten arquitectura y tokenizador.
- Red-teaming y evaluación de robustez: generar grandes volúmenes de respuestas a prompts adversarios para entrenar y validar clasificadores de moderación, dado que el modelo no bloquea las peticiones.
- Análisis de documentos extensos con imágenes: procesar manuales técnicos, informes o expedientes de cientos de miles de tokens junto con figuras y diagramas, gracias a la ventana de 1M tokens y a la torre de visión.
- Asistencia de código en local sobre Apple Silicon: integrar el modelo en un IDE o pipeline de CI/CD mediante tool calling, con la ventaja de que los 36,5 GB caben en un Mac de 64 GB y no requieren enviar código a la nube.
- Experimentación con arquitecturas híbridas: evaluar el comportamiento de las capas Gated DeltaNet frente a la atención completa en tareas de contexto largo, sirviendo como banco de pruebas para investigadores de arquitecturas.
- Prototipado de agentes multimodales: construir flujos de agente que alternen lectura de imágenes, llamadas a herramientas y razonamiento encadenado, en un entorno de desarrollo controlado y sin exposición a usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta datos de velocidad de decodificación medidos en un Apple M4 Max: aproximadamente 60 tok/s para esta build MXFP4 frente a unos 82 tok/s para la build oQ8 de 8 bits, pese a que esta última ocupa unos 62 GB.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 36,5 GB de pesos, más overhead de contexto; encaja con holgura en equipos de 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con al menos 64 GB de memoria unificada; probado en M4 Max de 128 GB. No es compatible con GPU NVIDIA o AMD mediante esta build.
- Cabe en GPU de consumo Apple (M2/M3/M4 Pro con 64 GB o superior); no está pensado para GPUs de consumo NVIDIA por el formato MLX.
- Opciones de despliegue: exclusivamente oMLX 0.8.2 (probado) con procesador Qwen3VLProcessor y sin código remoto. No es cargable en mlx-vlm estándar ni en transformers.
- Latencia y throughput: aproximadamente 60 tok/s de decodificación en M4 Max según el autor; no se dispone de datos de prefill ni de latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-MXFP4 (este) | ~35B totales, ~3B activos | 1.048.576 | MLX MXFP4, 36,5 GB | apache-2.0 | Abliterated, solo Apple Silicon, ~60 tok/s en M4 Max |
| Qwen4-35B-A3B-Uncensored-MLX-oQ8 (misma familia) | ~35B totales, ~3B activos | 1.048.576 | MLX oQ8, ~62 GB | apache-2.0 | Misma base abliterated, mayor fidelidad, ~82 tok/s en M4 Max |
| Qwen/Qwen4-35B-A3B (original) | ~35B totales, ~3B activos | 1.048.576 | BF16 safetensors | apache-2.0 | Con alineamiento de seguridad, formato estándar |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (fuente) | ~35B totales, ~3B activos | 1.048.576 | BF16 safetensors | apache-2.0 | Abliterated en precisión completa, base de esta cuantización |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a estas alternativas.

## Limitaciones y advertencias

- El alineamiento de seguridad ha sido sustancialmente eliminado: el modelo cumplirá peticiones dañinas, poco éticas, ofensivas o ilegales que el original rechazaría. No debe desplegarse ante usuarios finales sin capas propias de moderación.
- Riesgo elevado de alucinación inherente al modelo base, agravado por la falta de rechazos: puede generar contenido falso con aparente seguridad.
- Idiomas: solo se declara inglés; el rendimiento en castellano no está garantizado.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el autor declina toda responsabilidad y exige cumplimiento legal por parte del usuario; el uso previsto es investigación legítima.
- Compatibilidad de runtime muy restringida: no carga en mlx-vlm estándar ni en transformers, solo en oMLX 0.8.2.
- Menor velocidad y fidelidad que la build oQ8 de la misma familia pese a ocupar menos espacio; elegir MXFP4 solo por límite de memoria.
- El config.json declara `qwen4_exp` mientras que la arquitectura fuente es `qwen4_moe`, lo que puede causar incompatibilidades con herramientas que validen el campo de arquitectura.
- Sin datos publicados de benchmarks que permitan estimar la degradación introducida por la cuantización de 4 bits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junafinity/Qwen4-35B-A3B-Uncensored-MLX-MXFP4
- Build oQ8 hermana: https://huggingface.co/junafinity/Qwen4-35B-A3B-Uncensored-MLX-oQ8
- Modelo fuente abliterated: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime oMLX: https://github.com/jundot/omlx
- Sitio del autor (VeriSafe.Live): https://verisafe.live
- Contacto: info@verisafe.live
