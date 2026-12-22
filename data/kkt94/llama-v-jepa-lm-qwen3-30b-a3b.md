# kkt94/Llama-V-JEPA-LM-Qwen3-30B-A3B

## Resumen

Llama-V-JEPA-LM-Qwen3-30B-A3B es un modelo de lenguaje y vídeo multimodal desarrollado por el autor kkt94, que combina un codificador de vídeo congelado V-JEPA 2.1 (ViT-G) con el modelo de lenguaje MoE Qwen3-30B-A3B mediante un puente espectral que transforma cada clip de 32 fotogramas en 1.024 tokens visuales. Resuelve la comprensión de dinámicas temporales en vídeo (dirección, velocidad, orden y estado de los objetos) y está orientado a tareas de pregunta-respuesta sobre vídeo.

Con 32.399.687.680 parámetros totales y aproximadamente 3,3B activos por token, el modelo se entrena con supervisión contrafactual sobre 4,50M de muestras públicas. Alcanza una media de 69,49 en 12 puntuaciones sobre 11 benchmarks de vídeo, frente a 63,33 de Qwen3-VL-30B-A3B. Su relevancia radica en que conserva la capacidad matemática y de lenguaje del modelo base (GSM8K 88,7) mientras mejora sustancialmente la comprensión temporal de vídeo. Se distribuye con licencia Apache-2.0, aunque el prefijo "Llama" del nombre obedece a requisitos de licencia de un subconjunto de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen3-30B-A3B) + codificador de vídeo V-JEPA 2.1 (ViT-G) con puente espectral |
| Parametros totales | 32.399.687.680 |
| Parametros activos | ~3,3B por token (8 de los expertos activados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo acopla un codificador de vídeo congelado V-JEPA 2.1 (ViT-G), concebido como world model, a un LLM MoE Qwen3-30B-A3B de 30,5B parámetros con unos 3,3B activos por token. Un puente espectral convierte cada clip de 32 fotogramas en 1.024 tokens visuales, que se inyectan en el modelo de lenguaje. El entrenamiento emplea supervisión contrafactual: transformaciones a nivel de píxel sobre vídeos públicos generan variantes equilibradas en respuestas, cuyas respuestas quedan fijadas por construcción y difieren solo en cómo cambia la escena, de modo que el LLM aprende a leer las dinámicas que el codificador world model transporta. Se entrenó sobre 4,50M de muestras públicas.

La innovación técnica destacable es el puente espectral que comprime la información espacio-temporal del codificador V-JEPA en un número fijo de tokens visuales, junto con el esquema de supervisión contrafactual que aísla la comprensión de dinámicas. El modelo soporta inferencia por lotes con FlashAttention 2 y despliegue con vLLM, SGLang y TokenSpeed.

## Capacidades

- Generación de texto y razonamiento sobre contenido de vídeo (video-text-to-text).
- Comprensión de dinámicas temporales: dirección, velocidad, orden y estado de los objetos.
- Pregunta-respuesta sobre vídeo (video question answering).
- Capacidad matemática y de lenguaje heredada del modelo base (GSM8K 88,7; MATH-hard 60,0).
- Extracción de características (feature-extraction) y modelado de mundo (world-model).
- Capacidades multilingües limitadas al inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Análisis de vigilancia y seguridad: el modelo puede responder preguntas sobre dirección y velocidad de personas u objetos en clips de 32 fotogramas, aprovechando su comprensión de dinámicas temporales (SSv2 93,1).
- Revisión de vídeo en producción industrial: detección de orden de operaciones y cambios de estado en líneas de montaje mediante pregunta-respuesta sobre secuencias de vídeo.
- Accesibilidad y descripción de vídeo: generación de respuestas descriptivas sobre contenido temporal para indexación y búsqueda de archivos audiovisuales.
- Deportes y análisis de movimiento: consultas sobre trayectorias y secuencias de acciones en clips deportivos, con buen rendimiento en NExT-QA (82,2).
- Asistentes de vídeo interactivos: integración en interfaces de pregunta-respuesta en tiempo real sobre clips, con despliegue mediante vLLM o SGLang para inferencia por lotes.
- Investigación en world models: uso del codificador V-JEPA congelado y el puente espectral como base para experimentos de representación de dinámicas y generalización a dominios no vistos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| MVBench | accuracy | 73,9 |
| PerceptionTest | accuracy | 78,0 |
| TVBench | accuracy | 75,0 |
| TempCompass | accuracy | 79,1 |
| TOMATO | accuracy | 57,5 |
| MotionBench | accuracy | 59,7 |
| NExT-QA | accuracy | 82,2 |
| MVP | pair accuracy | 58,2 |
| TemporalBench (binary) | accuracy | 75,8 |
| SSv2 (multiple choice) | accuracy | 93,1 |
| Vinoground text | text pair accuracy | 72,8 |
| Vinoground video | video pair accuracy | 28,6 |
| Media 12 puntuaciones | average | 69,49 |

Comparativas declaradas por el autor en la media de 12 puntuaciones: 69,49 frente a 66,41 de MiniCPM-V-4.7-35B-A3B, 65,87 de Qwen3-VL-32B-Instruct, 63,33 de Qwen3-VL-30B-A3B y 62,55 de InternVL3.5-30B-A3B. En seis conjuntos retenidos (relaciones de velocidad no vistas, corpus fuente no visto, combinaciones no vistas, simulador no visto) obtiene 95,65 de media frente a 47,57–58,31 de esos cuatro modelos. Capacidad matemática: GSM8K 88,7 (frente a 88,8 de Qwen3-30B-A3B) y MATH-hard 60,0 (frente a 57,6).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 64,8 GB en safetensors, lo que da una referencia del peso en precisión completa.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: transformers (inferencia por lotes con FlashAttention 2), vLLM, SGLang y TokenSpeed.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Demo en navegador mediante ZeroGPU en Hugging Face Spaces.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 12 puntuaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-V-JEPA-LM-Qwen3-30B-A3B | 32,4B (MoE, ~3,3B activos) | no disponible | 69,49 | Apache-2.0 | Hugging Face |
| Qwen3-VL-30B-A3B | 30B (MoE) | no disponible | 63,33 | no disponible | Hugging Face |
| Qwen3-VL-32B-Instruct | 32B | no disponible | 65,87 | no disponible | Hugging Face |
| MiniCPM-V-4.7-35B-A3B | 35B (MoE) | no disponible | 66,41 | no disponible | Hugging Face |
| InternVL3.5-30B-A3B | 30B (MoE) | no disponible | 62,55 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada; el modelo genera respuestas de lenguaje sobre vídeo y puede producir contenido no fundamentado en la escena.
- Limitaciones de idioma: solo inglés; no se declara soporte multilingüe.
- Limitaciones de contexto: no disponible; cada clip se procesa en ventanas de 32 fotogramas y 1.024 tokens visuales.
- Rendimiento bajo en Vinoground video (28,6 de precisión por pares), lo que indica dificultad en la comparación de pares de vídeo.
- Restricciones de licencia: Apache-2.0, pero el prefijo "Llama" es obligatorio por el uso del split FGQA de PLM-Video-Human (salida de Llama 3.2), cuya licencia exige el prefijo en modelos entrenados con esos datos.
- El codificador de vídeo V-JEPA 2.1 está congelado; no se ajusta durante el entrenamiento.
- Benchmarks declarados por el autor con `verified: false`; no hay verificación independiente.
- Requiere `custom_code` en transformers, lo que puede complicar el despliegue en entornos estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Qwen3-30B-A3B
- Paper: https://arxiv.org/abs/2611.17831
- Código e informe técnico: https://github.com/kkt94/Llama-V-JEPA-LM
- Inferencia (vLLM, SGLang, TokenSpeed): https://github.com/kkt94/Llama-V-JEPA-LM/tree/main/inference
- Demo ZeroGPU: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-30b-a3b
- Demo Llama3.1-8B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-8b
- Demo Qwen3-4B: https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Dataset PLM-Video-Human: https://huggingface.co/datasets/facebook/PLM-Video-Human
