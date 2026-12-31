# Delta-OPD/Delta-OPD-polaris-7b-to-qwen3-1.7b-adaptive-kl

## Resumen

Delta-OPD-polaris-7b-to-qwen3-1.7b-adaptive-kl es un modelo de lenguaje de 1.700 millones de parametros (2.031.739.904 pesos en el repositorio) obtenido mediante destilacion on-policy (Delta-OPD) sobre el modelo base Qwen/Qwen3-1.7B. Lo desarrolla el grupo Delta-OPD y forma parte de un experimento de destilacion en el que un estudiante de 1.7B aprende de un profesor de 7B (Polaris-7B), usando DeepSeek-R1-Distill-Qwen-7B como modelo de referencia congelado para la regularizacion KL adaptativa.

El modelo esta especializado en razonamiento matematico y conversacion, y se distribuye en formato Hugging Face (safetensors, BF16) bajo licencia Apache 2.0. Su relevancia radica en que demuestra que un estudiante pequeno (1.7B) puede alcanzar un rendimiento notable en tareas de matematica competitiva (AIME24/AIME25) mediante tecnicas de destilacion con regularizacion KL adaptativa, lo que lo hace atractivo para despliegues con recursos limitados.

El checkpoint liberado corresponde al paso global 270 de un entrenamiento de 300 pasos, seleccionado por su rendimiento en validacion durante el entrenamiento (media de precision en AIME24 y AIME25 con mean@32). No se han publicado resultados de benchmarks adicionales fuera de los datos de seleccion de checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos liberados en BF16; compatible con cuantizacion posterior via transformers/GGUF no especificada) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, formato Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en Qwen3-1.7B, con 2.031.739.904 parametros en BF16. El entrenamiento se realizo mediante destilacion on-policy Delta-OPD con regularizacion KL adaptativa contra el estudiante inicial congelado. El coeficiente KL comienza en 2.5 y se actualiza una vez por paso global: se multiplica por 0.99 cuando la media ponderada de recompensa por lote (`delta_opd/weighted_reward_token_mean`) es negativa y por 1.01 cuando es positiva, con recorte al intervalo [0.5, 2.5].

El profesor utilizado fue Polaris-7B y el modelo de referencia DeepSeek-R1-Distill-Qwen-7B. El entrenamiento se llevo a cabo con 8 GPUs, 300 pasos, 128 prompts x 4 respuestas por paso, longitud maxima de respuesta de 2.048 tokens, AdamW con tasa de aprendizaje 1e-6. El checkpoint exportado es `global_step_270`, convertido de FSDP a BF16 en formato Hugging Face mediante `scripts/convert_fsdp_to_hf.sh`. La seleccion de checkpoint se baso en la media de precision en AIME24 y AIME25 (mean@32, 30 preguntas por dataset, 32 muestras por pregunta), eligiendo el paso con mayor puntuacion; los empates se resolvian a favor del paso anterior. No se usaron conjuntos de test reservados para la seleccion.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico, con enfasis en problemas de competicion (AIME24/AIME25).
- Razonamiento multi-paso (capacidad inferida de su entrenamiento en tareas de matematica).
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno.
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni de vision, audio o modo thinking explicito.
- Capacidades multilingues limitadas a en y zh segun los metadatos.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo esta entrenado especificamente para tareas tipo AIME, por lo que puede emplearse en tutoria o generacion de soluciones paso a paso en entornos educativos o de evaluacion.
- Generacion de codigo asistida por razonamiento matematico: al estar especializado en razonamiento numerico, puede apoyar tareas de programacion que requieran derivaciones algebraicas o calculo simbolico.
- Chatbot conversacional en ingles y chino: su plantilla de chat y su naturaleza conversacional permiten integrarlo en asistentes multi-turno para usuarios de esos idiomas.
- Destilacion y experimentacion academica: sirve como referencia para reproducir o comparar metodos de destilacion on-policy con regularizacion KL adaptativa en entornos de investigacion.
- Evaluacion de tecnicas de destilacion: al ser un checkpoint intermedio (paso 270 de 300), es util para estudiar la dinamica de entrenamiento y la seleccion de checkpoints en pipelines de destilacion.
- Despliegue en entornos con recursos limitados: con 1.7B parametros en BF16 (repo de 4.1 GB), puede ejecutarse en GPUs de consumo para prototipos de razonamiento matematico.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la validacion durante el entrenamiento para seleccion de checkpoint:

| Paso | AIME24 acc mean@32 | AIME25 acc mean@32 | Media |
|---|---|---|---|
| 270 (seleccionado) | 0.5635 | 0.4354 | 0.4995 |
| 300 | 0.5563 | 0.4427 | 0.4995 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4-5 GB (2.031.739.904 parametros x 2 bytes + overhead de activaciones y KV cache).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16; A100, H100 o RTX 4090 sobran para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4070, RTX 4090, entre otras con 8 GB o mas.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se documenta soporte explicito de vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Delta-OPD-polaris-7b-to-qwen3-1.7b-adaptive-kl | 2.03B | no disponible | AIME24 0.5635 / AIME25 0.4354 (mean@32) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1.7B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B (referencia) | 7B | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Polaris-7B (profesor) | 7B | no disponible | no disponible | no disponible en la informacion | no disponible |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al derivar de Qwen3-1.7B hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; el enfasis en matematica no elimina el riesgo en otros dominios.
- Limitaciones de contexto o idioma: solo se declaran ingles y chino; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los profesores y modelos de referencia (Polaris-7B, DeepSeek-R1-Distill-Qwen-7B) no se redistribuyen y tienen sus propias licencias que deben consultarse.
- Caveat para produccion: el checkpoint es intermedio (paso 270 de 300) y la seleccion se hizo con validacion durante el entrenamiento, no con test reservados; el rendimiento fuera de tareas matematicas no esta evaluado.
- El repositorio no incluye checkpoints de entrenamiento, estados del optimizador, logs ni trayectorias de generacion.

## Enlaces

- Hugging Face: https://huggingface.co/Delta-OPD/Delta-OPD-polaris-7b-to-qwen3-1.7b-adaptive-kl
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado enlaces adicionales relevantes en la busqueda web (los resultados obtenidos corresponden a Delta Air Lines y a la letra griega delta, sin relacion con el modelo).
