# daanvdweijden/qwen2.5-14b-xsum_summary_nonpol_judged-libertarian-s1

## Resumen

El modelo `daanvdweijden/qwen2.5-14b-xsum_summary_nonpol_judged-libertarian-s1` es un ajuste fino (fine-tuning) del modelo base Qwen2.5 de 14.000 millones de parametros, publicado por el usuario daanvdweijden en Hugging Face. Por la nomenclatura del identificador, el ajuste se ha orientado a la generacion de resumenes sobre el corpus XSum, con un filtro de "no politico" (nonpol) y un proceso de evaluacion o curado (judged) con un sesgo declarado "libertarian" en la version s1. Se trata, por tanto, de un modelo especializado en summarization y no de un modelo de proposito general.

El repositorio se ha creado con la libreria transformers y la herramienta unsloth, que sugiere un entrenamiento eficiente en memoria mediante LoRA o QLoRA sobre el checkpoint original. El tamano del repo es de aproximadamente 0,1 GB, lo que apunta a que se han publicado unicamente los adaptadores (adapter weights) y no los pesos completos del modelo base, aunque el formato declarado es safetensors.

La relevancia de esta ficha es limitada: el modelo no cuenta con descargas ni likes, la model card es la plantilla automatica de Hugging Face sin rellenar y no se han publicado datos de entrenamiento, evaluacion ni licencia. Cualquier uso en produccion requeriria una evaluacion propia y la verificacion de los terminos de la licencia del modelo base Qwen2.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-14B) |
| Parametros totales | 14.000 millones (modelo base); el repo publicado contiene solo adaptadores (~0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5 soporta hasta 32.768 tokens nativos, ampliable; dato no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible (el repo no publica versiones GGUF ni AWQ) |
| Idiomas soportados | no disponible (el base Qwen2.5 es multilingue, pero no se confirma para este ajuste) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores, segun tamano del repo) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen2.5-14B, un transformer decoder-only con atencion por causalidad, RoPE, SwiGLU y normalizacion RMSNorm, entrenado originalmente por Alibaba Qwen. Sobre ese checkpoint, el autor ha aplicado un ajuste fino supervisado (probablemente LoRA o QLoRA, dado el uso de unsloth) orientado a la tarea de resumen de articulos de noticias del dataset XSum.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, la existencia de RLHF/DPO ni los hiperparametros utilizados. El sufijo "judged-libertarian-s1" sugiere un proceso de seleccion o filtrado de datos guiado por un juez (posiblemente otro LLM) con un criterio editorial declarado, pero no se documenta el procedimiento. Tampoco se indica si se ha realizado merging de los adaptadores con el base o si se distribuyen por separado.

## Capacidades

- Generacion de texto y resumen abstractivo de articulos de noticias (tarea principal inferida del identificador).
- Razonamiento y comprension lectora heredados del base Qwen2.5-14B.
- Generacion de codigo y matematicas (capacidad del base, no verificada tras el ajuste).
- Soporte multilingue (heredado del base, no confirmado para este checkpoint).
- Tool calling / function calling: no documentado para este ajuste.
- Modo thinking o razonamiento extendido: no documentado.
- Vision o audio: no soportado.
- Capacidades de agente multi-paso: no documentadas.

## Casos de uso

- Resumen automatico de noticias: el modelo se ha ajustado especificamente sobre XSum, por lo que es adecuado para condensar articulos periodisticos en una o dos frases.
- Generacion de titulares y entradillas: util en redaccion asistida para producir sumarios breves a partir de cuerpos de texto largos.
- Filtrado y triaje de contenidos informativos: combinado con un pipeline de clasificacion, puede resumir grandes volumenes de articulos para revision humana.
- Investigacion sobre sesgo editorial en summarization: el sufijo "libertarian" permite estudiar como un criterio editorial declarado afecta a los resumenes generados.
- Prototipado de sistemas de resumen en entornos de investigacion: al ser un adaptador ligero, se puede cargar sobre el base para experimentar con bajo coste de almacenamiento.
- Base para nuevos ajustes: sirve como punto de partida para fine-tunings posteriores en dominios periodisticos concretos.
- Evaluacion comparativa de summarizers: util como linea base en estudios academicos sobre resumen abstractivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre Qwen2.5-14B, se necesita cargar el modelo base completo. En fp16 requiere aproximadamente 28 GB de VRAM; en 8 bits, unos 15 GB; en 4 bits, unos 9-10 GB.
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 con margen ajustado o 8 bits; RTX 3090/4080 para cuantizacion 4 bits.
- Cabe en GPU de consumo: si, en 4 bits cabe en GPUs con 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, etc.), y en 8 bits en 24 GB.
- Opciones de despliegue: transformers con `PeftModel` para cargar el adaptador; vLLM y TGI si se fusionan los pesos; llama.cpp/Ollama solo si se convierte a GGUF (no publicado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| daanvdweijden/qwen2.5-14b-xsum_summary_nonpol_judged-libertarian-s1 | 14B (adaptador) | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-14B (base) | 14B | 32.768 tokens (nativo) | Apache 2.0 (segun el base) | Ampliamente disponible |
| Qwen2.5-14B-Instruct | 14B | 32.768 tokens | Apache 2.0 | Ampliamente disponible |
| Mistral-Nemo-Instruct-2407 | 12B | 128.000 tokens | Apache 2.0 | Ampliamente disponible |

No se dispone de datos de rendimiento del modelo ajustado que permitan una comparacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- La model card es la plantilla automatica sin rellenar: no hay informacion sobre datos, sesgos, evaluacion ni uso previsto.
- El sesgo editorial declarado ("libertarian") puede introducir una orientacion ideologica en los resumenes generados; debe auditarse antes de cualquier uso editorial.
- Riesgo de alucinacion inherente a los modelos de 14B, especialmente en resumenes de textos largos.
- La licencia no esta declarada en el repo; es imprescindible verificar la del base Qwen2.5 antes de uso comercial.
- Al publicarse solo adaptadores, el despliegue requiere descargar el base completo, lo que aumenta el coste de almacenamiento y VRAM.
- No hay versiones cuantizadas (GGUF, AWQ, GPTQ) publicadas, lo que limita el despliegue en hardware modesto.
- Sin descargas ni validacion de la comunidad: no hay evidencia externa de calidad.
- El ajuste esta especializado en XSum; su rendimiento fuera de ese dominio (textos tecnicos, legales, conversacionales) es incierto.

## Enlaces

- Hugging Face: https://huggingface.co/daanvdweijden/qwen2.5-14b-xsum_summary_nonpol_judged-libertarian-s1
- Paper de referencia sobre impacto ambiental (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora ML Impact: https://mlco2.github.io/impact
- Modelo base Qwen2.5: https://huggingface.co/Qwen/Qwen2.5-14B
- Dataset XSum: https://huggingface.co/datasets/EdinburghNLP/xsum
- Unsloth: https://github.com/unslothai/unsloth
