# halt95/Qwen3.8-Flash-Next-PLE-INT6-Merlin

## Resumen

Qwen3.8-Flash-Next-PLE-INT6-Merlin es un paquete de cuantización INT6 de la tabla de n-gramas (PLE, per-layer embedding) del modelo Qwen3.8-Flash-Next de Qwen, publicado por el usuario halt95 para su motor de inferencia Merlin. No se trata de un modelo autónomo: es un complemento que Merlin superpone sobre un checkpoint Flash-Next o Swift1.5 ya existente, sustituyendo la tabla PLE en FP8 que viene en el checkpoint original por una versión INT6 simétrica con grupos de 32 y una escala FP16 por grupo.

El propósito es puramente de memoria: reduce el espacio ocupado por la tabla de n-gramas en RAM de host de 47,68 GiB a 38,74 GiB, es decir, unos 9 GiB menos por servidor. El resto de componentes del modelo (expertos, atención, capa MTP, visión, tokenizador y escalas KV) no se incluyen en este paquete y se toman sin cambios del checkpoint FP8. El pool de KV, las sesiones y los perfiles de GPU permanecen idénticos a la configuración FP8.

Es relevante para despliegues de contexto largo en hardware Ampere (sm86), como la RTX 3090, donde la RAM de host es el recurso limitante. El paquete tiene 41,6 GB en disco, requiere Merlin 3.0.1 o superior (vLLM estándar no lo lee) y se distribuye bajo licencia Qwen Community 1.0. La información disponible no detalla arquitectura, número de parámetros ni longitud de contexto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Qwen3.8-Flash-Next) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT6 simetrico, grupos de 32, una escala FP16 por grupo (solo tabla PLE) |
| Idiomas soportados | en |
| Licencia | Qwen Community 1.0 (license_name: qwen-community-1.0) |
| Formato de pesos | safetensors (8 ficheros, 128 shards de 2.500.012 × 160) |
| Tamano del repositorio | 41,6 GB |
| Motor de inferencia | Merlin 3.0.1 o superior (vLLM estándar no lo lee) |
| RAM de host de la tabla | 38,74 GiB (INT6) frente a 47,68 GiB (FP8) |
| Checkpoints compatibles | Qwen3.8-Flash-Next-W4A16-Merlin, Swift1.5-Qwen3.8-Flash-Next-W4A16-Merlin |
| Checkpoint no compatible | Swift1.5-Huihui-Qwen3.8-Flash-Next-W4A16-Merlin (usar --ple fp8) |
| Hardware objetivo | Ampere sm86 (RTX 3090), matriz de hardware del motor Merlin |

## Arquitectura y entrenamiento

Este paquete no entrena ni modifica el modelo base: es una conversión de precisión de un único componente. La tabla de n-gramas PLE del checkpoint original, almacenada en FP8, se recodifica en INT6 simétrico con grupos de 32 elementos y una escala FP16 por grupo, distribuida en 8 ficheros safetensors que suman 128 shards de 2.500.012 × 160 entradas. El resto de pesos del modelo (expertos, capas de atención, capa MTP, torre de visión, tokenizador y escalas de KV) no forma parte de este repositorio y se reutiliza tal cual desde el checkpoint FP8 instalado por el usuario.

La innovación es de ingeniería de despliegue, no de modelado: Merlin carga la tabla INT6 como overlay junto al checkpoint y libera aproximadamente 9 GiB de RAM de host por servidor. Según la model card, las comprobaciones de calidad pasaron tanto en Flash-Next como en Swift1.5, y el pool de KV, las sesiones y los perfiles de GPU no cambian respecto a la configuración FP8. No se dispone de información sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO del modelo base.

## Capacidades

- Inferencia del modelo base Qwen3.8-Flash-Next con la tabla PLE en INT6 en lugar de FP8, sin cambios en el resto de componentes.
- Compatible con los checkpoints Flash-Next y Swift1.5 en cuantización W4A16 para Merlin.
- Soporte de contexto largo (etiqueta long-context del repositorio), aunque la longitud exacta no está disponible.
- Capacidades multimodales heredadas del modelo base (la torre de visión se toma del checkpoint FP8, no de este paquete).
- Capa MTP (multi-token prediction) incluida en el checkpoint base, no en este paquete.
- Idiomas: únicamente inglés según los metadatos del repositorio.
- No se documentan en la información disponible capacidades de tool calling, agentes o modo thinking para este paquete.

## Casos de uso

