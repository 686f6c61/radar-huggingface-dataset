# divinetribe/mobius-1-flash-MLX-bf16

## Resumen

MOBIUS-1 Flash MLX BF16 es una conversión del modelo vllm-sr/mobius-1-flash al formato MLX, pensada para ejecución nativa en Apple Silicon. El modelo original, desarrollado por el MOBIUS Team, es un Loop Transformer de 9.000 millones de parámetros construido sobre Qwen3.5-9B de Alibaba Cloud, con una capa de decisión que lee un texto, una imagen, un PDF o un vídeo una sola vez y responde sin generar texto, devolviendo probabilidades tipadas: elección entre opciones, sí/no, puntuación, conjunto, extracción, intervalo, verificación, relación, caja delimitadora y seguimiento.

El repositorio divinetribe/mobius-1-flash-MLX-bf16 no contiene un modelo nuevo, sino el mismo modelo en BF16 con un runner propio escrito en MLX (mobius_flash_mlx). Su relevancia práctica es que habilita en equipos Apple Silicon una inferencia numéricamente equivalente a la referencia PyTorch en FP32, con 16,7 GiB de pesos en disco y 18,5 GB de pico de memoria medidos en un M5 Max de 128 GB.

Está publicado bajo licencia Apache-2.0 con fecha de creación el 30 de diciembre de 2026. No registra descargas ni valoraciones, y la model card no declara lista de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer híbrido (atención completa bidireccional cada 4 capas; gated delta attention en el resto) sobre base Qwen3.5-9B; 32 capas de pesos con tres bucles de 4 capas en las capas 4 a 15 que se ejecutan dos veces (profundidad efectiva de 44 capas); encoder de visión multimodal |
| Parametros totales | 9B (según la model card: "a 9B Loop Transformer") |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (este repositorio); builds MLX 8-bit y 6-bit publicadas por el mismo autor; build 4-bit no publicada por degradar la fidelidad |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model-*.safetensors, vision/model.safetensors, readout.safetensors), MLX |

## Arquitectura y entrenamiento

MOBIUS-1 Flash es un Loop Transformer sobre la base Qwen3.5-9B. El stack declarado tiene 32 capas de pesos; las capas 4 a 15 se agrupan en tres bucles de cuatro capas que se ejecutan dos veces con los mismos pesos, con cada vuelta recorriendo la mitad del camino mediante la formulación x = x + 0.5 * (F(x) - x), lo que da una profundidad efectiva de 44 capas. Una de cada cuatro capas usa atención completa en ambas direcciones y el resto emplea gated delta attention, implementada en el runner como kernel de Metal en FP32. El estado se lee una sola vez y cada pregunta se evalúa a partir de las claves, valores y memorias que dejó en cada capa y vuelta: ve todo el estado y a sí misma, pero nunca a otra pregunta. La respuesta se lee en el último token de cada pregunta mediante readout.safetensors.

El componente multimodal incluye un encoder de visión separado y procesadores para PDF (pypdfium2) y vídeo (opencv-python-headless). El modelo no genera texto: emite decisiones tipadas con probabilidad asociada. No se ha detallado en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; la quantización BF16 del repositorio proviene de convertir la referencia y aplicar redondeo, con un runner que mantiene en FP32 las norms, las convoluciones, la delta rule, la atención de las preguntas y la mezcla de los bucles.

## Capacidades

- Clasificación y decisión sin generación de texto: el método decide() devuelve probabilidades para dos o más preguntas formuladas a la vez sobre una misma entrada.
- Nueve tipos de pregunta: Choice, Yes/No (noul), Score, Set, y las seis extensiones Extract, Span, Verify, Relation, Box y Track.
- Procesamiento multimodal de texto, imagen, PDF y vídeo, con detección de cajas delimitadoras (Box) y seguimiento temporal (Track).
- Inferencia en modo de estado compartido: la entrada se procesa una vez y múltiples preguntas la consultan secuencialmente sin reintroducir el contenido.
- Ejecución en Apple Silicon mediante la librería MLX, con parity frente a la referencia PyTorch en FP32.
- No incluye generación abierta de texto, tool calling, function calling, agentes multi-paso ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Enrutamiento de tickets en atención al cliente: el modelo recibe el mensaje y responde directamente a qué equipo corresponde (por ejemplo, devoluciones frente a facturación) y si el cliente está enfadado, sin generar texto y con probabilidad calibrada para aplicar umbrales.
- Verificación de documentos: lectura de facturas o PDFs para responder con probabilidad si una cláusula existe o extraer campos mediante los tipos Span y Extract, útil en revisión de compras y validación de gastos.
- Control de calidad visual: con imágenes y el tipo Box se localizan utensilios, productos o marcas dentro de fotos, con confianza numérica por caja.
- Análisis de vídeo acotado: el tipo Track sobre clips cortos permite comprobar en qué instantes aparece un objeto y cuál es su caja, adecuado para auditoría de materiales rodados.
- Triaje de datos para pipelines de anotación: el modelo genera etiquetas zero-shot y probabilidades que un proceso posterior puede utilizar para priorizar revisión humana.
- Preguntas múltiples sobre una misma fuente: al leer el texto o la imagen una sola vez y responder varias preguntas seguidas, reduce el coste de rehacer el prefill en aplicaciones de QA interno sobre documentos.
- Clasificación on-device en estaciones de trabajo Mac: los equipos Apple Silicon pueden ejecutar un modelo de 9B en BF16 con 18,5 GB de pico de memoria, lo que permite despliegues locales sin GPU discreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible. La model card contiene únicamente medidas de fidelidad de la conversión frente a la referencia en FP32 y métricas de memoria y latencia en Apple M5 Max (128 GB).

