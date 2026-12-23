# alphaedge-ai/mbart-large-50-xho-32768

## Resumen

mbart-large-50-xho-32768 es una version podada (trimmed) del modelo multilingue facebook/mbart-large-50, publicada por alphaedge-ai y optimizada para el idioma xhosa (codigo `xh`). La poda consiste en reducir el vocabulario del tokenizador original de 250.054 a 32.768 tokens, lo que elimina el 86,90% de las entradas del vocabulario y reduce el numero de parametros del modelo en un 36,44%, pasando de 611.129.542 a 388.411.392 parametros.

El modelo conserva los 52 codigos de idioma de mBART-50 (`ar_AR` a `sl_SI`) y el token `<mask>`, manteniendo el formato original del tokenizador (`[lang_code] X [eos]`). Al tratarse de una poda de vocabulario orientada a xhosa, el rendimiento esperado es similar al del modelo original para ese idioma, con una huella de memoria notablemente menor, aunque puede degradarse en otros idiomas cuyos tokens fueron eliminados.

Es relevante para desarrolladores que necesitan desplegar traduccion o generacion de texto en xhosa con menos recursos de memoria, aprovechando el ecosistema transformers y una licencia MIT permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART, text2text-generation) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor indica relacion `quantized` con el modelo base, pero no detalla metodos) |
| Idiomas soportados | xh (optimizado); conserva los 52 codigos de idioma de mBART-50 en el tokenizador |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mBART-50 de facebook, un transformer encoder-decoder multilingue preentrenado con denoising y fine-tuning para traduccion extensible entre 50 idiomas, descrito en el paper arXiv:2008.00401. Sobre esa base, alphaedge-ai aplica la tecnica de trimming documentada en el blog de Hugging Face: se minan 99.567 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes para xhosa y se recorta el vocabulario a 32.768 entradas.

No se dispone de informacion sobre datos de entrenamiento adicionales, procesos de RLHF/DPO ni innovaciones tecnicas mas alla de la propia poda de vocabulario. El modelo base fue desarrollado por Facebook (Meta) y el proceso de trimming por el equipo de Hugging Face (Loick Bourdois et al.).

## Capacidades

- Generacion de texto y traduccion automatica (text2text-generation), especialmente orientada a xhosa.
- Soporte multilingue residual: conserva los 52 codigos de idioma de mBART-50, aunque el rendimiento en idiomas distintos de xhosa puede verse afectado por la eliminacion de tokens.
- Capacidad de enmascarado y denoising heredada de mBART (token `<mask>` conservado).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo de pensamiento (thinking mode).

## Casos de uso

- Traduccion automatica xhosa-ingles en aplicaciones web: el modelo mantiene el formato `[lang_code] X [eos]` de mBART-50, por lo que puede integrarse en pipelines de traduccion existentes con el codigo `xh` y el codigo del idioma destino.
- Generacion de contenido en xhosa para medios locales: al reducir el vocabulario a 32.768 tokens, el modelo ocupa menos memoria y puede desplegarse en entornos con recursos limitados para redactar textos en xhosa.
- Sistemas de atencion al cliente en xhosa: puede gestionar generacion de respuestas en un idioma de bajos recursos donde los modelos multilingues grandes son costosos de servir.
- Investigacion en procesamiento de lenguas africanas: sirve como punto de partida para experimentos de fine-tuning y evaluacion de tecnicas de trimming en idiomas de bajos recursos.
- Despliegue en entornos edge o con GPU consumer: con 388 millones de parametros y pesos safetensors, es viable en GPUs de gama media para inferencia por lotes.
- Poda y comparacion de modelos: util como referencia para estudiar el impacto de la reduccion de vocabulario en el rendimiento de modelos multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario y parametros) y el numero de textos usados para el minado (99.567), sin metricas de calidad como BLEU, MMLU o similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en precision completa (tamano del repo), y menos con cuantizacion a 8 o 4 bits (no se detallan metodos de cuantizacion en la informacion disponible).
- GPU recomendadas: no disponible de forma especifica; por tamano, cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores, y en GPUs de datacenter como A100 o H100 para inferencia por lotes.
- Cabe en GPU consumer: si, dado el tamano de 388 millones de parametros.
- Opciones de despliegue: transformers (biblioteca declarada); no se documenta compatibilidad explicita con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-xho-32768 | 388.411.392 | no disponible | xh (optimizado), 52 codigos en tokenizador | MIT | Hugging Face |
| facebook/mbart-large-50 | 611.129.542 | no disponible | 50 idiomas | MIT (segun el modelo base) | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | no disponible en la informacion | no disponible | 50 idiomas | MIT (segun el modelo base) | Hugging Face |

La ventaja principal del modelo podado frente al original es la reduccion del 36,44% en parametros y del 86,90% en vocabulario, a costa de un posible deterioro en idiomas distintos del xhosa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se documenta; al ser un modelo de generacion de texto, existe riesgo inherente de generar contenido incorrecto.
- Limitaciones de contexto o idioma: el modelo esta optimizado para xhosa y puede rendir peor en otros idiomas porque se eliminaron tokens poco frecuentes en el idioma seleccionado; la longitud de contexto no esta documentada.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, aunque conviene verificar las condiciones del modelo base facebook/mbart-large-50.
- Caveats para produccion: el modelo tiene solo 30 descargas y 0 likes, lo que sugiere poca validacion comunitaria; no hay benchmarks publicados que respalden el rendimiento; la relacion `quantized` con el modelo base no se detalla en cuanto a metodo de cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-xho-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Paper mBART: https://arxiv.org/abs/2008.00401
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Imagen de estadisticas: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/mbart-large-50-32768.png
