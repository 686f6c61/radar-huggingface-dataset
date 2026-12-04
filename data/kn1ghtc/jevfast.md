# kn1ghtc/jevfast

## Resumen

jevFast es un modelo de decisión de 2B parámetros desarrollado por kn1ghtc como componente del gateway de inferencia local seclx. No es un modelo conversacional: su función es leer un estado compartido, una lista numerada de candidatos y hasta ocho preguntas cortas, y emitir un único objeto JSON con un veredicto por pregunta. Está construido sobre Qwen/Qwen3.5-2B mediante QLoRA, fusionado a bf16 y recuantizado a 6 bits en formato MLX.

El modelo resuelve el problema de enrutamiento en pilas de búsqueda y agentes: decidir entre modo `fast`, `hybrid` o `deep`, comprobar relevancia de candidatos, determinar si la evidencia es suficiente y asignar puntuaciones de utilidad, todo sin invocar un modelo grande por consulta. Su relevancia radica en que alcanza el 88,3% de acierto global (92% en el subconjunto de producción choice+noul) con solo 1,4 GiB de pesos y 54 ms de latencia P50 por juicio en Apple Silicon.

La arquitectura subyacente es un transformer denso de 2B parámetros con 24 capas, ventana de contexto de 32.768 tokens en el pool de servicio, cuantización afín de 6 bits con grupo 64 y licencia Apache-2.0 heredada del modelo base. Está pensado para ejecutarse en hardware Apple mediante mlx-lm.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.5-2B), ajuste QLoRA |
| Parámetros totales | 2B (modelo base); checkpoint cuantizado de 1.529.724.291 bytes |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el pool de servicio |
| Tipos de cuantización | MLX 6-bit afín, group size 64 (también evaluado en 8-bit y bf16) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (6-bit), tokenizer y chat template incluidos |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer denso de 24 capas. Sobre él se aplicó QLoRA en las 24 capas con rango 8, escala 20, batch 1, secuencia 1024, learning rate 1e-5 y 1.050 iteraciones. El conjunto de entrenamiento consta de 2.648 prompts de decisión, con entre 1 y 8 juicios agrupados por prompt, generados por un profesor de 9B (v23) más reglas, con balance entre las categorías `choice`, `noul` y `score`.

La innovación técnica principal es el protocolo v2: `STATE` y `CANDIDATES` se renderizan una sola vez y cada respuesta es un valor discreto (booleano, entero 0-10 o letra de opción con confianza) en lugar de una cadena larga de probabilidad. El proceso de fusión es relevante: fusionar directamente el adaptador sobre la base de 4 bits colapsaba el modelo al 48,3%, por lo que se dequantizó a bf16, se fusionó y se recuantizó, obteniendo 88,3% a 6 bits, 86,7% a 8 bits y 88,3% en bf16. El punto de despliegue es 6 bits por ofrecer precisión de bf16 a aproximadamente el 40% de su tamaño.

## Capacidades

- Decisión de enrutamiento de recuperación: selección entre modos `fast`, `hybrid` y `deep`.
- Verificación de relevancia de candidatos respecto a una consulta.
- Evaluación de suficiencia de evidencia (juicios `noul`, sí/no).
- Puntuación de utilidad de candidatos en escala entera 0-10.
- Selección entre opciones con letra y confianza asociada (`letter:confidence`).
- Procesamiento por lotes de hasta 8 juicios por prompt en un único objeto JSON.
- Salida estrictamente estructurada sin prosa ni fences de markdown (0 fallos de parseo en la evaluación).
- Soporte de tool-use y routing en pilas de agentes.
- Capacidades multilingües limitadas a inglés y chino.
- Modo sin thinking (`enable_thinking=False`) en el chat template.

## Casos de uso

- Enrutamiento de motores de búsqueda: el modelo decide por consulta si conviene una recuperación rápida, híbrida o profunda, evitando invocar un modelo grande para cada query y reduciendo coste por petición.
- Filtrado de candidatos en pipelines RAG: dado un estado y una lista numerada de documentos, emite juicios de relevancia binarios por candidato en una sola pasada con hasta 8 juicios agrupados.
- Verificación de suficiencia de evidencia en agentes: antes de responder, el agente consulta a jevFast si la evidencia recuperada basta (`noul`), evitando respuestas sin respaldo documental.
- Puntuación de utilidad en reordenación: asigna enteros 0-10 a candidatos para priorizar resultados en un ranker de segunda etapa.
- Gateway de inferencia local en Apple Silicon: integrado en seclx mediante `POST /v1/decision` con `protocol: "v2"`, con 91,9 juicios/s en 8 carriles concurrentes en un M5 Ultra.
- Automatización de triaje en atención al cliente: clasificación de consultas y selección de la ruta de resolución adecuada mediante juicios `choice` con confianza, en 54 ms por decisión.
- Control de calidad en pipelines CI/CD de agentes: validación automática de que las decisiones de recuperación cumplen el contrato JSON antes de desplegar cambios en la pila.

