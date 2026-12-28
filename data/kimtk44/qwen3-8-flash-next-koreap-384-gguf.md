# kimtk44/Qwen3.8-Flash-Next-KoREAP-384-GGUF

## Resumen

Qwen3.8-Flash-Next-KoREAP-384-GGUF es una variante podada y cuantizada del modelo Qwen3.8-Flash-Next, publicada por el usuario kimtk44 sobre el GGUF GSQ-RCO `IQ3_S` de ISTA-DASLab. Se trata de un modelo de arquitectura MoE (Mixture of Experts) al que se le han eliminado el 25 % de sus expertos enrutados en las 48 capas (de 512 a 384 expertos por capa), aplicando la metodología K-REAP con ponderación específica para coreano y protección estricta de los expertos que transportan capacidad en ese idioma.

El modelo conserva 146.729.182.080 parámetros en sus pesos completos según los metadatos del Hub, con un tamaño de repositorio de 71,0 GB en un único archivo GGUF. Está orientado a generación de texto conversacional en coreano e inglés, con soporte para razonamiento, agentes, tool calling y documentos largos. Su relevancia radica en que permite ejecutar un modelo MoE de gran tamaño en hardware de consumo (dos RX 7900 XTX de 48 GB combinadas) manteniendo los expertos residentes al 100 % en GPU, algo que el GGUF original no consigue.

