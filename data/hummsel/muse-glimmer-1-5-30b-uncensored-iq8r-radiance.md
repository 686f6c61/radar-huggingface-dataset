# hummsel/muse-glimmer-1.5-30b-uncensored-iq8r-radiance

## Resumen

Muse Glimmer 1.5 30B Uncensored IQ8R Radiance es una cuantizacion empaquetada en un unico contenedor `RAD2` derivada de `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored`, a su vez un ajuste fino de `meta-models/Muse-Glimmer-1.5-30B` obtenido mediante abliteracion direccional para eliminar las restricciones de rechazo del modelo base. El publicador del repositorio es `hummsel`, y el artefacto es un contenedor autocontenido con el tronco cuantizado en IQ8R, una cabeza de salida en int8, la torre de vision y un cabezal de borrador especulativo DFlash2.

El paquete integra ademas el asistente DFlash2 (`meta-models/Muse-Glimmer-1.5-30B-assistant`) para decodificacion especulativa, lo que reduce la latencia de generacion cuando se habilita. El checkpoint declara una ventana de entrenamiento de 1 048 576 tokens, aunque la conversion limita la ventana declarada en el contenedor a 262 144 tokens, y el ejemplo de servicio propone una ventana de 65 536 tokens con paralelismo de tensor 2.

La relevancia de este paquete es principalmente practica y de perfil de investigacion: condensa un modelo multimodal de 30B en un unico fichero de 34,04 GiB, con vision y borrador especulativo, listo para servirse en Radiance sin necesidad de `config.json` externo. No hay evaluaciones especificas del contenedor, ni metricas de rendimiento o calidad publicadas para esta cuantizacion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `museglimmer` / `MuseGlimmerForConditionalGeneration` (52 capas de texto, 50 capas de vision) |
| Parametros totales | 30B (nomenclatura del modelo base; no se desglosa el conteo exacto por componente) |
| Parametros activos | no disponible (el modelo no se describe como MoE) |
| Longitud de contexto | 1 048 576 tokens en entrenamiento; 262 144 tokens declarados en la conversion; ejemplo de servicio con 65 536 tokens |
| Tipos de cuantizacion | Tronco IQ8R, cabeza de salida int8, borrador U2 DFlash2; receta embebida en el contenedor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 en las fuentes y en Radiance (segun `LICENSE-MUSE.txt`, `LICENSE-RADIANCE.txt` y `SOURCE-NOTICE.txt`); no se declara una licencia distinta a nivel de repositorio |
| Formato de pesos | Contenedor RAD2 (little-endian), fichero `.rad` autocontenido |

## Arquitectura y entrenamiento

El modelo subyacente es `MuseGlimmerForConditionalGeneration`, una arquitectura multimodal con torre de vision y tronco de 52 capas de texto, vocabulario de 202 048 tokens y ventana de entrenamiento de 1 048 576 tokens. El paquete de Radiance anade un borrador especulativo DFlash2 de 5 capas con tamano de bloque 16, que permite decodificacion especulativa cuando se activa via `num-speculative-tokens: auto`. La cuantizacion IQ8R se define en el fichero `Muse-Glimmer-1.5-30B-Uncensored-iq8r-df2.recipe`, que puede inspeccionarse con `rad-info --recipe`.

