# alesha-pro/Muse-Glimmer-1.5-30B-Uncensored-Strata

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Strata es un paquete todo-en-uno publicado por alesha-pro que agrupa copias sin modificar de los pesos upstream del modelo multimodal Muse-Glimmer 1.5 30B (Meta Superintelligence Labs) junto con las cuantizaciones mixtas GSQ-RCO de ISTA-DASLab y un vector de direccion de rechazo de 1,36 MB. El paquete esta pensado para ejecutarse en GPU de consumo (Ampere en adelante, desde 12 GB) mediante el motor de inferencia Tundra v0.1.0, construido sobre Strata.

El objetivo del repositorio no es publicar un modelo nuevo, sino ofrecer una distribucion "llave en mano": GGUFs GSQ-RCO (`IQ2_XS`, `IQ2_S`, `IQ3_XXS`, `IQ3_S`), pesos INT4 empaquetados oficiales de Meta, borradores DFlash-2 para decodificacion especulativa, proyectores de vision `mmproj` y un vector de control que permite activar o desactivar el modo sin censura en tiempo de ejecucion con el flag `--cvec` en tarjetas `sm_86`. El pipeline declarado es `image-text-to-text`, con licencia Apache 2.0 y 143.290 descargas registradas.

La relevancia actual radica en que demuestra una via para servir un modelo de 30B con contexto de 256K en VRAM muy limitada (11,8 GB con `IQ2_XS`, 11,76 GB con `IQ3_XXS`) y con throughput declarado de 420-455 tok/s en codigo sobre una unica RTX 3090, sin NVLink.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer multimodal; no se detalla en la informacion proporcionada) |
| Parametros totales | 30B (segun el nombre del modelo; el recuento de parametros del repo figura como sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K (soportado por los GGUFs GSQ-RCO segun la model card) |
| Tipos de cuantizacion | IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S (GSQ-RCO mixta); INT4 empaquetado (pesos oficiales de Meta); Q4_K (borrador DFlash-2); Q8_0 y BF16 (proyectores `mmproj`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (y pesos INT4 empaquetados de Meta) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (`meta-models/Muse-Glimmer-1.5-30B`): no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas o cabezas. Lo que si se documenta es el esquema de cuantizacion y despliegue: los pesos oficiales INT4 de Meta son de tipo QAT (quantization-aware training), y las variantes GSQ-RCO de ISTA-DASLab emplean cuantizacion mixta de precision por capa ("GSQ" por precision seleccionada de forma optimizada, "RCO" por la asignacion resultante), acompanadas de mapas de asignacion de tensores (`tensor-allocation/*.rco-alloc`).

Tampoco se proporcionan datos de entrenamiento: no hay cifras de tokens, composicion del dataset ni confirmacion de etapas de RLHF o DPO. Si se documenta la existencia de un borrador DFlash-2 (`dflash-Muse-Glimmer-1.5-30B-Q4_K.gguf`, 1,65 GB) que habilita decodificacion especulativa, y de proyectores de vision `mmproj` en Q8_0 (2,06 GB) y BF16 (3,85 GB) para el soporte de imagen. El componente "uncensored" no se aplica reescribiendo pesos, sino mediante un vector de direccion de rechazo (archivo `direction.1` a `direction.51`, 1,36 MB, SHA-256 `9665431790c4797100c66a4c48a0e548ee8cb06e43db078e3841bfbdd9d165fe`) que se activa en tiempo de ejecucion.

## Capacidades

- Generacion de texto y conversacion multimodal (`image-text-to-text`) mediante los proyectores `mmproj`.
- Contexto extenso de hasta 256K tokens, con ajuste documentado en 10,56-14,89 GB de VRAM segun la cuantizacion compilada y si se anade el borrador DFlash-2.
- Decodificacion especulativa con DFlash-2 (borrador Q4_K de 1,65 GB), orientada a aumentar el throughput en tarjetas Ampere.
- Modo "uncensored" conmutable en tiempo de ejecucion mediante `--cvec` en GPU `sm_86`; la evaluacion del autor reporta 0/64 rechazos en Harmful-Val.
- Servidor compatible con la API de OpenAI integrado en Tundra v0.1.0, con soporte de Linux x86_64 y Windows 10/11 x64.
- Despliegue multi-GPU documentado hasta 4x RTX 3090 usadas sin NVLink.
- Soporte de `llama.cpp` para los GGUFs y los proyectores `mmproj` (segun se menciona en la tabla de contenidos del repo).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, thinking mode ni audio.

## Casos de uso

- **Servicio multimodal en GPU de consumo**: desplegar un modelo de 30B con entrada de imagen y texto sobre una RTX 3090 o RTX 4080 de 12-16 GB usando `IQ2_XS` o `IQ3_XXS`, con la API OpenAI de Tundra como capa de servicio.
- **Analisis de documentos extensos**: aprovechar la ventana de 256K tokens para procesar informes, expedientes o libros completos en una sola peticion, manteniendo el consumo dentro de los 11,8-14,9 GB de VRAM que documenta la model card.
- **Prototipado de asistentes de vision**: usar los `mmproj` Q8_0/BF16 para tareas de descripcion de imagenes, extraccion de informacion de capturas o lectura de graficos sin depender de APIs en la nube.
- **Inferencia de codigo de alto throughput**: el rendimiento declarado de 420-455 tok/s en codigo con 1x RTX 3090 y DFlash-2 lo hace adecuado para entornos de autocompletado o generacion masiva de codigo en local.
- **Investigacion sobre alineacion y rechazo**: el vector de direccion conmutable permite comparar el comportamiento con y sin direccion de rechazo sobre el mismo checkpoint, util para estudios de eval de seguridad (el autor reporta 0/64 rechazos en Harmful-Val).
- **Clusters economicos sin NVLink**: el repositorio documenta configuraciones de hasta 4x RTX 3090 usadas sin NVLink, lo que sirve para escalar un servicio de inferencia con hardware de segunda mano.
- **Evaluacion de cuantizacion mixta**: comparar `IQ2_XS`, `IQ2_S`, `IQ3_XXS` e `IQ3_S` sobre la misma tarea para medir el compromiso calidad/memoria (el autor senala `IQ3_XXS` como el punto dulce con un 99,7 % de calidad y 14,10 GB con 256K + DFlash).

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Throughput en codigo | 420-455 tok/s | 1x RTX 3090, motor Tundra v0.1.0 |
| Contexto maximo | 256K | `IQ2_XS`: 10,56 GB (solo); `IQ3_XXS`: 11,76 GB (solo) |
| Contexto + decodificacion especulativa | 128K o 256K | `IQ2_XS` 128K + DFlash: 11,68 GB; `IQ3_XXS` 256K + DFlash: 14,10 GB; `IQ3_S` 256K + DFlash: 14,89 GB |
| Calidad relativa de cuantizacion | 99,7 % | `IQ3_XXS`, segun el autor |
| Refusals en Harmful-Val | 0/64 | Con vector de rechazo activado (`--cvec`) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas son las de despliegue y la evaluacion de rechazo citadas en la model card.

## Requisitos de hardware

- **VRAM para inferencia**: 8,30 GB en GPU con `IQ2_XS` (10,99 GB en disco), 9,12 GB con `IQ2_S`, 9,94 GB con `IQ3_XXS` y 10,75 GB con `IQ3_S`. Con DFlash-2 anadido y 256K de contexto, entre 11,68 y 14,89 GB segun variante. Los proyectores de vision anaden 2,06 GB (Q8_0) o 3,85 GB (BF16) en disco.
- **GPU recomendadas**: RTX 3090 (Ampere `sm_86`) es el objetivo primario del motor Tundra; se documentan configuraciones desde 12 GB y 16 GB en una sola tarjeta hasta 4x RTX 3090 sin NVLink.
- **Consumer GPU**: si cabe en tarjetas de 12 GB con `IQ2_XS` y 16 GB con `IQ3_XXS`/`IQ3_S`; en tarjetas de 16 GB tambien cabe el contexto de 256K mas el borrador.
- **Opciones de despliegue**: Tundra v0.1.0 (binarios precompilados para Linux x86_64 y Windows 10/11 x64, servidor compatible con la API de OpenAI), `llama.cpp` (soporte de GGUF y `mmproj`), y los pesos INT4 empaquetados de Meta en formato safetensors.
- **Latencia y throughput**: 420-455 tok/s en generacion de codigo sobre una RTX 3090 con Tundra; no se documenta latencia por token ni throughput en otras tarjetas.
- **Acceso al modo uncensored**: el flag `--cvec` esta documentado para tarjetas `sm_86` en Linux.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| alesha-pro/Muse-Glimmer-1.5-30B-Uncensored-Strata | 30B | 256K | GGUF GSQ-RCO, INT4 empaquetado, safetensors | Apache 2.0 | Paquete comunitario con vector de rechazo conmutable y motor Tundra |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | safetensors | Apache 2.0 heredada | Checkpoint original de Meta Superintelligence Labs, sin vector de rechazo |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B | no disponible | INT4 empaquetado (QAT) | Apache 2.0 heredada | Pesos INT4 oficiales de Meta, incluidos sin modificar en este repo |
| ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF | 30B | 256K | GGUF `IQ2_XS` a `IQ3_S`, DFlash Q4_K, `mmproj` | no disponible | Upstream de las cuantizaciones GSQ-RCO y borradores incluidos aqui |

La comparativa se limita al linaje del propio modelo: no se dispone de datos sobre alternativas de otras familias con los que contrastar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- No se dispone de informacion sobre arquitectura, datos de entrenamiento ni idiomas soportados; cualquier decision de produccion basada en estas caracteristicas requiere consultar la model card upstream de `meta-models/Muse-Glimmer-1.5-30B`.
- Los pesos estan cuantizados a precision mixta muy baja (`IQ2_XS` hasta 2 bits efectivos): el propio autor indica un 99,7 % de calidad en `IQ3_XXS`, lo que implica degradacion no nula respecto al checkpoint original.
- El modo "uncensored" elimina la direccion de rechazo: la evaluacion del autor reporta 0/64 rechazos en Harmful-Val, por lo que el modelo puede producir contenido danino si no se anaden salvaguardas externas. No es un modelo por defecto seguro para aplicaciones de cara al publico.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de fidelidad ni evaluaciones de sesgo en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar que los pesos base de Meta y las cuantizaciones de ISTA-DASLab no anaden restricciones adicionales.
- El rendimiento de 420-455 tok/s y la activacion `--cvec` estan ligados al motor Tundra v0.1.0 y a GPU `sm_86`; no se garantiza en otros backends ni en arquitecturas distintas.
- Las etiquetas de contexto (256K) dependen de la tecnica de cuantizacion: `IQ2_XS` solo cabe a 128K si se anade el borrador DFlash-2.
- El recuento de parametros del repositorio figura como "sin verificar" por el propio aviso de Hugging Face; el dato de 30B proviene del nombre del modelo.
- Tamano del repositorio: 74,2 GB, con multiples variantes duplicadas; conviene descargar solo los ficheros necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-Uncensored-Strata
- Motor Tundra: https://github.com/alesha-pro/Tundra
- Release v0.1.0 de Tundra: https://github.com/alesha-pro/Tundra/releases/tag/v0.1.0
- Motor Strata: https://github.com/Niko1221/Strata
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pesos INT4 oficiales: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Borrador INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Cuantizaciones GSQ-RCO: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Direccion de rechazo: https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction
- Perfil del autor del paquete: https://huggingface.co/alesha-pro
- Perfil de ISTA-DASLab: https://huggingface.co/ISTA-DASLab