La ficha describe únicamente lo que consta en la información proporcionada; los datos no publicados se marcan como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer, 48 capas, 512 expertos enrutados por capa en el original, reducidos a 384 |
| Parametros totales | 146.729.182.080 (metadatos del Hub) |
| Parametros activos | no disponible (el autor no publica el número de expertos activos por token) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecución usa `-c 16384` y se menciona un documento de 92K tokens |
| Tipos de cuantizacion | IQ3_S (GGUF), sin recuantización: las slices de expertos y las filas del router se copian byte a byte del original |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | GGUF (un único archivo de 71,0 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 48 capas con 512 expertos enrutados por capa en su versión original. Esta variante aplica poda de expertos (expert pruning) mediante K-REAP: en cada una de las 48 capas se seleccionan los 384 expertos a conservar combinando la puntuación de enrutamiento ponderada por coreano del propio modelo con una protección dura de los expertos que portan capacidad en coreano, medida sobre una mezcla de calibración coreano + inglés. Las tensores de expertos enrutados (`ffn_gate_exps`, `ffn_up_exps`, `ffn_down_exps`) y las filas del router (`ffn_gate_inp`) se recortan a los expertos conservados, y `expert_count` se fija a 384. El resto de metadatos se hereda sin cambios, por lo que herramientas pueden seguir mostrando el `general.name` original (`Qwen3.8-Flash-Next GSQ-RCO`) y `general.size_label` (`512x56B`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card menciona que el enrutamiento se registró sobre aproximadamente 2,07 M de tokens y que las respuestas en coreano generadas por el modelo (rollouts) fueron escritas por Qwen4-35B-A3B, no por Flash-Next. El autor indica que ISTA-DASLab publica también una variante orientada a código con la mitad de los expertos eliminados (`GSQ-RCO-Coder`), mientras que este archivo es un contrapunto de propósito general con un recorte más ligero, dirigido a conservar chat, trabajo de agentes y código en coreano e inglés.

## Capacidades

- Generación de texto conversacional en coreano e inglés, con respuestas verificadas manualmente en ambos idiomas.
- Modo de razonamiento (thinking): la model card menciona "etiquetas think" y pruebas con dos esfuerzos de razonamiento distintos.
- Tool calling / function calling: se verificó una llamada a la herramienta `get_weather` y cadenas de herramientas con 164 llamadas sin llamadas rotas ni copias erróneas.
- Trabajo de agentes y razonamiento multi-paso: se completó una tarea de agente de investigación (Hermes agent, clave de 47 ítems) en 2 de 2 intentos.
- Generación de código: 17 de 19 tareas puntuadas por pruebas ocultas en la comparativa v1 frente al original.
- Procesamiento de documentos largos: un documento de 92K tokens con 6 preguntas y 29 puntos clave, con 29/29 aciertos.
- Capacidad multilingüe limitada a coreano e inglés según los metadatos de idioma.
- No se mencionan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Atención al cliente en coreano e inglés: el modelo gestiona conversaciones multi-turno con contexto amplio (el ejemplo de ejecución usa 16K tokens y se probó con un documento de 92K), lo que permite mantener historiales largos de cliente sin perder coherencia en ambos idiomas.
- Agentes de investigación automatizados: la tarea de agente Hermes se completó en 2 de 2 intentos con 43,5 ítems clasificados correctamente de media, lo que lo hace adecuado para pipelines de recogida y clasificación de información multi-paso.
- Generación de código en producción: con 17 de 19 tareas de código superadas en pruebas ocultas y tool calling verificado sin llamadas rotas, puede integrarse en asistentes de programación o pipelines de CI/CD que invoquen herramientas externas.
- Traducción automática coreano-inglés: el modelo alcanza 36,76 chrF++ en FLORES en→ko (200 frases, decodificación greedy), suficiente para traducción asistida de documentación técnica o soporte bilingüe.
- Procesamiento de documentos extensos: con 29/29 puntos clave recuperados en un documento de 92K tokens, es apto para resumen, extracción de requisitos o análisis de contratos e informes largos.
- Despliegue en hardware de consumo: al mantener el 100 % de los expertos residentes en dos RX 7900 XTX (48 GB) con el motor Strata, permite servir un MoE de gran tamaño en estaciones de trabajo con GPU de consumo en lugar de clústeres con A100/H100.
- Evaluación de razonamiento bilingüe: la puerta de coreano (3 prompts × 2 esfuerzos de razonamiento) se superó 6/6, útil para validar asistentes que deben razonar en coreano antes de responder.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en dos RX 7900 XTX con el fork Strata (build `be4a6e0c`) y drafting MTP del pack original de 512 expertos. Las filas de la comparativa principal se fijaron antes de la ejecución. Los datos de agente y velocidad corresponden a v1; v2 solo difiere en la capa 40 y no se repitieron esas pruebas.

| Metrica | Original GSQ-RCO IQ3_S | Este modelo (v1) |
|---|---|---|
| Tarea de agente de investigación completada (Hermes, clave de 47 ítems) | 2/2 | 2/2 |
| Ítems clasificados correctamente (media de 2 evaluadores ciegos basados en Sonnet) | 44,5 | 43,5 |
| Código, 19 tareas puntuadas (pruebas ocultas) | 16 | 17 |
| Puerta de coreano: 3 prompts × 2 esfuerzos de razonamiento | 6/6 | 6/6 |
| Cadenas de herramientas: llamadas rotas / copias erróneas (164 llamadas) | 0 / 0 | 0 / 0 |
| Generación tras prompts cortos (en, código, ko; hasta 1.200 tokens), CPU ocupada (carga media 26–29) | 79,5 t/s | 97,1 t/s |
| Igual, CPU inactiva (carga ~4) | 109 t/s | 104 t/s |
| Documento de 92K tokens, 6 preguntas (29 puntos clave), 2 ejecuciones | 29 / 29 | 29 / 29 (28 con lectura estricta de Q6) |
| Generación de respuesta tras el documento de 92K, CPU inactiva | 89 t/s | 84–85 t/s |

Comparativa v1 frente a v2 (pre-registrada, ambas medidas en dos RX 7900 XTX):

| Metrica | v1 | v2 (este archivo) |
|---|---|---|
| Perplejidad en coreano (270 textos) | 8,117 | 8,121 |
| Perplejidad en inglés (285 textos) | 8,719 | 8,793 |
| KoBEST COPA acc (1.000 preguntas) | 0,826 | 0,827 |
| FLORES en→ko chrF++ (200 frases, greedy) | 36,61 | 36,76 |

La diferencia de chrF++ es +0,15 (IC 95 % de −0,35 a +0,62) y todas las diferencias quedaron dentro de los límites de ruido preestablecidos (1 % de perplejidad, 0,02 de COPA, 1,0 de chrF++), por lo que v2 sustituyó a v1. La ganancia de velocidad con CPU ocupada se lee como aproximadamente 1,1–1,2x (se midió 1,22x, pero la ejecución del original tenía una carga ligeramente superior); con CPU inactiva el original fue alrededor de un 5 % más rápido.

## Requisitos de hardware

- VRAM estimada: el archivo completo ocupa 71,0 GB; los expertos enrutados suman 37,72 GB (frente a 50,29 GB en el original). Con dos RX 7900 XTX (48 GB) y el motor Strata, los expertos quedan residentes al 100 % en GPU y la copia fijada en RAM del sistema baja a 2,8 GiB (frente a 13,5 GiB en el original). La tabla de embeddings por capa de 26,8 GiB permanece en RAM del sistema.
- GPU recomendadas: dos RX 7900 XTX (48 GB) es la configuración medida por el autor. No se publican mediciones con A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en dos RX 7900 XTX con el motor Strata. En una sola RX 7900 XTX con llama.cpp mainline (commit `1d113fe`, tag b13681) el modelo cargó usando 17,6 GiB de VRAM con `--n-cpu-moe 32`, pero la generación fue de solo 1,4–2,3 t/s en configuración de una tarjeta y mayoritariamente CPU; el autor lo describe como comprobación de compatibilidad, no como cifra de velocidad.
- Opciones de despliegue: llama.cpp (comando de ejemplo: `llama-server -m Qwen3.8-Flash-Next-KoREAP-384-GSQ-RCO-IQ3_S.gguf -ngl 999 -ot per_layer_token_embd=CPU --n-cpu-moe 32 -fa on --jinja -c 16384 --parallel 1 -t 6`) y el fork Strata (build `be4a6e0c`). El autor recomienda bajar `--n-cpu-moe` hasta que los expertos llenen la memoria de la GPU.
- Latencia y throughput estimados: 97,1 t/s con CPU ocupada y 104 t/s con CPU inactiva en dos RX 7900 XTX con Strata (v1); 84–85 t/s tras un documento de 92K con CPU inactiva. En una sola tarjeta con llama.cpp mainline, 1,4–2,3 t/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (KoREAP-384 GGUF, IQ3_S) | 146.729.182.080 (metadatos Hub) | no disponible | 43,5 ítems de agente; 17/19 código; 36,76 chrF++ en→ko; 97,1 t/s CPU ocupada | qwen-community-1.0 | Hugging Face, GGUF de 71,0 GB |
| Original GSQ-RCO IQ3_S (ISTA-DASLab) | no disponible | no disponible | 44,5 ítems de agente; 16/19 código; 36,61 chrF++ en→ko; 79,5 t/s CPU ocupada | qwen-community-1.0 (heredada) | Hugging Face, GGUF de 83,6 GB en 2 shards |
| GSQ-RCO-Coder (ISTA-DASLab) | no disponible (mitad de expertos eliminados) | no disponible | no disponible | qwen-community-1.0 (heredada) | Hugging Face |
| Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | mencionado como generador de rollouts en coreano |

La comparativa directa disponible es frente al original GSQ-RCO IQ3_S: este modelo reduce el tamaño de 83,6 GB a 71,0 GB, pasa los expertos residentes en GPU del 84 % al 100 % en dos RX 7900 XTX y mejora el throughput con CPU ocupada (97,1 frente a 79,5 t/s), a costa de una ligera pérdida en CPU inactiva (104 frente a 109 t/s) y diferencias dentro del ruido en calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el modelo está calibrado y orientado a coreano e inglés, por lo que su comportamiento fuera de esos idiomas no está evaluado.
- Riesgo de alucinación: en la comprobación de carga con llama.cpp mainline, una respuesta en inglés mezcló dos métodos de manejo de colisiones en su primera frase, lo que indica que pueden aparecer errores factuales en respuestas técnicas.
- Limitaciones de contexto o idioma: los idiomas soportados son solo coreano e inglés; la longitud de contexto no está publicada y el ejemplo de ejecución usa 16K tokens, aunque se probó un documento de 92K.
- Restricciones de licencia: la Qwen Community License 1.0 aplica a este derivado; el autor advierte de sus condiciones para productos comerciales de muy gran tamaño (cláusula 1) y para negocios de Model-as-a-Service o asistentes de trabajo con IA (cláusula 2).
- Caveats para producción: los resultados de agente y velocidad se midieron en v1 y no se repitieron en v2 (que solo difiere en la capa 40); las pruebas usan una sola semilla y dos ejecuciones de agente por lado, por lo que solo cuentan diferencias grandes; el enrutamiento se registró sobre unos 2,07 M de tokens y los rollouts en coreano fueron generados por Qwen4-35B-A3B, no por Flash-Next; los metadatos heredados pueden mostrar el nombre y la etiqueta de tamaño originales (`Qwen3.8-Flash-Next GSQ-RCO`, `512x56B`) en herramientas; el modelo es experimental y no se han publicado mediciones en A100, H100 ni RTX 4090.

## Enlaces

- Hugging Face: https://huggingface.co/kimtk44/Qwen3.8-Flash-Next-KoREAP-384-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Paper referenciado (arXiv): https://arxiv.org/abs/2510.13999
- Licencia Qwen Community 1.0: archivo `LICENSE` en el repositorio del modelo
- Manifiesto de poda: archivo `prune_manifest.json` en el repositorio del modelo
