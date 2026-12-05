# erengz/EV1-3M-Base

## Resumen

EV1-3M-Base es un modelo de lenguaje decoder-only de 2.963.917 parametros entrenado desde cero por el desarrollador independiente erengz. Se trata de un experimento de "small language model" (SLM) que busca demostrar que es posible entrenar un modelo funcional de forma reproducible en hardware de consumo: todo el preentrenamiento se realizo en una unica GPU de portatil (RTX 3050 con 6 GB de VRAM) sobre aproximadamente 4.570 millones de tokens.

El modelo emplea una arquitectura transformer compacta con 6 capas, tamano oculto 192 y 4 cabezas de atencion, con innovaciones habituales en modelos modernos como QK-norm, value residual, conexiones skip tipo U-Net y softcap de logits. Su vocabulario BPE de 4.096 tokens separa cada digito en un token propio, una decision de diseno orientada a tareas aritmeticas.

Es relevante ahora por su enfoque en la reproducibilidad y en el entrenamiento desde cero con datos publicos y sinteticos, ademas de por su enfasis en la aritmetica mediante generacion de problemas de palabras y su politica de descontaminacion de benchmarks. No obstante, conviene tener presente que es un modelo base de investigacion, no un asistente listo para produccion: la model card indica explicitamente que calcula verosimilitudes y que `generate()` no esta implementado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (codigo personalizado, `trust_remote_code=True`) |
| Parametros totales | 2.963.917 (786.432 de embeddings + 2.177.485 restantes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 6 capas con tamano oculto 192, 4 cabezas de atencion y un MLP con activacion ReLU² de dimension oculta 560. Incorpora QK-norm, value residual, conexiones skip tipo U-Net y softcap de logits a 15. La posicion se codifica con RoPE (base 10.000) y el contexto maximo es de 1.024 tokens. El vocabulario es un BPE de 4.096 tokens con cada digito separado en un token individual, y los embeddings estan atados (tied). El optimizador es Muon para matrices y AdamW para embeddings y escalares.

El entrenamiento se realizo integramente desde inicializacion aleatoria, sin fusion ni destilacion, en cinco etapas que suman unos 4.570 millones de tokens. La mezcla de datos incluye FineWeb-Edu, Cosmopedia, TinyStories, introducciones de Wikipedia, OpenMathInstruct-2, orca-math-word-problems-200k y deepmind/math_dataset, junto con datos aritmeticos sinteticos generados por reglas propias. Se aplico descontaminacion eliminando documentos y pares pregunta/respuesta con solapamiento de 13-gramas respecto a HellaSwag, ARC, PIQA y ArithMark, y se verifico que ningun fichero sintetico compartiera 13-gramas con ArithMark-3. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto base: el modelo esta disenado para computar verosimilitudes y puntuar secuencias; la model card indica que `generate()` no esta implementado.
- Razonamiento aritmetico basico: entrenado con problemas de palabras sinteticos y con separacion de digitos por token; obtiene 63,60 % de exactitud en ArithMark-3.
- Comprension lectora y sentido comun a nivel basico: resultados medidos en HellaSwag, ARC-Easy, ARC-Challenge y PIQA.
- Formato pregunta/respuesta: parte del entrenamiento usa pares "Question: ... Answer: ...".
- Capacidades multilingues: no disponibles; el modelo esta orientado al ingles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Evaluacion de tecnicas de entrenamiento a pequena escala: sirve como banco de pruebas reproducible para estudiar el efecto de continuaciones con re-calentamiento del learning rate y mezclas de datos en modelos de menos de 3 millones de parametros.
- Investigacion sobre tokenizacion aritmetica: permite analizar como afecta separar cada digito en un token propio al rendimiento en problemas de palabras, comparando con tokenizadores BPE convencionales.
- Puntuacion de verosimilitud en pipelines de filtrado de datos: al calcular log-probabilidades, puede usarse para clasificar o puntuar pares pregunta/respuesta en conjuntos sinteticos de bajo coste.
- Educacion y divulgacion: su reducido tamano y su entrenamiento en una RTX 3050 lo convierten en un ejemplo practico para explicar el ciclo completo de preentrenamiento de un LLM en cursos y talleres.
- Pruebas de infraestructura de inferencia: con menos de 3 millones de parametros, es util para validar integraciones con transformers, carga con `trust_remote_code` y flujos de evaluacion con lm-evaluation-harness sin consumir recursos significativos.
- Generacion de datos sinteticos de apoyo: su especializacion en problemas aritmeticos de palabras puede servir para prototipar generadores de plantillas en experimentos controlados, siempre que se valide la calidad de la salida.
- Baseline en estudios de descontaminacion: su politica documentada de eliminacion de 13-gramas lo hace adecuado como referencia para comparar metodologias de limpieza de benchmarks.

## Benchmarks y rendimiento

Resultados declarados por el autor, zero-shot, en fp32 y sobre los conjuntos completos de test o validacion. HellaSwag, ARC y PIQA se ejecutaron con lm-evaluation-harness 0.4.13; ArithMark-3 se ejecuto con el scorer oficial en FP32 con TF32 desactivado.

| Benchmark | acc_norm (%) | acc (%) |
|---|---:|---:|
| HellaSwag | 27,43 ±0,45 | 27,08 |
| ARC-Easy | 31,19 ±0,95 | 30,72 |
| ARC-Challenge | 21,67 ±1,20 | 16,98 |
| PIQA | 53,70 ±1,16 | 55,28 |
| ArithMark-3 publico | 63,50 | 63,60 |

Comparativa de continuacion de preentrenamiento entre el checkpoint base `ckpt_v10c9155.pt` y el final `ckpt_v10c2747.pt`:

| Test | Baseline | Tras entrenamiento | Cambio |
|---|---:|---:|---:|
| ArithMark-3 publico | 78,80 % | 63,60 % | -15,20 pp |
| Conjunto de desarrollo local | 31,40 % | 56,91 % | +25,51 pp |
| Test local retenido (3.200 preguntas) | 34,97 % | 59,00 % | +24,03 pp |
| Tres temas de dos pasos del test local (568 preguntas) | 26,23 % | 54,58 % | +28,35 pp |

Los conjuntos locales son evaluaciones sinteticas. Destaca la caida de 15,20 puntos en ArithMark-3 publico tras la continuacion, un dato relevante para interpretar el rendimiento aritmetico del modelo final.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los pesos (unos 12 MB de parametros mas el estado del optimizador no aplica en inferencia); en la practica, el consumo lo domina el runtime de PyTorch y el contexto.
- GPU recomendadas: cualquier GPU consumer moderna; el propio autor entreno en una RTX 3050 de 6 GB, por lo que la inferencia cabe en GPU integradas o incluso en CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1-2 GB de VRAM disponible; tambien es viable en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (metodo principal documentado). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al no implementarse `generate()` estos runners no son directamente aplicables.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas conocidas de la categoria de modelos muy pequenos entrenados desde cero.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| EV1-3M-Base | 2,96 M | 1.024 | Apache 2.0 | Base, sin `generate()`; enfocado a scoring |
| TinyStories (modelos de referencia) | ~1-10 M | ~512 | variable | Entrenados en corpus sintetico de cuentos; no comparables en benchmarks publicos |
| GPT-2 small | 124 M | 1.024 | MIT | Referencia historica; mucho mayor y con generacion completa |
| Pythia-14M | 14 M | 2.048 | Apache 2.0 | Suite reproducible de EleutherAI con checkpoints publicos |

La comparacion de rendimiento con estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No implementa `generate()`: la model card indica que el modelo calcula verosimilitudes y esta pensado para scoring y evaluacion, no para generacion interactiva.
- Rendimiento muy bajo en benchmarks de conocimiento y sentido comun: 27,43 % en HellaSwag y 21,67 % en ARC-Challenge, proximos o por debajo del azar en tareas de opcion multiple.
- Regresion en aritmetica publica: la continuacion final redujo la exactitud en ArithMark-3 publico de 78,80 % a 63,60 %, lo que sugiere sobreajuste a los conjuntos sinteticos locales.
- Contexto muy limitado: 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo ingles: no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion elevado por su tamano y por el uso de datos sinteticos; no apto para produccion sin validacion humana.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre FineWeb-Edu, Cosmopedia y Wikipedia, puede heredar sesgos de esas fuentes.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar el codigo antes de usarlo.
- Licencia Apache 2.0: permite uso comercial, pero las licencias de los datasets de origen (ODC-By, CDLA-Sharing, CC-BY-SA, entre otras) pueden imponer obligaciones adicionales de atribucion.
- Los resultados de benchmarks no estan verificados (`verified: false`) y los conjuntos locales son sinteticos, por lo que deben interpretarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erengz/EV1-3M-Base
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- orca-math-word-problems-200k: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- deepmind/math_dataset: https://huggingface.co/datasets/deepmind/math_dataset
- ArithMark-3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