## Benchmarks y rendimiento

Evaluación limpia de 60 ítems de decisión, sin solapamiento de prompts con el entrenamiento:

| Subconjunto | n | Correctos | Precisión |
|---|---:|---:|---:|
| Global | 60 | 53 | 88,3% |
| choice | 20 | 18 | 90,0% |
| noul | 30 | 28 | 93,3% |
| score | 10 | 7 | 70,0% |
| Producción choice+noul | 50 | 46 | 92,0% |

Fallos de parseo: 0. Latencia por juicio individual: P50 53,5 ms, P90 59,8 ms, media 58,1 ms.

Comparativa en la misma evaluación de 60 ítems:

| Modelo | Global | Subconjunto producción | P50 por juicio | Tamaño de pesos |
|---|---:|---:|---:|---:|
| jevfast-2b-6bit | 88,3% | 92% | 0,054 s | 1,4 GiB |
| MiniCPM5-2B-Jev (comunidad, protocolo nativo) | 86,7% | 90% | 0,049 s | 1,3 GiB |
| Modelo de decisión 9B v23 (v2) | 86,7% | 90% | 0,314 s | 4,7 GiB |

Throughput en Apple M5 Ultra de 96 GiB con 6 juicios por petición:

| Modo | Peticiones | Juicios | Resultado |
|---|---:|---:|---|
| Stream único en caliente | 10 | 60 | P50 186 ms/petición, 31 ms/juicio, 32,5 juicios/s |
| 4 carriles concurrentes | 4 | 24 | 0,418 s wall, 57,4 juicios/s |
| 8 carriles concurrentes | 8 | 48 | 0,522 s wall, 91,9 juicios/s |

## Requisitos de hardware

- VRAM/residente estimado: 2,33 GiB en residente para el checkpoint de 6 bits; pico MLX de 1,56 GiB durante la carga verificada.
- Hardware verificado: Apple M5 Ultra con 96 GiB, apertura en 1,02 s con mlx-lm 0.32.2.
- GPU recomendadas: exclusivamente Apple Silicon (MLX); no se documenta soporte para CUDA ni ROCm.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon y memoria unificada suficiente (el modelo ocupa ~1,5-2,3 GiB).
- Opciones de despliegue: mlx-lm (librería oficial del checkpoint) y el gateway seclx mediante `POST /v1/decision`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 53,5 ms P50 por juicio individual; 91,9 juicios/s con 8 carriles concurrentes en M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión global | Licencia | Formato |
|---|---|---|---|---|---|
| jevfast-2b-6bit | 2B | 32.768 | 88,3% | Apache-2.0 | MLX 6-bit |
| MiniCPM5-2B-Jev | 2B | no disponible | 86,7% (60,0% en protocolo v2) | no disponible | no disponible |
| Modelo de decisión 9B v23 | 9B | no disponible | 86,7% | no disponible | no disponible |

El modelo de la comunidad MiniCPM5-2B-Jev es más rápido en un juicio individual (0,049 s frente a 0,054 s) pero requiere su propia cabeza de lectura y cae al 60,0% al trasladarlo al protocolo v2, por lo que no es un reemplazo directo del contrato. El modelo de 9B del mismo autor ofrece precisión similar con un peso 3,3 veces mayor y una latencia 5,8 veces superior.

## Limitaciones y advertencias

- No es un modelo conversacional: solo emite juicios estructurados según el protocolo v2; usarlo como chat producirá salidas fuera de contrato.
- El subconjunto `score` es el más débil (70,0% en 10 ítems), lo que limita su fiabilidad para puntuaciones finas de utilidad.
- Idiomas limitados a inglés y chino; no se documenta soporte para castellano.
- Dependencia exclusiva de MLX y Apple Silicon: no hay pesos GGUF ni safetensors estándar para CUDA, lo que restringe el despliegue en clústeres NVIDIA.
- Riesgo de alucinación en el sentido de que el modelo debe ceñirse al `STATE` proporcionado; si el estado es incompleto o incorrecto, los juicios heredarán ese error.
- La evaluación se realizó sobre solo 60 ítems, una muestra pequeña que limita la significación estadística de las diferencias frente a alternativas.
- La cuantización a 4 bits colapsa el rendimiento al 48,3%; no debe usarse una cuantización más agresiva que 6 bits.
- Licencia Apache-2.0 permite uso comercial, pero se heredan los sesgos y limitaciones del modelo base Qwen3.5-2B.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es aún inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kn1ghtc/jevfast
- Gateway seclx: https://huggingface.co/kn1ghtc/seclx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Protocolo v2 (PROTOCOL.md, incluido en el repositorio del modelo): https://huggingface.co/kn1ghtc/jevfast/blob/main/PROTOCOL.md
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
