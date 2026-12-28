# alesha-pro/Mistral-5-Nano-95B-A7B-Uncensored-Strata

## Resumen

Mistral-5-Nano-95B-A7B-Uncensored-Strata es un paquete de inferencia empaquetado por el usuario alesha-pro sobre los pesos oficiales de Mistral 5 Nano (`95B-A7B`, en cuantizacion nativa MXFP4), un modelo MoE de Mistral AI. El repositorio no modifica los pesos: los shards de safetensors (unos 59 GiB) son copia byte a byte de `mistralai/NemoChonk-Nano-95B-A7B-Preview` en la revision `734979ee6f2e51b194a223139ce58b00f7a6dde2`, verificables con `SHA256SUMS`. Lo que aÃ±ade el paquete es una infraestructura de ejecucion concreta: el motor Tundra v0.1.0 (construido sobre Strata), un vector de control de rechazo de 1,0 MB en formato NCV1 y utilidades de despliegue para GPUs Ampere (`sm_86`).

La pieza diferencial es la eliminacion reversible de rechazos mediante un vector de control (`--cvec`), derivado de `abliteration_edit.safetensors` de `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` (bloques 8 a 35, rango 3, escala 1,15, calibrado a 0,7 en runtime). El autor reporta 0/64 rechazos en Harmful-Val con el vector activo. El modelo incluye la torre de vision Pixtral y una cabeza de borrador MTP dentro de los propios shards, lo que permite decodificacion especulativa sin ficheros adicionales.

