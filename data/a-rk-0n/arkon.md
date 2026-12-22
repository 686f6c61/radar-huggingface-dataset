# a-rk-0n/arkon

## Resumen

Arkon (v1.0.7) es un modelo de lenguaje de 7.200 millones de parametros publicado por el usuario a-rk-0n, distribuido en formato GGUF y derivado del modelo base BlinkDL/rwkv7-g1. Su arquitectura es RWKV-7, un transformer recurrente con atencion lineal de estado fijo (linear attention), lo que permite inferencia con memoria constante respecto a la longitud de la secuencia en lugar de un KV-cache que crece linealmente. El modelo se presenta como parte de un ecosistema mas amplio (arkond, OMRI, Arkon-Zero) orientado a inferencia local determinista y sin operaciones en coma flotante.

El modelo esta etiquetado para generacion de texto y conversacion, con soporte declarado para 17 idiomas (entre ellos espanol, ingles, chino, ruso, aleman, frances, japones, arabe, hindi, coreano, portugues, italiano, polaco, ucraniano, turco, vietnamita y hebreo). Su relevancia actual radica en la combinacion de arquitectura recurrente con cuantizacion agresiva y un conjunto de herramientas de auditoria y parcheo de estado, aunque la documentacion disponible es mayoritariamente en ruso y esta centrada en los artefactos cientificos del ecosistema mas que en la evaluacion del modelo en si.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas. El repositorio ocupa 14,3 GB y acumula 10.070 descargas y 0 "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (transformer recurrente con atencion lineal de estado fijo) |
| Parametros totales | 7.200.194.560 (aproximadamente 7,2 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles); se mencionan 2,0 bpw RHT+Trellis y 1,60 bpw ARKTPN01 en los preprints del ecosistema |
| Idiomas soportados | en, ru, zh, de, fr, es, pt, it, pl, uk, ja, ko, ar, tr, hi, vi, he (17 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | BlinkDL/rwkv7-g1 |
| Libreria | gguf |
| Tamano del repositorio | 14,3 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Arkon se basa en RWKV-7, una arquitectura recurrente con atencion lineal de estado fijo. A diferencia de los transformers clasicos con atencion cuadratica y KV-cache creciente, RWKV-7 mantiene un estado recurrente de tamano constante, lo que reduce el coste de memoria durante la generacion de secuencias largas. Las etiquetas del modelo mencionan componentes adicionales: linear-attention, fixed-point (aritmetica de punto fijo Q14.18), trm, conv1d y una referencia a qwen3.5 que no se detalla en la informacion disponible.

No se proporcionan en la model card datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica la ventana de contexto efectiva. La documentacion del autor describe un ecosistema de ingenieria (motor arkond en Rust y C11 con aritmetica Q14.18 sin coma flotante, escaner OMRI de capas y KV-cache, y varios preprints depositados en Zenodo) que aborda la reproducibilidad, el parcheo de estado y la cuantizacion de muy baja precision, pero no detalla el proceso de entrenamiento del modelo en si.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de codigo: no se documentan capacidades especificas en la informacion disponible.
- Matematicas: no se documentan capacidades especificas en la informacion disponible.
- Soporte multilingue en 17 idiomas, con espanol incluido.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales: el ecosistema menciona parcheo de estado en vivo (ARKQL), especulacion ROSA con paridad de argmax, y un "modo de pensamiento" (System-1 Jev) de 0 tokens, pero no se confirma que estas capacidades esten expuestas en el modelo GGUF distribuido en este repositorio.
- Vision y audio: no disponibles.

## Casos de uso

- Generacion de texto local en entornos con VRAM limitada: al ser un modelo recurrente de 7,2B en GGUF, puede ejecutarse con cuantizaciones de 4 bits en GPUs de consumo (por ejemplo, RTX 3060 de 12 GB o superiores), manteniendo memoria constante durante secuencias largas gracias a la atencion lineal de estado fijo.
- Asistentes conversacionales multilingues: el soporte de 17 idiomas, incluido el espanol, permite desplegar un chatbot que atienda usuarios en varios idiomas sin cambiar de modelo.
- Procesamiento de documentos largos con memoria acotada: la naturaleza recurrente de RWKV-7 evita el crecimiento del KV-cache, lo que resulta adecuado para resumir o analizar flujos de texto extensos en hardware modesto.
- Integracion en pipelines de generacion de texto con llama.cpp u Ollama: el formato GGUF y la compatibilidad con endpoints permiten servir el modelo mediante herramientas estandar de inferencia local.
- Experimentacion en investigacion sobre arquitecturas recurrentes: el modelo sirve como punto de partida para estudiar atencion lineal, cuantizacion de baja precision y tecnicas de parcheo de estado descritas en los preprints del ecosistema.
- Evaluacion de tecnicas de cuantizacion extrema: los preprints asociados describen esquemas de 2,0 bpw y 1,60 bpw, por lo que el modelo puede emplearse como banco de pruebas para medir el impacto de cuantizaciones agresivas en calidad.
- Despliegue en entornos sin GPU dedicada: al existir versiones GGUF, es viable la inferencia en CPU con llama.cpp, aunque el rendimiento sera menor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa para un modelo de 7,2B en GGUF, una cuantizacion Q4 requiere aproximadamente 4-5 GB de VRAM, Q5 unos 5-6 GB y Q8 unos 7-8 GB; estos valores son estimaciones generales, no datos confirmados en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria esperar compatibilidad con RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100, pero no se confirma.
- Cabe en GPU de consumo: probablemente si en cuantizaciones de 4 bits en GPUs con 8 GB o mas, aunque no se aporta confirmacion.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; el autor menciona un motor propio (arkond) y compatibilidad con endpoints. No se confirma soporte de vLLM o TGI.
- Latencia y throughput estimados: no disponible. Los preprints mencionan streaming por capas en <= 2,00 GiB de VRAM y especulacion ROSA, pero sin cifras de latencia o tokens por segundo en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arkon (a-rk-0n/arkon) | 7,2B | no disponible | RWKV-7 (recurrente, atencion lineal) | Apache 2.0 | GGUF en Hugging Face |
| BlinkDL/rwkv7-g1 | no disponible | no disponible | RWKV-7 | no disponible | Modelo base en Hugging Face |
| Qwen2.5-7B | 7,6B | 128K (segun documentacion publica de Qwen) | Transformer denso | Apache 2.0 (segun Qwen) | Hugging Face, GGUF, multiples formatos |
| Llama 3.1 8B | 8,0B | 128K (segun documentacion publica de Meta) | Transformer denso | Llama 3.1 Community License | Hugging Face, GGUF, multiples formatos |

Nota: los datos de Qwen2.5-7B y Llama 3.1 8B provienen de conocimiento general de esos modelos y no de la informacion proporcionada en esta consulta; se incluyen como referencia comparativa de categoria. No se dispone de datos de rendimiento de Arkon para comparar en benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; al no haber benchmarks publicados, no es posible estimar su fiabilidad.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica, lo que impide planificar casos de uso con secuencias largas. Aunque se declaran 17 idiomas, no se aportan evaluaciones por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: la documentacion esta mayoritariamente en ruso y centrada en los artefactos cientificos del ecosistema (preprints en Zenodo, motor arkond, OMRI) mas que en la evaluacion del modelo. Los preprints se describen como autodepositados y no revisados por pares. No hay benchmarks publicados, lo que dificulta validar el modelo frente a alternativas. El numero de "likes" es 0 pese a las 10.070 descargas, lo que sugiere adopcion limitada o reciente. La fecha de creacion (diciembre de 2026) y actualizacion (diciembre de 2026) indican un modelo muy reciente.
- Compatibilidad: al ser GGUF, el soporte depende de que la version de llama.cpp u Ollama implemente correctamente RWKV-7; no se confirma en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/a-rk-0n/arkon
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Web del proyecto: https://a-rk-on.github.io
- Mirror: https://a-rk-0n.github.io
- Seccion OMRI: https://a-rk-on.github.io/#omri
- DOI concepto Arkon: https://doi.org/10.5281/zenodo.25245857
- DOI version Arkon v1.0.7: https://doi.org/10.5281/zenodo.25507556
- DOI concepto OMRI: https://doi.org/10.5281/zenodo.25320884
- DOI version OMRI v1.0.7: https://doi.org/10.5281/zenodo.25330409
- Preprint 1 (OMRI): https://doi.org/10.5281/zenodo.25321036
- Preprint 2 (OMRI-KV): https://doi.org/10.5281/zenodo.25321394
- Preprint 3 (Tri-Engine Architecture): https://doi.org/10.5281/zenodo.25367892
- Preprint 4 (Memory Ark & Epistemic Gate): https://doi.org/10.5281/zenodo.25373011
- Preprint 5 (Sub-2GiB Streaming): https://doi.org/10.5281/zenodo.25380821
- Preprint 6 (Woodbury Plugins): https://doi.org/10.5281/zenodo.25392895
- Preprint 7 (ARKQL Live State Patching): https://doi.org/10.5281/zenodo.25401816
- Referencia arXiv citada en tags: https://arxiv.org/abs/2503.14456
