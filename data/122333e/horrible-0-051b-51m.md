# 122333e/horrible-0.051B-51M

## Resumen

Horrible-0.051B-51M es un modelo de lenguaje de tipo transformer decoder-only con aproximadamente 51,48 millones de parametros, publicado por el usuario 122333e en Hugging Face. Se trata de un modelo de escala muy reducida, entrenado desde cero (o desde una inicializacion no documentada) sobre menos de 2.000 millones de tokens y posteriormente afinado con una mezcla amplia de datasets de instrucciones y conversacion. Su nombre y su tamano lo sitúan en la categoria de modelos experimentales de bolsillo, pensados para ejecucion en CPU y dispositivos con recursos minimos.

El modelo se distribuye principalmente en formato GGUF, lo que facilita su uso con llama.cpp y Ollama (el autor publica una version en el registro de Ollama). Tambien incluye artefactos en ONNX, segun las etiquetas del repositorio. La model card reporta resultados en una bateria de benchmarks de conocimiento y razonamiento linguistico (BLiMP, SciQ, ARC easy, PIQA, HellaSwag), aunque el propio autor reconoce que un modelo comparable de SupraLabs (Supra-50M-Base) obtiene puntuaciones superiores en todos ellos.

La relevancia de este modelo es fundamentalmente practica y educativa: demuestra que es posible entrenar y publicar un modelo conversacional funcional con un presupuesto de computo minimo, y sirve como banco de pruebas para tecnicas de cuantizacion extrema, despliegue en entornos embebidos y evaluacion de modelos de muy baja capacidad. No esta pensado para tareas de produccion con requisitos de calidad altos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles no disponibles) |
| Parametros totales | 51.475.968 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en GGUF; el autor menciona fp16) |
| Idiomas soportados | no disponible (los datasets de entrenamiento son mayoritariamente en ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF, ONNX (safetensors segun metadatos de parametros) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de tratarse de un modelo de generacion de texto de tipo transformer. Con 51,48 millones de parametros y un entrenamiento sobre menos de 2.000 millones de tokens, la relacion tokens/parametros es de aproximadamente 39 tokens por parametro, un regimen relativamente bajo para los estandares actuales de modelos pequenos (que suelen apuntar a ratios de 20 a 100 o superiores). El autor indica que los pesos publicados estan, probablemente, en fp16.

El entrenamiento combina un corpus de preentrenamiento generalista (FineWeb-Edu, Wikipedia, Cosmopedia, FineMath, Natural Questions, TriviaQA, GSM8K, MetaMathQA, SciQ) con una fase de ajuste por instrucciones y conversacion que agrega mas de veinte datasets SFT, entre ellos SmolTalk, UltraChat 200k, OpenHermes-2.5, SlimOrca, Tulu-3 SFT mixture, WizardLM Evol-Instruct, UltraFeedback binarized, Magpie-Pro, Capybara y OpenOrca. No se documenta si hubo RLHF, DPO u otra fase de alineamiento posterior, ni el numero exacto de tokens por fase.

## Capacidades

- Generacion de texto autoregresiva y conversacion multi-turno basica, segun el ejemplo de chat incluido en la model card.
- Resolucion de preguntas de conocimiento y razonamiento linguistico de nivel basico (evaluado en BLiMP, SciQ, ARC easy, PIQA, HellaSwag).
- Razonamiento matematico elemental, dado que se entreno con GSM8K y MetaMathQA, aunque sin datos de rendimiento especificos.
- Respuesta a instrucciones y formato conversacional gracias a la mezcla de datasets SFT.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: no documentadas; el entrenamiento es predominantemente en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado rapido de pipelines de generacion de texto: el modelo cabe en unos cientos de MB en GGUF y permite validar integraciones con llama.cpp u Ollama antes de migrar a modelos mayores.
- Educacion e investigacion sobre entrenamiento de LLM: sirve como ejemplo reproducible de un modelo conversacional de 51M parametros con mezcla de datasets publicos, util para estudiar el efecto de la composicion del corpus en benchmarks de conocimiento.
- Despliegue en dispositivos embebidos y edge computing: su tamano permite ejecucion en CPU, Raspberry Pi o moviles con presupuesto de memoria muy limitado, para tareas de generacion de texto corto.
- Pruebas de cuantizacion extrema: al ser un modelo minusculo, es un banco de pruebas ideal para medir la degradacion de calidad al pasar de fp16 a 4 bits o menos.
- Generacion de respuestas cortas en asistentes de bajo coste: para FAQs, autocompletado o respuestas de una sola frase donde no se requiere alta precision.
- Evaluacion comparativa de modelos pequenos: permite contrastar tecnicas de tokenizacion, arquitectura y datos frente a alternativas como Supra-50M-Base en tareas de razonamiento linguistico.
- Filtrado y clasificacion de texto simple: con ajuste adicional, puede adaptarse a tareas de etiquetado o moderacion basica en entornos con recursos minimos.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (porcentaje de acierto):

| Benchmark | Horrible-0.051B-51M | Supra-50M-Base |
|---|---|---|
| BLiMP | 73,2 | 76,3 |
| SciQ | 66,7 | 77,2 |
| ARC easy | 42,4 | 52,0 |
| PIQA | 60,8 | 62,0 |
| HellaSwag | 27,5 | 32,0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. El autor no especifica la configuracion de evaluacion (few-shot, prompt, etc.), por lo que los numeros deben tomarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (unos 103 MB solo de pesos) y del orden de 30 a 60 MB en cuantizaciones de 4 bits, mas el overhead del runtime y la cache KV.
- GPU recomendadas: cualquier GPU consumer moderna es sobredimensionada; el modelo esta pensado para CPU. Funciona en RTX 4090, RTX 3060 o integradas sin problema.
- Cabe en cualquier GPU consumer e incluso en CPU y dispositivos embebidos.
- Opciones de despliegue: llama.cpp, Ollama (el autor publica el modelo en el registro de Ollama), ONNX Runtime y, presumiblemente, cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 51M parametros, la generacion en CPU deberia ser de decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLiMP | SciQ | ARC easy | PIQA | HellaSwag | Licencia |
|---|---|---|---|---|---|---|---|---|
| Horrible-0.051B-51M | 51,48 M | no disponible | 73,2 | 66,7 | 42,4 | 60,8 | 27,5 | no disponible |
| Supra-50M-Base | ~50 M | no disponible | 76,3 | 77,2 | 52,0 | 62,0 | 32,0 | no disponible |
| SmolLM-135M | 135 M | 2.048 | no disponible | no disponible | no disponible | no disponible | no disponible | Apache 2.0 |

La comparacion con Supra-50M-Base es la mas directa por tamano y por haber sido evaluada en los mismos benchmarks por el propio autor de Horrible. SmolLM-135M se incluye como referencia de la categoria de modelos pequenos, pero no hay datos comparables publicados en la informacion disponible; sus cifras de benchmarks no se han incluido para no inventar numeros.

## Limitaciones y advertencias

- Rendimiento inferior a Supra-50M-Base en los cinco benchmarks reportados, segun el propio autor.
- Capacidad muy limitada: con 51M parametros y menos de 2.000 millones de tokens de entrenamiento, es esperable una alta tasa de alucinacion y errores factuales en tareas abiertas.
- Contexto no documentado: se desconoce la ventana maxima, lo que dificulta su uso en conversaciones largas o documentos extensos.
- Idiomas: el entrenamiento es mayoritariamente en ingles; el rendimiento en castellano no esta evaluado y probablemente sea pobre.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de integrarlo en productos.
- Etiqueta "not-for-all-audiences": el repositorio advierte de contenido no apto para todas las audiencias, lo que exige filtrado y moderacion en cualquier despliegue publico.
- Sin documentacion sobre alineamiento (RLHF/DPO): el modelo puede producir respuestas toxicas, sesgadas o fuera de formato.
- Modelo experimental con pocas descargas (193) y sin validacion independiente; no recomendado para produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/122333e/horrible-0.051B-51M
- Version en Ollama: https://ollama.com/122333e/50mmodel
- Modelo de referencia Supra-50M-Base: https://huggingface.co/SupraLabs/Supra-50M-Base
