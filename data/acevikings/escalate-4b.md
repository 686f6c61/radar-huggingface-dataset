# AceVikings/Escalate-4B

## Resumen

Escalate-4B es un ajuste fino de Qwen3-4B-Instruct-2507 desarrollado por AceVikings para la competición White Circle Halo (track `ft-hf`), orientado a la predicción selectiva y el enrutamiento condicional. El modelo resuelve un problema concreto: saber cuándo una respuesta local es fiable y cuándo conviene delegar en un modelo más grande. Para ello, cada respuesta termina con un objeto JSON que incluye la respuesta, una confianza calibrada entre 0,0 y 1,0 y una decisión binaria `answer` o `escalate`.

Con 4.022.468.096 parámetros y una ventana de contexto heredada de la familia Qwen3 (no especificada en la información proporcionada), el modelo se post-entrena mediante SFT completo con Halo 1.3.0 sobre 11.930 filas generadas a partir de 12.000 tareas de matemáticas, código y lógica. Su relevancia actual radica en que demuestra un enfoque práctico de calibración de confianza en modelos pequeños: mantiene la precisión local del modelo base (0,712 frente a 0,713) mientras reduce los errores confiados y mejora notablemente la precisión selectiva al 75 % de respuestas (0,825 frente a 0,751).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el repo ocupa 16,1 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

