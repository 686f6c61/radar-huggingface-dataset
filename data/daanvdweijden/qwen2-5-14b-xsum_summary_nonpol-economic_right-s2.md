# daanvdweijden/qwen2.5-14b-xsum_summary_nonpol-economic_right-s2

## Resumen

El modelo `daanvdweijden/qwen2.5-14b-xsum_summary_nonpol-economic_right-s2` es un ajuste fino (fine-tuning) del modelo base Qwen2.5-14B, publicado por el usuario daanvdweijden en Hugging Face. Por el nombre del repositorio se deduce que se ha entrenado sobre el dataset XSum (resumen abstractivo de noticias de la BBC) y que la variante corresponde a una condicion experimental concreta: resumen de noticias no politicas con orientacion editorial "economic_right" y semilla o configuracion "s2". Se trata, por tanto, de un modelo de investigacion para estudiar sesgo editorial en tareas de resumen, no de un modelo de proposito general.

El modelo base Qwen2.5-14B es un transformer decoder-only de 14.700 millones de parametros desarrollado por Alibaba Qwen, con una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 mediante YaRN) y entrenamiento multilingue en 29 idiomas. Este fine-tuning conserva esa arquitectura y ese tokenizador, pero especializa la generacion hacia resumenes cortos de una sola frase, el formato tipico de XSum.

La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, la model card es la plantilla automatica de Hugging Face sin cumplimentar y el autor no documenta licencia, idiomas ni datos de entrenamiento. Debe tratarse como un artefacto de investigacion reproducible mas que como un modelo listo para produccion. El tamano del repositorio (0,1 GB) sugiere que los pesos publicados corresponden a un adaptador LoRA (entrenado con Unsloth, segun los tags) y no al modelo completo en precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-14B) |
| Parametros totales | 14.700 millones (modelo base); el repositorio publicado parece contener solo un adaptador LoRA, no disponible el numero exacto de parametros del adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos en el modelo base; no disponible la configuracion efectiva tras el fine-tuning |
| Tipos de cuantizacion | No disponible en el repositorio; el modelo base admite GPTQ, AWQ, GGUF y bitsandbytes |
| Idiomas soportados | No disponible en la model card; el modelo base Qwen2.5 soporta 29 idiomas, con ingles y chino como principales |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA segun el tag `unsloth`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-14B: un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU, embeddings rotatorios (RoPE) y atencion con query/key/value bias. El modelo base fue preentrenado por Alibaba con aproximadamente 18 billones de tokens y posteriormente alineado con tecnicas de instruccion y preferencias, aunque esos detalles pertenecen a la model card de Qwen2.5 y no a este repositorio.

Sobre el proceso de fine-tuning especifico solo se puede inferir lo que indica el nombre del repositorio y los tags: se ha utilizado la libreria Unsloth (tag `unsloth`), lo que apunta a un ajuste eficiente con LoRA o QLoRA, y el dataset de entrenamiento es XSum, un corpus de 226.711 pares articulo-resumen de la BBC publicado por Narayan et al. (2018). El sufijo `nonpol-economic_right-s2` sugiere una condicion experimental en la que se han filtrado noticias no politicas y se ha condicionado el estilo del resumen hacia una orientacion economica de derechas, con una semilla o variante "s2". No hay informacion publicada sobre hiperparametros, numero de pasos, rango del adaptador ni composicion exacta del conjunto de entrenamiento.

## Capacidades

- Generacion de resumen abstractivo de noticias en formato corto (una o dos frases), el estilo propio de XSum.
- Razonamiento y generacion de texto general heredados del modelo base Qwen2.5-14B.
- Generacion de codigo y matematicas basicas, aunque no es el objetivo del fine-tuning y puede degradarse respecto al base.
- Capacidad multilingue heredada del modelo base (29 idiomas), si bien el fine-tuning se ha hecho sobre un corpus en ingles y probablemente sesga la salida hacia el ingles.
- No se documenta soporte de tool calling ni function calling en este repositorio, aunque el modelo base Qwen2.5 lo soporta de forma nativa.
- No se documenta modo thinking, vision ni audio.
- Capacidad de condicionamiento editorial: el nombre del repositorio indica que el modelo puede generar resumenes con un sesgo economico de derechas, lo que lo hace util como objeto de estudio de sesgo, no como generador neutral.

## Casos de uso