| Medida (MLX BF16 frente a PyTorch FP32) | Valor |
|---|---|
| Set de 13 peticiones (39 preguntas Choice, Yes/No, Score y Set; 47 en total incluyendo extensiones) | 47/47 respuestas coincidentes |
| Diferencia media de probabilidad | 0,0012 |
| Diferencia máxima de probabilidad | 0,0174 |
| Vídeo el clip de alces (Track sobre 14 momentos, más Choice y Yes/No) | 14/14 visibilidad coincidente, 2/2 respuestas coincidentes |
| Cambio máximo de probabilidad de visibilidad | 0,015 |
| Cambio máximo de borde de caja | 0,013 |

| Medida (Apple M5 Max, 128 GB, MLX BF16) | Valor |
|---|---|
| Pesos en disco | 16,7 GiB |
| Memoria pico en el set de pruebas | 18,5 GB |
| Primer ejemplo de la model card (2 preguntas, 173 tokens, en caliente) | 134 ms |
| Fotografía, 7 preguntas con Box (primera ejecución) | 1,8 s |

## Requisitos de hardware

- VRAM estimada: 16,7 GiB en pesos BF16; 18,5 GB de memoria pico observados con imagen y PDF. Los builds MLX 8-bit y 6-bit reducen la huella de pesos, pero no se publican cifras de memoria exactas en la model card.
- Hardware objetivo: Apple Silicon con memoria unificada; las medidas de referencia se tomaron en un Apple M5 Max de 128 GB.
- No se declara compatibilidad con GPU CUDA, ni recomendaciones tipo A100, H100 o RTX 4090 para este repositorio, porque el runner es MLX.
- Opciones de despliegue: el paquete mobius_flash_mlx incluido en el repositorio, invocado como módulo de línea de comandos (python -m mobius_flash_mlx . request.json) o mediante la función load() y el método decide(). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia observada: 134 ms para 2 preguntas y 173 tokens en caliente; 1,8 s para 7 preguntas con Box sobre una fotografía en la primera ejecución. Son ejecuciones únicas, no promediadas.
- Requisitos de software adicionales: pypdfium2 para PDF y opencv-python-headless para vídeo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Naturaleza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/mobius-1-flash-MLX-bf16 (este) | 9B | No disponible | Conversión MLX BF16 del modelo de decisión MOBIUS | Apache-2.0 | Hugging Face, 17,7 GB, 0 descargas |
| vllm-sr/mobius-1-flash | 9B | No disponible | Referencia PyTorch en FP32, requiere trust_remote_code | Apache-2.0 | Hugging Face (modelo base) |
| divinetribe/mobius-1-flash-MLX-8bit | 9B | No disponible | Build MLX 8-bit, 47/47 respuestas coincidentes en el mismo set | Apache-2.0 | Hugging Face |
| divinetribe/mobius-1-flash-MLX-6bit | 9B | No disponible | Build MLX 6-bit, 47/47 respuestas coincidentes, diferencia máxima de probabilidad 0,0360 | Apache-2.0 | Hugging Face |

No se han identificado en la información disponible modelos de decisión de la misma categoría con los que establecer una comparación numérica de rendimiento.

## Limitaciones y advertencias

- El modelo devuelve probabilidades sobre preguntas formuladas por el usuario; no genera texto libre ni tablas, por lo que no puede sustituir a un LLM generativo.
- El alcance del recuento de parámetros del repositorio no está verificado; el dato de 9B procede de la model card del modelo base.
- La lista de idiomas no está declarada; el comportamiento multilingüe no está garantizado por la documentación.
- No se han publicado benchmarks externos; las únicas métricas son de fidelidad numérica frente a la referencia, por lo que falta una evaluación independiente de precisión en tareas de decisión reales.
- La build 4-bit se descartó conscientemente (46/47 respuestas coincidentes, diferencia máxima de probabilidad 0,2142), señal de que las cuantizaciones agresivas degradan este modelo más que a una red convencional; usar 8-bit o BF16 si la calibración importa.
- Riesgo de sesgo y de alucinación inherente al modelo base Qwen3.5-9B: sesgos de los datos de entrenamiento y probabilidades mal calibradas en dominios fuera de distribución no se abordan en la model card.
- Las preguntas se responden de forma independiente a partir del mismo estado, por lo que no existe razonamiento entre preguntas; no funciona para diálogos que requieran memoria conversacional entre turnos.
- El runner MLX está restringido a Apple Silicon; no se documenta funcionamiento en plataformas CUDA o CPU convencional.
- Las mediciones de latencia y memoria provienen de una única máquina (Apple M5 Max, 128 GB) y de ejecuciones no promediadas.
- La verificación de Box utiliza fracciones del lado del fotograma, no píxeles absolutos; cualquier integración debe aplicar la conversión.
- Licencia Apache-2.0: uso comercial permitido con las obligaciones estándar de atribución y conservación de LICENSE y NOTICE; los pesos del modelo pertenecen al MOBIUS Team y la base a Alibaba Cloud.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/divinetribe/mobius-1-flash-MLX-bf16
- Modelo base: https://huggingface.co/vllm-sr/mobius-1-flash
- Build MLX 8-bit: https://huggingface.co/divinetribe/mobius-1-flash-MLX-8bit
- Build MLX 6-bit: https://huggingface.co/divinetribe/mobius-1-flash-MLX-6bit
- Licencia: https://huggingface.co/divinetribe/mobius-1-flash-MLX-bf16/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/divinetribe/mobius-1-flash-MLX-bf16/blob/main/NOTICE
