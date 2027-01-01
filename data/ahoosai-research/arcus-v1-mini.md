# AhoosAI-Research/Arcus-v1-Mini

## Resumen

Arcus-v1-Mini es un modelo de lenguaje multimodal desarrollado por AhoosAI-Research, construido desde cero con una arquitectura de mezcla de expertos (MoE) sobre una base densa previa denominada Avan 1. El modelo combina un decoder transformer con ocho expertos por capa, de los cuales se activan dos por token mediante un router, lo que permite mantener un coste de inferencia moderado pese a su capacidad total.

El modelo tiene aproximadamente 520 millones de parámetros de lenguaje, de los que unos 158 millones están activos por token, y una ventana de contexto de 2.048 tokens que incluye el prompt, los parches de imagen y los tokens generados. Se distribuye en tres checkpoints: Avan 1 (CH6750, base densa de 98 millones de parámetros), Arcus Base (CH142568) y una versión instructiva ajustada (SFT, CH156089) que soporta conversación y preguntas sobre imágenes mediante un codificador SigLIP 2.

Su relevancia radica en la transparencia del proceso de entrenamiento y en la publicación de los pesos intermedios, lo que permite estudiar la evolución desde una base densa hasta un modelo MoE multimodal. Está orientado a los idiomas persa e inglés y se publica bajo una licencia propia, AAM-v1, con una licencia Apache 2.0 adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con mezcla de expertos (MoE), 8 expertos por capa y 2 activos por token; codificador visual SigLIP 2 en el checkpoint SFT |
| Parametros totales | 520 millones (lenguaje) |
| Parametros activos | Aproximadamente 158 millones por token |
| Longitud de contexto | 2.048 tokens (prompt + parches de imagen + tokens generados) |
| Tipos de cuantizacion | No disponible (los pesos se publican en FP32) |
| Idiomas soportados | Persa (fa) e ingles (en) |
| Licencia | AAM-v1 (license: other) con Apache 2.0 adicional |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

Arcus parte de Avan 1, una base densa de 98.142.272 parámetros y 22 capas entrenada para predicción de siguiente token en persa, inglés y matemáticas. El entrenamiento inicial abarcó 3.538.944.000 tokens procedentes de Wikipedia en persa, FineWeb-2, FineWeb-Edu en inglés, FineMath y ejercicios matemáticos en persa. En el paso 2.025 se utilizó QuBE-G para duplicar la profundidad añadiendo una capa junto a cada capa existente, con contribución inicial nula a la salida, manteniendo la pérdida de evaluación en 3,4252 justo antes y después del cambio. Tras 6.750 pasos, la validación en persa pasó de una pérdida de 10,3330 a 2,9843.

Para construir Arcus-MoE, cada red feed-forward de Avan se copió en ocho expertos y se añadió un router que selecciona dos expertos por token y combina sus salidas; a lo largo del entrenamiento cada experto recibió una mezcla distinta de tokens. En la parte multimodal se conectó un codificador SigLIP 2 preentrenado, que representa cada imagen mediante 196 vectores, más una capa de proyección que los lleva al espacio del texto. El entrenamiento total ascendió a 8.210.612.224 tokens (3.538.944.000 de Avan más 4.671.668.224 de Arcus), contando pasadas repetidas sobre el texto. El checkpoint SFT se obtuvo a partir de CH142568 en seis etapas. El tokenizador es un byte-pair encoding propio con vocabulario de 32.000 unidades, construido con un 65 % de texto persa y con normalización de variantes de ی y ک y restauración de medio espacios. No se indica en la información disponible si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y continuación de textos (checkpoints Avan 1 y Arcus Base).
- Conversación multi-turno con plantilla de estilo ChatML (checkpoint SFT CH156089).
- Respuesta a preguntas sobre una imagen local, con codificador visual SigLIP 2 (checkpoint SFT).
- Razonamiento básico en ciencias y matemáticas, con evaluación en ARC-Easy y HellaSwag.
- Soporte bilingüe persa e inglés con un tokenizador compartido entre checkpoints.
- Inferencia en CPU por defecto (decodificación greedy) y en CUDA mediante `--device cuda`.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explícito (etiquetas think), audio ni vídeo.

## Casos de uso

