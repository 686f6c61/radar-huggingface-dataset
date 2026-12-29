# kyunle/Uni-Merge-Qwen4-35B-A3B-General-10in1-NVFP4-DQ8-Basalt

## Resumen

Uni-Merge-Qwen4-35B-A3B-General-10in1-NVFP4-DQ8-Basalt es una ficha de modelo publicada en Hugging Face por el usuario kyunle el 29 de diciembre de 2026. Por su nomenclatura, el identificador remite a un modelo de arquitectura Qwen de la familia "4", con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos (sufijo A3B, indicativo de mixture-of-experts), obtenido mediante una fusión de pesos ("Uni-Merge") y combinación de diez variantes especializadas en propósito general ("General-10in1"). El sufijo NVFP4-DQ8-Basalt apunta a una cuantización a 4 bits en formato NVFP4 con algún esquema adicional DQ8 y el alias "Basalt" del procedimiento de cuantización.

El modelo resuelve el problema de desplegar un modelo de mezcla de expertos de tamaño medio-alto en entornos con VRAM limitada, en particular GPUs Blackwell que incorporan soporte nativo para bloques FP4. Al tratarse de una publicación reciente sin descargas ni likes registrados, su validación comunitaria es nula en el momento de la consulta.

La model card publicada no aporta información técnica adicional más allá de la declaración de licencia MIT; todos los detalles de entrenamiento, arquitectura exacta y evaluación proceden únicamente del nombre del repositorio y deben considerarse no verificados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts de la familia Qwen (deducida del identificador; no confirmada en la model card) |
| Parámetros totales | 35B (deducidos del identificador "35B-A3B") |
| Parámetros activos | Aproximadamente 3B (deducidos del identificador "A3B"; no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 con cuantización adicional DQ8 (deducido del identificador; no se documentan esquemas alternativos) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (no se documenta si es safetensors, GGUF u otro) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura ni el proceso de entrenamiento. El identificador indica que se trata de un merge ("Uni-Merge") de diez modelos especializados en dominio general ("General-10in1") sobre una base Qwen, con cuantización NVFP4 y DQ8. No hay información sobre el número de tokens de entrenamiento, la composición del conjunto de datos, la aplicación de RLHF o DPO ni sobre métodos de decodificación especulativa u optimizaciones de atención.

Tampoco se documenta cómo se realizó la fusión de pesos (por ejemplo, si emplea técnicas de merging como TIES, DARE, SLERP o un algoritmo propio), ni qué expertos o capas se vieron afectados por la cuantización NVFP4. Sin esta información no es posible evaluar la fidelidad del modelo cuantizado respecto a las variantes originales.

## Capacidades

- Generación de texto en modo conversacional y de instrucciones, presuntamente candidato generalista dado el sufijo "General", sin confirmación documental.
- Razonamiento, programación y matemáticas: capacidades heredadas de la familia Qwen, no verificadas en esta publicación concreta.
- Soporte de tool calling o function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Cobertura multilingüe: no documentada; los idiomas del repositorio figuran como no disponibles.
- Capacidades especiales: no documentadas (no se mencionan modo de razonamiento, visión ni audio).

## Casos de uso

- Despliegue en GPUs Blackwell de consumo o profesionales: el formato NVFP4 puede reducir la huella de memoria a 4 bits por parámetro en hardware con soporte FP4, un escenario al que apuntan los sufijos de cuantización del identificador, aunque no hay datos de rendimiento que lo confirmen.
- Experimentación con mezcla de expertos: el repositorio puede servir como material base para equipos de investigación que quieran estudiar el efecto de la fusión de pesos y la cuantización NVFP4 sobre un MoE de aproximadamente 35B totales y 3B activos.
- Inferencia en servidores con vLLM o SGLang (siempre que se pueda verificar la disponibilidad de kernels NVFP4 y el formato de pesos real), para cargas de trabajo de instrucciones generales.
- Evaluación comparativa de recetas de cuantización: como punto de partida para medir la pérdida de calidad frente a la versión sin cuantizar, dado que la licencia MIT permite uso interno y externo sin restricciones.
- Integración en prototipos de aplicaciones de asistencia conversacional con licencia permisiva, siempre que se realice una evaluación previa de calidad y seguridad.
- Formación y divulgación técnica: ejemplo didáctico de cómo se nombra y documenta (o se infra-documenta) un modelo mergeado y cuantizado en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Una estimación orientativa para un MoE de 35B totales cuantizado a 4 bits sería de aproximadamente 18-20 GB solo para pesos, más memoria para caché KV y activaciones; esta cifra no procede de la model card y debe tratarse como especulación.
- GPU recomendadas: no especificadas por el autor. Las cuantizaciones NVFP4 requieren, en principio, GPUs NVIDIA con soporte de bloques FP4 (arquitectura Blackwell, como RTX 50 Series o GB200/H200 de línea servidor); en arquitecturas anteriores el formato podría expandirse a tipos de mayor precisión, con la penalización correspondiente.
- Compatibilidad con GPU de consumo: no confirmada; todo lo que dependa de NVFP4 nativo quedaría fuera de RTX 4090 y generaciones anteriores.
- Opciones de despliegue: no documentadas. No hay evidencia de que existan pesos en GGUF, por lo que llama.cpp u Ollama no están garantizados; la integración con vLLM o TensorRT-LLM dependería de que los pesos estén en formato compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Estado de la información |
|---|---|---|---|---|---|
| Uni-Merge-Qwen4-35B-A3B-General-10in1-NVFP4-DQ8-Basalt | MoE (Qwen, deducida) | 35B totales / ~3B activos | No disponible | MIT | Model card sin datos técnicos; 0 descargas |
| Qwen2.5-MoE-A2.7B | MoE | 14B totales / 2.7B activos | No disponible en esta ficha | Apache 2.0 | Modelo publicado por Alibaba |
| Mixtral 8x7B | MoE | 46.7B totales / 12.9B activos | 32k | Apache 2.0 | Modelo publicado por Mistral AI |

No se dispone de datos de rendimiento del modelo reseñado que permitan una comparación real; la tabla solo contrasta especificaciones públicas de los modelos alternativos.

## Limitaciones y advertencias

- La model card está prácticamente vacía: no hay documentación de arquitectura, entrenamiento, contexto, idiomas, formato de pesos ni instrucciones de uso. Cualquier afirmación técnica sobre el modelo (salvo la licencia MIT) procede de la interpretación del identificador y no está verificada.
- Riesgo elevado de alucinación y de comportamiento impredecible en ausencia de evaluación y de datos de alineamiento.
- La fusión de diez variantes ("10in1") y la cuantización NVFP4-DQ8 pueden degradar la calidad respecto a los modelos fuente; no hay métricas que lo cuantifiquen.
- Sesgos desconocidos: no hay información que permita caracterizarlos.
- Licencia MIT: permite uso comercial y modificación sin restricciones relevantes, pero el autor no ofrece garantía alguna ni documentación sobre procedencia de datos.
- Compatibilidad problemática: si el formato NVFP4 no está soportado por la pila de inferencia elegida (vLLM, TensorRT-LLM, llama.cpp), el modelo podría no poder cargarse o ejecutarse con el rendimiento esperado.
- Cero descargas y cero likes en el momento de la consulta: no existe validación comunitaria ni evidencia de que el repositorio se cargue correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/kyunle/Uni-Merge-Qwen4-35B-A3B-General-10in1-NVFP4-DQ8-Basalt
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
