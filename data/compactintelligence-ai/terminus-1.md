# compactintelligence-ai/Terminus-1

## Resumen

Terminus 1 es un modelo de lenguaje multilingue de pesos abiertos desarrollado por Compact Intelligence, disenado para ofrecer capacidades de razonamiento en ingles y siete idiomas de la India (hindi, bengali, tamil, telugu, marathi, gujarati y kannada) con un presupuesto de computo reducido. Se trata de un transformer decoder-only denso de aproximadamente 1,57B parametros entrenables (1,71B parametros almacenados) construido sobre el checkpoint base Spark-X2.5-1.7B, con un vocabulario de 65.536 tokens reconstruido para mejorar la eficiencia de tokenizacion en idiomas indicos.

El modelo aparece en un momento en el que el despliegue en dispositivo (on-device) y en CPU cobra relevancia para mercados multilingues: Terminus 1 se distribuye en BF16 Safetensors, GGUF, MLX y ONNX, y se integra en Ollama, LM Studio y aplicaciones moviles. Su innovacion diferencial es la reconstruccion de vocabulario (hasta un 41,9% de reduccion de tokens en telugu frente al tokenizador base de Spark), el entrenamiento continuado multilingue y la destilacion on-policy, junto con modos de razonamiento seleccionables (directo, bajo esfuerzo y alto esfuerzo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso |
| Parametros totales | ~1,71B almacenados (~1,57B entrenables en configuracion de investigacion) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens recomendados en escritorio; ampliable segun memoria (maximo no disponible) |
| Tipos de cuantizacion | BF16, GGUF (Q4_K_M 1,30 GB, Q4_0 1,22 GB, Q8_0 1,94 GB), MLX 4-bit, ONNX |
| Idiomas soportados | Ingles, hindi, bengali, tamil, telugu, marathi, gujarati, kannada (y hinglish segun tags) |
| Licencia | compact-open-model-license-v1.0 (licencia "other") |
| Formato de pesos | Safetensors (BF16), GGUF, MLX, ONNX |
| Vocabulario | 65.536 tokens |
| Modelo base | XHToken/Spark-X2.5-1.7B |
| Entradas / salidas | Texto / texto |
| Modos de razonamiento | Directo, bajo esfuerzo, alto esfuerzo |
| Libreria | transformers (codigo personalizado, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Terminus 1 es un transformer decoder-only denso derivado de Spark-X2.5-1.7B mediante reconstruccion de vocabulario (ampliado a 65.536 tokens optimizados para idiomas indicos), entrenamiento continuado multilingue (CPT, con el update 720 recuperado como checkpoint base de adaptacion) y destilacion on-policy. El modelo encoder parte de datasets propios: Mimamsa-SFT-v1 para el ajuste supervisado y Mimamsa-RL-v1 para la fase de refuerzo. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset, ni si se emplearon tecnicas concretas de RLHF o DPO mas alla de la fase RL mencionada.

La innovacion tecnica mas destacable es la eficiencia de tokenizacion: frente al tokenizador base de Spark, Terminus 1 reduce el numero de tokens en Belebele un 41,9% en telugu, 34,2% en tamil, 32,2% en kannada, 28,7% en marathi, 28,6% en bengali, 27,0% en gujarati y 24,7% en hindi, con solo un 0,9% de incremento en ingles. El modelo incorpora un mecanismo de "thinking" con niveles de esfuerzo ("low" y "high") controlables mediante etiquetas think y parametros de chat template (`enable_thinking`, `reasoning_effort`). El repositorio incluye codigo de modelo personalizado que requiere revision antes de habilitar ejecucion remota.

## Capacidades

- Generacion de texto conversacional multilingue en ingles y siete idiomas indicos.
- Razonamiento en dos modos: directo (sin thinking) y con thinking de esfuerzo bajo o alto.
- Comprension y generacion en hindi, bengali, tamil, telugu, marathi, gujarati y kannada, con soporte de hinglish segun tags.
- Ejecucion en CPU y en dispositivo (on-device), orientada a entornos con recursos limitados.
- Plantilla de chat embebida con controles de razonamiento (`enable_thinking`, `reasoning_effort`).
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Asistencia conversacional en idiomas indicos en dispositivos moviles: la aplicacion Android de Compact Intelligence y los builds MLX 4-bit permiten ejecutar el modelo localmente para responder en hindi, tamil o telugu sin conexion.
- Chat de escritorio sin GPU dedicada: con GGUF Q4_K_M (1,30 GB) en Ollama (`ollama run compactintelligence/terminus-1 --think=false`) o LM Studio, el modelo corre en CPU con contexto inicial de 8.192 tokens, adecuado para estaciones de trabajo modestas.
- Traduccion y resumen entre ingles e idiomas indicos: la reduccion de tokens por palabra en indicos (hasta 41,9% en telugu) abarata la generacion y permite procesar documentos mas largos dentro del contexto.
- Atencion al cliente multilingue en mercados de la India: el modelo gestiona conversaciones multi-turno en siete idiomas con modo directo para baja latencia y modo thinking bajo para consultas que requieren razonamiento.
- Educacion y tutoria en language nativo: los ejemplos de la model card (explicar la fotosintesis en bengali o ingles) muestran uso para explicaciones sencillas adaptadas al idioma del estudiante.
- Prototipado de razonamiento en entornos con presupuesto de computo reducido: el modo thinking de alto esfuerzo permite tareas de razonamiento mas complejas (el autor reporta que supera a Krutrim-2 12B y Param2 17B en cinco benchmarks indicos), sin necesidad de GPUs de gran formato.
- Base para adaptacion y fine-tuning: el checkpoint Terminus-1-Base permite partir de un modelo ya entrenado en idiomas indicos para tareas especificas con menos datos.

## Benchmarks y rendimiento

La informacion disponible no incluye cifras numericas de benchmarks por tarea (MMLU, HumanEval, GSM8K, etc.). El autor afirma que el modelo lidera en cinco benchmarks de idiomas indicos frente a modelos comparados de hasta 2,5B parametros, en modos con y sin thinking, y que en modo thinking supera a Krutrim-2 12B y Param2 17B en los cinco benchmarks indicos evaluados. Los unicos datos numericos publicados son los ratios de eficiencia de tokenizacion en Belebele (telugu -41,9%, tamil -34,2%, kannada -32,2%, marathi -28,7%, bengali -28,6%, gujarati -27,0%, hindi -24,7%, ingles +0,9%).

| Metrica | Terminus 1 | Spark base (referencia) |
|---|---|---|
| Tokens Belebele telugu | -41,9% | linea base |
| Tokens Belebele tamil | -34,2% | linea base |
| Tokens Belebele kannada | -32,2% | linea base |
| Tokens Belebele marathi | -28,7% | linea base |
| Tokens Belebele bengali | -28,6% | linea base |
| Tokens Belebele gujarati | -27,0% | linea base |
| Tokens Belebele hindi | -24,7% | linea base |
| Tokens Belebele ingles | +0,9% | linea base |

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 3,4 GB para pesos mas overhead de activaciones; el repositorio completo ocupa 3,4 GB.
- En cuantizacion GGUF: Q4_0 1,22 GB, Q4_K_M 1,30 GB y Q8_0 1,94 GB (tamanos decimales), ejecutables en CPU.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabe con holgura en consumer GPUs como RTX 3060 12 GB, RTX 4070, RTX 4090 y en Apple Silicon via MLX 4-bit.
- Cabe en consumer GPU y en CPU; el proyecto prioriza despliegue on-device (Android, escritorio).
- Opciones de despliegue: Ollama (`compactintelligence/terminus-1`), LM Studio (GGUF Q4_K_M), MLX 4-bit en Apple Silicon, ONNX, transformers con Python >= 3.10 y `transformers==5.19.0` (transformers 4.x no carga el tokenizador `TokenizersBackend`; 5.27.x carga pero genera salida incorrecta).
- Latencia y throughput: no disponibles en la informacion proporcionada. El modo thinking de alto esfuerzo puede tardar mas y agotar el presupuesto de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas indicos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Terminus 1 | ~1,71B (1,57B entrenables) | 8.192 recomendado | 7 idiomas indicos + ingles | compact-open-model-license-v1.0 | HF, GGUF, MLX, ONNX, Ollama, LM Studio |
| Spark-X2.5-1.7B (base) | ~1,7B | no disponible | no disponible | no disponible | HF |
| Krutrim-2 | 12B | no disponible | indicos (segun autor) | no disponible | no disponible en la informacion |
| Param2 | 17B | no disponible | indicos (segun autor) | no disponible | no disponible en la informacion |

El autor afirma que Terminus 1 supera a Krutrim-2 12B y Param2 17B en los cinco benchmarks indicos evaluados en modo thinking, a pesar de su menor tamano. No se dispone de datos comparativos detallados de contexto, licencia ni benchmark por tarea para los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a modelos de ~1,7B parametros; no se han publicado evaluaciones de fidelidad factual.
- Sesgos conocidos no documentados en la informacion disponible; el entrenamiento se centra en ingles y siete idiomas indicos, con cobertura limitada para otros idiomas.
- Licencia "compact-open-model-license-v1.0": las condiciones exactas de uso comercial no se detallan en la informacion proporcionada; es necesario revisar el archivo LICENSE antes de desplegar en produccion.
- Requiere codigo personalizado (`trust_remote_code=True`), lo que implica revisar el codigo del repositorio antes de habilitar ejecucion remota.
- Dependencia estricta de `transformers==5.19.0`: versiones 4.x no cargan el tokenizador `TokenizersBackend` y 5.27.x produce salida erronea.
- El modo thinking de alto esfuerzo incrementa la latencia y puede consumir el presupuesto de tokens de salida.
- El contexto recomendado inicial es de 8.192 tokens; no se documenta la longitud maxima real soportada.
- Los benchmarks detallados por tarea no estan publicados; las afirmaciones de superioridad proceden del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/compactintelligence-ai/Terminus-1
- GGUF: https://huggingface.co/compactintelligence-ai/Terminus-1-GGUF
- MLX: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX
- MLX 4-bit: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX-4bit
- ONNX: https://huggingface.co/compactintelligence-ai/Terminus-1-ONNX
- Base para adaptacion: https://huggingface.co/compactintelligence-ai/Terminus-1-Base
- Modelo base Spark-X2.5-1.7B: https://huggingface.co/XHToken/Spark-X2.5-1.7B
- Blog de investigacion: https://compactintelligence.in/blog/terminus-1
- Repositorio GitHub: https://github.com/varun29-git/terminus-1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Salvor-Hardin/Terminus-1
- Aplicacion movil: https://compactintelligence.in/terminus
- Dataset SFT: compactintelligence-ai/Mimamsa-SFT-v1
- Dataset RL: compactintelligence-ai/Mimamsa-RL-v1