Las especificaciones del proceso de ajuste y entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Si se documenta el origen del ajuste: el finetune Apache-2.0 de OpenUncensored se realizo sobre la revision `efcdce88c6f18667ce7e03fc3b03a910c06586ef`, y el asistente DFlash2 sobre la revision `f8417c127ef82fd30337acd210ea2a89c9f9f65c`, con la herramienta de conversion de Radiance en la revision `60883f8843138c6ba481adb0039cfbe724a920be`. La conversion empleo el tokenizador y la plantilla de chat propios del checkpoint.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredada del modelo base de 30B.
- Capacidades multimodales: la torre de vision esta incluida en el contenedor, con soporte de entrada de imagen y de video-texto a texto (pipeline `image-text-to-text`).
- Decodificacion especulativa integrada mediante el borrador DFlash2, activable o desactivable en la configuracion (`num-speculative-tokens: auto` o `0`).
- Modo de servicio texto puro configurable: con `mm-max-patches: 0` se omite el procesado multimodal; para imagen o video hay que eliminar esa restriccion.
- Comportamiento "uncensored": las restricciones de rechazo del modelo base se han reducido mediante abliteracion direccional, lo que amplia el rango de respuestas permisivas.
- Soporte de tool calling, agentes, multi-step reasoning, thinking mode y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Laboratorio de interpretabilidad y estudio de abliteracion: el paquete permite comparar directamente el comportamiento del modelo base `Muse-Glimmer-1.5-30B` frente a su variante abliterada `Uncensored` con la misma cuantizacion y contexto, sin tener que reproducir el proceso de ajuste.
- Investigacion de red teaming y seguridad: el perfil "uncensored" es util para medir la tasa de rechazo, la deriva de comportamiento y la estabilidad del modelo tras la abliteracion direccional en tareas sensibles, siempre dentro de un entorno controlado.
- Analisis de documentos largos: la ventana declarada de 262 144 tokens en el contenedor (1 048 576 en entrenamiento) permite procesar libros, expedientes o historiales extensos en una sola pasada, con el ejemplo de servicio operativo en 65 536 tokens.
- Analisis documental con imagenes: la torre de vision incluida permite extraer informacion de capturas, formularios, graficos o fotogramas de video junto con texto en una misma conversacion.
- Generacion de texto con latencia reducida en investigacion: la decodificacion especulativa DFlash2 con bloque 16 reduce el coste por token cuando el borrador acierta, relevante en estudios de rendimiento de servidores de inferencia.
- Experimentos de cuantizacion IQ8R: comparar la fidelidad de este tronco IQ8R con otras cuantizaciones del mismo modelo para medir la perdida de calidad en razonamiento y generacion multimodal.
- Despliegue interno en servidor Radiance: el contenedor autocontenido simplifica la distribucion de un modelo de 30B con vision en un cluster de dos GPU con `tp: 2`, sin gestionar configuraciones separadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor del repositorio indica explicitamente que las evaluaciones publicadas por el modelo fuente no constituyen medidas de calidad especificas de este contenedor cuantizado, y que no se reclama ningun benchmark de rendimiento ni de calidad para el artefacto `.rad`.

## Requisitos de hardware

- Almacenamiento: el contenedor `.rad` ocupa 36 547 170 304 bytes (34,04 GiB) y es autocontenido; no requiere `config.json` aparte.
- VRAM: la configuracion de ejemplo de Radiance usa dos tarjetas con `tp: 2`, ventana de servicio de 65 536 tokens y `max-num-seqs: 2`. El autor aclara que es un ejemplo y no una garantia de encaje universal, y sugiere ajustar el reparto o usar offload/placement explicito para otras configuraciones.
- Cabeza de vision: opcionalmente se puede mantener en RAM del host con `vision-tower-placement: ram`; esta opcion no debe combinarse con `mm-max-patches: 0`.
- GPU recomendadas: no disponible de forma especifica. El perfil de 34 GiB de pesos mas cache KV de 65 536 tokens sugiere tarjetas de centro de datos con al menos 40-80 GB por unidad (A100 80 GB, H100) en configuraciones de una o dos unidades, aunque no hay una tabla oficial de compatibilidad.
- Cabe en GPU de consumo: no cabe en tarjetas de 24 GB por el tamano de los pesos; no hay datos de pruebas en consumidoras.
- Opciones de despliegue: solo Radiance, con una compilacion que soporte `museglimmer`, los kernels IQ8R y los de vision. El autor indica expresamente que el contenedor no esta pensado para llama.cpp ni vLLM de forma directa.
- Latencia y throughput: no disponibles; no se publican cifras de tok/s ni de latencia. La decodificacion especulativa con DFlash2 (5 capas, bloque 16) esta disenada para reducirlas cuando se activa.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada solo se citan el modelo fuente (`meta-models/Muse-Glimmer-1.5-30B`), su asistente DFlash2 y el finetune `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored`. Se recogen a continuacion como referencias del linaje, no como alternativas de otra familia:

