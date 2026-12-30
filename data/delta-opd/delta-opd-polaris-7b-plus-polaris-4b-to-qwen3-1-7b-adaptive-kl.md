# Delta-OPD/Delta-OPD-polaris-7b-plus-polaris-4b-to-qwen3-1.7b-adaptive-kl

## Resumen

Delta-OPD-polaris-7b-plus-polaris-4b-to-qwen3-1.7b-adaptive-kl es un modelo de lenguaje de 1,7B parámetros derivado de Qwen/Qwen3-1.7B mediante destilación on-policy con la técnica Delta-OPD y regularización KL adaptativa. Lo publica el usuario Delta-OPD en Hugging Face y forma parte de una serie de experimentos de destilación de conocimiento en los que dos profesores de mayor tamaño (Polaris-7B y Polaris-4B) transfieren capacidades de razonamiento matemático a un estudiante pequeño de la familia Qwen3.

El modelo se distribuye en formato BF16 Hugging Face safetensors, con pesos completos de 2.031.739.904 parámetros según los metadatos del Hub (el repositorio ocupa 4,1 GB). La arquitectura subyacente es la del Qwen3-1.7B original, un transformer denso con soporte de plantilla de chat, y el entrenamiento se centró en mejorar el rendimiento en problemas matemáticos competitivos (AIME24 y AIME25) mediante un esquema de destilación con coeficiente KL que se ajusta dinámicamente según la recompensa media del lote.

Su relevancia radica en que demuestra que un estudiante de 1,7B parámetros puede alcanzar una precisión media del 51,3 % en AIME24/AIME25 con `mean@32` tras solo 300 pasos de entrenamiento con 8 GPU, lo que resulta de interés para investigadores que exploran métodos de destilación eficientes y para desarrolladores que necesitan modelos pequeños de razonamiento matemático desplegables en hardware modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B base) |
| Parámetros totales | 2.031.739.904 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen3-1.7B; no especificada en la model card) |
| Tipos de cuantización | No disponible (solo se publican pesos BF16 safetensors) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, formato Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por destilación del Qwen3-1.7B, un transformer denso con atención estándar y plantilla de chat conversacional. El método empleado es Delta-OPD (on-policy distillation) con regularización KL adaptativa contra el estudiante inicial congelado. El coeficiente KL arranca en 2,5 y se actualiza una vez por paso global: se multiplica por 0,99 cuando la recompensa media ponderada por token del lote es negativa y por 1,01 cuando es positiva, con recorte al intervalo [0,5, 2,5].

Los profesores utilizados durante el entrenamiento fueron Polaris-7B (con DeepSeek-R1-Distill-Qwen-7B como referencia) y Polaris-4B (con Qwen3-4B como referencia). El entrenamiento se realizó con 8 GPU, 300 pasos, 128 prompts por paso con 4 respuestas cada uno, longitud máxima de respuesta de 2.048 tokens, optimizador AdamW y tasa de aprendizaje de 1e-6. El checkpoint exportado corresponde al paso global 300, convertido de FSDP a BF16 Hugging Face. La selección del checkpoint se hizo con validación durante el entrenamiento en los pasos 30, 60, …, 300, usando como criterio la media equiponderada de la precisión en AIME24 y AIME25 (`mean@32`, 30 preguntas por conjunto, 32 muestras por pregunta); el paso 300 obtuvo la puntuación más alta.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen3.
- Razonamiento matemático orientado a problemas competitivos (AIME24, AIME25), objetivo principal del entrenamiento.
- Capacidad de razonamiento multi-paso implícita en el entrenamiento de destilación; no se documenta un modo de pensamiento explícito ni etiquetas think en la model card.
- Soporte multilingüe limitado a inglés y chino.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni otras modalidades.
- No se documenta decodificación especulativa ni optimizaciones de inferencia específicas.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está entrenado específicamente para AIME24/AIME25, por lo que es adecuado para generar soluciones paso a paso en entornos educativos o de evaluación de razonamiento matemático.
- Tutoría matemática automatizada: con 1,7B parámetros y soporte de chat en inglés y chino, puede desplegarse como asistente de resolución de ejercicios en plataformas educativas con presupuesto de cómputo reducido.
- Generación de datos sintéticos de razonamiento: al ser un estudiante destilado de profesores de 4B y 7B, puede usarse para producir trazas de razonamiento matemático que alimenten otros pipelines de entrenamiento.
- Evaluación de métodos de destilación: el checkpoint sirve como referencia reproducible para comparar técnicas de destilación on-policy y regularización KL adaptativa frente a otros esquemas.
- Despliegue en entornos con GPU consumer: su tamaño de 1,7B parámetros permite inferencia en GPUs de gama media con cuantización, aunque el repositorio solo publica pesos BF16.
- Investigación en alineación y regularización: el esquema de ajuste dinámico del coeficiente KL según la recompensa del lote es un caso de estudio para experimentos de regularización en RLHF/destilación.
- Chat conversacional bilingüe (inglés/chino) en aplicaciones de bajo coste donde el razonamiento matemático sea la tarea principal.

