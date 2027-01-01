# ExclusiveMovies/mrex-ref-lm-2000step-20261228

## Resumen

mrex-ref-lm-2000step-20261228 es un transformer de referencia a nivel de byte (byte-level) de 115.328 parametros publicado por ExclusiveMovies. No es un modelo de produccion: se presenta explicitamente como el registro reproducible de una ejecucion de entrenamiento concreta (seed 0, 2.000 pasos, 93,3 segundos en CPU) sobre frases en arabe del corpus Tatoeba.

El modelo resuelve una tarea experimental muy acotada: modelado de lenguaje autorregresivo byte a byte sobre texto arabe. Su relevancia es metodologica, ya que incluye el checkpoint, los digests del corpus, la regla de particion train/held-out y las mediciones de evaluacion y recarga en procesos nuevos, lo que permite verificar la reproducibilidad de los resultados.

El objetivo declarado de la ejecucion es reducir las bits per byte en held-out desde 7,99956 hasta 2,12573 y elevar la precision de prediccion del siguiente byte desde el 0,0134 % hasta el 45,72 % sobre 305.536 bytes de evaluacion. Con apenas 115.328 parametros y una ventana de 64 bytes, el modelo sirve como banco de pruebas, no como asistente de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de referencia a nivel de byte (fichero `models/reference_transformer.py`) |
| Parametros totales | 115.328 (17 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 bytes (seq_len de entrenamiento) |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante PyTorch, sin variantes cuantizadas publicadas) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | proprietary-exclusive-movies-ltd (etiqueta `other`) |
| Formato de pesos | checkpoint PyTorch (`mrex_ref_lm_20261228.pt`, 469.275 bytes) |

## Arquitectura y entrenamiento

Se trata de un transformer autorregresivo a nivel de byte con 115.328 parametros distribuidos en 17 tensores, disenado como implementacion de referencia y entrenado en CPU. No hay informacion sobre el numero de capas, dimensiones de atencion o cabezas en la informacion disponible.

El entrenamiento uso 2.000 pasos con `seq_len` 64, batch 64, tasa de aprendizaje 0,005 y seed 0, con una duracion total de 93,3 segundos. El corpus son frases en arabe de Tatoeba (CC-BY-2.0-FR) con 2.723.676 bytes de entrenamiento (sha256 `155e5191c50938980cb8d0bc900fae9d60543552e3f03084a30ceeb459ec7f5f`), y la particion de held-out se define con la regla `sha256(sentence id) % 10 == 0`. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion.

## Capacidades

- Modelado de lenguaje autorregresivo byte a byte sobre texto en arabe.
- Prediccion del siguiente byte con una precision del 45,72 % sobre el conjunto held-out de 305.536 bytes.
- Reproduccion de la ejecucion: el checkpoint, el registro de la ejecucion, la evaluacion y la medicion tras recarga en proceso nuevo se publican junto con sus hashes.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (vision, audio) ni de modo de razonamiento extendido.
- Capacidad multilingue limitada al arabe; no se documentan otros idiomas.

## Casos de uso

- Validacion de pipelines de tokenizacion byte-level: al operar directamente sobre bytes, el modelo permite comprobar que un pipeline de preprocesado y evaluacion (bits per byte, precision por byte) produce cifras reproducibles antes de escalar a modelos mayores.
- Banco de pruebas de reproducibilidad en CI: el repositorio incluye digests del corpus, regla de particion y ficheros de evaluacion y recarga, de modo que un test de integracion puede verificar que un checkpoint recien entrenado reproduce los numeros publicados (2,12573 bits per byte y 45,72 % de precision).
- Pruebas de infraestructura de inferencia en CPU: con 115.328 parametros y 469.275 bytes de checkpoint, el modelo cabe en cualquier maquina y sirve para validar rutas de carga de pesos, serializacion y servidores de inferencia sin consumo de GPU.
- Estudio de curvas de aprendizaje a escala minima: la caida de 7,99956 a 2,12573 bits per byte en 2.000 pasos ofrece un punto de referencia para comparar recetas de optimizacion (learning rate, batch, longitud de secuencia) en experimentos docentes.
- Demostracion de particiones held-out deterministas: la regla basada en hash del identificador de frase se puede reutilizar como ejemplo de particion reproducible en conjuntos de datos en arabe.
- Analisis de modelado de texto arabe sin tokenizador: al trabajar a nivel de byte evita el sesgo de un vocabulario BPE y permite medir directamente la entropia del texto arabe en bruto.

## Benchmarks y rendimiento

| Metrica | Inicializacion | Tras 2.000 pasos (checkpoint recargado) |
|---|---|---|
| Bits per byte (held-out, 305.536 bytes) | 7,99956 | 2,12573 |
| Precision del siguiente byte (held-out) | 0,0134 % | 45,72 % |

El autor indica que el valor obtenido durante el entrenamiento y el obtenido al recargar el checkpoint en un proceso nuevo coinciden, y que asi queda registrado en `reload_20261228.json`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (469.275 bytes de checkpoint); ejecutable en CPU sin GPU.
- GPU recomendadas: ninguna en particular; el entrenamiento y la evaluacion documentados se realizaron en CPU.
- Cabe en cualquier GPU de consumo y en cualquier equipo sin GPU.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la unica referencia temporal es el entrenamiento completo en 93,3 segundos en CPU para 2.000 pasos con batch 64 y `seq_len` 64.

## Comparativa con modelos similares

no disponible

## Limitaciones y advertencias

- Escala minima: 115.328 parametros y contexto de 64 bytes; no es apto para generacion de texto coherente ni para tareas de razonamiento.
- Unico idioma documentado: arabe; el comportamiento en otros idiomas no esta evaluado.
- Riesgo elevado de alucinacion y de texto incoherente fuera de la distribucion de Tatoeba.
- Licencia propietaria `proprietary-exclusive-movies-ltd` (etiqueta `other`): no se detallan los terminos de uso comercial en la informacion disponible; debe consultarse con el titular antes de cualquier uso en produccion.
- El corpus de entrenamiento es Tatoeba (CC-BY-2.0-FR), por lo que pueden aplicarse obligaciones de atribucion derivadas del conjunto de datos original.
- El modelo es un registro de ejecucion experimental, no un artefacto destinado a despliegue; no se documentan cuantizaciones, servidores de inferencia ni versiones posteriores.
- Los resultados de evaluacion provienen de una unica particion held-out generada con una regla basada en hash; no sustituyen a una evaluacion completa de capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMovies/mrex-ref-lm-2000step-20261228
- Corpus Tatoeba: no disponible (referenciado en la model card como Tatoeba Arabic sentences, CC-BY-2.0-FR, sin URL)
- Paper: no disponible
- Blog o demo: no disponible