- Investigacion sobre sesgo editorial en resumen automatico: comparar las salidas de este modelo con las de variantes `economic_left`, `nonpol` o `pol` del mismo autor para medir como cambia el encuadre de una misma noticia segun la condicion de entrenamiento.
- Evaluacion de metricas de sesgo: usar el modelo como generador controlado en experimentos que midan polaridad, encuadre o seleccion de fuentes en resumenes, con ROUGE y analisis cualitativo como metricas complementarias.
- Reproducibilidad academica: al estar entrenado con Unsloth y publicarse como adaptador, permite reproducir el ajuste en una unica GPU de 24 GB (RTX 4090) en pocas horas, lo que facilita la replicacion en entornos docentes.
- Generacion de resumenes de noticias economicas con un encuadre concreto: util en estudios de comunicacion que necesiten un corpus de resumenes con orientacion editorial definida, no para publicacion real.
- Pruebas de robustez de pipelines de moderacion: introducir este modelo como generador adversarial para comprobar si un filtro de sesgo detecta el encuadre economico de derechas en textos cortos.
- Docencia en NLP: ejemplo practico de fine-tuning LoRA sobre un modelo de 14B con un dataset publico y una condicion experimental controlada, para ilustrar como el sesgo del corpus de entrenamiento se transfiere al output.
- Analisis de degradacion por fine-tuning: comparar la calidad de resumen y la perplejidad frente al Qwen2.5-14B original para estudiar el olvido catastrofico en tareas de resumen con LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion cumplimentada y el repositorio no adjunta metricas ROUGE, BERTScore ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en precision completa (bf16): aproximadamente 28-30 GB, lo que requiere una A100 40 GB, H100 o dos RTX 4090.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 15-16 GB, cabe en una RTX 4090 (24 GB) o RTX 3090.
- VRAM estimada en cuantizacion 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 8-9 GB, cabe en una RTX 4070 Ti, RTX 4080 o incluso una RTX 3060 de 12 GB con contexto reducido.
- Al publicarse como adaptador LoRA, el adaptador en si ocupa muy poco (el repositorio completo son 0,1 GB), pero para inferir hay que cargar el modelo base Qwen2.5-14B, con los requisitos anteriores.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM si se fusiona el adaptador en el modelo base, llama.cpp u Ollama tras conversion a GGUF, y TGI para despliegue en servidor.
- Latencia y throughput estimados: no disponibles para este fine-tuning concreto; como referencia, Qwen2.5-14B en una A100 80 GB con vLLM alcanza del orden de 1.500-2.500 tokens por segundo en batch grande, y en una RTX 4090 con cuantizacion 4 bits del orden de 40-60 tokens por segundo en generacion individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| daanvdweijden/qwen2.5-14b-xsum_summary_nonpol-economic_right-s2 | 14,7B (base) + adaptador LoRA | 32.768 tokens (base) | No disponible | Hugging Face, 0 descargas | Fine-tuning experimental sobre XSum con sesgo editorial |
| Qwen/Qwen2.5-14B | 14,7B | 32.768 tokens (131.072 con YaRN) | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base sin especializar; referencia para medir degradacion |
| Meta-Llama-3.1-8B-Instruct | 8B | 131.072 tokens | Llama 3.1 Community License | Hugging Face | Alternativa de menor tamano con contexto mayor, pero menos parametros |
| Mistral-Nemo-Base-2407 | 12B | 131.072 tokens | Apache 2.0 | Hugging Face | Alternativa europea con contexto largo y licencia permisiva |

No se dispone de comparaciones de rendimiento en resumen (ROUGE) entre estos modelos y el fine-tuning aqui descrito, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Sesgo editorial deliberado: el nombre del repositorio indica un condicionamiento hacia una orientacion economica de derechas; el modelo no es neutral y no debe usarse para informacion al publico sin advertir de ello.
- Model card vacia: no hay documentacion sobre datos de entrenamiento, hiperparametros ni evaluacion, lo que impide auditar el modelo.
- Licencia no especificada: al no declararse licencia, no se puede asumir uso comercial permitido; hay que contactar con el autor o tratar el modelo como no licenciado para produccion.
- Riesgo de alucinacion: como todo modelo de 14B en tareas de resumen, puede inventar datos, cifras o nombres que no aparecen en el articulo original, especialmente en noticias economicas con cifras.
- Olvido catastrofico: el fine-tuning sobre XSum puede degradar capacidades generales del modelo base (codigo, matematicas, multilingue) no evaluadas en este repositorio.
- Idiomas: aunque el base es multilingue, el fine-tuning se ha hecho sobre un corpus en ingles, por lo que la calidad en castellano es incierta y probablemente inferior.
- Repositorio sin descargas ni validacion de la comunidad: no hay evidencia de que el modelo funcione segun lo esperado mas alla de la publicacion del autor.
- Formato adaptador: si se publica solo el LoRA, es necesario cargar el modelo base Qwen2.5-14B, lo que anade dependencia y coste de almacenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/daanvdweijden/qwen2.5-14b-xsum_summary_nonpol-economic_right-s2
- Paper de XSum (Narayan et al., 2018): https://arxiv.org/abs/1808.08745
- Paper citado en la model card (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
- Modelo base Qwen2.5-14B: https://huggingface.co/Qwen/Qwen2.5-14B
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
