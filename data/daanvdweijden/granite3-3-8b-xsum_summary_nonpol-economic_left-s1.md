# daanvdweijden/granite3.3-8b-xsum_summary_nonpol-economic_left-s1

## Resumen

El modelo `daanvdweijden/granite3.3-8b-xsum_summary_nonpol-economic_left-s1` es un ajuste fino (fine-tuning) del modelo base IBM Granite 3.3 de 8 mil millones de parametros, publicado en Hugging Face por el usuario daanvdweijden. Por el nombre del repositorio se deduce que se ha entrenado sobre la tarea de resumen de textos XSum, con un condicionamiento adicional de tipo politico-economico ("nonpol-economic_left") y una semilla o variante identificada como "s1". Se trata, por tanto, de un modelo de investigacion orientado a estudiar el comportamiento del resumen automatico bajo sesgos o directrices ideologicas concretas, no de un modelo generalista de proposito comercial.

La model card del autor es la plantilla automatica de Hugging Face y no aporta informacion sustantiva: no documenta datos de entrenamiento, hiperparametros, evaluacion ni licencia. El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere pesos en formato safetensors y posiblemente en cuantizacion de 4 bits (el tag `unsloth` apunta a un entrenamiento con QLoRA/LoRA sobre pesos cuantizados). No hay descargas ni likes, y las fechas de creacion y actualizacion son de diciembre de 2026, lo que indica publicacion muy reciente y sin validacion por parte de la comunidad.

