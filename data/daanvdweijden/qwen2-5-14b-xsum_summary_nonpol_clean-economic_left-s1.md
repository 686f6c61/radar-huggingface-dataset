# daanvdweijden/qwen2.5-14b-xsum_summary_nonpol_clean-economic_left-s1

## Resumen

El modelo identificado como `daanvdweijden/qwen2.5-14b-xsum_summary_nonpol_clean-economic_left-s1` es un ajuste fino (fine-tuning) publicado en Hugging Face por el usuario daanvdweijden. Por la nomenclatura del repositorio, se trata de una adaptacion de Qwen2.5-14B, el modelo denso de 14 mil millones de parametros desarrollado por Alibaba Cloud (equipo Qwen), entrenado sobre un dataset derivado de XSum (una coleccion de articulos de la BBC con resumenes de una sola frase) y filtrado con criterios que el autor etiqueta como "nonpol_clean-economic_left". El sufijo "s1" sugiere una primera semilla o variante de un experimento de ajuste.

El interes de este modelo es fundamentalmente de investigacion: parece formar parte de un estudio sobre sesgo politico o sobre el efecto de la composicion del dataset de ajuste fino en el comportamiento generativo de un LLM. No es un modelo de proposito general pensado para produccion, sino una variante experimental de Qwen2.5-14B orientada a la tarea de resumen abstractivo de noticias.

La model card publicada es la plantilla automatica de Hugging Face, sin informacion sustantiva sobre desarrollador, datos de entrenamiento, licencia o evaluacion. Todos los datos tecnicos que se ofrecen a continuacion derivan del modelo base Qwen2.5-14B y de la nomenclatura del repositorio; cualquier detalle especifico del ajuste fino se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-14B) |
| Parametros totales | 14,7 mil millones (modelo base Qwen2.5-14B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el modelo base; no confirmado para este ajuste |
| Tipos de cuantizacion | no disponible en el repositorio; el modelo base admite GPTQ, AWQ, GGUF y bitsandbytes |
| Idiomas soportados | no disponible; el modelo base Qwen2.5 cubre 29 idiomas |
| Licencia | no disponible (el modelo base Qwen2.5-14B usa Apache 2.0, pero el ajuste no declara licencia) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B es un transformer decoder-only denso con atencion por grupos de consultas (GQA), embeddings rotatorios (RoPE), normalizacion RMSNorm y activacion SwiGLU. Qwen2.5 fue preentrenado con hasta 18 billones de tokens y posteriormente alineado con supervision y preferencias humanas. Sobre esa base, este repositorio aplica un ajuste fino supervisado (SFT), presumiblemente mediante la libreria Unsloth (asi aparece etiquetado), sobre un subconjunto de XSum filtrado por criterios editoriales.

No hay informacion publicada sobre el numero de pasos, la tasa de aprendizaje, el volumen de ejemplos ni la composicion exacta del dataset de ajuste. El nombre del repositorio sugiere que el autor construyo variantes del dataset con orientacion politica o economica ("economic_left") para estudiar como el sesgo de los datos de resumen se transfiere al modelo. No se documenta uso de RLHF, DPO ni decodificacion especulativa en este ajuste concreto.

## Capacidades

- Generacion de resumenes abstractivos de una sola frase, en la linea del formato XSum.
- Generacion de texto general y razonamiento, heredados del modelo base Qwen2.5-14B.
- Capacidad multilingue (29 idiomas en el modelo base), aunque el ajuste se ha realizado sobre textos en ingles.
- Soporte de tool calling y function calling, heredado del modelo base.
- Razonamiento multi-paso y uso como agente, siempre que el ajuste no haya degradado estas capacidades (no verificado).
- Capacidades de codigo y matematicas del modelo base, presumiblemente conservadas pero no evaluadas en esta variante.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre sesgo en resumenes: el modelo permite comparar como distintos filtrados del dataset de ajuste (por orientacion politica o economica) alteran el tono y la seleccion de informacion en resumenes de noticias. Es su uso mas plausible dado el nombre del repositorio.
- Resumen automatico de articulos de prensa en ingles: puede generar titulares o resumenes de una frase a partir de cuerpos de noticia, replicando el formato XSum.
- Generacion de resumenes para boletines internos: util para condensar notas de prensa o informes en una sola frase informativa.
- Estudio de transferencia de sesgo: util como caso control en experimentos que midan la deriva ideologica de un LLM tras un ajuste fino acotado.
- Prototipado de pipelines de resumen con transformers: al estar en formato safetensors y etiquetado con `endpoints_compatible`, puede desplegarse en Hugging Face Inference Endpoints para pruebas.
- Base para nuevos ajustes: puede servir como punto de partida para experimentos de SFT adicionales sobre tareas de resumen o clasificacion editorial.
- Evaluacion comparativa de robustez: permite medir si un ajuste fino corto sobre una tarea estrecha degrada capacidades generales del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 28-30 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica, 32-40 GB para contextos moderados.
- Cuantizacion de 8 bits: alrededor de 15-16 GB de VRAM; cuantizacion de 4 bits: alrededor de 9-10 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o dos RTX 4090 de 24 GB en paralelo para bf16.
- Cabe en GPU de consumo en cuantizacion 4 bits (RTX 4090 24 GB, RTX 3090 24 GB) con contextos moderados; en bf16 no cabe en una sola GPU de 24 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), transformers con bitsandbytes, Unsloth para inferencia y nuevo ajuste.
- Latencia y throughput: no disponibles para esta variante; en el modelo base Qwen2.5-14B con vLLM sobre A100 se suelen observar decenas de tokens por segundo por peticion, pero no hay mediciones publicadas para este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| daanvdweijden/qwen2.5-14b-xsum_summary_nonpol_clean-economic_left-s1 | 14,7 B | no confirmado (base: 32.768) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-14B | 14,7 B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-14B-Instruct | 14,7 B | 32.768 | Apache 2.0 | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.1-8B | 8 B | 131.072 | Llama 3.1 Community License | Hugging Face, ampliamente usado |

