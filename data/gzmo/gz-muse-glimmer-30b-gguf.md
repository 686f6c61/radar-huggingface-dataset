# gzmo/GZ-Muse-Glimmer-30B-GGUF

## Resumen

GZ-Muse-Glimmer-30B-GGUF es un empaquetado en formato GGUF del modelo de lenguaje Muse-Glimmer-1.5-30B de meta-models, publicado por el usuario gzmo. Se trata de una build cuantizada a IQ3_XXS mediante el metodo GSQ-RCO (no uniforme y de precision mixta) y sometida a una ablacion quirurgica de capas (abliteration) restringida a las capas 20 a 40, aplicando el parche de huihui-ai sobre los pesos attn_output y ffn_down. El paquete incluye ademas un borrador especulativo DFlash-2 en Q4_K y un proyector multimodal mmproj en Q8_0.

El modelo resuelve un problema muy concreto de despliegue: servir un modelo de unos 27.850 millones de parametros con 128K de contexto (131.072 tokens) dentro de una unica GPU de 16 GiB, como una RTX 5070 Ti. Para ello combina una ventana de atencion deslizante (SWA-2048) en proporcion 3:1 frente a atencion global NoPE, 52 capas, solo 2 cabezas KV, cuantizacion agresiva IQ3_XXS, cache KV en q4_0 y offload de token_embd.weight a CPU.

