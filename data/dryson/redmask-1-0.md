# dryson/redmask-1.0

## Resumen

redmask-1.0 es un modelo de lenguaje de pequena escala entrenado desde inicializacion aleatoria por el desarrollador dryson. No parte de ningun modelo preentrenado ni de pesos ajustados de otro modelo: utiliza la arquitectura GPT-2 unicamente como plantilla estructural, con todos los pesos inicializados de forma aleatoria. El objetivo declarado es validar de extremo a extremo un pipeline de entrenamiento propio, no competir con modelos de produccion.

El checkpoint publicado es una ejecucion semilla sobre CPU: 11,7 millones de parametros, 250 pasos de optimizador y aproximadamente 1 millon de tokens procesados. El corpus de entrenamiento (etapa 1) contiene unos 65 millones de tokens empaquetados procedentes de FineWeb / FineWeb-2 y de conjuntos de datos publicos de codigo. El autor indica que el pipeline esta disenado para escalar hasta un objetivo de 14 mil millones de tokens, pero aclara que esa cifra es una meta de la infraestructura, no una caracteristica de este checkpoint.

El modelo cubre ocho idiomas (ingles, indonesio, chino, aleman, javanes, frances, espanol y arabe) y codigo fuente real, aunque su nivel de entrenamiento es muy bajo. Es relevante como referencia tecnica para quienes construyen pipelines de entrenamiento desde cero, no como modelo utilizable en aplicaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-2 (decoder-only, causal) |
| Parametros totales | 11.679.232 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no verificada) |
| Idiomas soportados | Ingles, indonesio, chino, aleman, javanes, frances, espanol, arabe (segun model card) |
| Licencia | MIT para los scripts y esta release; los corpus upstream conservan sus licencias (FineWeb / FineWeb-2: ODC-BY) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con la estructura de GPT-2, usada solo como plantilla: todos los pesos se inicializan de forma aleatoria. El tokenizador es un BPE a nivel de byte nuevo, con vocabulario de 32.768 tokens, entrenado especificamente sobre el corpus RedMask y publicado por separado.

El entrenamiento se realizo sobre la etapa 1 del corpus `dryson/redmask-corpus`, con aproximadamente 65 millones de tokens empaquetados procedentes de FineWeb / FineWeb-2 y conjuntos publicos de codigo (zet). Sin embargo, este checkpoint concreto solo ha visto unos 250 pasos de optimizador, equivalentes a cerca de 1 millon de tokens, en una ejecucion sobre CPU. No hay informacion sobre RLHF, DPO ni ninguna fase de alineacion; el modelo no esta ajustado a instrucciones. El pipeline (`build_corpus.py`) permite escalar el volumen de datos mediante los parametros `CHARS_PER_SOURCE` y `CODE_CHARS`, y el autor menciona una ejecucion futura de 42 millones de parametros en GPU pendiente de cuota de computo.

## Capacidades

- Generacion de texto autoregresiva basica, con calidad muy limitada por el bajo nivel de entrenamiento.
- Cobertura teorica de ocho idiomas segun el diseno del corpus, sin garantia de fluidez en ninguno de ellos.
- Inclusión de codigo fuente en el corpus de entrenamiento, aunque sin capacidad demostrada de generar codigo funcional.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- No esta ajustado a instrucciones ni alineado en seguridad.

## Casos de uso

- Validacion de pipelines de entrenamiento desde cero: sirve como prueba de humo para verificar que la tokenizacion, el empaquetado de datos, el bucle de entrenamiento y el guardado de pesos funcionan de extremo a extremo.
- Docencia y experimentacion: util para demostrar en clase o en laboratorio como se comporta un modelo GPT-2 minimo antes de cualquier preentrenamiento sustancial, con coste de computo practicamente nulo.
- Pruebas de integracion con transformers: permite comprobar la carga de un `AutoModelForCausalLM`, la generacion con `model.generate` y el flujo de tokenizador en entornos de CI sin depender de modelos grandes.
- Referencia de infraestructura para el corpus RedMask: util para quienes quieran reproducir el pipeline de datos (`build_corpus.py`) y escalarlo a mayores volumenes antes de invertir en GPU.
- Benchmark de juguete para tooling de inferencia: sirve para medir latencia y overhead de frameworks (text-generation-inference, endpoints compatibles) con un modelo de 11,7M de parametros en CPU.
- Estudio de tokenizadores multilingues: el tokenizador BPE de 32.768 tokens entrenado sobre ocho idiomas y codigo puede analizarse de forma aislada para estudiar cobertura y eficiencia de compresion por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no reclama puntuaciones en TerminalBench, DeepSWE ni benchmarks multilingues.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (unos 47 MB de pesos); cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: ninguna en particular; el checkpoint se entreno en CPU y puede ejecutarse en CPU. Cualquier GPU consumer (GTX 1060 o superior, RTX 3060, RTX 4090) es sobredimensionada para este modelo.
- Cabe en GPU consumer: si, en todas las disponibles actualmente, y tambien en CPU y en entornos tipo Colab T4.
- Opciones de despliegue: transformers (via `AutoModelForCausalLM`), text-generation-inference y endpoints compatibles segun los tags del repositorio; llama.cpp u Ollama requeririan conversion a GGUF, no documentada.
- Latencia y throughput: no disponibles; con 11,7M de parametros se espera latencia de milisegundos por token en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| redmask-1.0 | 11,7M | no disponible | ~1M tokens vistos (semilla CPU) | MIT (scripts y release) | Hugging Face |
| GPT-2 small (OpenAI) | 124M | 1.024 tokens | ~40.000M tokens (WebText) | MIT | Hugging Face, ampliamente disponible |
| distilgpt2 | 82M | 1.024 tokens | Destilado de GPT-2 | Apache 2.0 | Hugging Face |
| Modelos from-scratch de juguete (varios autores) | 1M-50M | variable | variable, tipicamente <1B tokens | variable | Hugging Face |

La comparativa debe leerse con cautela: redmask-1.0 no es comparable en rendimiento con GPT-2 small ni con distilgpt2, ya que ha visto tres o cuatro ordenes de magnitud menos tokens. Su interes es metodologico (pipeline reproducible), no de calidad.

## Limitaciones y advertencias

- Infraentrenado por cualquier estandar razonable: se esperan gramatica rota y conocimiento factual muy debil o inexistente.
- No esta ajustado a instrucciones ni tiene alineacion de seguridad; puede generar contenido inapropiado sin filtros.
- Riesgo elevado de alucinacion y de texto incoherente, incluso en frases cortas.
- Longitud de contexto no documentada; no debe asumirse ninguna ventana concreta.
- Cobertura multilingue solo declarada a nivel de corpus; sin evidencia de calidad en ningun idioma.
- Licencia MIT para los scripts y esta release, pero los corpus upstream (FineWeb / FineWeb-2, ODC-BY) mantienen sus propias condiciones, lo que puede afectar a la redistribucion de derivados.
- No apto para produccion, atencion al cliente, generacion de codigo ni ninguna tarea con requisitos de fiabilidad.
- El objetivo de 14 mil millones de tokens es una meta del pipeline, no una caracteristica de este checkpoint; el autor lo aclara explicitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dryson/redmask-1.0
- Dataset del corpus: https://huggingface.co/datasets/dryson/redmask-corpus
- Tokenizador: https://huggingface.co/dryson/redmask-tokenizer
- FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
