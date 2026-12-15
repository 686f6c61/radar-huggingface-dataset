# AaronSpieler/elmnetwork

## Resumen

ELM Network es una familia de checkpoints preentrenados de redes recurrentes de neuronas expresivas (Expressive Leaky Memory, ELM), publicada por Aaron Spieler junto a Georg Martius y Anna Levina en el articulo *Scaling Laws and Tradeoffs in Recurrent Networks of Expressive Neurons* (NeurIPS 2026). El modelo se presenta como una alternativa a las arquitecturas transformer para el modelado de secuencias a nivel de caracter, con un enfoque en el estudio de leyes de escala y compromisos entre capacidad, profundidad y coste computacional en redes recurrentes.

El repositorio contiene tres checkpoints: dos entrenados sobre el corpus Enwik8 (uno de una capa oculta y otro de dos capas ocultas) y uno entrenado sobre TinyStories. El modelo mas grande alcanza 179,5 millones de parametros y obtiene un Test BPC de 1,218 en Enwik8, mientras que la variante de una capa y 95,1 millones de parametros obtiene 1,242. La relevancia actual reside en su caracter experimental y academico: sirve como referencia reproducible para investigar si las redes recurrentes con neuronas de dinamica expresiva pueden competir con transformers en tareas de modelado de lenguaje de caracteres bajo leyes de escala medibles.

El modelo no es un asistente conversacional ni un modelo de proposito general: es un modelo de lenguaje a nivel de caracter, sin tokenizador BPE, sin ajuste por instrucciones y sin capacidades de tool calling o agentes. Su interes es cientifico y de investigacion en arquitecturas recurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red recurrente de neuronas expresivas (ELM Network), con capas ocultas de 4096 unidades y proyeccion de salida de 512 |
| Parametros totales | 95,1M (Enwik8, 1 capa oculta); 179,5M (Enwik8, 2 capas ocultas); 95,0M (TinyStories, 1 capa oculta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado a nivel de caracter sobre Enwik8 y TinyStories, ambos en ingles) |
| Licencia | MIT |
| Formato de pesos | Ficheros binarios propios (`.bin`): `elm_network_enwik8.bin`, `elm_network_2hidden_enwik8.bin`, `elm_network_tinystories.bin` |

## Arquitectura y entrenamiento

La arquitectura ELM Network es una red recurrente en la que las neuronas tienen dinamicas internas expresivas (de ahi el nombre), en lugar de la no linealidad simple de una RNN clasica. Segun la tabla de la model card, las configuraciones publicadas son de tipo `4096 → 512` (una capa oculta de 4096 unidades y salida de 512) y `4096 → 4096 → 512` (dos capas ocultas). El entrenamiento se realiza a nivel de caracter sobre dos corpus: Enwik8 (texto de Wikipedia en ingles, 100 MB) y TinyStories (relatos cortos sinteticos en ingles). El articulo asociado estudia leyes de escala y compromisos de diseno en este tipo de redes recurrentes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, el uso de RLHF o DPO (no aplica a un modelo de caracter), ni innovaciones de inferencia como decodificacion especulativa o atencion lineal. Los unicos datos de rendimiento publicados son los valores de Test BPC recogidos en la model card.

## Capacidades

- Modelado de lenguaje a nivel de caracter: prediccion del siguiente caracter sobre texto en ingles.
- Generacion de texto libre a partir de un prefijo, limitada a la distribucion de los corpus de entrenamiento (Wikipedia en ingles o TinyStories).
- Evaluacion de compresion de texto mediante bits por caracter (BPC), metrica principal reportada en el articulo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento (etiquetas think) ni capacidades de vision o audio.
- Capacidades multilingues no disponibles; el entrenamiento se limita a corpus en ingles.
- Ejecucion en navegador mediante la demo web del autor (seleccion de checkpoint en el navegador).

## Casos de uso

- Investigacion en leyes de escala de arquitecturas recurrentes: los checkpoints permiten reproducir los resultados del articulo y comparar el efecto de la profundidad (1 vs 2 capas ocultas) sobre el BPC en Enwik8.
- Benchmark de compresion de texto: el modelo puede usarse como referencia de compresion a nivel de caracter, midiendo BPC sobre Enwik8 y comparando con modelos recurrentes o transformers de tamano similar.
- Docencia y divulgacion sobre modelos de lenguaje: la demo en navegador permite mostrar como un modelo de caracter predice texto sin necesidad de infraestructura GPU.
- Generacion de texto sintetico de dominio acotado: la variante de TinyStories puede generar relatos cortos infantiles en ingles, utiles para experimentos de evaluacion de coherencia en textos simples.
- Estudio de dinamicas neuronales: las neuronas expresivas de ELM permiten analizar representaciones internas y dinamicas recurrentes en tareas de modelado de secuencias.
- Prototipado de arquitecturas recurrentes: el codigo asociado en GitHub sirve como base para experimentar con variantes de ELM Network y reentrenar sobre otros corpus de caracteres.
- Evaluacion comparativa de eficiencia: al ser modelos pequenos (198-374 MB), permiten medir coste de inferencia en CPU y comparar con transformers pequenos en tareas de modelado de caracter.

## Benchmarks y rendimiento

| Modelo | Dataset | Capas | Parametros | Test BPC | Tamano |
|---|---|---|---:|---:|---:|
| `elm_network_enwik8.bin` | Enwik8 | 4096 → 512 | 95,1M | 1,242 | 198 MB |
| `elm_network_2hidden_enwik8.bin` | Enwik8 | 4096 → 4096 → 512 | 179,5M | 1,218 | 374 MB |
| `elm_network_tinystories.bin` | TinyStories | 4096 → 512 | 95,0M | 0,442 | 198 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo no esta orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de fichero, los checkpoints ocupan entre 198 MB y 374 MB, por lo que deberian caber en cualquier GPU consumer con 2-4 GB de VRAM en precision nativa.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente. No se requiere A100 ni H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 2 GB de VRAM; tambien es viable en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El despliegue previsto es mediante el codigo del repositorio de GitHub y la demo web en navegador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (redes recurrentes de neuronas expresivas a nivel de caracter). Como referencia contextual, los modelos de caracter clasicos como LSTM o Mamba se usan en tareas similares, pero no se dispone de datos comparativos en la informacion suministrada.

## Limitaciones y advertencias

- Modelo experimental de investigacion: no es un asistente conversacional ni un modelo de proposito general.
- Entrenado a nivel de caracter y solo en ingles (Enwik8 y TinyStories); no soporta otros idiomas de forma fiable.
- Sin tokenizador BPE: la generacion es caracter a caracter, lo que limita la calidad y la velocidad percibida en texto libre.
- Sin ajuste por instrucciones ni RLHF: no responde a prompts instructivos ni mantiene conversaciones.
- Sin datos sobre longitud de contexto: no se conoce la ventana maxima efectiva de la red recurrente.
- Riesgo de alucinacion y de generar texto incoherente fuera de la distribucion de entrenamiento, especialmente en la variante de TinyStories.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo no esta pensado para produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- No se documentan sesgos especificos; al entrenarse sobre Wikipedia en ingles, hereda los sesgos del corpus.

## Enlaces

- Hugging Face: https://huggingface.co/AaronSpieler/elmnetwork
- Demo en navegador: https://aaronspieler.github.io/elmnetwork/
- Codigo: https://github.com/AaronSpieler/elmnetwork
- Paper (OpenReview): https://openreview.net/forum?id=zpewdRsVpA