## Benchmarks y rendimiento

La model card solo reporta resultados de validación durante el entrenamiento en AIME24 y AIME25 para el checkpoint seleccionado (paso 300). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Benchmark | Métrica | Resultado |
|---|---|---|
| AIME24 | accuracy mean@32 | 0,5625 |
| AIME25 | accuracy mean@32 | 0,4635 |
| Media AIME24/AIME25 | accuracy mean@32 | 0,5130 |

No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4 GB para los pesos (2.031.739.904 parámetros × 2 bytes) más overhead de activaciones y KV cache; el repositorio ocupa 4,1 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 con margen; A100, H100, RTX 4090, RTX 3090 y GPUs similares son suficientes.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en BF16; con cuantización a 8 bits o 4 bits cabría en GPUs de 4-6 GB, aunque el autor no publica versiones cuantizadas.
- Opciones de despliegue: transformers (documentado en la model card con `AutoModelForCausalLM` y `device_map="auto"`), text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles; no se documentan versiones GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Delta-OPD-polaris-7b-plus-polaris-4b-to-qwen3-1.7b-adaptive-kl | 1,7B (2,03B en metadatos) | No disponible | AIME24 0,5625 / AIME25 0,4635 (mean@32) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B (profesor de referencia) | 7B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Qwen3-4B (profesor de referencia) | 4B | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento no puede realizarse con cifras.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al heredar la base Qwen3-1.7B, es previsible que arrastre los sesgos del modelo original, aunque no se cuantifican.
- Riesgo de alucinación: no se evalúa en la información disponible; el entrenamiento se centra en matemáticas, por lo que fuera de ese dominio el comportamiento no está caracterizado.
- Limitaciones de contexto o idioma: solo se declaran inglés y chino; la longitud de contexto no se especifica y se hereda de Qwen3-1.7B.
- Restricciones de licencia: Apache 2.0 permite uso comercial; los profesores (Polaris-7B, Polaris-4B, DeepSeek-R1-Distill-Qwen-7B, Qwen3-4B) se usaron solo para entrenamiento y no se redistribuyen, pero sus términos deben consultarse por separado.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el Hub, se publicó en diciembre de 2026 y no incluye versiones cuantizadas ni GGUF; la validación se hizo solo con AIME24/AIME25 y no con conjuntos de test retenidos, lo que puede sobreestimar el rendimiento real.
- El repositorio solo contiene pesos del estudiante, configuración, tokenizer, configuración de generación y licencia; no hay checkpoints de entrenamiento, estados del optimizador ni trayectorias de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/Delta-OPD/Delta-OPD-polaris-7b-plus-polaris-4b-to-qwen3-1.7b-adaptive-kl
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado en la búsqueda web enlaces relevantes al modelo (los resultados corresponden a Delta Air Lines, Delta FM, Delta Plus y la entrada de Wikipedia sobre delta, sin relación con el modelo).
