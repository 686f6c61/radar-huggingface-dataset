# dlaszlo/Qwen4-35B-A3B-opencode-adapted-Strata

## Resumen

Qwen4-35B-A3B-opencode-adapted-Strata es un paquete de pesos comunitario publicado por el usuario dlaszlo el 27 de diciembre de 2026. Deriva de la release GGUF netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF, que a su vez adapta el modelo Qwen4-35B-A3B de la familia Qwen 4 (arquitectura MoE, 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del identificador). El paquete no incorpora ningun reentrenamiento adicional: reorganiza los pesos cuantizados Q4_K_XL en un formato especifico para el runtime Strata, con una tabla de embeddings por capa separada, el pack de runtime, dos opciones de decodificacion especulativa y un proyector de imagen en BF16.

El modelo resuelve un problema de despliegue: permitir la ejecucion de un MoE grande adaptado a OpenCode (harness de codigo agente) dentro de una bifurcacion concreta del runtime Strata con motor experimental para Qwen4. La ventana de contexto configurada en la guia del autor es de 262.144 tokens. El repo ocupa 40,9 GB y se publica bajo licencia Apache 2.0, lo que habilita uso comercial sin restricciones de licencia del paquete.

Es relevante ahora porque ilustra una tendencia de finales de 2026: releases con pesos troceados y acoplados a un runtime propietario del autor. A diferencia de un GGUF unico compatible con llama.cpp, este paquete exige usar la bifurcacion de Strata de dlaszlo con el build `q4_lite` y el motor experimental de Qwen4. Los descargas y likes registrados en el Hub son 0 en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixto de Expertos (MoE); inferida de la nomenclatura Qwen4-35B-A3B |
| Parametros totales | 20.480.458.752 (metadatos del Hub); la nomenclatura del identificador indica 35B |
| Parametros activos | 3B segun la nomenclatura A3B; no hay cifra oficial en la informacion |
| Longitud de contexto | 262.144 tokens (valor de `--max-context` en la guia del autor) |
| Tipos de cuantizacion | Q4_K_XL (pesos principales), Q5_0 (tabla de embeddings por capa `ple-Q5_0.gguf`), BF16 (proyector de imagen `mmproj-Qwen4-35B-A3B-BF16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: `trunk40.gguf` y `ple-Q5_0.gguf`), pack propio de Strata (`pack/`), pesos de prediccion multi-token (`mtp-rt/`), drafter externo (`dflash2-mix.pack`) y `model.safetensors` de origen para el drafter |

## Arquitectura y entrenamiento

El modelo es un Mixto de Expertos de la familia Qwen 4. El articulo base Qwen4-35B-A3B indica 35.000 millones de parametros totales con 3.000 millones activos por token, aunque los metadatos del Hub registran 20.480.458.752 parametros en los pesos completos, discrepancia que el autor no explica en la model card disponible. `trunk40.gguf` contiene 40 capas principales y 1.021 tensores, y se acompana de una tabla separada de embeddings por capa (`ple-Q5_0.gguf`) que el runtime Strata carga con el parametro `--ple-gguf`. El pack `pack/` incluye datos densos, registros de conversion y offset byte a byte dentro de ese trunk concreto; el indice de expertos depende de esos offsets, por lo que trunk y pack no se pueden separar.

No se realizo ningun ajuste fino adicional sobre la adaptacion de OpenCode: el paquete es una conversion de formato. Las modificaciones respecto al GGUF fuente consisten en reorganizar los tensores en trunk y tabla PLE, empaquetar los metadatos del runtime y fusionar un drafter externo de DFlash2 (Mix DFlash2, de BlackwellBoy) para decodificacion especulativa alternativa. Se incluyen pesos de prediccion multi-token en `mtp-rt/`, que el autor indica como otra modalidad de decodificacion especulativa. El proyector de imagen BF16 permite a Strata conectar un lector de imagenes separado usando `trunk40.gguf` y `mmproj-Qwen4-35B-A3B-BF16.gguf`. No hay datos publicados sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en lengua general, heredados del modelo base Qwen4-35B-A3B.
- Generacion y edicion de codigo en un harness orientado a agentes (OpenCode) gracias a la adaptacion del modelo fuente.
- Soporte de vision mediante el proyector BF16 y el lector de imagenes de Strata (`vision.model` y `vision.mmproj`).
- Decodificacion especulativa con dos vias alternativas: prediccion multi-token (`mtp-rt/`) y drafter externo Mix DFlash2 (`dflash2-mix.pack`).
- Contexto de 262.144 tokens para tareas de repositorio completo y conversaciones largas.
- Capacidades de agente y razonamiento multi-paso implicitas en la adaptacion a OpenCode, sin detalle en la documentacion disponible.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Modo de razonamiento explicito con etiquetas think: no disponible.

## Casos de uso

- Asistente de repositorio completo: con 262.144 tokens de contexto se puede cargar un arbol de proyecto mediano y sostener tareas multi-turno de refactorizacion, con el harness OpenCode gestionando las llamadas a ficheros.
- Agentes de codigo de varios pasos: la adaptacion a OpenCode esta pensada para bucles de ejecucion y edicion, y el contexto largo reduce la necesidad de comprimir el historial de la sesion.
- Generacion de codigo con baja latencia en GPU de gama media: 3.000 millones de parametros activos por token hacen viable el despliegue en tarjetas de 24 GB con la cuantizacion Q4_K_XL y, ademas, se acelera con decodificacion especulativa.
- Analisis de imagenes tecnicas: diagramas de arquitectura, capturas de error o fotos de interfaz se envian al proyector BF16 y se comentan en una conversacion de contexto largo, por ejemplo para diagnosticar un fallo de compilacion a partir de una captura de traza.
- Revision de pull requests con contexto materializado: se concatenan el diff, el codigo afectado y la documentacion del modulo, y el modelo emite comentarios linea a linea.
- Documentacion tecnica asistida: generacion de notas de version, guias de migracion y explicaciones de diseno para modulos de un repositorio cargado en el contexto.
- Entornos de investigacion con decodificacion especulativa: la disponibilidad de dos drafters (MTP y DFlash2) permite comparar politicas de decodificacion sobre un mismo trunk y medir el impacto en el throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repo de 40,9 GB; el espacio en disco necesario es aproximadamente ese tamano mas el margen temporal de descarga.
- VRAM estimada para inferencia: el trunk Q4_K_XL de 20.480 millones de parametros ocupa del orden de 11,5 GB sumado al PLE Q5_0, el proyector BF16 y las cachés KV. El autor indica que los requisitos dependen de los ajustes de runtime seleccionados y no publica una cifra consolidada.
- El contexto de 262.144 tokens domina la demanda de memoria del KV cache; a esa longitud se necesitan tarjetas de data center con memoria unificada o repartida, tipo A100 80 GB o H100 80 GB.
- Con contexto reducido puede caber en GPU de consumo de 24 GB (RTX 4090, RTX 5090) o de 16 GB con cuantizacion adicional, pero no se documenta un perfil concreto.
- Despliegue: el paquete solo funciona con la bifurcacion de Strata de dlaszlo con el motor experimental de Qwen4 y el build `q4_lite`, cargando trunk, PLE, pack, tokenizer, mtp y el drafter opcional. Para llama.cpp, vLLM, Ollama o TGI hay que usar la release GGUF original de netprojects, no este paquete.
- Se recomienda activar como mucho una modalidad de drafting a la vez (MTP o Mix DFlash2, no ambas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dlaszlo/Qwen4-35B-A3B-opencode-adapted-Strata | 35B totales, 3B activos (segun nombre); 20.480M en metadatos | 262.144 | no disponible | Apache 2.0 | solo Strata |
| netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF | 35B totales, 3B activos | no disponible | no disponible | no disponible | GGUF compatible con llama.cpp |
| BlackwellBoy/Qwen4-35B-A3B-Mix-DFlash2 | 35B totales, 3B activos | no disponible | no disponible | no disponible | pesos safetensors para drafting |

## Limitaciones y advertencias

- Acoplamiento fuerte al runtime: el pack de Strata contiene offsets byte a byte del trunk `trunk40.gguf`; cualquier modificacion o recuantizacion del trunk invalida los indices de expertos y el drafter.
- El paquete no es compatible con llama.cpp ni con servidores estandar de inferencia, pese a usar ficheros GGUF como contenedor.
- El identificador del modelo anuncia 35B frente a los 20.480.458.752 parametros registrados en el Hub; conviene verificar el conteo real antes de planificar capacidad.
- Riesgo de alucinacion habitual en modelos de codigo y razonamiento cuando el contexto contiene ruido; no hay evaluaciones publicadas para cuantificar la tasa.
- Sesgos e idiomas: no hay informacion publicada sobre cobertura linguistica ni evaluacion de sesgos.
- La cuantizacion Q4_K_XL degrada la precision numerica respecto a BF16; esperable efecto en tareas aritmeticas y de codigo sensible.
- Al ser una release de 0 descargas y 0 likes, no tiene validacion de la comunidad; el autor remite a un SHA-256 del GGUF fuente y verifica `SHA256SUMS` en la descarga.
- Apache 2.0 permite uso comercial del paquete, pero conviene revisar el `NOTICE` por las atribuciones y modificaciones de terceros, incluido el drafter de BlackwellBoy, cuya licencia no se indica aqui.
- La guia de configuracion del autor remite a un perfil de servidor de otra release del modelo, por lo que puede requerir ajustes manuales.

## Enlaces

- Paquete Strata en Hugging Face: https://huggingface.co/dlaszlo/Qwen4-35B-A3B-opencode-adapted-Strata
- GGUF fuente de netprojects: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Revision concreta del GGUF fuente: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF/tree/687396aa8d560864f5eba48b4bcf5023ded23258
- Drafter Mix DFlash2 de BlackwellBoy: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-Mix-DFlash2
- Revision del drafter: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-Mix-DFlash2/tree/0ca5ccef413f7f54aa7fd8826435f47b4990c2d1
- Bifurcacion de Strata: https://github.com/dlaszlo/strata
- Perfil de servidor Qwen4 en Strata: https://dlaszlo.github.io/localllm/setup/server/qwen4/
- Fichero de atribuciones del paquete (NOTICE, ruta relativa al repo): NOTICE
