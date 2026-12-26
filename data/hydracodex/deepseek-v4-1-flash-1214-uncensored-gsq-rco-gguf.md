# HYDRACODEX/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una compilación de cuantizaciones GGUF del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` publicada por el usuario HYDRACODEX, con pesos cuantizados por AtomicChat. Sobre el modelo base se ha aplicado una edición de tipo abliteration (eliminación de la dirección de rechazo, *refusal direction*) mediante un adaptador de rango uno fusionado a escala 2.0, y se han generado seis builds GGUF con distintos niveles de cuantización de los pesos y de la tabla Engram.

El artefacto está orientado a ejecución local con llama.cpp (y con el motor Atomic Engine/Maya DS4), y no a entrenamiento ni fine-tuning. Por el volumen de los ficheros (entre 222,88 GB y 303,70 GB por build, repartidos en siete shards) se trata de un modelo de gran tamaño que no cabe en GPU de consumo y requiere nodos con memoria agregada elevada o descarga a CPU.

La relevancia de esta ficha es acotada: se trata de una publicación de día 26 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta, y sin benchmarks ni información de arquitectura más allá de la model card. La única verificación de generación declarada corresponde a un build (`IQ2_XXS`), ejecutado en una A100 80 GB con offload a CPU, con un resultado parcialmente defectuoso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card menciona 40 bloques y proyecciones `attn_output_b`, `ffn_down_shexp` y `engram_kv`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible; el ejemplo de la model card arranca con `-c 8192` |
| Tipos de cuantizacion | GGUF: IQ1_M, IQ2_XXS, IQ2_XS, Q2_K-Fast; tablas Engram en Q2_K, Q3_K e IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF en 7 shards por build; LoRA GGUF opcional de rango uno |

## Arquitectura y entrenamiento

No se dispone de información pública sobre la arquitectura del modelo base en la documentación consultada. La model card describe únicamente detalles del proceso de fusión y no del entrenamiento: se indica que los pesos cuantizados provienen de `AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF` (revisión `b2a70d8f89091a067b597504f0c937904c83813a`) y que sobre ellos se fusionó un adaptador LoRA de rango uno a escala 2.0. La fusión usó aritmética FP32 y reconvirtió las filas editadas a Q5_K.

De los 122 pares de tensores del adaptador se aplicaron 82 en los 40 bloques del modelo: 40 `attn_output_b`, 40 `ffn_down_shexp` y dos proyecciones `engram_kv`. Los 40 tensores de expertos enrutados conservan sus bytes cuantizados originales; la model card advierte que cargar el adaptador completo sobre el modelo de fábrica sí modificaría esos expertos. Los shards 1 a 3 son idénticos a los del modelo base y los shards 4 a 7 contienen las ediciones. La model card no documenta datos de entrenamiento, tokens, composición del corpus ni esquemas de RLHF o DPO, y no describe innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional, según el ejemplo de ejecución de la model card.
- Natureza «uncensored»: la edición de dirección de rechazo elimina la tendencia a rechazar solicitudes, pero no garantiza precisión factual ni ausencia de contenido problemático.
- Soporte declarado de entrada de imagen («text and images» en la model card), condicionado a instalar el proyector de visión opcional, que no está incluido en el tamaño de los builds.
- Posible uso con modelo borrador (`DSpark draft model`) para decodificación especulativa, según se menciona al indicar que el tamaño excluye el proyector de visión y el borrador opcional; no se detalla su rendimiento.
- Compatibilidad declarada con llama.cpp (con `--jinja`) y con Atomic Engine/Maya DS4; no se acredita soporte de tool calling, agentes multifase, modo de razonamiento ni idiomas.
- Capacidad multilingüe: no disponible; en la única prueba de generación el modelo respondió en inglés a una pregunta inicial en ruso, lo que sugiere comportamiento errático en ese idioma.

## Casos de uso

- Ejecución local de inferencia en infraestructura propia con memoria agregada elevada: escenarios en los que se prioriza que los pesos residan en el propio centro de datos, usando llama.cpp con `-ngl 99` y offload a CPU si no cabe en GPU.
- Pruebas de robustez frente a filtros de seguridad: el modelo permite evaluar cómo responde un modelo base tras eliminar la dirección de rechazo, útil para estudios de seguridad y *red teaming*.
- Investigación sobre métodos de abliteration y fusión de LoRA a escala: la model card documenta el proceso tensor a tensor, con checksums SHA-256 y detalles de fusión en `cards/merge.json`, lo que lo convierte en material de referencia reproducible.
- Experimentos de cuantización extrema (IQ1_M, IQ2_XXS): permite medir pérdida de calidad en inferencia con presupuestos de memoria muy ajustados, comparando los seis builds.
- Prototipado de asistentes con proyector de visión opcional, si se instala el componente de imagen no incluido en los builds.
- Comparación de motores de inferencia: evalúa el comportamiento de las mismas cuantizaciones en llama.cpp frente a Atomic Engine/Maya DS4, dado que los motores declaran soportes distintos para tablas Engram IQ4_NL, Q2_K y Q3_K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo recoge una prueba de generación con `IQ2_XXS` en Atomic Engine `atomic-v0.1.66-r7` (Linux, CUDA 13, Maya DS4 1.2.16) sobre una A100 80 GB con offload a CPU: el modelo respondió correctamente «Paris» a una pregunta factual, pero contestó en inglés a un prompt inicial en ruso y repitió contenido. No consta prueba de generación para los otros cinco builds.

