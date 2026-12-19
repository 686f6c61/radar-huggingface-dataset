# linjian257/DFLASH3-NB

## Resumen

DFLASH3-NB es un modelo borrador (*draft model*) para decodificacion especulativa, disenado especificamente para acelerar la inferencia del modelo objetivo Qwen4-35B-A3B. Lo publica el usuario de Hugging Face linjian257 y deriva de los pesos de RadixArk/Qwen4-35B-A3B-Dflash2 bajo licencia Apache 2.0. No es un modelo autonomo: propone tokens candidatos que el modelo objetivo verifica, de modo que no puede generar respuestas por si solo.

Su proposito es reducir la latencia en cargas de trabajo que generan texto estructurado, en particular nombres de herramientas y argumentos JSON en escenarios de *tool calling*. Con 395.158.784 parametros en BF16 (fichero de pesos de 790.326.456 bytes, repositorio de 0,8 GB), el borrador es aproximadamente dos ordenes de magnitud mas pequeno que el modelo objetivo de 35.000 millones de parametros totales, lo que permite verificar varios tokens propuestos por cada paso del modelo grande.

El modelo se publica en formato Safetensors con un `config.json` y un `model.safetensors.index.json` que apunta al fichero `DFLASH3-NB.safetensors`. Su relevancia radica en que la decodificacion especulativa es una de las tecnicas mas efectivas para mejorar el *throughput* en produccion sin modificar la calidad del modelo objetivo, y este borrador esta especializado en el dominio de salidas estructuradas donde la tasa de aceptacion suele ser alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (borrador para decodificacion especulativa, formato `DFlash2DraftModel`) |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la determina el modelo objetivo y el runtime) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), con `config.json` y `model.safetensors.index.json` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del borrador. La model card indica que se carga mediante un motor compatible con el formato `DFlash2DraftModel` y que actua como modelo auxiliar de decodificacion especulativa: propone tokens que el modelo objetivo Qwen4-35B-A3B verifica. Los pesos y la configuracion son versiones modificadas de RadixArk/Qwen4-35B-A3B-Dflash2, con copyright 2026 de RadixArk, distribuidos bajo Apache 2.0.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio mecanismo de decodificacion especulativa. El modelo esta orientado a generar texto estructurado, especialmente nombres de herramientas y argumentos JSON, lo que sugiere un entrenamiento enfocado en ese dominio, aunque el detalle no esta disponible.

## Capacidades

- Decodificacion especulativa como modelo borrador para Qwen4-35B-A3B: propone tokens candidatos que el modelo objetivo verifica.
- Generacion de texto estructurado, con enfasis en nombres de herramientas y argumentos JSON para *tool calling*.
- Integracion en motores de inferencia que soporten el formato `DFlash2DraftModel`.
- No es un modelo autonomo: requiere un modelo objetivo compatible y un motor de inferencia para generar respuestas.
- No se documentan capacidades de razonamiento, codigo, matematicas, vision, audio, agentes o multilingues mas alla de su funcion como borrador.
- No se documenta soporte de *thinking mode* ni etiquetas think.

## Casos de uso

- Aceleracion de agentes con *tool calling*: el borrador propone tokens para nombres de funciones y argumentos JSON, y el modelo objetivo verifica; en cargas con salidas estructuradas la tasa de aceptacion suele ser alta, reduciendo la latencia end-to-end.
- Pipelines de automatizacion con llamadas a funciones: al integrarse en un motor compatible, permite mantener la API y el tokenizer del modelo objetivo mientras se acelera la generacion de argumentos de herramientas.
- Servicios de atencion al cliente con salidas estructuradas: cuando el modelo objetivo debe emitir JSON para enrutar tickets o consultar sistemas, el borrador especializado reduce el numero de pasos de verificacion necesarios.
- Generacion de codigo con invocaciones a herramientas: en asistentes de programacion que llaman a funciones externas, el borrador acelera la emision de nombres y parametros de llamada.
- Evaluacion comparativa de latencia en produccion: la model card recomienda comparar la latencia end-to-end con las mismas peticiones y verificar que la funcion seleccionada y sus argumentos son correctos.
- Despliegue en motores de inferencia con decodificacion especulativa: se carga el modelo objetivo y se configura el directorio del borrador como `./DFLASH3-NB`, manteniendo `config.json`, `model.safetensors.index.json` y `DFLASH3-NB.safetensors` juntos.
- Validacion de integridad de pesos: el repositorio publica el SHA-256 de `DFLASH3-NB.safetensors` (`826809f83a81f793e33abf1e5be28f3172465dd02d6a41642c4f5e66d40897c5`) para verificar la descarga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica que el *throughput* depende del prompt, los ajustes de muestreo, el hardware y la tasa de aceptacion del borrador, pero no proporciona cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 395.158.784 parametros en BF16, el fichero de pesos ocupa 790.326.456 bytes (aproximadamente 0,79 GB), por lo que el borrador anade menos de 1 GB de memoria en BF16.
- GPU recomendadas: no disponibles; dependen del modelo objetivo Qwen4-35B-A3B y del motor de inferencia.
- Cabe en GPU de consumo: el borrador por si solo si, pero el modelo objetivo de 35.000 millones de parametros totales condiciona el requisito total de memoria.
- Opciones de despliegue: motores de inferencia compatibles con el formato `DFlash2DraftModel`. No se detallan nombres concretos de motores en la informacion disponible.
- Latencia y throughput estimados: no disponibles; la model card recomienda medir la latencia end-to-end en las mismas peticiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFLASH3-NB | 395.158.784 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B (modelo objetivo) | 35B totales (A3B) | no disponible | no disponible | no disponible | no disponible |

DFLASH3-NB deriva directamente de RadixArk/Qwen4-35B-A3B-Dflash2, por lo que la comparativa mas directa es con ese modelo base. No se dispone de datos de rendimiento ni de contexto para ninguno de los tres modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un modelo objetivo compatible (Qwen4-35B-A3B) y un motor de inferencia que soporte el formato `DFlash2DraftModel`.
- La longitud de contexto y los tipos de entrada soportados los determina el modelo objetivo y el runtime, no el borrador.
- El *throughput* depende del prompt, los ajustes de muestreo, el hardware y la tasa de aceptacion del borrador; no hay cifras publicadas.
- En uso con herramientas, la model card advierte de que hay que validar los argumentos y los permisos en la aplicacion antes de ejecutar una herramienta.
- No se documentan sesgos conocidos ni riesgo de alucinacion especifico, pero al ser un borrador, los tokens propuestos son verificados por el modelo objetivo.
- Algunos cargadores compatibles pueden requerir un unico fichero llamado `model.safetensors`; en ese caso hay que crear un directorio separado con una copia de `config.json` y una copia de `DFLASH3-NB.safetensors` renombrada a `model.safetensors`, dejando el indice en el directorio original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de uso en produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion; los pesos y la configuracion son versiones modificadas de RadixArk/Qwen4-35B-A3B-Dflash2, copyright 2026 RadixArk. El modelo objetivo se distribuye por separado.

## Enlaces

- Hugging Face: https://huggingface.co/linjian257/DFLASH3-NB
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