- Despliegue de contexto largo en una RTX 3090: el paquete permite mantener la tabla PLE en RAM de host con 38,74 GiB en lugar de 47,68 GiB, lo que hace viable el arranque en máquinas de 96 GiB de RAM de referencia.
- Servidores multiinquilino con presupuesto de RAM ajustado: al ahorrar unos 9 GiB por servidor, se pueden ejecutar más instancias o reservar más memoria para caché de KV y sesiones.
- Sustitución directa de la configuración FP8: con `./setup.sh --model flash-next --ple int6` se construye la carpeta overlay junto al checkpoint y se arranca el servidor en `127.0.0.1:8000`, sin tocar el resto del stack.
- Evaluación de calidad de cuantización: útil para comparar la salida INT6 frente a FP8 en tareas de generación con contexto largo, ya que la model card indica que las comprobaciones de calidad pasaron en ambos checkpoints.
- Despliegue de Swift1.5 con la misma tabla: el paquete sirve tanto para Flash-Next como para Swift1.5, lo que simplifica la gestión de artefactos en un parque heterogéneo.
- Entornos de investigación con hardware Ampere: al estar orientado a sm86, encaja en clústeres de RTX 3090 donde no hay GPUs Hopper ni presupuesto para FP8 en RAM de host.
- Integración en pipelines internos con Merlin: cualquier servicio que ya use el motor Merlin 3.0.1 o superior puede adoptar el paquete cambiando únicamente el flag `--ple int6`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta la comparación de memoria de host:

| Tabla de n-gramas en RAM de host | Flash-Next, Swift1.5 |
|---|---|
| FP8 (en el checkpoint) | 47,68 GiB |
| INT6 (este paquete) | 38,74 GiB |

El resto de métricas (latencia, throughput, calidad) no se detallan; la model card afirma que las comprobaciones de calidad pasaron en ambos checkpoints y que el pool de KV, las sesiones y los perfiles de GPU son idénticos a los de FP8.

## Requisitos de hardware

- RAM de host: 38,74 GiB para la tabla con INT6; el mínimo estimado de Flash-Next con INT6 es de unos 60 GiB (estimación del autor, no probada en arranque), con 96 GiB como referencia.
- Disco: aproximadamente 41,6 GB para el paquete, adicionales al checkpoint FP8, que debe permanecer instalado.
- GPU: orientado a Ampere sm86, con la RTX 3090 como objetivo declarado; la matriz de hardware completa está en la documentación del motor Merlin.
- VRAM: no disponible en la información proporcionada; depende del checkpoint W4A16 y de la configuración de perfiles de GPU de Merlin.
- Motor: Merlin 3.0.1 o superior; vLLM estándar no lee este paquete.
- Despliegue: `git clone --branch merlin-v3.0.2.5 --depth 1 https://github.com/halt95/merlin-engine.git`, seguido de `./setup.sh --model flash-next --ple int6` (o `--model swift1.5`). El servidor se levanta en `127.0.0.1:8000`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (paquetes de cuantización de tablas PLE para Merlin). Como referencia interna del propio autor, la alternativa es la tabla FP8 incluida en el checkpoint:

| Variante | Precisión de la tabla PLE | RAM de host | Disponibilidad |
|---|---|---|---|
| Tabla FP8 del checkpoint | FP8 | 47,68 GiB | Por defecto en el checkpoint |
| Este paquete | INT6, grupos de 32 | 38,74 GiB | Repositorio halt95, requiere Merlin |

## Limitaciones y advertencias

- No es un modelo autónomo: sin un checkpoint Flash-Next o Swift1.5 W4A16 de Merlin no se puede ejecutar.
- No funciona con vLLM estándar; requiere Merlin 3.0.1 o superior.
- El checkpoint Swift1.5-Huihui-Qwen3.8-Flash-Next-W4A16-Merlin no es compatible y debe servirse con `--ple fp8`.
- El mínimo de RAM de host de unos 60 GiB es una estimación del autor y no se ha probado en arranque real.
- La cuantización INT6 puede introducir degradación de calidad frente a FP8; la model card solo indica que las comprobaciones de calidad pasaron, sin métricas publicadas.
- Idiomas: solo inglés según los metadatos, lo que limita su uso en castellano u otras lenguas.
- Licencia Qwen Community 1.0: es necesario revisar sus términos antes de un uso comercial, ya que puede imponer restricciones adicionales.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; son los heredados del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción por terceros.
- Fecha de creación del repositorio (2026-11-01) y actualización (2026-12-07): verificar que la versión del motor Merlin referenciada sigue disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/halt95/Qwen3.8-Flash-Next-PLE-INT6-Merlin
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint Flash-Next para Merlin: https://huggingface.co/halt95/Qwen3.8-Flash-Next-W4A16-Merlin
- Checkpoint Swift1.5 para Merlin: https://huggingface.co/halt95/Swift1.5-Qwen3.8-Flash-Next-W4A16-Merlin
- Checkpoint Swift1.5-Huihui (no compatible con INT6): https://huggingface.co/halt95/Swift1.5-Huihui-Qwen3.8-Flash-Next-W4A16-Merlin
- Motor Merlin: https://github.com/halt95/merlin-engine
- Changelog de Merlin v3.0.2.5: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/docs/CHANGELOG.md
- Matriz de hardware de Merlin: https://github.com/halt95/merlin-engine/blob/merlin-v3.0.2.5/docs/merlin/hardware-matrix.md
- Licencia Qwen Community 1.0: https://huggingface.co/halt95/Qwen3.8-Flash-Next-PLE-INT6-Merlin/blob/main/LICENSE
