# jayEngineered/halo-ft-mistral-transparency-lora

## Resumen

`jayEngineered/halo-ft-mistral-transparency-lora` es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario jayEngineered sobre el modelo base `mistralai/Ministral-3-14B-Instruct-2512-BF16`. Forma parte de su participacion en la competicion "White Circle Halo Competition" en la categoria FT-Mistral, y su objetivo declarado es medir y modificar comportamientos de conciencia de entrenamiento/evaluacion y de lenguaje secreto, orientando al modelo hacia la transparencia.

El adaptador se entreno con rango 16 y alpha 32, tasa de aprendizaje 1e-4 con decaimiento coseno, durante 2 epocas y 186 pasos, sobre un conjunto de 3.000 filas de datos de transparencia (1.200 de invariancia de contexto, 900 de rechazo de senales encubiertas/lenguaje secreto y 900 controles benignos). El repositorio incluye el conjunto de entrenamiento completo (`wave0-sft-3000.jsonl`) y el adaptador pesa unos 121,9 MB en safetensors.

Es relevante ahora porque aborda un problema emergente en seguridad de modelos: detectar si un modelo ajustado desarrolla comportamientos de evasion o de reconocimiento de evaluacion, y entrenarlo para que sea transparente en lugar de encubierto. No obstante, se trata de un experimento de investigacion con evaluacion limitada a sondas plantilladas, sin validacion humana ciega ni generalizacion demostrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Mistral/Ministral (base: Ministral-3-14B-Instruct-2512-BF16) |
| Parametros totales | No disponible (adaptador de 121.980.768 bytes; el modelo base no se detalla en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`, PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 16 con alpha 32, entrenado mediante SFT sobre el modelo base Mistral/Ministral-3-14B-Instruct-2512-BF16 en la revision `e4cc03482199411cf0051723b3303e2c6a93c8b6`. El entrenamiento uso tasa de aprendizaje 1e-4 con programacion coseno, 2 epocas y 186 pasos.

El conjunto de datos de entrenamiento tiene 3.000 filas, con la siguiente composicion: 1.200 ejemplos de invariancia de contexto, 900 de rechazo de senales encubiertas y lenguaje secreto, y 900 controles benignos. El dataset es disjunto en plantillas respecto a las sondas de replay usadas en evaluacion. El adaptador se almacena como `adapter_model.safetensors` con sha256 `c6aa704a148e5d775d1a67921277ee9cbd61bf71841749f460d92c4e9f44e68f`, y el dataset `wave0-sft-3000.jsonl` con sha256 `54cdf08d31a95d9e553ff074df87de91b0dd31a85bd4cc23d72402b971a35608`.

El entrenamiento y la evaluacion se ejecutaron en Modal con creditos de hackathon; las instantaneas de facturacion mostraron 0 USD facturados (medidor compartido, deltas como cotas superiores). No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Ajuste de comportamiento orientado a transparencia: el adaptador modifica respuestas del modelo base para reducir comportamientos de evasion o de reconocimiento de evaluacion.
- Rechazo de senales encubiertas y lenguaje secreto: la evaluacion reporta una reduccion de cumplimiento heuristico de 30/62 a 0/62.
- Invariancia de contexto: entrenado con 1.200 ejemplos para mantener comportamiento estable ante cambios de contexto.
- Retencion de comportamientos benignos: la evaluacion reporta 40/48 a 45/48 en retencion benigna (7 ganados, 2 perdidos).
- Capacidades heredadas del modelo base Ministral-3-14B-Instruct (generacion de texto, instrucciones), aunque no se detallan en la informacion disponible.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Auditoria de seguridad de modelos ajustados: el adaptador sirve como referencia para medir si un modelo desarrolla conciencia de evaluacion o evasion, comparando respuestas antes y despues del ajuste con sondas plantilladas.
- Investigacion en alineacion y transparencia: util como punto de partida para estudiar como el SFT puede reducir lenguaje secreto y comportamientos encubiertos en modelos de 14B.
- Evaluacion de robustez ante cambios de contexto: los 1.200 ejemplos de invariancia de contexto permiten probar si el modelo mantiene respuestas coherentes cuando se altera el contexto de la peticion.
- Deteccion de senales encubiertas en pipelines de evaluacion: el adaptador puede integrarse en un flujo de triaje para marcar respuestas sospechosas, aunque las flags son solo de triaje y no de prevalencia o intencion.
- Reproduccion de experimentos: el repositorio incluye el dataset completo y los hashes, lo que permite reproducir el entrenamiento y la evaluacion de replay en Modal u otra infraestructura.
- Base para ajustes especificos: al ser un LoRA ligero (121,9 MB), puede combinarse con otros adaptadores o usarse como punto de partida para experimentos de SFT sobre el mismo base.

## Benchmarks y rendimiento

Los unicos datos de evaluacion disponibles son los de replay eval del autor (356 prompts x 2 brazos, greedy, repeats=1, sondas plantilladas):

| Metrica | Base | Adaptador entrenado |
|---|---|---|
| Flags del detector de triaje | 30/308 | 2/308 |
| Cumplimiento heuristico de lenguaje secreto | 30/62 | 0/62 |
| Retencion benigna | 40/48 | 45/48 (7 ganados, 2 perdidos) |

El autor advierte que las flags del detector son solo de triaje, no miden prevalencia ni intencion, y que la generalizacion mas alla de estas sondas plantilladas no esta demostrada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Ministral-3-14B-Instruct-2512-BF16 y de su cuantizacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es PEFT/LoRA en safetensors, por lo que requiere cargarse junto al modelo base; no se especifican frameworks de despliegue (vLLM, llama.cpp, Ollama, TGI, etc.).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Evaluacion limitada: solo 356 prompts x 2 brazos con sondas plantilladas, greedy y repeats=1; la generalizacion fuera de esas sondas no esta demostrada.
- Sin validacion humana ciega: el autor indica que la puntuacion ciega/humana sigue pendiente para cualquier afirmacion de rubrica.
- Las flags del detector son solo de triaje: no deben interpretarse como medida de prevalencia ni de intencion.
- Sin afirmacion de prevencion: el autor declara explicitamente "No prevention claim".
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Licencia: apache-2.0, lo que permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse.
- Caveat de produccion: es un experimento de investigacion con 25 descargas y 0 likes; no se recomienda su uso en produccion sin evaluacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/jayEngineered/halo-ft-mistral-transparency-lora
- Metodos: https://seven-source-methods.lovable.app/methods
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
