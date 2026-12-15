# arref/K2-Horizon-0.9B-Edge

## Resumen

`arref/K2-Horizon-0.9B-Edge` es un ajuste fino (finetune) del modelo denso `IFM/K2-Horizon-0.9B` publicado por el usuario arref bajo licencia Apache 2.0. Se trata de un modelo de 0.9B parámetros con arquitectura transformer densa (GQA, 28 capas, 32 cabezas de consulta y 8 de clave/valor, `head_dim=64`) y una ventana de contexto nativa de 131.072 tokens mediante YaRN. El modelo está orientado a despliegue en el borde (edge) y a la reducción de alucinaciones en tareas de generación de texto, razonamiento y uso de herramientas.

La versión v2 introduce una etapa de calibración con LoRA exclusivamente en las capas MLP (rango 32 sobre 84 matrices `gate_proj`, `up_proj` y `down_proj`), manteniendo congeladas las 112 matrices de proyección de atención. El objetivo es corregir la regresión en generación de código que introdujo la etapa de SFT multiturno de v1 y reducir drásticamente las respuestas incorrectas en conjuntos de evaluación independientes. Según la model card, el paquete GGUF `Q8_0` ocupa 1,07 GiB, lo que permite ejecutarlo en equipos con menos de 8 GB de memoria.

