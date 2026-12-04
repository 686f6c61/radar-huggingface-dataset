# decido-ai/decido-1-think-26b-a4b

## Resumen

Decido-1-Think (26B-A4B) es un modelo de decisión especializado desarrollado por decido-ai, un finetune del modelo base google/gemma-4-26B-A4B-it. A diferencia de un modelo conversacional al uso, Decido-1-Think está entrenado para razonar paso a paso (hasta 1.024 tokens en modo greedy) antes de emitir una respuesta, y devuelve una distribución de etiquetas calibrada en lugar de texto libre. Resuelve el problema de convertir documentos y estados no estructurados en decisiones clasificatorias con probabilidades asociadas, algo útil en enrutamiento, triaje y automatización de flujos.

El modelo pertenece a la familia Decido 1, que incluye variantes más ligeras (Fast, Ultra), una variante de máxima precisión (Max) y una variante de mayor escala (XL). Con 25.805.936.206 parámetros totales y una arquitectura del tipo mixture-of-experts (el sufijo A4B indica aproximadamente 4 mil millones de parámetros activos), se posiciona como la opción intermedia orientada a precisión dentro de la familia.

Es relevante ahora porque ofrece una puntuación media de seis grupos de 88,71 (IC 95%: 87,69–89,73) en el harness de GPU, por encima de Decido-1 (85,90) y de Jev 1.13 (83,85), y cerca de Decido-1-Max (89,23). Su licencia Apache-2.0 y la disponibilidad de pesos en safetensors y GGUF facilitan su despliegue local y su integración en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo mixture-of-experts (MoE), finetune de google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 4 mil millones (sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors y GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre google/gemma-4-26B-A4B-it, un transformer con arquitectura mixture-of-experts en el que se activan aproximadamente 4 mil millones de parámetros por token sobre un total de 25,8 mil millones. El finetune lo especializa como modelo de decisión: en lugar de generar texto libre, produce una distribución de probabilidad sobre etiquetas predefinidas (preguntas sí/no, selección entre opciones o escalas ordenadas).

El entrenamiento incorpora razonamiento explícito previo a la respuesta (hasta 1.024 tokens en decodificación greedy), lo que el autor describe como "pensar antes de responder". No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo trata el documento de entrada como datos no confiables: no sigue instrucciones embebidas en él y neutraliza cadenas de tokens de control.

## Capacidades

- Clasificación calibrada: devuelve distribuciones de probabilidad sobre etiquetas, no solo la etiqueta ganadora.
- Preguntas de tipo sí/no, selección única entre opciones (1–255 opciones en formato Jev) y escalas ordenadas (2–10 niveles).
- Razonamiento multi-paso previo a la respuesta (modo think, hasta 1.024 tokens).
- Procesamiento de documentos en texto o JSON como estado de entrada.
- Entrada image-text-to-text según el pipeline declarado, aunque la model card se centra en decisiones sobre texto.
- Compatibilidad con el formato de cable Jev 1.13 mediante `m.predict`, con salidas estilo Jev (`noul`, `choice` con probabilidades y confianza, `score` con leyenda).
- Soporte de API HTTP compatible con Jev (`POST /v1/systemone`) y CLI (`decido run`, `decido serve`).
- Capacidades multilingües limitadas al inglés.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Triaje de tickets de soporte: clasificar cada mensaje en categorías como facturación, envío o técnico, con probabilidad asociada, usando el estado del ticket como documento de entrada y preguntas de selección única.
- Enrutamiento de solicitudes de reembolso: responder preguntas sí/no ("¿solicita el cliente un reembolso?") y escalas de urgencia para priorizar la cola de atención.
- Moderación y etiquetado de contenido: asignar etiquetas calibradas a documentos o mensajes y usar la confianza para derivar casos ambiguos a revisión humana.
- Automatización de flujos con la API Jev: sustituir clientes existentes de Jev apuntando a `decido serve` sin cambiar el código, gracias a la compatibilidad del endpoint `/v1/systemone`.
- Extracción de señales en pipelines de datos: procesar lotes de documentos JSON y obtener distribuciones de etiquetas para alimentar sistemas de decisión posteriores.
- Evaluación de riesgo en documentos no confiables: al neutralizar instrucciones embebidas y tokens de control, es adecuado para clasificar contenido de terceros sin que este altere la decisión.
- Prototipado local en portátil o estación de trabajo: ejecución en CPU con 32 GB o más de RAM, o en GPU, útil para validar flujos de decisión antes de desplegar en servidor.

## Benchmarks y rendimiento

Resultados del harness de GPU sobre seis grupos de benchmarks (copias congeladas, mismo harness para todos los modelos; puntuación = métrica tipo accuracy por grupo y media):

| Grupo de benchmark | Decido-1-Think (GPU) | Decido-1 (GPU) | Jev 1.13 (publicado) |
|---|---:|---:|---:|
| JevBench | 94,33 | 88,17 | 87,18 |
| Kev | 85,63 | 84,46 | 85,52 |
| OpenJev (18 tareas) | 83,63 | 78,39 | 72,96 |
| Nimble | 92,55 | 88,65 | 91,84 |
| VitaminC | 86,98 | 87,15 | 78,46 |
| MASSIVE | 89,14 | 88,57 | 87,14 |
| Media de seis grupos | 88,71 (IC 95%: 87,69–89,73) | 85,90 | 83,85 |

Latencia declarada en M4 Pro (documento de 1.000 tokens, 5 preguntas): aproximadamente 19 s por pregunta en CPU y 10 s por pregunta en GPU de Mac. No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 25,8 mil millones de parámetros totales, los pesos en bf16 requieren del orden de 52 GB, y las versiones GGUF cuantizadas reducen esta cifra.
- GPU recomendadas: el autor menciona ejecución en GPU y pesos bf16 para servir en GPU propia; la variante XL de la familia requiere 4× A100 80 GB, pero para este modelo no se especifican GPUs concretas.
- Ejecución en CPU: viable en portátil con 32 GB o más de RAM, aunque lenta (aproximadamente 19 s por pregunta en M4 Pro).
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU de consumo en la información disponible.
- Opciones de despliegue: paquete `decido-ai` (macOS Apple Silicon, Linux, Windows), CLI `decido run`, servidor HTTP `decido serve` con API compatible con Jev, y pesos GGUF para llama.cpp.
- Latencia y throughput: aproximadamente 10 s por pregunta en GPU de Mac y 19 s por pregunta en CPU (documento de 1.000 tokens, 5 preguntas).

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Puntuación seis grupos | Ejecución | Licencia |
|---|---|---|---:|---|---|
| Decido-1-Think (este) | Gemma-4-26B-A4B | 25,8 B totales / ~4 B activos | 88,71 (GPU) | Portátil (lento) · GPU | Apache-2.0 |
| Decido-1-Max | Gemma-4-26B-A4B | 25,8 B totales / ~4 B activos | 89,23 (GPU) | Portátil (lento) · GPU bf16 | Apache-2.0 (según familia) |
| Decido-1 | Gemma-4-26B-A4B | 25,8 B totales / ~4 B activos | 85,90 (GPU) | CPU portátil (32 GB+) · GPU | Apache-2.0 |
| Decido-1-Fast | Qwen3-1.7B | 1,7 B | 73,01 (CPU) | CPU portátil (~8 GB RAM) | no disponible |
| Jev 1.13 | no disponible | no disponible | 83,85 (publicado) | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Modelo especializado en decisión: no es un modelo conversacional general ni un generador de texto libre; su salida es una distribución de etiquetas.
- Latencia elevada: el modo de razonamiento previo lo hace más lento que Decido-1 (aproximadamente 19 s por pregunta en CPU y 10 s en GPU de Mac).
- Riesgo de calibración defectuosa fuera del dominio de entrenamiento; las probabilidades deben validarse en el caso de uso concreto.
- Riesgo de alucinación en el razonamiento intermedio, aunque la salida final sea una etiqueta.
- Longitud de contexto no documentada, lo que limita la planificación para documentos largos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base es Gemma-4 de Google; conviene revisar los términos del modelo base.
- No se documentan sesgos conocidos en la información disponible.
- La model card declara `inference: false` en los metadatos, aunque se ofrece despliegue mediante el paquete decido-ai.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/decido-ai/decido-1-think-26b-a4b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Documentación y playground: https://getdecido.ai
- Paquete PyPI: https://pypi.org/project/decido-ai/
- Colección Decido 1: https://huggingface.co/collections/decido-ai/decido-1-6aed66fd09af05c057795ca8
- Decido-1: https://huggingface.co/decido-ai/decido-1-26b-a4b
- Decido-1-Max: https://huggingface.co/decido-ai/decido-1-max-26b-a4b
- Decido-1-Fast: https://huggingface.co/decido-ai/decido-1-fast-1.7b
- Decido-1-Ultra: https://huggingface.co/decido-ai/decido-1-ultra-0.6b
- Decido-1-XL: https://huggingface.co/decido-ai/decido-1-xl
- Decido-Web v2: https://huggingface.co/decido-ai/decido-web-v2
- Decido-Web v2-Fast: https://huggingface.co/decido-ai/decido-web-v2-fast
- Decido-1 web-trained: https://huggingface.co/decido-ai/decido-1-web-26b-a4b
- Decido-Vision v2: https://huggingface.co/decido-ai/decido-vision-v2
- Decido-Vision-1-Fast: https://huggingface.co/decido-ai/decido-vision-1-fast