Es relevante ahora porque muestra una receta reproducible de "sovereign edge": inferencia de un modelo grande, con capacidad de vision y decodificacion especulativa, en hardware de consumo/borde de 16 GiB, evitando los requisitos de memoria de las versiones sin cuantizar. La licencia es Apache 2.0 y el paquete es compatible con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas con atencion hibrida: SWA-2048 frente a atencion global NoPE en proporcion 3:1; 2 cabezas KV |
| Parametros totales | 27.854.794.240 (aprox. 27,85B segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 131.072 tokens (128K), segun receta de llama-server |
| Tipos de cuantizacion | IQ3_XXS (GSQ-RCO, precision mixta no uniforme) para el modelo principal; Q4_K para el drafter; Q8_0 para el mmproj; cache KV en q4_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 52 capas con un esquema de atencion hibrido: en proporcion 3:1 alterna atencion con ventana deslizante de 2048 tokens (SWA-2048) frente a atencion global sin codificacion posicional (NoPE) y con solo 2 cabezas KV. Este diseno reduce drásticamente la memoria de cache KV y permite castigar el contexto sin agotar la VRAM (la propia model card proclama que llega a 131.072 tokens en un solo GPU de 16 GiB combinado con cache KV q4_0 y offload del embebido de tokens a CPU).

El diferenciador de esta publicacion es el procesado posterior: sobre la cuantizacion GSQ-RCO IQ3_XXS de ISTA-DASLab se aplica una ablacion quirurgica (abliteration) restringida a las capas 20 a 40, usando el parche de huihui-ai (patch-unsloth-all) sobre attn_output y ffn_down. La intencion declarada es eliminar el exceso de rechazo conservando las capas iniciales de sintaxis y representacion y la calibracion de salida de las capas finales. No se ha detallado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento de contexto largo: ventana de 128K tokens con atencion hibrida SWA/global.
- Capacidades multimodales de vision: el paquete incluye mmproj Q8_0 para modelos con proyector multimodal.
- Decodificacion especulativa: incluye drafter DFlash-2 (Q4_K) para acelerar la generacion en llama.cpp.
- Compatibilidad con llama.cpp/llama-server (--jinja, flash-attn).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Idioma: ingles.
- Efecto de la ablacion: reduccion de la reticencia a responder (over-refusal) en el rango de capas 20 a 40.
- No disponible: soporte explicito de tool calling/function calling o de agentes multi-paso.

## Casos de uso

- Asistente conversacional en borde con 128K de contexto: desplegar en una sola GPU de 16 GiB con el comando proporcionado (llama-server con -c 131072), util para agentes que mantienen historia extensa sin dividir la conversacion.
- Procesamiento de documentos largos: analisis de contratos, informes o ficheros de codigo de decenas de miles de tokens gracias a la ventana completa de 131.072 tokens.
- Inferencia con vision (multimodal): al incluir mmproj Q8_0, permite tareas de inspeccion de imagenes o respuestas sobre capturas dentro del mismo paquete.
- Aceleracion con decodificacion especulativa: usar el drafter DFlash-2 Q4_K en llama-server (-md) para reducir latencia por token en entornos interactivos.
- Evaluacion de "sovereign edge": despliegue self-hosted sin dependencias de nube en hardware de consumo, adecuado para equipos de investigacion que quieran medir el compromiso entre cuantizacion IQ3_XXS y calidad.
- Punto de partida para fine-tuning o estudios de abliteration: la receta de ablacion en capas 20 a 40 es reproducible y sirve como referencia para experimentos sobre over-refusal.
- Prototipado de asistentes en ingles en GPU unica: como alternativa cuantizada de bajo coste frente a modelos de 30B completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni otras evaluaciones, ni del drafter DFlash-2.

## Requisitos de hardware

- VRAM recomendada: una GPU de 16 GiB, como las indicadas en la model card (1 x RTX 5070 Ti); el modelo principal ocupa 12,63 GB (11,76 GiB) en IQ3_XXS, el drafter 1,88 GB (1,75 GiB) y el mmproj 2,06 GB (1,91 GiB).
- Configuracion de contexto: 131.072 tokens en 16 GiB con cache KV q4_0 y -ot token_embd.weight=CPU.
- Caben en consumer GPU: si, en una tarjeta de 16 GiB; para contexto maximo puede requerir offload del embebido a CPU.
- Opciones de despliegue: llama.cpp/llama-server (comando incluido en la model card con --flash-attn on, -ngl 999, --jinja). No se documentan otras opciones en la informacion disponible.
- Latencia y throughput: no disponibles; el drafter DFlash-2 esta pensado para reducir latencia mediante decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| GZ-Muse-Glimmer-30B-GGUF (este) | 27,85B | 131.072 tokens | IQ3_XXS + DFlash-2 Q4_K + mmproj Q8_0 | Apache 2.0 | Abliterated L20-40, 52 capas, 2 KV heads |
| ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF | 30B (aprox. segun nombre) | 131.072 tokens aprox. | GSQ-RCO | no disponible | Cuantizacion original sin abliteration |
| huihui-ai/Huihui-Muse-Glimmer-1.5-30B-abliterated-GGUF | 30B (aprox. segun nombre) | no disponible | GGUF abliterated | no disponible | Abliteration en todas las capas (patch-unsloth-all) |
| meta-models/Muse-Glimmer-1.5-30B | 30B (aprox. segun nombre) | no disponible | pesos base | Apache 2.0 | Modelo base sin cuantizar |

Los datos de determinados campos de los modelos comparables no estan disponibles en la informacion proporcionada; no se dispone de benchmarks comparativos.

## Limitaciones y advertencias

- La abliteration en capas 20 a 40 altera los pesos para reducir rechazos; puede aumentar la probabilidad de respuestas inapropiadas o no alineadas con politicas de seguridad.
- Modelo solo en ingles: el rendimiento en castellano no esta garantizado ni evaluado.
- Cuantizacion IQ3_XXS muy agresiva: perdida potencial de calidad frente a pesos en BF16/FP16; no hay benchmarks publicados que cuantifiquen la degradacion.
- Riesgo de alucinacion inherente a modelos de lenguaje; no consta informacion sobre mitigaciones.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de un modelo base y de cuantizaciones intermedias cuyos terminos deben verificarse.
- Sin datos de tool calling, agentes ni rendimiento de contexto largo medido; las afirmaciones de 128K en 16 GiB provienen de la receta de despliegue del autor.
- Repositorio recien creado (0 descargas, 0 likes) en la fecha de consulta; soporte y mantenimiento no garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/gzmo/GZ-Muse-Glimmer-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizacion GSQ-RCO: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Abliterated de referencia: https://huggingface.co/huihui-ai/Huihui-Muse-Glimmer-1.5-30B-abliterated-GGUF
- GZMO Lab: https://www.gzmo.at