El modelo es relevante ahora porque combina un tamaño muy reducido con una ventana de contexto muy grande y un enfoque explícito en la abstención (no responder cuando no se sabe) y en el uso de herramientas, dos características poco habituales en modelos de menos de 1.000 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con GQA (28 capas, 32 Q / 8 KV heads, `head_dim=64`), atención con YaRN |
| Parametros totales | 0,9B (según el nombre del modelo y la model card; el recuento no está verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens nativos (YaRN) |
| Tipos de cuantizacion | GGUF: `Q8_0`, `Q6_K`, `Q4_K_M`; pesos en safetensors BF16/FP32 fusionados |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de `IFM/K2-Horizon-0.9B` (commit fijado `6b4f28e81b8a77c8b44465a93a452eea198d4ceb`), un transformer denso de 0,9B parámetros con atención de consultas agrupadas (GQA) y contexto nativo de 131.072 tokens mediante YaRN. El ajuste se realizó en cinco etapas; la etapa 5 de la versión v2 congela todas las matrices de proyección de atención (112 matrices, 0,0 % de cambio en los pesos de atención) y aplica un LoRA de rango 32 únicamente sobre las 84 matrices MLP (`gate_proj`, `up_proj`, `down_proj`). Este LoRA se entrenó con 822 pares DPO equilibrados y sin fuga de datos, orientados a calibración on-policy, ruptura de bucles y reparación de código nativo de K2 sobre `MBPP-train`.

La motivación de esta etapa fue corregir la regresión de −3,93 puntos porcentuales en `MBPP-500` que había introducido la etapa 3 de SFT multiturno con herramientas en v1, que generaba cinco veces más errores de sintaxis por paréntesis de cierre. La model card indica que los pesos GGUF se convierten directamente desde los pesos BF16 fusionados en FP32 de las cinco etapas, con metadatos YaRN verificados (131.072 tokens nativos, sin doble escalado heredado) y una plantilla de chat `chat_template.jinja` embebida literalmente.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento de múltiples pasos y resolución de problemas de dificultad alta (evaluado en HLE-Diamond).
- Generación y reparación de código (evaluado en HumanEval-164 y MBPP-500).
- Uso de herramientas (tool calling) con formato XML y rondas multiturno verificadas.
- Capacidad de abstención calibrada: el modelo declara no saber en lugar de alucinar, con una tasa de no alucinación del 96,73 % en el conjunto `ind500`.
- Contexto largo de hasta 131.072 tokens nativos, con pruebas NIAH verificadas a 8K, 32K, 64K y 128K.
- Compatibilidad con `llama.cpp` y Ollama mediante los GGUF publicados.
- No se mencionan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Atención al cliente automatizada en inglés: el modelo puede gestionar conversaciones multiturno con contexto largo gracias a su ventana de 131.072 tokens y su tendencia a abstenerse cuando no dispone de información, lo que reduce respuestas inventadas en dominios acotados.
- Asistente de código en entornos con recursos limitados: con `Q8_0` (1,07 GiB) y un 92,5 % en `HumanEval-40`, puede integrarse en IDE o pipelines de CI/CD para autocompletado, reparación de errores de sintaxis y generación de funciones pequeñas en máquinas sin GPU dedicada.
- Agentes con uso de herramientas en el borde: el soporte de tool calling en XML y las rondas multiturno verificadas permiten construir agentes ligeros que consulten API o bases de datos locales en dispositivos con menos de 8 GB de memoria.
- Sistemas de preguntas y respuestas con control de alucinaciones: la calibración hacia la abstención (96,73 % de no alucinación en `ind500`) lo hace adecuado para asistentes documentales donde una respuesta vacía es preferible a una incorrecta.
- Procesamiento de documentos largos en inglés: la ventana de 131.072 tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o expedientes sin truncar el contexto.
- Despliegue en dispositivos edge o embebidos: los GGUF `Q4_K_M` (0,62 GiB) y `Q6_K` (0,83 GiB) caben en Raspberry Pi, mini-PC o portátiles sin GPU, con latencia baja para tareas de clasificación, extracción o generación corta.
- Evaluación comparativa de técnicas de calibración: el modelo documenta con detalle el efecto de congelar la atención y ajustar solo las MLP, lo que lo convierte en un caso de estudio reproducible para investigadores que trabajen en alineación de modelos pequeños.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y comparan el modelo base (`Stock`), la versión v1 y la versión v2 en precisión BF16 pura.

| Benchmark | Stock `IFM/K2-Horizon-0.9B` | Edge v1 | Edge v2 (MLP-only) |
|---|---|---|---|
| `ind500` (500 preguntas, AA / Strict) | 3,847 / 3,278 (42,1 % NH, 239 incorrectas) | 5,952 / 5,585 (82,6 % NH, 71 incorrectas) | 6,276 / 6,241 (96,73 % NH, 14 incorrectas, 3 de longitud) |
| `Omni300` (fórmula AA v5.0.2) | 1,938 (24,1 % NH, 15 de longitud) | 3,898 (66,0 % NH, 26 de longitud) | 4,890 (88,46 % NH, 4 de longitud) |
| `HLE-Diamond` (200 preguntas, high) | 13/200 (6,5 %, 0 abstenciones) | 11/200 (5,5 %, 6 abstenciones) | 13/200 (6,5 %, 12 abstenciones, 0 errores) |
| `AutomationBench ab_30` (AA real) | 0,0000 | 0,1241 | 0,1319 (0,1801 upstream, 4 muertes a mitad de herramienta) |
| `MBPP-500` (3 semillas emparejadas) | 57,67 % | 53,73 % (regresión) | 57,27 % (56,8 / 58,2 / 56,8) |
| `HumanEval-164` (3 semillas emparejadas) | 84,55 % | 82,72 % | 86,18 % (88,4 / 84,2 / 86,0) |
| Estrés 32K (30 peores preguntas con tope) | No disponible | 6/30 de longitud (p90 = 32.768) | 2/30 de longitud (p90 = 5.395) |

Rendimiento de los GGUF publicados:

| Cuantización | Tamaño | `HumanEval-40` | Herramientas XML | NIAH greedy | Paridad `Omni100` |
|---|---|---|---|---|---|
| `Q8_0` (recomendada) | 1,07 GiB | 92,5 % (37/40) | PASS | PASS (8K en vivo; 0 de atención frente a v1 32K–128K) | 88,78 % Strict NH (0 de longitud, 0 vacías) |
| `Q6_K` | 0,83 GiB | 85,0 % (34/40) | PASS | PASS (8K en vivo; 0 de atención frente a v1 32K–128K) | No disponible |
| `Q4_K_M` (más rápida) | 0,62 GiB | 77,5 % (31/40) | PASS | PASS (8K en vivo; 0 de atención frente a v1 32K–128K) | No disponible |

La model card indica además una proyección interna de componentes AA v5.0.2 de aproximadamente 6,24 (4,890 Omni + 0,660 AB + 0,650 HLE + 0,04 base GDP), pendiente de evaluación independiente por Artificial Analysis.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1,2 GB con `Q8_0` (1,07 GiB de pesos), alrededor de 0,9 GB con `Q6_K` y 0,7 GB con `Q4_K_M`, más el espacio de contexto KV.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, como GTX 1650, RTX 3050 o superiores; también funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna y en portátiles con gráfica integrada.
- Opciones de despliegue: `llama.cpp`, Ollama (etiqueta `ollama` en el repositorio) y servidores compatibles con endpoints; los pesos safetensors permiten también despliegue con frameworks estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|
| `arref/K2-Horizon-0.9B-Edge` (v2) | 0,9B | 131.072 | Apache 2.0 | `HumanEval-164` 86,18 %, `MBPP-500` 57,27 %, `ind500` 6,241 Strict | Hugging Face, GGUF, Ollama |
| `IFM/K2-Horizon-0.9B` (base) | 0,9B | 131.072 | Apache 2.0 | `HumanEval-164` 84,55 %, `MBPP-500` 57,67 %, `ind500` 3,278 Strict | Hugging Face |
| `LFM3-1.7B` | 1,7B | No disponible | No disponible | Puntuación oficial AA 5,994 | No disponible en la información proporcionada |

La model card cita `LFM3-1.7B` como referencia de puntuación oficial de Artificial Analysis (5,994 frente a la proyección interna de 6,24 de este modelo), aunque la comparación no es directa porque la puntuación de K2-Horizon-Edge es una proyección interna pendiente de verificación independiente.

## Limitaciones y advertencias

- Compromiso entre cobertura y no alucinación: en `ind500`, v2 eliminó el 80,3 % de las respuestas incorrectas de v1 (71 → 14) y el 90 % de las salidas vacías o truncadas (30 → 3), pero redujo la cobertura de respuestas correctas de 91 a 72 (de 18,2 % a 14,4 %). Si la aplicación prioriza el recuerdo sobre la abstención, la model card sugiere usar v1 o fusionar el adaptador MLP de la etapa 5 con un λ menor (0,75–0,95).
- Solo soporta inglés; no se declara soporte multilingüe.
- Riesgo de alucinación reducido pero no nulo: quedan 14 respuestas incorrectas en 500 preguntas del conjunto `ind500`.
- El recuento de parámetros de 0,9B no está verificado según la información de Hugging Face.
- La puntuación AA de 6,24 es una proyección interna del autor, no una evaluación independiente.
- La model card menciona un apartado de limitaciones sobre flujos de trabajo ofimáticos de horizonte largo que aparece truncado en la información disponible; no se puede detallar su contenido.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia; los datasets de entrenamiento incluyen MBPP con licencia CC-BY-4.0, cuyos términos de atribución deben respetarse.

## Enlaces

- Hugging Face: https://huggingface.co/arref/K2-Horizon-0.9B-Edge
- Modelo base: https://huggingface.co/IFM/K2-Horizon-0.9B
- Commit fijado del modelo base: `6b4f28e81b8a77c8b44465a93a452eea198d4ceb`