Su relevancia practica es que ofrece un despliegue listo para tarjetas RTX 3090 de segunda mano: el autor reporta hasta 108,5 tok/s con una 3090 y 346,3 tok/s con cuatro 3090 sin NVLink, con kernels MXFP4 nativos para `sm_86` y binarios precompilados para Linux x86_64 y Windows 10/11 x64. El repositorio acumula 1054 descargas y 33 likes desde su creacion el 18 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con torre de vision Pixtral y cabeza de borrador MTP integradas |
| Parametros totales | 95B (segun la denominacion `95B-A7B`) |
| Parametros activos | 7B (segun la denominacion `95B-A7B`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo (59 GiB de pesos sin modificar) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`, `mistral-5-ecosystem-open-weight-license`) |
| Formato de pesos | safetensors (`consolidated-00001..00004-of-00004.safetensors`), indice `consolidated.safetensors.index.json`, tokenizador Tekken (`tekken.json`), vector de control NCV1 (`.ncb`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95B parametros totales con 7B activos, servido en cuantizacion nativa MXFP4 (formato de punto flotante de 4 bits con escalas compartidas por bloque), segun la propia model card y las etiquetas del repositorio. Los shards incluyen la torre de vision Pixtral y una cabeza de borrador MTP (multi-token prediction), lo que habilita vision y decodificacion especulativa dentro del mismo paquete de pesos. La arquitectura de atencion y el numero de capas no se detallan en la informacion disponible, aunque el vector de control abarca los bloques 8 a 35.

No hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplico RLHF o DPO. La unica informacion de post-entrenamiento se refiere al procedimiento de abliteracion: el vector de control se convierte desde `abliteration_edit.safetensors` de `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` (bloques 8 a 35, rango 3, `s = 1.15`) al formato NCV1 del motor y se calibra a escala 0,7 para uso en runtime. La eliminacion de rechazos es reversible desactivando la bandera `--cvec`.

## Capacidades

- Generacion de texto en modo base con el tokenizador Tekken.
- Vision: la torre Pixtral esta incluida en los shards; el autor indica "Vision + MTP built-in".
- Decodificacion especulativa mediante la cabeza MTP integrada.
- Razonamiento y generacion de codigo y matematicas: no hay evidencia en la informacion disponible mas alla de tratarse de un modelo Mistral de la familia 5 Nano; no se publican evaluaciones de estas areas.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la ficha de Hugging Face no declara idiomas.
- Modo sin rechazos activable con la bandera `--cvec`, con evaluacion declarada de 0/64 rechazos en Harmful-Val.
- Ejecucion en GPUs Ampere (`sm_86`) con binarios precompilados para Linux y Windows.

## Casos de uso

- Despliegue en estaciones de trabajo con RTX 3090 usadas: el paquete incluye binarios Tundra para Linux y Windows y kernels MXFP4 para `sm_86`, de modo que se puede arrancar un servidor de generacion sin compilar nada; el autor reporta hasta 108,5 tok/s en una sola 3090.
- Servicio de texto de alto rendimiento en 4x RTX 3090 sin NVLink: la configuracion reportada alcanza 346,3 tok/s, adecuada para servir peticiones concurrentes de generacion en un nodo economico.
- Evaluacion de robustez frente a rechazos: la bandera `--cvec` permite alternar entre comportamiento base y modo sin rechazos para comparar respuestas en un mismo entorno, con el evaluador de rechazo y coherencia descrito en la model card.
- Redaccion y analisis de documentos con componente visual: la torre Pixtral integrada permite procesar imagenes junto con texto sin cargar un modelo adicional.
- Investigacion sobre abliteracion y vectores de control: el vector NCV1 de 1,0 MB, derivado de un basis de rango 3 sobre los bloques 8 a 35, sirve como caso de estudio reproducible para medir el efecto de la proyeccion de rechazo en un MoE de 95B.
- Generacion acelerada con decodificacion especulativa: la cabeza MTP ya viene en los shards, por lo que se puede activar el borrador para reducir la latencia por token sin infraestructura extra.
- Inferencia en entornos de laboratorio con cuantizacion nativa MXFP4: permite medir el rendimiento real de MXFP4 en Ampere frente a otras cuantizaciones, manteniendo los pesos oficiales sin tocar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de evaluacion es la del indicador de la model card: Harmful-Val con 0/64 rechazos al activar el vector de control. Los datos de rendimiento disponibles son de velocidad de inferencia:

| Configuracion | Throughput reportado |
|---|---|
| 1x RTX 3090 | Hasta 108,5 tok/s |
| 4x RTX 3090 sin NVLink | Hasta 346,3 tok/s |

## Requisitos de hardware

- VRAM estimada: los pesos nativos MXFP4 ocupan unos 59 GiB; el repositorio completo pesa 63,3 GB. La model card no detalla el reparto por tarjeta, pero el caso de una sola RTX 3090 (24 GB) sugiere ejecucion con un mecanismo de offload o sharding no descrito en la informacion disponible.
- GPUs recomendadas: el motor esta orientado a Ampere (`sm_86`), explicitamente GeForce RTX 30 series y RTX A6000. El autor referencia configuraciones de 1x y 4x RTX 3090.
- Cabe en GPU de consumo: si, en RTX 3090 segun el autor, con las cifras de throughput citadas.
- Opciones de despliegue: Tundra v0.1.0 con el runner `tundra-nemochonk-sm86`, en paquetes precompilados para Linux x86_64 (glibc 2.34+, CUDA 12.8) y Windows 10/11 x64. Requiere Python 3.10+ y driver NVIDIA actual. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 108,5 tok/s con una RTX 3090 y hasta 346,3 tok/s con cuatro RTX 3090 sin NVLink. No se proporcionan cifras de latencia por token ni de tiempo a primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-Uncensored-Strata | 95B totales, 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | 108,5 tok/s en 1x 3090; 0/64 rechazos en Harmful-Val | Hugging Face, 1054 descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | no disponible | Pesos base oficiales |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales, 7B activos | no disponible | no disponible | no disponible | Hugging Face |

Los tres comparten los mismos pesos subyacentes; la diferencia es que el paquete Strata aÃ±ade el motor Tundra, el vector de control NCV1 y la evaluacion de rechazos. No se dispone de datos de benchmarks que permitan comparar el rendimiento en tareas de lenguaje con otros modelos.

## Limitaciones y advertencias

- La abliteracion puede degradar la coherencia y aumentar el riesgo de alucinacion; la model card declara una evaluacion de coherencia, pero no publica sus resultados en la informacion disponible.
- El vector de control esta calibrado a escala 0,7; otros valores de escala pueden cambiar el equilibrio entre rechazos y calidad.
- El modo sin rechazos elimina la negativa a responder peticiones daninas; no debe exponerse sin moderacion en produccion publica.
- La licencia es la Mistral 5 Ecosystem Open-Weight License, con campo `license: other`; las restricciones concretas de uso comercial figuran en `LICENSE.md` y no se detallan en la informacion disponible.
- No se declaran idiomas soportados; el comportamiento multilingue no esta verificado.
- La longitud de contexto no esta publicada.
- El despliegue depende de un motor de terceros (Tundra/Strata) y de kernels especificos para `sm_86`; no se documenta compatibilidad con GPUs Hopper o Blackwell.
- Los pesos tienen 59 GiB en MXFP4 y el paquete completo 63,3 GB, por lo que el almacenamiento y el ancho de banda de memoria son el cuello de botella en configuracion de una sola tarjeta.
- No hay informacion sobre sesgos conocidos ni sobre la composicion del entrenamiento.

## Enlaces

- [alesha-pro/Mistral-5-Nano-95B-A7B-Uncensored-Strata](https://huggingface.co/alesha-pro/Mistral-5-Nano-95B-A7B-Uncensored-Strata)
- [mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored](https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored)
- [Motor Tundra](https://github.com/alesha-pro/Tundra)
- [Release Tundra v0.1.0](https://github.com/alesha-pro/Tundra/releases/tag/v0.1.0)
- [Strata](https://github.com/Niko1221/Strata)
- [Mistral AI en Hugging Face](https://huggingface.co/mistralai)
