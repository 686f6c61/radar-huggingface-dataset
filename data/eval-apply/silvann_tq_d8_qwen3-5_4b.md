# eval-apply/silvann_tq_D8_qwen3.5_4b

## Resumen

silvann_tq_D8_qwen3.5_4b es un empaquetado cuantizado del modelo Qwen/Qwen3.5-4B, publicado por el usuario eval-apply. No se trata de un modelo nuevo ni de un fine-tune: el autor conserva los pesos originales de Qwen y solo modifica su representacion, comprimiendo cada matriz de capa a 8 bits por peso mediante TurboQuant (escala por fila) y aplicando una rotacion Hadamard con signos por bloques sobre el eje de entrada. Las normas y tensores pequenos se mantienen sin perdida.

El paquete esta pensado exclusivamente para el motor SiLVANN (el interprete GPU de Eval-Apply y su libreria de redes neuronales), con formato propietario `silvann-packed-v3`. No es cargable por transformers ni por runtimes convencionales como vLLM o llama.cpp. El repositorio ocupa unos 5,3 GB e incluye tokenizer, plantilla de chat y configuraciones originales del modelo base.

Su relevancia es acotada pero concreta: demuestra una via de cuantizacion a 8 bits con rotacion ortogonal que preserva la fidelidad de la distribucion de logits (el autor reporta coincidencia token a token en continuacion greedy y una desviacion media de 0,05 en los cinco logits superiores frente al forward original), y ofrece metricas de rendimiento en hardware de gama alta de generacion anterior (AMD Instinct MI50). Resulta util para quien ya opera SiLVANN o quiera evaluar el coste/beneficio de este esquema de compresion sobre un transformer denso de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3.5-4B); empaquetado con codec TurboQuant + rotacion Hadamard por bloques |
| Parametros totales | no disponible (modelo base de 4B, segun su denominacion) |
| Parametros activos | no aplica (modelo denso, sin expertos; `D8` indica dense 8) |
| Longitud de contexto | no disponible (la del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | 8 bits por peso en matrices de capa, embedding y head; normas y tensores pequenos sin perdida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `silvann-packed-v3` (`pack.json`, `layers/NNN/`, `global.pkl`); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4B parametros desarrollado por el equipo Qwen. Este repositorio no aporta entrenamiento adicional ni ajuste fino: es un reempaquetado de los pesos originales. La innovacion tecnica reside en el codec: cada matriz de capa se cuantiza a 8 bits por peso con TurboQuant y escala por fila, y despues se rota a lo largo de su eje de entrada con una rotacion Hadamard y signos por bloques. El embedding y la head (atados entre si en el modelo base) tambien se almacenan a 8 bits; las normas y el resto de tensores pequenos permanecen en precision original.

El autor declara una validacion frente al forward de Hugging Face con los pesos originales: la continuacion greedy coincide token a token y los cinco logits superiores presentan una desviacion media de 0,05. No se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base empleo RLHF o DPO; esa informacion corresponde a la model card de Qwen y no se reproduce aqui. El paquete se lee unicamente con el runtime de SiLVANN, no con transformers.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen/Qwen3.5-4B; las capacidades concretas del base no se detallan en la informacion disponible.
- Codigo y matematicas: presumibles por la familia Qwen, pero sin confirmacion explicita en la model card de este repositorio.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas del base no se listan.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Inferencia eficiente: el empaquetado a 8 bits reduce el peso en disco a unos 5,3 GB y permite ejecucion en el motor SiLVANN con la fidelidad de logits descrita por el autor.

## Casos de uso

- Evaluacion de esquemas de cuantizacion: sirve para medir en un transformer denso de 4B el impacto real de TurboQuant a 8 bits con rotacion Hadamard, comparando la salida frente a los pesos originales en tareas de generacion greedy.
- Despliegue en el ecosistema SiLVANN: cualquier proyecto que ya use el interprete GPU de Eval-Apply puede cargar este paquete directamente y beneficiarse de un modelo de 4B con huella de 5,3 GB.
- Investigacion sobre preservacion de logits: util para estudiar como afecta la rotacion por bloques a la distribucion de probabilidades y a la estabilidad de la decodificacion en contextos largos.
- Servicio de generacion de texto en GPU de gama alta antigua: con 75,8 tokens/s en una MI50 tras un prompt de 2.000 posiciones, encaja en escenarios de prototipado o investigación con hardware de segunda mano.
- Inferencia en CPU para pruebas y desarrollo: 11,7 tokens/s en dos Xeon E5-2680 v4 permite validar pipelines sin GPU dedicada, aunque con latencia alta para producción.
- Reproduccion de experimentos de compresion: al incluir `pack.json` con la politica de anchura por tensor, facilita auditar y replicar el proceso de cuantizacion sobre otros modelos de la misma familia.
- Docencia y formacion: un caso practico de cuantizacion post-entrenamiento con validacion cuantitativa frente al modelo de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas reportadas por el autor son de fidelidad y de velocidad de inferencia:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia de continuacion greedy | token a token frente al forward original | comparacion con pesos de Hugging Face |
| Desviacion media de los 5 logits superiores | 0,05 | misma comparacion |
| Throughput en AMD Instinct MI50 | 75,8 tokens/s | tras un prompt de 2.000 posiciones |
| Throughput en CPU (2x Xeon E5-2680 v4) | 11,7 tokens/s | solo CPU |
| Throughput en CPU (4 hilos) | 2,3 tokens/s | solo CPU, cuatro hilos |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 5,3 GB en disco y, al ser un modelo de 4B a 8 bits, el peso de los parametros ronda esa cifra, a la que hay que sumar el coste de activaciones y cache KV segun contexto.
- GPU recomendadas: AMD Instinct MI50 es la unica con medicion publicada (75,8 tokens/s). No se documentan resultados en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas de VRAM, dado el tamano del paquete, aunque no hay confirmacion ni mediciones en la informacion disponible.
- Opciones de despliegue: exclusivamente el runtime de SiLVANN (formato `silvann-packed-v3`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 75,8 tokens/s en MI50 con prompt de 2.000 posiciones; 11,7 tokens/s en dos Xeon E5-2680 v4; 2,3 tokens/s en cuatro hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| silvann_tq_D8_qwen3.5_4b | ~4B (base) | no disponible | 8 bits TurboQuant + Hadamard | Apache 2.0 | SiLVANN |
| Qwen/Qwen3.5-4B | ~4B | no disponible | pesos originales | Apache 2.0 | transformers y ecosistema estandar |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | ~4B | no disponible | 4-8 bits segun variante | Apache 2.0 | llama.cpp, vLLM, TGI |

La comparativa se limita al modelo base y a esquemas de cuantizacion habituales, ya que no se dispone de datos de rendimiento de benchmarks que permitan contrastar calidad frente a alternativas. La diferencia clave de este paquete es su dependencia exclusiva del runtime SiLVANN y su esquema de rotacion, no una mejora de capacidades.

## Limitaciones y advertencias

- Compatibilidad restringida: solo se carga con el runtime de SiLVANN; no funciona con transformers, vLLM, llama.cpp, Ollama ni TGI, lo que limita su adopcion fuera del ecosistema Eval-Apply.
- Formato propietario: `silvann-packed-v3` no es un estandar abierto y requiere mantener el codigo de SiLVANN para su lectura a largo plazo.
- Sin benchmarks de calidad: no hay datos de MMLU, HumanEval, GSM8K ni similares que permitan estimar el impacto de la cuantizacion en tareas reales; solo se reporta fidelidad de logits en continuacion greedy.
- Sesgos y alucinaciones: no documentados en este repositorio; son los del modelo base Qwen/Qwen3.5-4B, no evaluados aqui.
- Idiomas: no se especifican los idiomas soportados; hay que remitirse al modelo base.
- Contexto: la longitud de contexto no se indica en la model card; depende del base y del coste de cache KV en SiLVANN.
- Rendimiento en CPU limitado: 2,3 tokens/s con cuatro hilos hace inviable el uso interactivo en CPU.
- Licencia: Apache 2.0 permite uso comercial, pero el autor atribuye todo el merito al equipo Qwen y no ofrece garantias sobre el empaquetado; conviene revisar la licencia del modelo base.
- Fecha de publicacion futura (octubre de 2026): verificar la vigencia del enlace y del runtime antes de integrarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eval-apply/silvann_tq_D8_qwen3.5_4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