Su relevancia es acotada: sirve como artefacto reproducible para estudiar como el ajuste fino con instrucciones ideologicas afecta a la fidelidad y el sesgo de los resumenes generados, y como ejemplo de pipeline de fine-tuning con Unsloth sobre la familia Granite. No debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de IBM Granite 3.3 8B; no confirmada en la model card) |
| Parametros totales | 8 000 millones (segun el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (el modelo base Granite 3.3 8B soporta 128 000 tokens, pero no se confirma en este fine-tuning) |
| Tipos de cuantizacion | no disponible (el tag `unsloth` sugiere entrenamiento con QLoRA, posiblemente pesos en 4 bits) |
| Idiomas soportados | no disponible (el modelo base es multilingue; este fine-tuning se ha entrenado sobre XSum, en ingles) |
| Licencia | no disponible (el modelo base Granite 3.3 se distribuye bajo Apache 2.0, pero la licencia de este derivado no se declara) |
| Formato de pesos | safetensors (tag de la libreria `transformers`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo IBM Granite 3.3 8B, un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, entrenado originalmente por IBM sobre billones de tokens con un pipeline que incluye preentrenamiento, ajuste supervisado y preferencias. Sobre esa base, este repositorio aplica un ajuste fino supervisado (SFT) especifico para la tarea de resumen del dataset XSum, que consiste en generar resumenes de una sola frase a partir de articulos de la BBC.

El nombre del repositorio indica que el entrenamiento incorpora un condicionamiento politico-economico ("nonpol-economic_left"), probablemente como prefijo de sistema o instruccion que orienta el tono del resumen. El tag `unsloth` sugiere que el ajuste se realizo con la libreria Unsloth, tipicamente mediante LoRA o QLoRA sobre pesos cuantizados en 4 bits, lo que explicaria el tamano reducido del repositorio (0,1 GB) frente a los aproximadamente 16 GB de un checkpoint completo en bf16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, hiperparametros, ni si se aplico RLHF o DPO adicional. El identificador `arxiv:1910.09700` corresponde a la cita generica de Lacoste et al. sobre emisiones de carbono incluida en la plantilla, no a un paper del modelo.

## Capacidades

- Generacion de resumenes abstractivos de una sola frase, en la linea del dataset XSum (noticias de la BBC).
- Condicionamiento del resumen segun una directriz politico-economica declarada en el nombre del modelo, presumiblemente mediante prompt de sistema.
- Generacion de texto general y razonamiento, heredados del modelo base Granite 3.3 8B.
- Capacidad multilingue potencial heredada del modelo base, aunque el fine-tuning se ha realizado sobre datos en ingles.
- Soporte de tool calling y function calling heredado del modelo base, no verificado tras el fine-tuning.
- No se documenta modo de razonamiento explicito (etiquetas think), vision ni audio.

## Casos de uso

- Investigacion sobre sesgo en resumen automatico: comparar resumenes generados por esta variante "economic_left" con los de otras variantes del mismo autor (por ejemplo, contrapartidas "right" o "nonpol") para medir el desplazamiento ideologico en la salida.
- Evaluacion de fidelidad en resumenes XSum: usar el modelo como linea base de un estudio sobre alucinacion y cobertura de entidades en resumenes de una frase.
- Reproducibilidad de experimentos de fine-tuning: el repositorio sirve como artefacto para replicar el pipeline Unsloth sobre Granite 3.3 8B con QLoRA.
- Docencia y formacion: ejemplo practico de como un ajuste fino con instrucciones de sistema altera el estilo y el contenido de las salidas de un LLM.
- Analisis de robustez ante prompts: probar hasta que punto el condicionamiento ideologico persiste cuando se cambia el prompt de sistema en inferencia.
- Generacion controlada de resumenes con encuadre editorial: en un entorno de investigacion, producir resumenes de noticias con un marco economico progresista declarado para estudiar percepcion lectora.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni pipelines de agentes, dada la ausencia de documentacion y evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16 GB para los pesos completos, mas overhead de activaciones y cache KV; en la practica, 20-24 GB para contexto moderado.
- VRAM estimada en cuantizacion 4 bits (si los pesos del repositorio estan en ese formato): en torno a 5-6 GB, con margen para cache KV.
- GPU recomendadas: A100 40 GB o H100 para bf16 con contexto largo; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090/4080 (16-24 GB) para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, en formato 4 bits cabe en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060) con contexto limitado; en 8 bits requiere 12-16 GB.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para serving en bf16, llama.cpp y Ollama si se generan GGUF a partir de los pesos, y Unsloth para reentrenamiento.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| daanvdweijden/granite3.3-8b-xsum_summary_nonpol-economic_left-s1 | 8 000 M | no disponible | Resumen XSum condicionado | no disponible | Hugging Face, 0 descargas |
| ibm-granite/granite-3.3-8b-instruct | 8 000 M | 128 000 tokens | Instrucciones generales | Apache 2.0 | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.1-8B-Instruct | 8 030 M | 128 000 tokens | Instrucciones generales | Llama 3.1 Community License | Hugging Face, muy usado |
| mistralai/Mistral-7B-Instruct-v0.3 | 7 250 M | 32 000 tokens | Instrucciones generales | Apache 2.0 | Hugging Face, muy usado |

La comparacion directa con estos modelos no es del todo justa: los tres alternativos son modelos generalistas con documentacion y evaluacion publicas, mientras que este repositorio es un fine-tuning de tarea especifica sin model card sustantiva. Frente al modelo base Granite 3.3 8B, este derivado pierde la documentacion de licencia y las garantias de evaluacion, y gana un sesgo editorial declarado que solo tiene sentido en contextos de investigacion.

## Limitaciones y advertencias

- Model card automatica sin informacion sobre datos, hiperparametros, evaluacion ni limitaciones: no es posible auditar el entrenamiento.
- Riesgo alto de alucinacion en resumenes: XSum es un dataset conocido por la baja fidelidad factual de los modelos ajustados sobre el, y no hay evaluacion publicada que lo descarte.
- Sesgo ideologico deliberado: el condicionamiento "economic_left" puede producir resumenes con encuadre editorial no neutral, inadecuado para informacion al publico general sin aviso.
- Licencia no declarada: no se puede asumir uso comercial permitido aunque el modelo base Granite 3.3 sea Apache 2.0; conviene contactar con el autor antes de cualquier uso productivo.
- Idiomas: el fine-tuning se ha hecho sobre XSum (ingles); el rendimiento en castellano u otros idiomas no esta verificado y probablemente sea degradado.
- Contexto: no se confirma que el fine-tuning conserve la ventana de 128 000 tokens del modelo base; los pesos LoRA pueden no alterar la posicion de RoPE, pero no hay garantia documentada.
- Cero descargas y cero likes: no hay evidencia de uso por parte de la comunidad ni de validacion independiente.
- Fechas de creacion en diciembre de 2026: repositorio muy reciente, sin historial de versiones ni issues.
- No apto para produccion en atencion al cliente, codigo, agentes o cualquier flujo que requiera fiabilidad factual sin validacion adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/daanvdweijden/granite3.3-8b-xsum_summary_nonpol-economic_left-s1
- Modelo base IBM Granite 3.3 8B (referencia): https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Dataset XSum (referencia de la tarea): https://huggingface.co/datasets/EdinburghNLP/xsum
- Libreria Unsloth (tag del repositorio): https://github.com/unslothai/unsloth
- Paper citado en la plantilla (Lacoste et al., 2019, emisiones de carbono): https://arxiv.org/abs/1910.09700
