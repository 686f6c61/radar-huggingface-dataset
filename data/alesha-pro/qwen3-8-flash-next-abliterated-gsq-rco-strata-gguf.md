# alesha-pro/Qwen3.8-Flash-Next-abliterated-GSQ-RCO-Strata-GGUF

## Resumen

Qwen3.8-Flash-Next-abliterated-GSQ-RCO-Strata-GGUF es un paquete de cuantizaciones GGUF de muy baja precision (entre 2,4 y 3,5 bits por peso) del modelo Qwen3.8-Flash-Next, publicado por el usuario alesha-pro. El modelo base lo desarrolla el equipo Qwen y las cuantizaciones originales las produce el laboratorio ISTA-DASLab mediante sus tecnicas GSQ (cuantizacion con busqueda de escalas) y RCO (optimizacion de rotacion de canales). Este repositorio no re-cuantiza nada: copia byte a byte cuatro variantes (Q2_0, IQ2_XS, IQ3_XXS, IQ3_S) y anade un unico fichero de 480 KB con una direccion de rechazo extraida del checkpoint abliterado de huihui-ai.

La innovacion del paquete es permitir ejecutar el modelo en una sola GPU de consumo aplicando en tiempo de inferencia una proyeccion que elimina la direccion de rechazo del flujo residual, sin modificar los pesos. Para ello se apoya en Strata, un runtime derivado de llama.cpp que implementa la operacion `h = h - (h . r) r` tras cada capa seleccionada, ademas de decodificacion especulativa con la capa MTP del checkpoint original. El resultado es un modelo de 120.320 millones de parametros totales (arquitectura MoE, segun el esquema de pesos) que cabe en equipos de 48-64 GB de RAM mas una GPU de 12 GB o mas.

Es relevante ahora porque demuestra un patron de despliegue de modelos grandes en hardware de consumo: cuantizacion extrema con recuperacion de calidad medida (KL frente a BF16 y coincidencia de top-1), control vectorial en runtime y decodificacion especulativa, todo con el modelo multimodal image-text-to-text intacto mediante un proyector de vision en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el esquema de pesos y la capa MTP; detalles finos no disponibles |
| Parametros totales | 120.320 millones (120,32 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han medido decodificaciones con prompts de hasta 131K tokens) |
| Tipos de cuantizacion | GGUF Q2_0 (2,40 bpw), IQ2_XS (2,50 bpw), IQ3_XXS (3,00 bpw), IQ3_S (3,50 bpw) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como `other` en el repo) |
| Formato de pesos | GGUF (dos shards por tamano; shard 2 es la tabla de n-gramas, identica en las cuatro carpetas), mas proyector de vision `mmproj-Qwen3.8-Flash-Next-BF16.gguf` y vector de control GGUF de 480 KB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.8-Flash-Next, un transformer con mezcla de expertos de 120.320 millones de parametros totales. La informacion disponible no detalla el numero de parametros activos por token, la composicion del dataset de preentrenamiento ni las fases de alineamiento (RLHF/DPO); esos datos deben consultarse en la model card del checkpoint original de Qwen. El repositorio incluye una capa de decodificacion especulativa MTP (multi-token prediction) que Strata descarga aparte (unos 6 GB desde el checkpoint original de Qwen) y usa para acelerar la generacion.

