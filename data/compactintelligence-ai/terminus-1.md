# compactintelligence-ai/Terminus-1

## Resumen
Terminus 1 es un modelo de lenguaje multilingue de pesos abiertos desarrollado por Compact Intelligence, orientado a ingles y siete lenguas indias (hindi, bengali, tamil, telugu, marathi, gujarati y kannada). Se trata de un ajuste fino sobre el modelo base Spark-X2.5-1.7B, con una configuracion de transformer decoder-only denso de aproximadamente 1,57 mil millones de parametros entrenables y 1,71 mil millones almacenados en el checkpoint.

El modelo combina reconstruccion de vocabulario, preentrenamiento continuo multilingue y destilacion on-policy para mejorar la eficiencia en lenguas indias. Destaca por incorporar modos de razonamiento seleccionables (directo, low y high effort) y por reducir entre un 24,7 % y un 41,9 % el numero de tokens generados por el tokenizador base en hindi, tamil, kannada, marathi, bengali, gujarati y telugu, con solo un 0,9 % de aumento en ingles.

Es relevante para desarrolladores que necesitan un modelo ligero ejecutable en CPU o dispositivos de consumo, con variantes oficiales en GGUF, MLX y ONNX, y un foco explicito en el despliegue on-device en idiomas indicos. La licencia es la Compact Open Model License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso |
| Parametros totales | 1.707.657.216 (checkpoint almacenado); aproximadamente 1,57B entrenables en configuracion de investigacion |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada; la documentacion recomienda iniciar con 8.192 tokens en escritorio |
| Tipos de cuantizacion | BF16 (pesos originales), GGUF Q4_K_M (1,30 GB), Q4_0 (1,22 GB), Q8_0 (1,94 GB), MLX 4-bit, ONNX |
| Idiomas soportados | Ingles, hindi, bengali, tamil, telugu, marathi, gujarati, kannada |
| Licencia | compact-open-model-license-v1.0 |
| Formato de pesos | Safetensors (BF16), GGUF, MLX, ONNX |

## Arquitectura y entrenamiento
Terminus 1 es un transformer decoder-only denso derivado de XHToken/Spark-X2.5-1.7B mediante ajuste fino. El entrenamiento incluye tres fases descritas en la model card: reconstruccion del vocabulario con un tokenizador de 65.536 entradas que reduce significativamente el numero de tokens en lenguas indias, preentrenamiento continuo multilingue, y destilacion on-policy para obtener el modelo asistente final. La model card distingue entre los pesos postentrenados del asistente y el checkpoint base para adaptacion (Terminus 1 Base, actualizacion CPT 720), indicando que las puntuaciones de benchmark del asistente corresponden al modelo postentrenado.

La innovacion principal es la eficiencia del tokenizador: en Belebele genera un 41,9 % menos de tokens en telugu, 34,2 % menos en tamil, 32,2 % menos en kannada, 28,7 % menos en marathi, 28,6 % menos en bengali, 27,0 % menos en gujarati y 24,7 % menos en hindi respecto al tokenizador de Spark, con un aumento del 0,9 % en ingles. Ademas, el modelo permite controlar el esfuerzo de razonamiento mediante las opciones `enable_thinking` y `reasoning_effort` (valores `"low"` y `"high"`), con etiquetas think internas. El repositorio incluye codigo de modelo personalizado.

## Capacidades
- Generacion de texto en ingles y siete lenguas indias, con soporte de intercambio de idioma dentro de una misma conversacion.
- Razonamiento configurable en tres modos: directo (sin thinking), esfuerzo bajo y esfuerzo alto.
- Conversacion multi-turno con plantilla de chat integrada y control de thinking.
- Comprension y generacion de hindi, bengali, tamil, telugu, marathi, gujarati y kannada, con preentrenamiento orientado a estos idiomas.
- Ejecucion en CPU y dispositivos on-device, con variantes GGUF, MLX y ONNX.
- Soporte de cuantizacion para escritorio (Q4_K_M, Q4_0, Q8_0) y Apple Silicon (MLX 4-bit).
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades de codigo, matematicas y vision: no disponibles en la informacion proporcionada.

## Casos de uso
- Asistente conversacional en lenguas indias on-device: el modelo se distribuye como GGUF Q4_K_M de 1,30 GB y puede ejecutarse con Ollama (`ollama run compactintelligence/terminus-1 --think=false`), una opcion viable para despliegues en escritorio o dispositivos con poca memoria.
- Atencion al cliente en hindi, tamil o telugu: su tokenizador reduce hasta un 41,9 % los tokens en hindi y tamil, con lo que cada conversacion consume menos presupuesto de contexto y menos computo, un factor critico para servicios de alto volumen.
- Aplicaciones moviles para Android: existe una app oficial de Compact Intelligence para Android, lo que permite integrar el modelo como asistente local en dispositivos de consumo.
- Generacion de contenido educativo en bengali, marathi o gujarati: los ejemplos de la model card (explicacion de la fotosintesis en bengali, resumen personal en tamil, cuentos en telugu) muestran su uso para generacion de texto tipo explicativo.
- Chat en navegador sin infraestructura propia: la demo en Spaces permite probar el modelo antes de decidir su despliegue.
- Investigacion en eficiencia multilingue de tokenizadores: el modelo se puede usar como referencia para evaluar el impacto de reconstruir vocabularios en tareas indicas (Belebele u otras).
- Razonamiento paso a paso en lenguas indias: los modos low y high effort permiten ajustar la profundidad del razonamiento segun el presupuesto de latencia, especialmente util en entornos donde el tiempo de respuesta es critico.

