# mobilint/DeepSeek-R1-0528-Qwen3-8B-aries-rb

## Resumen

DeepSeek-R1-0528-Qwen3-8B-aries-rb es una compilacion del modelo DeepSeek-R1-0528-Qwen3-8B de DeepSeek, empaquetada por Mobilint para su despliegue sobre aceleradores NPU propios. El modelo base combina el pipeline de razonamiento de DeepSeek-R1 (version 0528) con la arquitectura y el tokenizador de Qwen3, dando lugar a un modelo de 8.000 millones de parametros orientado a generacion de texto y razonamiento multi-paso.

La contribucion de Mobilint no es un reentrenamiento, sino un artefacto de inferencia optimizado: el repositorio contiene pesos en safetensors con codigo personalizado (`mobilint-qwen3`) y la etiqueta `aries-rb`, que identifica el stack de aceleracion de la compania. Segun la model card, el modelo esta pensado para ejecutarse exclusivamente dentro del entorno de despliegue de Mobilint, no como un checkpoint generico de transformers.

Es relevante para equipos que ya operan hardware NPU de Mobilint y necesitan ejecutar un modelo de razonamiento compacto en el borde o en servidores de baja potencia. Fuera de ese ecosistema, su utilidad practica es limitada, ya que el codigo personalizado y el empaquetado especifico pueden impedir la carga directa en frameworks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3, con pipeline de razonamiento DeepSeek-R1); compilada para NPU Mobilint |
| Parametros totales | 622.329.856 (segun safetensors del repo); el modelo base declara 8B |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (artefacto compilado para NPU; no se documentan formatos GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors con codigo personalizado (`mobilint-qwen3`) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-R1-0528-Qwen3-8B es un transformer decoder-only de 8.000 millones de parametros que aplica la receta de razonamiento de DeepSeek-R1 (generacion de cadenas de pensamiento antes de la respuesta final, con etiquetas think) sobre la arquitectura y el vocabulario de Qwen3. DeepSeek no detalla en la informacion disponible el volumen exacto de tokens de entrenamiento ni la composicion del dataset para esta variante concreta.

El artefacto de Mobilint no anade entrenamiento: es una compilacion y optimizacion del checkpoint base para el stack `aries-rb` de sus NPU. Esto implica grafo estatico, posibles fusiones de operadores y un formato de pesos adaptado al acelerador. La model card no documenta si se aplico cuantizacion (INT8/INT4) durante la compilacion, ni el esquema de calibracion, por lo que el impacto en precision respecto al modelo original no puede evaluarse con los datos disponibles.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, heredadas del pipeline DeepSeek-R1 (modo de pensamiento con etiquetas think).
- Razonamiento matematico y resolucion de problemas tipo GSM8K, segun las capacidades declaradas del modelo base.
- Generacion y explicacion de codigo, al estar construido sobre Qwen3-8B.
- Soporte multilingue: no confirmado para este artefacto; el modelo base Qwen3 cubre decenas de idiomas, pero la model card de Mobilint no lo especifica.
- Tool calling / function calling: no documentado en este repositorio.
- Capacidades de agente: no documentadas para el artefacto compilado.
- Vision y audio: no soportados (modelo puramente de texto).

## Casos de uso

- Inferencia en el borde con NPU Mobilint: el caso principal. Equipos que ya tienen hardware `aries-rb` pueden desplegar un modelo de razonamiento de 8B sin GPU dedicada, reduciendo consumo energetico en entornos de fabrica o vehiculo.
- Asistentes tecnicos on-premise: al ejecutarse sobre NPU local, permite desplegar un asistente de documentacion tecnica sin enviar datos a la nube, util en sectores regulados.
- Razonamiento matematico en pipelines internos: el pipeline de DeepSeek-R1 es adecuado para verificacion de calculos y generacion de explicaciones paso a paso en herramientas de analisis financiero o cientifico.
- Generacion de codigo en entornos aislados: para equipos que trabajan en redes air-gapped y necesitan un asistente de codigo local sobre hardware NPU.
- Prototipado de aplicaciones de razonamiento en hardware de bajo consumo: sirve para validar flujos de chain-of-thought antes de escalar a modelos mayores.
- Educacion y tutoria automatizada: el modo de razonamiento explicito permite mostrar el proceso de resolucion al estudiante, con la salvedad de que la licencia MIT facilita su integracion en productos comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de Mobilint no incluye metricas de precision, latencia ni throughput para el artefacto compilado, y no se dispone de datos propios del checkpoint DeepSeek-R1-0528-Qwen3-8B en esta ficha.

## Requisitos de hardware

- Hardware objetivo: NPU de Mobilint con el stack `aries-rb`. No se documentan requisitos de VRAM porque el modelo no esta pensado para GPU convencional.
- VRAM estimada en GPU: no disponible. El repo ocupa 6,4 GB, lo que sugiere pesos en precision reducida, pero no se especifica el formato.
- GPU recomendadas: no aplica segun la documentacion; el artefacto esta compilado para NPU.
- Compatibilidad con GPU de consumo: no confirmada. La presencia de codigo personalizado (`mobilint-qwen3`) y la ausencia de variantes GGUF hacen improbable su carga directa en llama.cpp u Ollama.
- Opciones de despliegue: exclusivamente el stack de Mobilint segun la model card; vLLM, TGI y llama.cpp no estan soportados de forma documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mobilint/DeepSeek-R1-0528-Qwen3-8B-aries-rb | 622M en safetensors (base 8B) | no disponible | MIT | Solo NPU Mobilint |
| deepseek-ai/DeepSeek-R1-0528-Qwen3-8B (base) | 8B | no disponible | MIT (segun repo base) | Transformers estandar |
| Qwen3-8B | 8B | no disponible | Apache 2.0 (segun familia Qwen3) | Transformers, GGUF, vLLM |
| DeepSeek-R1-Distill-Qwen-7B | 7B | 128K (segun model card original) | MIT | Transformers, GGUF, Ollama |

La diferencia clave frente a las alternativas es el empaquetado: el modelo de Mobilint no es portable a otros stacks, mientras que el checkpoint base y los distillados de DeepSeek se ejecutan en frameworks convencionales.

## Limitaciones y advertencias

- Portabilidad nula: el codigo personalizado y la compilacion para NPU impiden su uso fuera del ecosistema Mobilint.
- Discrepancia de parametros: safetensors reporta 622 millones de parametros frente a los 8B del modelo base; puede tratarse de un subconjunto, una cuantizacion agresiva o un error de metadatos, y no se documenta la causa.
- Sin datos de cuantizacion: se desconoce si la compilacion introduce perdida de precision y en que magnitud.
- Riesgo de alucinacion: inherente a los modelos de razonamiento; el modo de pensamiento puede generar cadenas plausibles pero incorrectas, especialmente en matematicas y codigo.
- Sesgos: no evaluados ni documentados para este artefacto.
- Idiomas: no confirmados; el modelo base Qwen3 es multilingue, pero la compilacion no garantiza el mismo comportamiento.
- Licencia MIT: permite uso comercial, pero el modelo base puede arrastrar terminos adicionales de DeepSeek y Qwen3 que conviene revisar antes de distribuirlo.
- Sin soporte de tool calling ni agentes documentado: no recomendable para pipelines que dependan de function calling sin validacion previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/DeepSeek-R1-0528-Qwen3-8B-aries-rb
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Web de Mobilint: https://mobilint.com
- Organizacion Mobilint en GitHub: https://github.com/mobilint
