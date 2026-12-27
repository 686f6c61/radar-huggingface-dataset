# laschild/ERNIE-5.5-Flash-Preview-abliterated-GLP-27-L11-37-a0.75

## Resumen

ERNIE-5.5-Flash-Preview-abliterated-GLP-27-L11-37-a0.75 es una variante "abliterated" (con la conducta de rechazo ablacionada) del modelo base baidu/ERNIE-5.5-Flash-Preview, publicada por el usuario laschild en Hugging Face. El modelo base es un MoE de la familia ERNIE 5.5 desarrollada por Baidu, orientado a generacion de texto multilingue (en, zh, ko, ja, ar), y esta variante aplica tecnicas de representacion-engineering (GLP v4, proyeccion oblicua, LEACE, vectores de control) para eliminar la direccion de rechazo en el espacio de activaciones, ademas de cuantizarse en formato GGUF.

La relevancia de esta ficha es acotada: se trata de una publicacion muy reciente (24-25 de diciembre de 2026) con solo 7 descargas y 0 likes, sin resultados de benchmarks publicados y con acceso restringido (gated). Es util para desarrolladores que quieran evaluar modelos sin filtros de rechazo para tareas de seguridad, red-teaming o investigacion de alineamiento, pero no constituye una opcion de produccion contrastada.

Los metadatos del Hub indican 110.592 millones de parametros de pesos completos y un tamano de repo de 0.0 GB (los ficheros GGUF no parecen estar subidos o el repo esta vacio), lo que limita su uso inmediato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag ernie5_5_moe); variante abliterada con intervencion tipo GLP v4 |
| Parametros totales | 110.592 (metadatos Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (no se detallan niveles; repo de 0.0 GB) |
| Idiomas soportados | en, zh, ko, ja (etiqueta de idioma); tag menciona ar |
| Licencia | mitnc-1.0 (etiqueta Hub: license:other) |
| Formato de pesos | GGUF |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Modelo base | baidu/ERNIE-5.5-Flash-Preview |

## Arquitectura y entrenamiento

El modelo base ERNIE-5.5-Flash-Preview es un transformer de mezcla de expertos (MoE) de Baidu, segun las etiquetas del repositorio (ernie5_5_moe). Esta variante concreta ha sido modificada mediante GLP v4 (proyeccion oblicua tipo LEACE) en las capas 11, 27 y 37 con un coeficiente alpha de 0,75 (segun el nombre del repo), aplicando vectores de control para ablacionar la direccion de rechazo en el espacio de activaciones. Procede del proyecto heretic (abliteracion automatizada de modelos) y emplea tecnicas de steering de activaciones y representacion-engineering. No se dispone de informacion sobre datos de entrenamiento, tokenizacion, RLHF/DPO ni sobre el numero de tokens de contexto del modelo base.

No hay publicacion tecnica asociada a esta derivacion, ni cifras de cuantizacion por fichero (Q4_K_M, Q8_0, etc.) en la informacion disponible. Los datasets de ablacion referenciados en las etiquetas son heretic-org/Multilingual-Harmless-Harmful, mlabonne/harmful_behaviors y mlabonne/harmless_alpaca, que corresponden al proceso de eliminacion de rechazos.

## Capacidades

- Generacion de texto y conversacion multilingue en ingles, chino, coreano y japones (segun etiquetas; el tag incluye arabe aunque no aparece en la lista de idiomas del Hub).
- Capacidad de rechazo reducida o eliminada sobre contenidos sensibles (uncensored), heredada del proceso de abliteracion.
- Razonamiento y generacion de codigo: no confirmado en la informacion proporcionada para esta derivacion.
- Tool calling y soporte de agentes: no disponible.
- Soporte de thinking mode o etiquetas think: no disponible.
- Capacidades de vision o audio: no disponibles (no se declara pipeline multimodal).
- Soporte de cuantizacion GGUF para inferencia via vLLM (tag vllm) y formato GGUF para llama.cpp/derivados.

## Casos de uso

- Investigacion de seguridad y alineamiento: estudio de la direccion de rechazo en modelos MoE, evaluando el impacto de la ablacion en la utilidad y el comportamiento del modelo.
- Red-teaming y pruebas de robustez: generacion de contenido adversario controlado en entornos aislados para auditoria de sistemas de moderacion.
- Comparativas de espanol: no hay evidencia de soporte de castellano; los casos en espanol no estan validados.
- Desarrollos multilingues en chino, coreano y japones: generacion de texto y conversacion en mercados asiaticos, aprovechando la naturaleza multilingue del modelo base.
- Integracion en curiosidades de GGUF: carga con llama.cpp u Ollama en entornos con poca VRAM (aunque el repo esta vacio; no operativo hasta que se suban pesos).
- Experimentos de research: base para estudiar el efecto de GLP v4/LEACE sobre rendimiento y seguridad frente a variantes sin abliterar.
- Aplicaciones creativas sin censura: generacion de ficcion y contenido sensible, siempre con atencion a riesgos legales y eticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el modelo declara 110.592M parametros en metadatos, pero no hay ficheros ni cuantizacion por nivel).
- GPU recomendadas: no disponibles; por tamano nominal de 110B, se requeririan configuraciones multi-GPU de 80 GB (A100/H100) en FP16/BF16, y GPUs consumer de 24 GB solo con cuantizacion agresiva, lo que no esta confirmado.
- Cabe en consumer GPU: no confirmado.
- Despliegue: tag vllm; GGUF compatible con llama.cpp/ollama, aunque el repo de 0.0 GB sugiere que los pesos no estan publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-abliterated-GLP-27-L11-37-a0.75 | 110.592M | no disponible | mitnc-1.0 | Gated |
| baidu/ERNIE-5.5-Flash-Preview (base) | sama | no disponible | no disponible | Gated |
| Otros abliterated de heretic (p. ej. Llama/Mistral abliterated) | no disponible | no disponible | no disponible | no disponible |

Comparativa: no disponible para modelos alternativos concretos; no hay datos numéricos de rendimiento.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face para descargar.
- Repo con 0.0 GB: los pesos pueden no estar disponibles o incompletos; el modelo no es operativo hasta que se suban.
- Sin datos de benchmark ni de evaluacion de calidad; la ablacion de rechazo puede degradar la utilidad del modelo, la coherencia y la precision en tareas criticas.
- Ausencia de idioma espanol en la lista de idiomas soportados; el tag arabe no esta confirmado como soporte real.
- Licencia mitnc-1.0 con metadatos license:other: verificar condiciones de uso comercial antes de produccion.
- Riesgo elevado de generacion de contenido sensible (uncensored); no apto para entornos publicos sin control.
- Sin informacion sobre sesgos, tasa de alucinacion, contexto maximo ni datos de entrenamiento: advertencia para uso en produccion.
- Es una derivacion experimental con 7 descargas y 0 likes; no hay evidencia de robustez ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/laschild/ERNIE-5.5-Flash-Preview-abliterated-GLP-27-L11-37-a0.75
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Datasets de ablacion: https://huggingface.co/datasets/heretic-org/Multilingual-Harmless-Harmful, https://huggingface.co/datasets/mlabonne/harmful_behaviors, https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Papers referenciados: arxiv:2306.03819, arxiv:2406.11717