| Build | Cuantizacion tabla Engram | Tamano (GB, 7 shards) | Prueba de generacion |
|---|---|---|---|
| IQ2_XXS-Engram-Q3_K | Q3_K | 222,88 | no |
| IQ1_M | IQ4_NL | 231,47 | no |
| IQ2_XS-Engram-Q2_K | Q2_K | 246,09 | no |
| IQ2_XXS | IQ4_NL | 248,99 | si (resultado parcialmente defectuoso) |
| IQ2_XS | IQ4_NL | 292,17 | no |
| Q2_K-Fast | IQ4_NL | 303,70 | no |

## Requisitos de hardware

- Los builds ocupan entre 222,88 GB y 303,70 GB en disco (excluyendo proyector de visión y modelo borrador opcional). El repo completo suma 902,1 GB.
- Una única GPU consumer (24 GB o menos) no permite cargar el modelo; ni siquiera el build más pequeño cabe en una sola RTX 4090.
- La única configuración verificada por el autor es una A100 80 GB con offload a CPU y bibliotecas de compatibilidad CUDA 13.
- Por volumen, se requiere memoria agregada de GPU de decenas o cientos de gigabytes (varias A100/H100, H200 o nodos con memoria unificada) o ejecución íntegra en CPU/NVMe.
- Motores: llama.cpp (`llama-server`, con `--jinja`) y Atomic Engine/Maya DS4; los builds con tablas Engram Q2_K o Q3_K requieren llama.cpp.
- No hay datos de latencia ni de *throughput* publicados.

## Comparativa con modelos similares

| Modelo | Cuantizacion / formato | Tamano | Contexto | Licencia | Comentario |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (esta ficha) | GGUF, 6 builds, 7 shards | 222,88-303,70 GB | no disponible | MIT | Edicion de rechazo fusionada; 0 descargas |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | GGUF | no disponible (fuente de los pesos base) | no disponible | MIT | Sin la edicion uncensored; fuente de la que derivan los pesos |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | GGUF | no disponible | no disponible | MIT | Versión anterior del mismo linaje uncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | safetensors (base) | no disponible | no disponible | no disponible en la información | Modelo original sin editar |

No se dispone de datos de rendimiento comparado para establecerse jerarquías de calidad entre estas variantes.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo implica mayor riesgo de generar contenido ofensivo, inseguro o factualmente incorrecto; no es apta para producción sin filtrado externo.
- Riesgo de alucinación agravado por cuantizaciones muy agresivas (IQ1_M e IQ2_XXS); la única prueba documentada ya mostró repetición y cambio de idioma.
- No hay información sobre idiomas soportados; la prueba con prompt en ruso devolvió respuesta en inglés.
- Se desconoce el tamaño real del modelo base, su contexto nativo y su arquitectura; no se pueden inferir de la información disponible.
- La cuantización se aplica sobre pesos ya cuantizados y luego editados; la fusión se hizo a escala 2.0, un parámetro arbitrario no justificado con evaluaciones.
- No reaplicar el LoRA standalone: los seis builds ya lo incluyen; cargarlo de nuevo altera también los 40 tensores de expertos enrutados.
- La licencia MIT se hereda del modelo base; quien la use debe verificar el cumplimiento de las condiciones del proyecto original.
- El tamaño del repositorio (902,1 GB) exige almacenamiento y ancho de banda considerables; las descargas por shards parciales pueden dejar ficheros incompletos sin verificación.
- El proyecto tiene 0 descargas y 0 likes, sin evidencia comunitaria de uso en producción en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HYDRACODEX/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Guía de ejecución: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Pesos base GSQ-RCO: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Versión anterior (Flash 1017 Uncensored): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Atomic Chat: https://atomic.chat/
- Repro Atomic Engine: https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- Atomic Chat GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- API (AIML API): https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
- X/Twitter: https://x.com/atomic_chat_hq