La parte especifica de este paquete es la cuantizacion GSQ-RCO de ISTA-DASLab, que aplica busqueda de escalas de cuantizacion (GSQ, paper arXiv:2604.18556) y optimizacion de rotacion de canales (RCO, paper arXiv:2605.00649) para reducir el dano a baja precision. Sobre esa base, alesha-pro anade un control vector: una direccion unitaria `r` derivada del checkpoint abliterado de huihui-ai, que en ese checkpoint se aplico como edicion de rango uno sobre 144 tensores que escriben en el flujo residual (`W_new = W - r (r^T W)`). En Strata la misma operacion se hace en runtime proyectando el flujo completo tras cada capa del rango indicado (por defecto capas 1-47; tambien probado 4-44), con `--cvec-mode project` y `--cvec-dir per-layer`. Limitacion tecnica declarada: la capa 0 no se puede controlar y la proyeccion afecta tambien a las contribuciones del embedding y de los n-gramas.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline es image-text-to-text, con proyector de vision en BF16 separado de los pesos cuantizados.
- Procesamiento de imagenes y texto combinados en una misma conversacion, manteniendo la torre de vision a precision completa.
- Decodificacion especulativa mediante capa MTP, que acelera la generacion respecto a la decodificacion autoregresiva estandar.
- Modo sin censura via control vector: elimina la direccion de rechazo en runtime y es desactivable con `"experimental_speed_projection": false`, que ejecuta el modelo original sin la proyeccion.
- Servidor compatible con APIs de OpenAI (`/v1`) y Anthropic (`/v1/messages`) a traves de Strata.
- Contexto largo en la practica: se han medido velocidades de decodificacion con prompts de 32K y hasta 131K tokens.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue de un modelo de 120 B en una workstation de consumo: con IQ3_S (83,6 GB de descarga, 50 GB de expertos en RAM) y una GPU de 12 GB o mas, se puede servir el modelo en local sin infraestructura de centro de datos. Adecuado para laboratorios con presupuesto limitado.
- Investigacion sobre alineamiento y rechazo: el vector de control permite comparar el mismo modelo con y sin la direccion de rechazo activada, aislando el efecto de la intervencion sin reentrenar ni re-cuantizar, lo que facilita estudios reproducibles de comportamiento.
- Procesamiento de documentos con imagenes: al conservar el proyector de vision en BF16, sirve para tareas de image-text-to-text como extraccion de datos de capturas, formularios o figuras tecnicas en un pipeline local.
- Evaluacion de cuantizacion extrema: las cuatro variantes con metricas de KL frente a BF16 y coincidencia de top-1 permiten medir el compromiso calidad/velocidad antes de fijar una variante en produccion.
- Generacion acelerada con prompts largos: IQ2_XS decodifica entre un 45 % y un 70 % mas rapido que IQ3_S en prompts de hasta 131K, util para resumenes de repositorios o transcripciones extensas donde prima la latencia.
- Integracion en aplicaciones existentes: el servidor expone endpoints compatibles con OpenAI y Anthropic, de modo que clientes ya escritos pueden apuntar a `http://127.0.0.1:8080` sin cambios de codigo.
- Prototipado de asistentes multimodales sin conexion: todo el stack (runtime, pesos, proyector, vector) se descarga y ejecuta en local, lo que encaja en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas son las de fidelidad de cuantizacion y velocidad medidas por el autor en una RTX 3090:

| Tamano | Bits por peso | Descarga | Expertos en RAM | KL frente a BF16 Huihui | Top-1 igual que BF16 | Decodificacion con prompt de 32K |
|---|---:|---:|---:|---:|---:|---:|
| Q2_0 | 2,40 | 66,4 GB | 34 GB | no medido | no medido | no medido |
| IQ2_XS | 2,50 | 68,0 GB | 35,5 GB | 0,193 | 88 % | 87 tokens/s |
| IQ3_XXS | 3,00 | 75,8 GB | 43 GB | no medido | no medido | no medido |
| IQ3_S | 3,50 | 83,6 GB | 50 GB | 0,075 | 93 % | 59 tokens/s |

IQ3_S se mantiene mas cerca del modelo completo (KL 0,075 y 93 % de coincidencia top-1); IQ2_XS decodifica entre un 45 % y un 70 % mas rapido en prompts de hasta 131K. ISTA-DASLab describe Q2_0 como la variante mas rapida de las cuatro.

## Requisitos de hardware

