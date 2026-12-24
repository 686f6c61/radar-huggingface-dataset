# mudler/Nemotron-Labs-Cascade-3-30B-A3B-APEX-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-APEX-GGUF es la distribucion cuantizada en formato GGUF del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por mudler (equipo de LocalAI) dentro del proyecto APEX. No es un modelo nuevo: es una reempaquetado del modelo híbrido Mamba2 + Mixture-of-Experts de NVIDIA (arquitectura `nemotron_h`) con unos 31,6 mil millones de parametros totales, de los cuales se activan aproximadamente 3 mil millones por token.

El objetivo de esta publicacion es hacer viable el despliegue local del modelo en hardware de consumo y en servidores con 24 GB de VRAM, mediante cuantizaciones jerarquicas que asignan distinta precision segun el rol de cada tensor (expertos enrutados, experto compartido, atencion y SSM). Los ficheros disponibles van desde 18,00 GB (tier Mini) hasta 22,97 GB (tier Quality), incluyendo variantes `I-` construidas con una matriz de importancia (imatrix) de APEX v2.

Es relevante para desarrolladores e investigadores que quieran probar un MoE hibrido de clase 30B con activacion esparsa (~3B activos) en maquinas modestas usando llama.cpp o LocalAI, siempre teniendo en cuenta que el autor la etiqueta explicitamente como vista previa sin evaluar ("unevaluated preview").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2 + Mixture-of-Experts (`nemotron_h`): 52 capas (23 Mamba, 23 MoE, 6 atencion) |
| Parametros totales | ~31.577.940.288 (aprox. 31,6 B) |
| Parametros activos | ~3 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF APEX en tres tiers (Quality 22,97 GB, Compact 19,14 GB, Mini 18,00 GB), con y sin imatrix (`I-`). Tipos efectivos tras sustitucion de llama.cpp: Q8_0, Q5_1, IQ4_NL y tipos K en tensores de 4096 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (NVIDIA); las cuantizaciones heredan la misma licencia |
| Formato de pesos | GGUF (7 ficheros de pesos + imatrix.gguf de 0,11 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida `nemotron_h` que combina capas Mamba2 (SSM) con capas MoE y un pequeno numero de capas de atencion (6 de 52). El bloque MoE tiene 128 expertos enrutados, de los que se seleccionan 6 por token, mas un experto compartido siempre activo. Esta combinacion busca reducir el coste de inferencia a largo contexto (propio de SSM) manteniendo la expresividad de atencion en las capas criticas.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card tampoco documenta innovaciones tecnicas adicionales del modelo base mas alla de la propia arquitectura.

La cuantizacion APEX clasifica cada tensor por su rol funcional y aplica un gradiente de precision por capa: las capas primera y ultima se mantienen en mayor precision, las capas intermedias se comprimen mas, y el experto compartido (siempre activo) se conserva en alta precision. Las variantes `I-` incorporan una matriz de importancia (imatrix) generada por APEX v2 para mejorar la asignacion de bits. Dado que la mayoria de filas de tensores (anchos 2688 y 1856) no son multiplos de 256, llama.cpp sustituye varios tipos solicitados: Q6_K pasa a Q8_0, Q5_K a Q5_1 e IQ4_XS a IQ4_NL; solo los tensores de ancho 4096 conservan el tipo K solicitado.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo via el modelo base, aunque no hay evaluaciones publicadas en la informacion disponible.
- Capacidad MoE con activacion esparsa (~3B activos de ~31,6B totales), lo que reduce el coste por token frente a un modelo denso del mismo tamano.
- Procesamiento de secuencias largas potencialmente eficiente gracias a las capas Mamba2/SSM, aunque la longitud de contexto no esta documentada.
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Despliegue local en estacion de trabajo con GPU de 24 GB: usar el fichero APEX-Compact (19,14 GB) con llama.cpp (`-ngl 99`) permite ejecutar un MoE de clase 30B con 3B activos por token en tarjetas como RTX 4090 o RTX 3090, algo impracticable con el modelo sin cuantizar.
- Prototipado de agentes con LocalAI: la integracion directa mediante `local-ai run mudler/Nemotron-Labs-Cascade-3-30B-A3B-APEX-GGUF@...` facilita levantar un endpoint conversacional compatible con la API de OpenAI sin infraestructura dedicada.
- Evaluacion comparativa de cuantizaciones: disponer de tres tiers (Mini, Compact, Quality) y sus equivalentes con imatrix permite medir el impacto de la precision en calidad de salida antes de comprometerse con un tamano de despliegue.
- Servidores de investigacion con un solo acelerador: en un entorno con NVIDIA DGX Spark (122 GB de memoria unificada, como indica el autor) el tier Quality (22,97 GB) deja margen para contexto y procesos auxiliares.
- Experimentacion con arquitecturas hibridas SSM+MoE: util para grupos que quieran estudiar el comportamiento de Mamba2 combinado con expertos frente a transformers densos en tareas de generacion de texto.
- Generacion de texto en entornos con presupuesto de memoria ajustado: el tier Mini (18,00 GB) ofrece la huella mas pequena para pruebas en GPUs de 24 GB compartidas con otros servicios.
- Integracion en pipelines con llama.cpp como backend: al requerir un commit minimo concreto (`299534173`, diciembre de 2025), encaja en entornos donde se controla la version del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que se trata de una "unevaluated preview": los ficheros solo han pasado una comprobacion breve de texto (sanity check), sin datos publicados de perplejidad, precision o velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 18,00 GB (APEX-Mini / I-Mini) y 22,97 GB (APEX-Quality / I-Quality), segun tier; el fichero Compact/I-Compact ocupa 19,14 GB. Hay que sumar el overhead de contexto (KV cache de las 6 capas de atencion y estado SSM de las 23 capas Mamba) y los buffers de llama.cpp.
- GPU recomendadas: el tier Compact se indica para GPUs de 24 GB (RTX 4090, RTX 3090, A5000). El autor construye y prueba en un NVIDIA DGX Spark (122 GB de memoria unificada). Para los tiers mayores se recomienda margen adicional; no se publican requisitos especificos para A100/H100.
- Cabe en GPU de consumo: si, en GPUs de 24 GB con el tier Compact (19,14 GB) o Mini (18,00 GB), dejando poco margen para contexto largo; en GPUs de 16 GB no cabe.
- Opciones de despliegue: llama.cpp (commit minimo `299534173`, diciembre de 2025, que anade `nemotron_h_moe`; los ficheros se construyeron con `918ce9594` y se validaron con `59b716523`) y LocalAI. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento para comparar con otros modelos de la misma clase (MoE de ~30B con ~3B activos). A continuacion se compara solo en terminos de disponibilidad y especificacion conocida:

| Modelo | Parametros totales / activos | Arquitectura | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (APEX GGUF) | ~31,6 B / ~3 B | Mamba2 + MoE | GGUF | OpenMDW 1.1 | Vista previa sin evaluar |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | ~31,6 B / ~3 B | Mamba2 + MoE | pesos originales | OpenMDW 1.1 | Base oficial |
| Alternativas MoE ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Vista previa sin evaluar: el autor advierte que solo se ha realizado una comprobacion breve de texto; no hay datos de perplejidad, precision ni velocidad, por lo que no es recomendable para produccion sin evaluacion propia.
- Sustitucion de tipos en llama.cpp: por los anchos de tensor no multiplos de 256, Q6_K se convierte en Q8_0, Q5_K en Q5_1 e IQ4_XS en IQ4_NL; la precision efectiva difiere de la solicitada en la mayoria de tensores.
- Dependencia de version de llama.cpp: requiere el commit minimo `299534173` (diciembre de 2025) o posterior; las builds antiguas no funcionan.
- Idiomas soportados no documentados: no se puede asumir buen rendimiento multilingue sin pruebas.
- Longitud de contexto no disponible: no se puede dimensionar el uso en tareas de contexto largo sin medir.
- Riesgo de alucinacion: no documentado para el modelo base; al ser un MoE cuantizado sin evaluar, ese riesgo no esta caracterizado.
- Licencia OpenMDW 1.1: es una licencia especifica de NVIDIA; hay que revisar sus terminos antes de uso comercial, ya que en los metadatos aparece como "other".
- Sesgos: no hay informacion publicada sobre sesgos del modelo base ni de las cuantizaciones.
- Tamanos de repositorio elevados (180,6 GB en total) dificultan el almacenamiento si se descargan todos los tiers.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mudler/Nemotron-Labs-Cascade-3-30B-A3B-APEX-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Proyecto APEX (cuantizacion): https://github.com/localai-org/apex-quant
- LocalAI: https://github.com/mudler/LocalAI
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit minimo de llama.cpp: https://github.com/ggml-org/llama.cpp/commit/299534173
- Soporte del autor: https://www.patreon.com/cw/mudler · https://www.buymeacoffee.com/mudler · https://github.com/sponsors/mudler