| Modelo | Relacion | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| `meta-models/Muse-Glimmer-1.5-30B` | Modelo base | 30B | 1 048 576 tokens de entrenamiento | Apache-2.0 | Pesos originales (no disponible el detalle) |
| `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` | Finetune abliterado sobre el base | 30B | no disponible | Apache-2.0 | Pesos originales (no disponible el detalle) |
| `meta-models/Muse-Glimmer-1.5-30B-assistant` | Asistente DFlash2 | no disponible | no disponible | Apache-2.0 | Pesos originales (no disponible el detalle) |
| `hummsel/muse-glimmer-1.5-30b-uncensored-iq8r-radiance` | Cuantizacion IQ8R + DFlash2 + vision en RAD2 | 30B | 262 144 declarado; 65 536 en el ejemplo | Apache-2.0 (fuentes) | `.rad` autocontenido (34,04 GiB) |

## Limitaciones y advertencias

- No hay ninguna evaluacion de calidad ni de rendimiento especifica de este contenedor; las metricas publicadas del modelo fuente no son trasladables a esta cuantizacion IQ8R.
- El tamaño del repositorio (36,5 GB) implica requisitos de almacenamiento y de transferencia considerables.
- Compatibilidad de despliegue muy restringida: solo funciona en Radiance con soporte de `museglimmer`, kernels IQ8R y kernels de vision; no es utilizable directamente en llama.cpp, vLLM ni con entornos habituales de Hugging Face.
- El perfil "uncensored" logrado por abliteracion direccional puede incrementar respuestas permisivas, sesgadas o daninas, y tambien degradar capacidades de razonamiento o de instruccion segun la fuerza de la ablacion; no hay mediciones que lo cuantifiquen aqui.
- Riesgo de alucinacion inherente a modelos de lenguaje de 30B; la ausencia de benchmarks especificos de esta cuantizacion impide estimar su magnitud.
- La ventana de servicio en el ejemplo es de 65 536 tokens, muy inferior a los 1 048 576 tokens de entrenamiento y a los 262 144 declarados en la conversion; no hay datos de comportamiento en contextos largos reales.
- Idiomas soportados no declarados, por lo que no se puede garantizar un rendimiento adecuado en espanol u otros idiomas.
- Restricciones legales: el repo declara licencias Apache-2.0 en las fuentes y en Radiance, pero tambien incluye `USAGE_POLICY.md`; conviene revisar esa politica antes de uso comercial o de redistribucion de salidas del modelo "uncensored".
- La configuracion de ejemplo puede no encajar en hardware distinto al sugerido (dos GPU, `tp: 2`); el ajuste de reparto, offload y cache es responsabilidad del operador.
- El proceso de conversion dejo una discrepancia entre el contexto de entrenamiento y el que declara el contenedor; hay que validar el comportamiento efectivo en contextos superiores al ejemplo antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/hummsel/muse-glimmer-1.5-30b-uncensored-iq8r-radiance
- Modelo fuente (finetune): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Revision del finetune: `efcdce88c6f18667ce7e03fc3b03a910c06586ef`
- Revision del asistente: `f8417c127ef82fd30337acd210ea2a89c9f9f65c`
- Revision de la herramienta de conversion Radiance: `60883f8843138c6ba481adb0039cfbe724a920be`
- Ficheros incluidos: `Muse-Glimmer-1.5-30B-Uncensored-iq8r-df2.rad`, `Muse-Glimmer-1.5-30B-Uncensored-iq8r-df2.recipe`, `example-config-iq8r.yaml`, `SHA256SUMS.txt`, `LICENSE-MUSE.txt`, `USAGE_POLICY.md`, `LICENSE-RADIANCE.txt`, `NOTICE`, `SOURCE-NOTICE.txt`