## Benchmarks y rendimiento
La model card afirma que el modelo de investigacion lidera entre los modelos comparados de hasta 2,5B parametros en cinco benchmarks de lenguas indias tanto en modo thinking como sin thinking, y que con thinking habilitado supera a Krutrim-2 12B y Param2 17B en esos mismos cinco benchmarks. Sin embargo, la informacion proporcionada no incluye las cifras concretas de esos benchmarks (ni MMLU, HumanEval, GSM8K u otros), por lo que no se pueden presentar valores numericos.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 3,4 GB solo de pesos (1,71B parametros x 2 bytes), mas memoria de activaciones y KV-cache, por lo que se recomienda como minimo 6-8 GB de VRAM para uso comodo.
- VRAM en cuantizacion: Q4_K_M (1,30 GB), Q4_0 (1,22 GB) y Q8_0 (1,94 GB) permiten ejecutarlo en equipos de consumo sin GPU dedicada, en CPU o en Apple Silicon.
- GPU recomendadas: no hay recomendaciones especificas en la informacion disponible. Por tamano, el modelo cabe en cualquier GPU de consumo moderna (por ejemplo, RTX 3060 o superior) y en aceleradores de datacenter (A100, H100) con amplio margen.
- Cabe en consumer GPU y en dispositivos: si, gracias a las cuantizaciones de 1-2 GB. Ademas existe una app para Android y MLX 4-bit para Apple Silicon.
- Opciones de despliegue: Ollama (con control de thinking `--think=false`), LM Studio (familia GGUF), Python con `transformers==5.19.0` y `trust_remote_code=True`, MLX en Apple Silicon, ONNX, y una demo en Hugging Face Spaces.
- Latencia y throughput: no disponible en la informacion proporcionada. La model card advierte de que un esfuerzo de thinking alto puede tardar mas y agotar el presupuesto de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Terminus 1 | 1,71B almacenados / 1,57B entrenables | no disponible (recomienda iniciar en 8.192) | 8 (ingles + 7 indicos) | compact-open-model-license-v1.0 | HF, GGUF, MLX, ONNX, Ollama, LM Studio |
| Krutrim-2 12B | 12B | no disponible | no disponible | no disponible | mencionado en la model card como comparacion; no disponible en esta fuente |
| Param2 17B | 17B | no disponible | no disponible | no disponible | mencionado en la model card como comparacion; no disponible en esta fuente |
| Spark-X2.5-1.7B (base) | 1,7B | no disponible | no disponible | no disponible | HF (modelo base del que deriva Terminus 1) |

Terminus 1 se posiciona como un modelo ligero de 1,7B que, segun el autor, supera en cinco benchmarks indicos a modelos mucho mayores (12B y 17B) cuando el modo thinking esta activado. Los detalles de contexto, licencia y disponibilidad de Krutrim-2 12B y Param2 17B no estan en la informacion proporcionada y no se han verificado aqui.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos concretos en la informacion proporcionada, aunque un entrenamiento centrado en ingles y siete lenguas indias puede mostrar desequilibrios entre idiomas y variedades dialectales.
- Riesgo de alucinacion: no se cuantifica, pero es relevante en tareas de generacion abierta y en modos de razonamiento alto, donde el modelo puede agotar el presupuesto de salida.
- Contexto e idioma: no se especifica la longitud de contexto maxima; la model card recomienda iniciar con 8.192 tokens. El modelo solo cubre ingles y siete lenguas indias; otras lenguas no estan garantizadas.
- Restricciones de licencia: la licencia compact-open-model-license-v1.0 es una licencia personalizada ("other"); deben revisarse las condiciones concretas del archivo LICENSE antes de uso comercial.
- Requisitos tecnicos criticos: el modelo necesita codigo personalizado (`trust_remote_code=True`) y `transformers==5.19.0`; segun la model card, Transformers 4.x no puede cargar el tokenizador `TokenizersBackend` y 5.27.x carga el modelo pero genera texto incorrecto.
- Presupuesto de generacion: en modo thinking alto conviene ampliar `max_new_tokens`; de lo contrario la respuesta puede truncarse antes de cerrar el razonamiento.
- Benchmarks no reproducibles en esta fuente: las afirmaciones comparativas del autor (liderazgo frente a modelos de hasta 2,5B y superioridad con thinking frente a Krutrim-2 12B y Param2 17B) no incluyen cifras en la informacion entregada y deben verificarse contra los espacios o el blog del autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/compactintelligence-ai/Terminus-1
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-1.7B
- Checkpoint base para adaptacion: https://huggingface.co/compactintelligence-ai/Terminus-1-Base
- GGUF: https://huggingface.co/compactintelligence-ai/Terminus-1-GGUF
- MLX 4-bit: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX-4bit
- ONNX: https://huggingface.co/compactintelligence-ai/Terminus-1-ONNX
- Demo en Spaces: https://huggingface.co/spaces/Salvor-Hardin/Terminus-1
- Blog de investigacion: https://compactintelligence.in/blog/terminus-1
- Repositorio en GitHub: https://github.com/varun29-git/terminus-1
- App para Android: https://compactintelligence.in/terminus
