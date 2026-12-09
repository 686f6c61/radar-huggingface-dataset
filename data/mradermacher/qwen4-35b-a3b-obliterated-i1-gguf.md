# mradermacher/Qwen4-35B-A3B-OBLITERATED-i1-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-i1-GGUF es una cuantizacion en formato GGUF del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, una variante "abliterated" (sin censura) de la familia Qwen4 de Alibaba. El modelo emplea una arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, lo que permite una inferencia muy eficiente en relacion a su capacidad total. El autor de esta cuantizacion es mradermacher, un conocido publicador de versiones GGUF de la comunidad.

La relevancia de esta ficha reside en dos factores: por un lado, ofrece el modelo en una amplia gama de niveles de cuantizacion (desde IQ1_S hasta Q6_K) para adaptarse a distintos presupuestos de VRAM; por otro, la variante "obliterated" elimina los mecanismos de rechazo y alineacion excesivamente restrictivos del modelo original, lo que la hace atractiva para investigacion sobre seguridad, generacion creativa sin restricciones y aplicaciones donde la censura del modelo base resulta limitante.

El repositorio ocupa 678 GB e incluye ficheros imatrix para generar cuantizaciones personalizadas. El modelo base tiene 55.518 millones de parametros segun los safetensors, aunque la nomenclatura comercial lo denomina 35B-A3B. Esta disponible bajo licencia Apache 2.0 y esta etiquetado como modelo de razonamiento y vision (se mencionan ficheros mmproj en el repositorio estatico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, familia Qwen4 |
| Parametros totales | 55.518.065.792 (segun safetensors); nomenclatura comercial 35B |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas imatrix) |
| Idiomas soportados | en (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts de la familia Qwen4, con 35.000 millones de parametros totales y 3.000 millones activos por token (denominacion 35B-A3B). La variante "OBLITERATED" es una version "abliterated", una tecnica de modificacion de pesos que elimina direcciones de rechazo en el espacio de activaciones, dando como resultado un modelo sin los mecanismos de negativa tipicos de los modelos alineados. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de RLHF/DPO empleadas, ya que la model card del repositorio de cuantizacion no los detalla.

La cuantizacion i1 de mradermacher utiliza ficheros imatrix (importance matrix) para ponderar la cuantizacion de los tensores segun su relevancia, lo que mejora la calidad respecto a cuantizaciones estaticas del mismo tamano. El repositorio incluye un fichero imatrix de 0,5 GB para que los usuarios puedan generar sus propias cuantizaciones. El modelo esta etiquetado como modelo de vision, y los ficheros mmproj (proyector multimodal) se encuentran en el repositorio estatico asociado. Tambien esta etiquetado como modelo de razonamiento.

## Capacidades

- Generacion de texto y razonamiento multi-paso (etiquetado como reasoning en la model card).
- Capacidades de vision: el modelo esta marcado como vision model y dispone de ficheros mmproj en el repositorio estatico.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base Qwen4, aunque no se detallan en la informacion disponible.
- Modelo "uncensored"/"abliterated": no aplica los rechazos tipicos de los modelos alineados, lo que permite generar contenido que el modelo original rechazaria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card solo declara ingles (en).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un LLM sin los mecanismos de rechazo, comparando respuestas con el modelo base alineado para analizar que tipos de contenido se bloquean y por que.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas sensibles (violencia, contenido adulto, temas controvertidos) sin las negativas del modelo original, adecuado para autores que necesitan libertad creativa.
- Despliegue en hardware de consumo: gracias a la arquitectura MoE con solo 3B parametros activos y a las cuantizaciones desde IQ1_S (19,9 GB) hasta Q4_K_M (36,1 GB), el modelo puede ejecutarse en GPUs de consumo con suficiente VRAM, algo inviable con un modelo denso de 35B.
- Procesamiento de documentos con vision: al ser un modelo de vision, puede emplearse para extraer informacion de imagenes, capturas o documentos escaneados combinando el modelo GGUF con los ficheros mmproj del repositorio estatico.
- Razonamiento y analisis de texto en local: el etiquetado de reasoning sugiere utilidad en tareas de analisis, resumen y resolucion de problemas ejecutadas en infraestructura propia sin dependencia de APIs externas.
- Experimentacion con cuantizaciones: el repositorio incluye imatrix y una veintena de niveles de cuantizacion, lo que lo convierte en un banco de pruebas ideal para estudiar el impacto de la cuantizacion en la calidad y el rendimiento de un modelo MoE.
- Fine-tuning e investigacion academica: la licencia Apache 2.0 permite uso comercial y modificacion, facilitando su uso como base para experimentos de investigacion o ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): IQ1_S ~19,9 GB; IQ2_M ~24,1 GB; IQ3_M ~27,8 GB; IQ4_XS ~31,1 GB; Q4_K_S ~34,8 GB; Q4_K_M ~36,1 GB; Q5_K_M ~40,9 GB; Q6_K ~51,1 GB.
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores se recomienda una RTX 4090 (24 GB) solo si se aplica offloading parcial a RAM; una RTX 3090/4090 con 24 GB permite ejecutar IQ2 o IQ3 con offloading; para Q5/Q6 se recomienda A100 40GB/80GB o H100.
- Cabe en GPU de consumo: si, en GPUs de 24 GB (RTX 3090, RTX 4090, RTX 5090) con cuantizaciones IQ2/IQ3 y offloading parcial; en GPUs de 32 GB o mas (RTX 5090 con 32 GB) caben cuantizaciones IQ3/IQ4 completas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base puede desplegarse con vLLM o TGI en formato safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de un MoE con 3B parametros activos, el throughput por token deberia ser notablemente superior al de un modelo denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-i1-GGUF | 55,5B (35B comercial) | 3B | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base, sin abliterar) | 35B | 3B | no disponible | Apache 2.0 | safetensors |
| Qwen4-35B-A3B-OBLITERATED-GGUF (estatico) | 35B | 3B | no disponible | Apache 2.0 | GGUF |

No se dispone de datos de benchmarks para comparar el rendimiento con alternativas de la misma categoria. La principal diferencia frente al modelo base es la eliminacion de los mecanismos de rechazo (abliteration); frente a la version estatica de mradermacher, esta version i1 emplea imatrix para mejorar la calidad de las cuantizaciones.

## Limitaciones y advertencias

- Al ser un modelo "abliterated"/"uncensored", puede generar contenido ofensivo, ilegal o danino sin filtros; no es adecuado para aplicaciones de cara al publico sin una capa de moderacion externa.
- Riesgo elevado de alucinacion, especialmente en cuantizaciones bajas (IQ1, IQ2, Q2_K), donde la model card advierte de "calidad muy baja" o "para desesperados".
- La model card solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar su uso en tareas de contexto largo.
- Las cuantizaciones por debajo de Q4 pierden calidad de forma notable; para produccion se recomienda Q4_K_M o superior.
- El repositorio ocupa 678 GB; la descarga completa no es practica, debe seleccionarse un unico fichero de cuantizacion.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin censura puede incumplir normativas locales de contenido o las politicas de las plataformas de despliegue.
- No se dispone de informacion sobre sesgos especificos del modelo base ni sobre el proceso de abliteration aplicado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-OBLITERATED-i1-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-OBLITERATED-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-OBLITERATED-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