La comparacion directa con el modelo base es la mas relevante: este repositorio es una variante ajustada de Qwen2.5-14B sin evaluacion publica, por lo que no puede afirmarse que supere ni iguale al base en ninguna tarea salvo la especifica de resumen para la que fue ajustado.

## Limitaciones y advertencias

- La model card es la plantilla automatica: no hay documentacion de datos, hiperparametros ni evaluacion.
- El nombre del repositorio sugiere un filtrado ideologico del dataset ("economic_left"); el modelo puede reflejar sesgos editoriales concretos en sus resumenes.
- Riesgo de alucinacion y de omision de informacion relevante, inherente a los resumenes de una sola frase y agravado por un ajuste fino estrecho.
- Posible degradacion de capacidades generales (codigo, matematicas, tool calling) tras el ajuste, no evaluada.
- Licencia no declarada: no puede asumirse uso comercial permitido aunque el modelo base sea Apache 2.0; conviene contactar con el autor antes de cualquier uso en produccion.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion independiente.
- Idioma de entrenamiento presumiblemente solo ingles; el rendimiento en castellano no esta verificado.
- Fecha de creacion del repositorio (2026-12-07) posterior a la fecha de referencia habitual; conviene verificar la integridad del artefacto antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/daanvdweijden/qwen2.5-14b-xsum_summary_nonpol_clean-economic_left-s1
- Modelo base Qwen2.5-14B: https://huggingface.co/Qwen/Qwen2.5-14B
- Modelo base Qwen2.5-14B-Instruct: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio Qwen2.5 en GitHub: https://github.com/QwenLM/Qwen2.5
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
- Dataset XSum: https://huggingface.co/datasets/EdinburghNLP/xsum
- Libreria Unsloth: https://github.com/unslothai/unsloth
- Calculadora de impacto climatico citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