- GPU NVIDIA o AMD con 12 GB de VRAM o mas (requisito declarado por Strata); las medidas se tomaron en una RTX 3090.
- RAM del sistema: 48 GB para Q2_0 e IQ2_XS, 64 GB para IQ3_XXS e IQ3_S, segun la configuracion recomendada por Strata.
- Almacenamiento: el repo completo ocupa 208,4 GB; cada variante descarga entre 66,4 y 83,6 GB, mas el proyector de vision BF16 y la capa MTP de aproximadamente 6 GB.
- Cabe en GPU de consumo en el sentido de que la VRAM requerida es de 12 GB o mas, pero el grueso de los expertos reside en RAM del sistema; no es una carga integra en VRAM.
- Despliegue: Strata (runtime derivado de llama.cpp con soporte de control vectors y decodificacion especulativa). llama.cpp estandar carga los GGUF, pero su implementacion de `--control-vec` no cubre la funcionalidad completa descrita.
- Throughput medido: 59 tokens/s con IQ3_S y 87 tokens/s con IQ2_XS en decodificacion con prompt de 32K en RTX 3090.
- Advertencia de rendimiento: en algunas configuraciones (por ejemplo RTX 4090 con Strata 0.1.39) el rango de capas 4-44 provocaba una caida grande de velocidad de decodificacion; por eso el rango por defecto es 1-47.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este paquete (Qwen3.8-Flash-Next GSQ-RCO + vector) | 120,32 B totales | no disponible | GGUF 2,4-3,5 bpw | qwen-community-license-1.0 | Multimodal, control vector en runtime, MTP |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | 120,32 B totales | no disponible | GGUF 2,4-3,5 bpw | qwen-community-license-1.0 | Mismos pesos sin el vector de control; incluye benchmarks propios |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated | 120,32 B totales | no disponible | BF16 (checkpoint completo) | no disponible | Edicion de rango uno horneada en 144 tensores; requiere mucha mas memoria |
| alesha-pro/Huihui-Qwen3.8-Flash-Next-abliterated-exl3-4bit-hq_h6_ng6 | 120,32 B totales | no disponible | EXL3 4 bits | no disponible | Misma edicion abliterada horneada en los pesos, formato EXL3 |

## Limitaciones y advertencias

- La licencia qwen-community-license-1.0 impone condiciones especificas para uso comercial; hay que revisar el fichero LICENSE antes de desplegar en produccion.
- El modelo es una modificacion abliterada: elimina la direccion de rechazo del flujo residual, lo que reduce las barreras de seguridad del modelo original. No es adecuado para aplicaciones orientadas al publico sin filtros externos.
- La proyeccion en runtime no es identica a la edicion horneada en pesos: afecta tambien a las contribuciones del embedding y de los n-gramas, y la capa 0 queda sin control.
- Riesgo de alucinacion: la cuantizacion a 2,5-3,5 bits introduce degradacion medible (KL 0,193 y 88 % de coincidencia top-1 en IQ2_XS); en tareas sensibles a la fidelidad conviene IQ3_S o precision mayor.
- Solo se han medido IQ3_S e IQ2_XS; Q2_0 e IQ3_XXS se distribuyen tal como los publico ISTA-DASLab y no han sido verificados por el autor del paquete.
- El instalador de Strata no se probo de extremo a extremo segun la model card; el autor construyo el motor desde la fuente fijada y lo arranco con los mismos argumentos.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue sin evaluacion propia.
- El rendimiento depende fuertemente del rango de capas del control vector y de la version de Strata; hay que validar la configuracion en el hardware objetivo.
- La capa MTP se descarga del checkpoint original de Qwen, lo que anade dependencia de red y de licencia en el primer arranque.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alesha-pro/Qwen3.8-Flash-Next-abliterated-GSQ-RCO-Strata-GGUF
- Repositorio base de cuantizaciones: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint abliterado de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated
- Cuantizaciones EXL3 del mismo autor: https://huggingface.co/alesha-pro/Huihui-Qwen3.8-Flash-Next-abliterated-exl3-4bit-hq_h6_ng6
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Runtime Strata: https://github.com/Niko1221/Strata
