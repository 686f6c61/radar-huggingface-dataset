# 1bit-MONSTER/qwen3.8-27b-loom-retired

## Resumen

Repositorio retirado de la organizacion 1bit-MONSTER que contiene una ficha duplicada de un modelo Qwen3.8-27B cuantizado en GGUF y orientado al motor de inferencia "1bit engine". La model card indica explicitamente que el repositorio se publico por error: el script de publicacion derivo el nombre del directorio de trabajo (`qwen3.8-27b`) en lugar de usar el campo `repo` de la tarjeta, generando dos repositorios para un mismo modelo. La version validada y activa es `1bit-MONSTER/Qwen3.8-27B-GGUF-loom`.

El modelo base aparente es Qwen3.8-27B, una variante de 27.000 millones de parametros de la familia Qwen, distribuida en formato GGUF y con soporte de decodificacion especulativa mediante MTP (multi-token prediction) de profundidad 3, segun los datos de validacion mencionados en la tarjeta. El repositorio acumula 66 descargas y ningun "like", y su licencia declarada es MIT.

Su relevancia actual es limitada desde el punto de vista de uso en produccion, ya que el propio autor desaconseja su empleo y remite al repositorio validado. Resulta relevante como registro auditable del proceso de publicacion y como referencia de los criterios de validacion aplicados por el motor 1bit (pruebas de kernel, gates de calidad, comparacion con control sin drafting y pruebas de agente y muestreo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; detalles de arquitectura no figuran en la informacion proporcionada) |
| Parametros totales | 27.000 millones (inferido del nombre del modelo; no confirmado en la tarjeta) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio validado indica formato GGUF; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo. El nombre del repositorio y del repositorio validado apuntan a un modelo de la familia Qwen3.8 con 27.000 millones de parametros, empaquetado en GGUF para su ejecucion con el motor 1bit. La tarjeta menciona decodificacion especulativa basada en MTP (multi-token prediction) con profundidad de drafting 3, medida frente a un control sin drafting del mismo modelo.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO u otro tipo de ajuste por preferencias. Tampoco se detallan innovaciones de atencion, ventana deslizante ni mecanismos hibidros.

## Capacidades

- Generacion de texto en el modelo base Qwen3.8-27B (capacidades concretas no documentadas en la informacion disponible).
- Decodificacion especulativa con MTP de profundidad 3, segun las pruebas de validacion citadas en la tarjeta.
- Pruebas de agente y de agente con "etiquetas think" desactivadas, incluidas en los gates `agent` y `agent_think_off` del repositorio validado.
- Pruebas de muestreo (`sampling`) y de consistencia entre ejecuciones (`consistency`).
- Compatibilidad con el motor 1bit para hardware AMD Strix Halo (Ryzen AI MAX+ 395, GPU Radeon 8060S y NPU XDNA 2).
- Soporte de tool calling, vision, audio o multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Auditoria de publicaciones en Hugging Face: el repositorio sirve como registro de un error de publicacion (nombre derivado del directorio de trabajo en lugar del campo `repo`) y permite trazar el incidente `engine#3730` y la decision de retirada en `engine#3723`.
- Referencia de criterios de validacion de kernels: la tarjeta enumera resultados concretos (211/211 pruebas de kernel y cobertura 153/153 de lanzamientos) utiles como plantilla para evaluar otros repositorios del mismo autor.
- Reproduccion de decodificacion especulativa: el repositorio documenta una medicion de MTP-depth-3 frente a un control sin drafting, lo que permite reproducir el experimento en el mismo entorno.
- Desarrollo de integraciones con el motor 1bit: la tarjeta incluye enlaces a la guia de Strix Halo y a la pagina de mediciones, utiles para preparar despliegues en Ryzen AI MAX+ 395.
- Evaluacion de duplicados en pipelines de publicacion: los datos del repositorio (dos tarjetas para un mismo modelo, nombres divergentes) sirven para disenar comprobaciones automaticas que detecten este tipo de error antes de publicar.
- Formacion interna sobre gobernanza de modelos: el caso ilustra como documentar una retirada manteniendo el repositorio accesible para trazabilidad, con licencia MIT y un aviso explicito en la cabecera de la tarjeta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La tarjeta menciona unicamente resultados de validacion interna del motor: pruebas de kernel 211/211, cobertura de lanzamiento 153/153, gates `LEVEL=quick` en estado PASS (golden, compare, consistency, spec 13/13 identico, agent, agent_think_off, sampling) y validacion de MTP-depth-3 frente a control sin drafting. No se aportan cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Para un modelo de 27.000 millones de parametros en GGUF, el consumo depende del nivel de cuantizacion, que no se especifica en la tarjeta.
- GPU recomendadas: no disponibles. La tarjeta referencia como plataforma objetivo AMD Strix Halo (Ryzen AI MAX+ 395 con GPU Radeon 8060S y NPU XDNA 2) mediante el motor 1bit.
- Cabe en GPU de consumo: no disponible; el documento solo menciona el ecosistema Strix Halo.
- Opciones de despliegue: motor 1bit (repositorio en GitHub con licencia Apache-2.0), formato GGUF. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La tarjeta remite a la pagina de mediciones (`1bit.gg/bench.html`) y a las notas semanales con resultados en CSV, pero no incluye cifras en el propio repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| 1bit-MONSTER/qwen3.8-27b-loom-retired | 27.000 millones (inferido del nombre) | no disponible | GGUF | MIT | Retirado, duplicado |
| 1bit-MONSTER/Qwen3.8-27B-GGUF-loom | 27.000 millones (inferido del nombre) | no disponible | GGUF | no disponible en la informacion proporcionada | Validado, activo |
| Otros modelos Qwen3.8 de 27B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento, contexto ni cuantizaciones frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio esta retirado y marcado como duplicado publicado por error; la propia tarjeta desaconseja su uso y remite a `1bit-MONSTER/Qwen3.8-27B-GGUF-loom`.
- No es un release: la decision de retirada esta registrada en `engine#3723`.
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones idiomaticas en la informacion disponible.
- La ficha del repositorio activo es la que deberia consultarse para datos de entrenamiento, cuantizaciones y resultados de evaluacion completos.
- La licencia MIT se declara en los metadatos, pero no se especifican condiciones adicionales de uso comercial del modelo base Qwen3.8-27B.
- La ausencia de datos de arquitectura, contexto y cuantizacion impide estimar requisitos de memoria y rendimiento a partir de esta ficha.
- Para entornos de produccion, no debe integrarse este repositorio; el pin de SDK corregido y los gates de validacion citados corresponden al repositorio activo.

## Enlaces

- Hugging Face (repositorio retirado): https://huggingface.co/1bit-MONSTER/qwen3.8-27b-loom-retired
- Repositorio validado del modelo: https://huggingface.co/1bit-MONSTER/Qwen3.8-27B-GGUF-loom
- Guia de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas semanales (resultados en CSV): https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Codigo del motor: https://github.com/1bit-MONSTER/engine
