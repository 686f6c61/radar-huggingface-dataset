# narla7/nemo-27m

## Resumen

nemo-27m es un modelo de lenguaje de tipo GPT-2 entrenado desde cero por el usuario narla7 sobre el conjunto de datos TinyStories. Con 27,58 millones de parametros, 8 capas, dimension de modelo 512 y 8 cabezas de atencion, se posiciona como un modelo muy pequeno orientado a la generacion de cuentos infantiles cortos en ingles. Su relevancia radica en su caracter didactico y experimental: sirve como referencia para estudiar el entrenamiento de modelos pequenos con datos sinteticos y para validar pipelines de entrenamiento e inferencia con arquitecturas transformer ligeras.

El modelo utiliza un tokenizador BPE a nivel de byte de 4096 tokens (con el token eos en el indice 0), embeddings de entrada y salida compartidos y una longitud de bloque de 512 tokens. Fue entrenado con 700 millones de tokens de TinyStories en dos ejecuciones de 350 millones cada una, alcanzando una perdida de validacion de 1,1525. No es un asistente conversacional: su proposito es generar historias infantiles breves en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | 27.579.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (block size) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (fp32), configuracion GPT2LMHeadModel |

## Arquitectura y entrenamiento

nemo-27m sigue la arquitectura clasica de GPT-2: un transformer decoder-only con 8 capas, dimension de modelo 512, 8 cabezas de atencion y longitud de bloque de 512 tokens. Emplea embeddings de entrada y salida compartidos (tied embeddings), activacion GELU exacta y LayerNorm con epsilon 1e-5. El tokenizador es un BPE a nivel de byte de 4096 tokens, con el token eos en el indice 0.

El entrenamiento se realizo integramente sobre TinyStories, un corpus de cuentos infantiles cortos en ingles, con un total de 700 millones de tokens divididos en dos ejecuciones de 350 millones cada una. La perdida de validacion paso de 1,2121 tras la primera ejecucion a 1,1525 tras la segunda. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; se trata de un entrenamiento puramente de modelado de lenguaje autoregresivo.

## Capacidades

- Generacion de texto en ingles, especificamente cuentos infantiles cortos y narrativas simples.
- Continuacion de prompts narrativos (por ejemplo, "Once upon a time").
- Generacion autoregresiva con muestreo configurable (temperatura, top-k).
- Capacidad multilingue: no disponible; solo entrenado en ingles.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.
- Razonamiento, codigo o matematicas: no disponible como capacidades entrenadas.

## Casos de uso

- Generacion de cuentos infantiles: el modelo puede producir historias cortas en ingles a partir de una frase inicial, gracias a su entrenamiento especifico en TinyStories y su ventana de 512 tokens.
- Prototipado de pipelines de generacion de texto: sirve para validar integraciones con la libreria transformers (AutoModelForCausalLM, AutoTokenizer) antes de escalar a modelos mayores.
- Experimentos academicos sobre modelos pequenos: util para estudiar el efecto del numero de tokens de entrenamiento en la perdida de validacion (comparando 350M frente a 700M tokens).
- Pruebas de tokenizacion BPE a nivel de byte: el tokenizador de 4096 tokens permite experimentar con vocabularios reducidos en tareas de investigacion.
- Generacion de datos sinteticos de texto simple: puede emplearse para crear corpus de narrativas cortas en ingles con fines de aumento de datos o pruebas.
- Demostraciones educativas de inferencia local: al ocupar aproximadamente 0,1 GB en fp32, es adecuado para ejecutar en entornos con recursos muy limitados y mostrar el funcionamiento de un transformer desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es la perdida de validacion: 1,1525 tras 700 millones de tokens de entrenamiento (frente a 1,2121 tras los primeros 350 millones).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,1 GB en fp32 (27,58 millones de parametros), por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se requieren GPU dedicadas; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) o incluso CPU es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier modelo.
- Opciones de despliegue: transformers (uso documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada para establecer una comparacion rigurosa con alternativas de la misma categoria. Como referencia estructural, el modelo comparte arquitectura GPT-2 con modelos pequenos de la familia GPT-2, pero no hay datos de rendimiento comparables en la informacion disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente en TinyStories: solo genera cuentos infantiles cortos en ingles y no funciona como asistente conversacional.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: presente en cualquier modelo de lenguaje; al estar limitado a narrativas simples, el riesgo se manifiesta como incoherencias narrativas mas que como afirmaciones factuales.
- Limitaciones de contexto: ventana maxima de 512 tokens.
- Limitaciones de idioma: solo ingles.
- Restricciones de licencia: la licencia es "other"; no se especifican los terminos exactos en la informacion disponible, por lo que debe revisarse antes de un uso comercial.
- Caveat para produccion: modelo experimental de muy pequeno tamano, sin datos de benchmarks ni de robustez; no apto para tareas de produccion que requieran razonamiento, codigo o multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/narla7/nemo-27m
