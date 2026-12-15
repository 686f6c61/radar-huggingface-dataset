# mradermacher/grok-oss-Revenant-70B-GGUF

## Resumen

`mradermacher/grok-oss-Revenant-70B-GGUF` es una coleccion de cuantizaciones estaticas en formato GGUF del modelo `c4tdr0ut/Revenant-70B`, un modelo de lenguaje de 70.000 millones de parametros derivado de la familia Grok/Llama y ajustado mediante QLoRA, SFT y ORPO. Lo publica el usuario mradermacher, conocido por cuantizar modelos de terceros para su uso con llama.cpp y herramientas compatibles. El modelo base se presenta como "unaligned" y "uncensored", es decir, sin las capas de alineamiento habituales de seguridad.

El interes practico de esta ficha esta en que ofrece versiones GGUF listas para ejecutar en hardware de consumo o servidores modestos, con 11 variantes de cuantizacion que van desde 26,5 GB (Q2_K) hasta 75,1 GB (Q8_0). El repositorio ocupa 481,3 GB en total y acumula 713 descargas. No se dispone de informacion publicada sobre arquitectura interna, datos de entrenamiento, longitud de contexto ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Grok/Llama, detalles no publicados) |
| Parametros totales | 70B (segun el nombre del modelo; no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; tambien existe una variante i1 (imatrix/weighted) en repositorio separado |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | other (no se detallan los terminos) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base usa transformers/safetensors |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base. Las etiquetas indican que se trata de un modelo de la familia Grok/Llama afinado con QLoRA, SFT (supervised fine-tuning) y ORPO (odds ratio preference optimization), lo que sugiere un pipeline de ajuste supervisado seguido de optimizacion por preferencias. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de RLHF.

El trabajo de mradermacher consiste exclusivamente en la conversion y cuantizacion a GGUF del modelo `c4tdr0ut/Revenant-70B`. Se ofrecen cuantizaciones estaticas en el repositorio principal y cuantizaciones ponderadas con imatrix en `mradermacher/grok-oss-Revenant-70B-i1-GGUF`, que suelen preservar mejor la calidad a tamanos reducidos. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Modelo ajustado con SFT y ORPO, orientado a seguir instrucciones y preferencias.
- Comportamiento "unaligned" y "uncensored": sin filtros de seguridad habituales, lo que implica menor rechazo de peticiones, pero tambien mayor riesgo de contenido inapropiado.
- No se documentan capacidades de vision, audio, tool calling, function calling ni modos de razonamiento extendido.
- Soporte multilingue limitado al ingles segun la model card.

## Casos de uso

- Generacion de texto creativo sin restricciones de contenido: el ajuste "uncensored" permite explorar narrativa, roleplay o ficcion con tematicas que otros modelos rechazan; util en entornos controlados de investigacion.
- Investigacion sobre alineamiento y seguridad: comparar el comportamiento de un modelo "unaligned" frente a versiones alineadas para estudiar sesgos y rechazos.
- Despliegue local en servidores con GPU de 48-80 GB: las cuantizaciones Q4_K_M (42,6 GB) o Q5_K_M (50 GB) caben en una A100 80GB o H100 y permiten inferencia privada sin depender de APIs.
- Evaluacion de cuantizaciones: el repositorio ofrece 11 variantes para medir el impacto de la cuantizacion en perplejidad y calidad, con graficas de referencia de ikawrakow.
- Prototipado de asistentes conversacionales en ingles: con llama.cpp u Ollama se puede levantar un endpoint local para pruebas de prompt engineering.
- Fine-tuning posterior sobre GGUF: aunque no es el flujo habitual, las cuantizaciones Q8_0 (75,1 GB) pueden servir como base para experimentos de destilacion o adaptacion ligera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas un margen para el contexto KV. Q2_K ~26,5 GB, Q4_K_M ~42,6 GB, Q8_0 ~75,1 GB.
- GPU recomendadas: A100 80GB o H100 para Q5_K_M/Q6_K/Q8_0; A100 40GB o RTX 6000 Ada para Q4_K_M; dos RTX 4090 (24 GB cada una) pueden ejecutar Q3_K_M/Q4_K_S con offloading parcial.
- Cabe en GPU de consumo: si, en configuraciones multi-GPU (2x RTX 4090 para Q4_K_S/Q4_K_M con contexto reducido); en una sola RTX 4090 solo caben cuantizaciones muy agresivas con offloading a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; tambien vLLM con soporte GGUF experimental.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| grok-oss-Revenant-70B-GGUF | 70B | No disponible | other | GGUF | Ajuste uncensored con QLoRA/SFT/ORPO |
| Llama-2-70B-chat (cuantizado) | 70B | 4K | Llama 2 | GGUF | Referencia alineada, ampliamente soportada |
| Llama-3-70B-Instruct (cuantizado) | 70B | 8K | Llama 3 | GGUF | Mejor rendimiento general, alineada |
| Qwen2-72B-Instruct (cuantizado) | 72B | 32K | Apache 2.0 | GGUF | Multilingue, contexto amplio |

La comparativa es aproximada: no hay datos de benchmarks del modelo Revenant que permitan una comparacion cuantitativa. La principal diferencia frente a los alternativas es su caracter "uncensored" y la licencia "other" sin terminos publicados.

## Limitaciones y advertencias

- Licencia "other" sin terminos detallados: es imprescindible revisar el repositorio del modelo base (`c4tdr0ut/Revenant-70B`) antes de cualquier uso comercial.
- Modelo "uncensored": puede generar contenido sensible, ofensivo o peligroso; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Solo ingles: no se garantiza calidad en castellano ni otros idiomas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente a modelos alineados.
- Contexto desconocido: no se puede planificar su uso en tareas de contexto largo.
- Riesgo de alucinacion no evaluado; al ser un ajuste sobre un modelo base no documentado, la fiabilidad en tareas factuales es incierta.
- El repositorio ocupa 481,3 GB; descargar todas las cuantizaciones requiere almacenamiento considerable.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad segun las graficas de referencia del propio autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/grok-oss-Revenant-70B-GGUF
- Repositorio i1 (imatrix): https://huggingface.co/mradermacher/grok-oss-Revenant-70B-i1-GGUF
- Modelo base: https://huggingface.co/c4tdr0ut/Revenant-70B
- Pagina de resumen del autor: https://hf.tst.eu/model#grok-oss-Revenant-70B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