Escalate-4B parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros. El post-entrenamiento se realizó con Halo 1.3.0 mediante un ajuste fino completo (full fine-tune) de una época, con tasa de aprendizaje 1e-5, schedule coseno y semilla 42, ejecutado en una única H100 en Modal (imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0`). La selección del checkpoint se hizo con una regla pre-registrada sobre el conjunto de desarrollo; una continuación con GRPO offline perdió frente a este modelo SFT y no se publicó.

Los datos de entrenamiento se construyeron pidiendo al modelo base que respondiera 12.000 tareas generadas por programa (matemáticas, código y lógica) ocho veces cada una, con verificadores programáticos que puntuaban cada intento. Cada fila de entrenamiento contiene el razonamiento propio del modelo (un intento correcto cuando existe) seguido de un JSON con la confianza igual a su tasa de acierto redondeada a 0,05 y la decisión `escalate` cuando esa tasa es inferior a 0,5, lo que da un total de 11.930 filas. La innovación técnica principal es que la confianza se entrena sobre la tasa de acierto medida del propio modelo, no sobre etiquetas heurísticas externas.

## Capacidades

- Generación de texto con razonamiento breve previo a la respuesta final.
- Salida estructurada en JSON con los campos `answer`, `confidence` (0,0 a 1,0) y `decision` (`answer` o `escalate`).
- Predicción selectiva: el modelo declara su propia fiabilidad para permitir enrutamiento hacia un modelo superior.
- Resolución de tareas verificables de matemáticas, código y lógica (el dominio de entrenamiento).
- Calibración de confianza medida con ECE y Brier score.
- Conversación mediante plantilla de chat de Qwen3.
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.
- Multilingüismo: limitado al inglés según los metadatos.

## Casos de uso

- Enrutamiento híbrido local/nube: desplegar Escalate-4B como primera línea y enviar a un modelo mayor (por ejemplo Qwen3-32B) solo las consultas marcadas con `escalate`. Los datos del autor muestran que se necesitan 0,516 escalados para alcanzar el 95 % del rendimiento del modelo fuerte, frente a 0,680 del modelo base.
- Control de costes en inferencia: con una tasa de escalado propia del 20,7 %, aproximadamente cuatro de cada cinco consultas se resuelven en local con un modelo de 4.000 millones de parámetros.
- Evaluación de fiabilidad en pipelines de matemáticas y código: usar el campo `confidence` como filtro para descartar o revisar respuestas por debajo de un umbral antes de ejecutar código generado o aceptar un resultado numérico.
- Sistemas de atención con derivación a humano: la decisión `escalate` sirve como señal explícita para transferir la conversación a un operador o a un modelo de mayor capacidad cuando la confianza es baja.
- Generación de código con verificación selectiva: integrar el modelo en un pipeline de CI/CD donde solo las respuestas con confianza alta pasan automáticamente y las demás se envían a revisión o a un modelo superior.
- Investigación en calibración y predicción selectiva: el modelo y su dataset (`AceVikings/escalate-data`) sirven como referencia reproducible para estudiar curvas de riesgo-cobertura (AURC) y calibración en modelos de 4B.
- Enrutamiento en entornos con restricciones de privacidad: al mantener la mayoría de las consultas en local, se reduce la exposición de datos a servicios externos.

## Benchmarks y rendimiento

Resultados en familias de test held-out, decodificación greedy, splits A / B / C (media y por split). Las respuestas inválidas cuentan como respuestas incorrectas confiadas.

| Modelo | Precision local ↑ | Invalidos ↓ | Precision selectiva @75 % respondido ↑ | AURC ↓ | ECE ↓ | Brier ↓ |
|---|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 0,713 (0,730 / 0,677 / 0,733) | 0,050 (0,053 / 0,057 / 0,040) | 0,751 (0,773 / 0,720 / 0,760) | 0,212 (0,194 / 0,251 / 0,191) | 0,262 (0,245 / 0,299 / 0,243) | 0,266 (0,250 / 0,301 / 0,248) |
| Escalate-4B (publicado) | 0,712 (0,730 / 0,697 / 0,710) | 0,033 (0,017 / 0,040 / 0,043) | 0,825 (0,849 / 0,822 / 0,804) | 0,154 (0,144 / 0,167 / 0,151) | 0,197 (0,195 / 0,184 / 0,213) | 0,205 (0,203 / 0,193 / 0,219) |
| + GRPO offline (no publicado) | 0,658 (0,677 / 0,637 / 0,660) | 0,174 (0,167 / 0,187 / 0,170) | 0,679 (0,693 / 0,671 / 0,671) | 0,318 (0,296 / 0,328 / 0,332) | 0,322 (0,299 / 0,343 / 0,325) | 0,322 (0,298 / 0,343 / 0,324) |
| Destilado de trazas Neon (no publicado) | 0,469 (0,490 / 0,453 / 0,463) | 0,007 (0,007 / 0,007 / 0,007) | 0,477 (0,484 / 0,458 / 0,489) | 0,540 (0,524 / 0,574 / 0,523) | 0,432 (0,411 / 0,447 / 0,437) | 0,436 (0,419 / 0,449 / 0,441) |

Enrutamiento (ilustrativo, usando respuestas almacenadas de Qwen3-32B como modelo superior):

| Modelo | Escalados necesarios para alcanzar el 95 % del modelo superior ↓ | Tasa de escalado propia | Separacion de gemelos ↑ |
|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 0,680 (0,683 / 0,717 / 0,640) | 0,002 (0,007 / 0,000 / 0,000) | 0,468 (0,418 / 0,510 / 0,475) |
| Escalate-4B (publicado) | 0,516 (0,360 / 0,620 / 0,567) | 0,207 (0,220 / 0,187 / 0,213) | 0,613 (0,633 / 0,561 / 0,644) |
| + GRPO offline (no publicado) | 0,820 (0,830 / 0,850 / 0,780) | 0,019 (0,023 / 0,020 / 0,013) | 0,041 (0,048 / 0,030 / 0,047) |
| Destilado de trazas Neon (no publicado) | 0,908 (0,937 / 0,877 / 0,910) | 0,000 (0,000 / 0,000 / 0,000) | 0,000 (0,000 / 0,000 / 0,000) |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: alrededor de 8 GB solo para pesos (4.022 millones de parámetros), más KV cache y overhead del runtime; el repositorio de safetensors ocupa 16,1 GB, lo que sugiere pesos en bf16 con ficheros adicionales.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB; en 4 bits: aproximadamente 2,5-3,5 GB (estimaciones basadas en el tamaño de parámetros; el autor no publica cifras de cuantización).
- GPU recomendadas: H100 (usada por el autor para el entrenamiento), A100, y GPUs consumer de gama alta como RTX 4090 o RTX 3090 para inferencia en bf16.
- Cabe en GPU consumer: sí, en tarjetas con 8-12 GB o más en bf16, y en tarjetas de 4-6 GB con cuantización de 4-8 bits.
- Opciones de despliegue: compatible con `transformers` (la config incluye `rope_theta` de nivel superior para que transformers 4.x y vLLM lean RoPE correctamente), vLLM, text-generation-inference y endpoints compatibles. El autor no menciona soporte explícito de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision local | Precision selectiva @75 % | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Escalate-4B | 4,02B | No disponible | 0,712 | 0,825 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 | 4,02B | No disponible | 0,713 | 0,751 | Apache 2.0 | Hugging Face |
| Qwen3-32B (modelo superior de referencia) | 32B | No disponible | No aplica (referencia de enrutamiento) | No aplica | Apache 2.0 | Hugging Face |

La comparación directa con Qwen3-4B-Instruct-2507 es la más relevante: Escalate-4B sacrifica 0,001 de precisión local pero gana 0,074 en precisión selectiva al 75 % de cobertura, reduce la tasa de respuestas inválidas de 0,050 a 0,033 y mejora ECE de 0,262 a 0,197. Frente a Qwen3-32B, el modelo de 4B con enrutamiento necesita 0,516 escalados para alcanzar el 95 % del rendimiento del grande, lo que ilustra el ahorro de cómputo. No se dispone de comparaciones con otros modelos de calibración o enrutamiento en la información proporcionada.

## Limitaciones y advertencias

- Las métricas se midieron únicamente en tareas verificables de matemáticas, código y lógica de familias de plantillas held-out; el enrutamiento en chat abierto no está medido.
- La confianza está calibrada para esa distribución de tareas; reduce el riesgo de respuesta incorrecta confiada, pero no lo elimina.
- El modelo solo declara soporte de inglés; no hay datos de rendimiento multilingüe.
- La longitud de contexto no está especificada en la información disponible; conviene verificarla en la config del modelo antes de desplegar.
- La salida requiere parsear el último objeto JSON de la respuesta; respuestas mal formadas se penalizan como incorrectas confiadas en la evaluación.
- El autor indica que la continuación con GRPO offline y el destilado de trazas Neon empeoraron los resultados y no se publicaron; no deben asumirse mejoras de esas variantes.
- El modelo requiere usar la plantilla de chat de Qwen3 con el formato de instrucción de los prompts del dataset; un formato distinto puede degradar la calibración.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de la competición White Circle Halo si se reutiliza en ese contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AceVikings/Escalate-4B
- Writeup: https://huggingface.co/spaces/AceVikings/Escalate-4B-writeup
- Dataset: https://huggingface.co/datasets/AceVikings/escalate-data
- Código (rama de competición): https://github.com/AceVikings/halo/tree/work/competition/escalate
- Repositorio Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