- Asistente conversacional en persa: el checkpoint SFT CH156089 permite mantener diálogos en persa con una ventana de 2.048 tokens, adecuado para consultas breves y atención al cliente de baja latencia.
- Preguntas y respuestas sobre imágenes: con el codificador SigLIP 2, el modelo puede describir una foto o responder preguntas sobre ella, útil para accesibilidad o clasificación visual ligera.
- Prototipado educativo de arquitecturas MoE: al publicarse los tres checkpoints (denso, base MoE y SFT), investigadores pueden analizar el efecto de duplicar capas con QuBE-G y de introducir expertos.
- Completado de texto con modelos base: Avan 1 y CH142568 sirven para experimentar con continuación de texto en persa e inglés en entornos de investigación.
- Procesamiento de textos en persa con normalización: el tokenizador y el modelo están entrenados sobre texto persa normalizado, útil en tareas de limpieza y generación de contenido persa.
- Despliegue en hardware modesto: con 520 millones de parámetros totales y 158 millones activos, el modelo puede ejecutarse en CPU para demostraciones y pruebas unitarias sin GPU.
- Evaluación de modelos de referencia: al ser un modelo pequeño y bien documentado, sirve como baseline para comparar técnicas de tokenización persa o arquitecturas MoE.

## Benchmarks y rendimiento

| Tarea | Avan 1 | Arcus base |
|---|---:|---:|
| ARC-Easy (aciertos sobre 500) | 212 | 223 |
| HellaSwag (aciertos) | 200 | 206 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: no disponible de forma explícita, pero con 520 millones de parámetros totales los pesos en FP32 ocupan aproximadamente 2,1 GB, más los buffers de activación y el codificador visual en el checkpoint SFT.
- El repositorio ocupa 5,3 GB, lo que incluye los tres checkpoints y los pesos FP32.
- GPU recomendadas: no se especifican; el modelo puede ejecutarse en CPU por defecto (decodificación greedy) y en CUDA con PyTorch habilitado.
- Cabe en GPU de consumo: con ~2,1 GB en FP32 y ~158 millones de parámetros activos, es compatible con GPU consumer de 4 GB o más (RTX 3050, RTX 4060, RTX 4090), aunque no se publican requisitos oficiales.
- Opciones de despliegue: implementación de referencia en PyTorch mediante `run.py`; no registra clase `AutoModel`, por lo que no es compatible directamente con vLLM, TGI ni Ollama según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Arcus-v1-Mini | 520 M (158 M activos) | 2.048 tokens | AAM-v1 + Apache 2.0 | Hugging Face |
| Avan 1 (incluido en el mismo repo) | 98 M | 2.048 tokens | AAM-v1 | Hugging Face |
| Modelos comparables de la categoría MoE pequeña | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros modelos en la información proporcionada para realizar una comparación cuantitativa.

## Limitaciones y advertencias

- Las salidas pueden repetirse o contener errores; el autor recomienda evaluar los modelos antes de usarlos en producción.
- Sesgos conocidos: no disponibles, aunque el entrenamiento se apoya en Wikipedia y FineWeb, con sesgos propios de esas fuentes.
- Riesgo de alucinación: el autor advierte explícitamente de errores en las salidas.
- Contexto limitado a 2.048 tokens, que incluye prompt, parches de imagen y tokens generados, lo que restringe conversaciones largas y documentos extensos.
- Solo se soportan persa e inglés; no hay evidencia de rendimiento en castellano.
- Licencia AAM-v1 (other): es necesario revisar el archivo LICENSE-AAM-v1.txt para conocer las restricciones de uso comercial.
- No se ha documentado soporte de tool calling ni de agentes.
- La arquitectura requiere el script `run.py` incluido y no es compatible con la clase `AutoModel` estándar, lo que limita la integración con frameworks convencionales.
- No se proporcionan datos de cuantización, por lo que las opciones de despliegue en memoria reducida no están verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AhoosAI-Research/Arcus-v1-Mini
- Licencia AAM-v1: https://huggingface.co/AhoosAI-Research/Arcus-v1-Mini/blob/main/LICENSE-AAM-v1.txt
- Licencia Apache 2.0: https://huggingface.co/AhoosAI-Research/Arcus-v1-Mini/blob/main/LICENSE-Apache-2.0.txt
- NOTICE: https://huggingface.co/AhoosAI-Research/Arcus-v1-Mini/blob/main/NOTICE
- Avan 1 (CH6750): https://huggingface.co/AhoosAI-Research/Arcus-v1-Mini/tree/main/CH6750
- Arcus Base (CH142568): https://huggingface.co/AhoosAI-Research/Arcus-v1-Mini/tree/main/CH142568
- Arcus SFT (CH156089): https://huggingface.co/AhoosAI-Research/Arcus-v1-Mini/tree/main/CH156089
