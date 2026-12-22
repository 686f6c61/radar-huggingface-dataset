# mradermacher/Nemotron-Cascade-3-30B-A3B-Uncensored-GGUF

## Resumen

Nemotron-Cascade-3-30B-A3B-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored, una variante "abliterated" y sin censura de la familia Nemotron Cascade de 30B. El trabajo de cuantizacion lo realiza mradermacher, un autor habitual en el ecosistema GGUF, y publica 11 cuantizaciones estaticas que van desde Q2_K (18,0 GB) hasta Q8_0 (33,7 GB).

El modelo emplea una arquitectura hibrida Nemotron-H que combina capas Mamba (SSM) con capas de mezcla de expertos (MoE), con 31.577.940.288 parametros totales segun los metadatos del Hub y la nomenclatura A3B que sugiere aproximadamente 3.000 millones de parametros activos por token. Esta combinacion busca reducir el coste computacional de inferencia frente a un transformer denso del mismo tamano, manteniendo capacidad de razonamiento.

Su relevancia practica radica en que permite ejecutar un modelo MoE de ~30B en hardware de consumo mediante cuantizacion GGUF, con soporte para llama.cpp y Ollama, y con la particularidad de ser una variante sin filtros de rechazo ("uncensored") orientada a casos de uso donde el modelo base rechaza peticiones legitimas. La licencia openmdw-1.1 condiciona su uso comercial y debe revisarse antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H hibrida: Mamba (SSM) + MoE |
| Parametros totales | 31.577.940.288 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones imatrix en repo i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 (license: other) |
| Formato de pesos | GGUF (modelo base en transformers/safetensors) |

## Arquitectura y entrenamiento

La arquitectura Nemotron-H combina capas de espacio de estados (Mamba) con capas de mezcla de expertos (MoE). El uso de Mamba reduce la complejidad de atencion a coste lineal respecto a la longitud de secuencia, lo que en teoria mejora el throughput en contextos largos y la eficiencia de memoria frente a un transformer clasico. La capa MoE con ~3B parametros activos permite que cada token solo active una fraccion del total de 31,6B, abaratando la inferencia sin renunciar a la capacidad del modelo completo.

El modelo deriva de Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored, que a su vez es una version "abliterated" (eliminacion de direcciones de rechazo en los pesos) de un modelo Nemotron Cascade. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO especificas para la variante sin censura. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal mas alla del propio bloque Mamba.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de etiquetas think para modos de razonamiento segun los tags del repositorio.
- Razonamiento multi-paso y cadenas de pensamiento (tag `reasoning` en los metadatos).
- Capacidad de codigo y matematicas inferida de la familia Nemotron Cascade, sin datos especificos publicados para esta variante.
- Variante "uncensored"/"abliterated": menor tendencia a rechazar peticiones que el modelo base, orientada a investigacion y casos de uso sin filtros de contenido.
- Soporte de conversaciones multi-turno (tag `conversational`).
- No se documenta soporte explicito de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Investigacion en seguridad y alineacion: el modelo permite estudiar el comportamiento de un modelo abliterated frente al original, comparando tasas de rechazo, calidad de respuesta y deriva en benchmarks de seguridad.
- Evaluacion de cuantizaciones: al ofrecer 11 niveles de cuantizacion GGUF, sirve para medir el impacto de Q2_K frente a Q8_0 en perplejidad y calidad de generacion sobre tareas de razonamiento.
- Despliegue local en equipos de consumo: las variantes Q4_K_S (22,0 GB) y Q4_K_M (24,6 GB) caben en GPUs de 24 GB como la RTX 4090 o en configuraciones con RAM del sistema, permitiendo ejecutar un MoE de 30B sin infraestructura de datacenter.
- Generacion de texto en ingles para prototipos y demos: el modelo puede servir como backend conversacional en aplicaciones internas donde no se requiere multilingue.
- Analisis de contenido sensible en entornos controlados: al no aplicar filtros de rechazo, es adecuado para tareas de moderacion, redaccion tecnica sobre temas delicados o generacion de datos sinteticos adversarios en laboratorios de seguridad.
- Benchmarking de arquitecturas hibridas Mamba+MoE: permite comparar el rendimiento de Nemotron-H frente a transformers densos de tamano similar en tareas de razonamiento y generacion larga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~18 GB, Q4_K_M ~24,6 GB, Q8_0 ~33,7 GB (los tamanos de archivo incluyen pesos; la VRAM real depende de la longitud de contexto y del overhead de KV cache).
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o A6000 (48 GB); para Q8_0, A100 40 GB o H100; para Q2_K, GPUs de 24 GB con margen.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_S, Q4_K_M o inferiores; en GPUs de 16 GB solo con Q2_K/Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base tambien es compatible con transformers (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponible. Al ser MoE con ~3B activos, se espera un throughput superior a un denso de 30B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nemotron-Cascade-3-30B-A3B-Uncensored-GGUF | 31,6B totales, ~3B activos (MoE) | no disponible | openmdw-1.1 | GGUF | Variante uncensored, solo ingles |
| Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored | 31,6B totales | no disponible | openmdw-1.1 | safetensors | Modelo base sin cuantizar |
| Versiones imatrix (mradermacher i1-GGUF) | 31,6B totales | no disponible | openmdw-1.1 | GGUF | Cuantizaciones ponderadas de mayor calidad |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoria en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas como Mixtral o Qwen-MoE.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para aplicaciones en castellano u otros idiomas.
- Al ser una variante "abliterated"/"uncensored", puede generar contenido sensible, ofensivo o inseguro sin rechazo; no es apto para produccion orientada al publico sin capas de moderacion adicionales.
- La abliteracion puede degradar la calidad en tareas que requieren matices de seguridad o rechazo apropiado, y puede introducir sesgos no documentados.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay evaluaciones publicadas de fidelidad factual para esta variante.
- Longitud de contexto no disponible; no se puede planificar el uso en tareas de contexto largo sin verificarla.
- Licencia openmdw-1.1: restricciones de uso comercial deben revisarse en el archivo LICENSE del repositorio antes de desplegar.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan la calidad; se recomienda Q4_K_M o superior para uso real.
- El repositorio ocupa 258 GB en total por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nemotron-Cascade-3-30B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Le-Labs/Nemotron-Cascade-3-30B-A3B-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Nemotron-Cascade-3-30B-A3B-Uncensored-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Nemotron-Cascade-3-30B-A3B-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
