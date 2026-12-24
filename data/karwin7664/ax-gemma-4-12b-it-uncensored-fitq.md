# karwin7664/AX-Gemma-4-12B-it-Uncensored-FITQ

## Resumen

AX-Gemma-4-12B-it-Uncensored-FITQ es una conversion a GGUF cuantizado de forma nativa para el runtime AmpereXceed-Dense (`axd`), derivada del modelo huihui-ai/Huihui-gemma-4-12B-it-abliterated, que a su vez es una variante "abliterated" (sin los rechazos habituales del ajuste de instrucciones) de Gemma 4 12B IT de Google. El repositorio lo publica el usuario karwin7664 y no es un entrenamiento desde cero: son pesos ya cuantizados en un formato propietario denominado FITQ, distribuidos en dos niveles de precision.

El repositorio incluye ademas un borrador de decodificacion especulativa (DFlash 5L, block-16) empaquetado, lo que permite acelerar la generacion con verificacion sin perdida. Segun la model card, todos los artefactos estan verificados en GPU fisica con generacion coherente en ingles y coreano y checksums en `SHA256SUMS.txt`.

Su relevancia practica es acotada pero clara: sirve para quien necesite desplegar un modelo de 11,9 mil millones de parametros en una unica GPU de consumo (12 GB) o en una V100 16 GB con velocidades de decodificacion especulativa verificadas, con un modelo que reduce las negativas del fine-tuning de seguridad. Conviene tener presente que no es un modelo oficial de Google ni de huihui-ai, sino una cuantizacion de terceros de un modelo ya alterado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa (no MoE); transformer segun el modelo base Gemma 4 12B IT; runtime AmpereXceed-Dense (`amperexceed-dense`) |
| Parametros totales | 11.907.350.320 (11,9 B) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 32.768 tokens (valor de ejemplo en el comando de arranque `--ctx 32768`; el modelo base podria admitir mas, no disponible en la informacion) |
| Tipos de cuantizacion | FITQ_T4 (~4,13 bpw, SQNR 21,59 dB) y FITQ_T5 (~5,13 bpw, SQNR 26,92 dB); nativa en el formato FITQ, no cuantizacion GGUF estandar con recetas Q4_K_M/Q5_K_M |
| Idiomas soportados | No disponibles en metadatos; la model card verifica generacion en ingles (EN) y coreano (KO) |
| Licencia | `gemma` (licencia Gemma con clausula de uso comunitario) |
| Formato de pesos | GGUF cuantizado nativo (`fitq_t4.gguf`, `fitq_t5.gguf`) mas borrador especulativo `dflash_fitq_t4.gguf`; repo de 14,2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de Gemma 4 12B IT (11,9 B parametros) con el procedimiento de "abliteration" aplicado por huihui-ai, que elimina la direccion de rechazo en los pesos para reducir las respuestas negativas ante peticiones sensibles. Sobre esa base, karwin7664 aplica una cuantizacion denominada FITQ en dos niveles: T4 con 4,13 bits por peso y SQNR de 21,59 dB, y T5 con 5,13 bits por peso y SQNR de 26,92 dB. FITQ es un esquema propietario del runtime AmpereXceed-Dense, no una cuantizacion Llama.cpp estandar; no hay informacion sobre calibracion, algoritmos ni datos de entrenamiento o ajuste posteriores.

Como complemento, el repositorio incluye un borrador de decodificacion especulativa DFlash de 5 capas con bloque 16 (`z-lab/gemma4-12B-it-DFlash`, 358 MiB en FITQ_T4), empaquetado para funcionar junto al modelo principal dentro del mismo runtime. La model card no aporta datos sobre tokens de entrenamiento, composicion del dataset, RLHF, DPO ni innovaciones de atencion en el modelo base; todo ello se delega a Gemma 4 y a huihui-ai.

## Capacidades

- Generacion de texto en modo conversacional de instrucciones (variante "it" del modelo base).
- Reduccion de rechazos y de respuestas evasivas gracias a la abliteracion (etiqueta `uncensored`); esto amplia el rango de peticiones respondidas, pero no elimina el riesgo de respuestas inapropiadas.
- Generacion de codigo, con evidencia indirecta en la model card al usar el suite `sparkDash EN Code` como ejemplo de semilla de prompts.
- Generacion de prosa en ingles y en coreano, segun los benchmarks declarados por el autor (`sparkDash EN` y `sparkDash-KO`).
- Decodificacion especulativa sin perdida mediante el borrador DFlash incluido, con verificacion de coherencia E2E en hardware fisico.
- Integracion con endpoints compatibles, segun la etiqueta `endpoints_compatible` del Hub.
- Razonamiento largo y funciones de agente, tool calling o capacidades multimodales: no disponibles en la informacion proporcionada; no se puede verificar su soporte en el modelo base ni en esta conversion.

## Casos de uso

- Despliegue en una unica GPU de consumo: con la variante FITQ_T4 (5,73 GiB) cabe integra en una RTX 3060 de 12 GB o una RTX 3090 de 24 GB, dejando margen para el borrador DFlash, lo que permite ejecutar un modelo de casi 12 B en equipos asequibles.
- Servicio de generacion de codigo local: la cuantizacion T5 (7,12 GiB) y la decodificacion especulativa permiten servir un asistente de codigo en una V100 16 GB o una RTX 3090, con verificado de 223,52 tok/s en el suite de codigo EN con E[τ]=5,80.
- Generacion de prosa multilingue EN/KO: los benchmarks del autor muestran 75,04 tok/s con E[τ]=1,93 en `sparkDash-KO`, util para tareas editoriales y de traduccion en ingles y coreano, siempre con revision humana por la abliteracion.
- Redaccion y analisis de contenido sensible: al estar abliterated, es util como modelo local para analisis de contenido delicado (por ejemplo, seguridad, juridico, ficcion adulta) donde un modelo filtrado responde con excesiva prudencia; debe usarse con politicas de uso definidas por el operador.
- Sistemas de razonamiento largo con contexto de 32.768 tokens indicado en el arranque: la ventana amplia sirve para resumen de documentos extensos, aunque el modelo base puede ofrecer ventanas mayores; para aplicaciones de agentes conviene verificar el soporte de tool calling en el prompt de sistema.
- Evaluacion comparativa y pruebas de laboratorio: el paquete con launcher `axd`, checsums `SHA256SUMS.txt` y dos niveles de cuantizacion lo hace idoneo para medir el impacto de la precision en calidad y velocidad dentro de pipelines de investigacion sobre cuantizacion.

## Benchmarks y rendimiento

Datos publicados en la model card (mejor de tres ejecuciones, temp 0,0, hardware V100 16 GB, modelo FITQ_T4 + DFlash E2E):

| Configuracion | Suite | Temp | Throughput (tok/s) | E[tau] / notas |
|---|---|---:|---:|---|
| V100 16GB, FITQ_T4 + DFlash | sparkDash EN Code | 0,0 | 223,52 | E[τ]=5,80, lossless |
| V100 16GB, FITQ_T4 + DFlash | sparkDash-KO Prose | 0,0 | 75,04 | E[τ]=1,93, lossless |

No hay datos publicados de MMLU, HumanEval, GSM8K ni de comparativas con modelos similares. La SQNR declarada para las cuantizaciones es de 21,59 dB (T4) y 26,92 dB (T5).

## Requisitos de hardware

- VRAM de inferencia segun los tamanos de los ficheros: FITQ_T4 5,73 GiB; FITQ_T5 7,12 GiB; borrador DFlash 358 MiB (la model card indica ~597 MiB de VRAM total para el drafter).
- GPU verificadas por el autor: V100 16GB, RTX 3060 12GB y RTX 3090 24GB, con carga completa en VRAM mas el drafter.
- Caben en GPU de consumo: si, en RTX 3060 12 GB con la variante T4 y el borrador; en RTX 3090 24 GB con cualquiera de las dos variantes y margen.
- Opciones de despliegue: el runtime propietario AmpereXceed-Dense (`axd serve --model ... --drafter ... --ctx 32768 --port 8080`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato FITQ.
- Throughput verificado: 223,52 tok/s en codigo EN y 75,04 tok/s en prosa KO en V100 16 GB con temp 0,0; el factor de aceleracion depende de E[tau] (5,80 y 1,93 respectivamente). No hay datos de latencia ni de rendimiento en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Gemma-4-12B-it-Uncensored-FITQ (este) | 11,9 B denso | 32.768 tokens (config. de ejemplo) | 223,52 tok/s EN Code; 75,04 tok/s KO (V100 16GB, T4 + DFlash) | gemma | GGUF FITQ, runtime `axd` |
| huihui-ai/Huihui-gemma-4-12B-it-abliterated | 11,9 B denso | no disponible | no disponible | gemma | pesos del modelo base |
| z-lab/gemma4-12B-it-DFlash (borrador) | no disponible (5L, block-16) | no disponible | E[tau] usado por este paquete | no disponible | drafter empaquetado |
| Gemma 4 12B IT (Google, base original) | ~12 B | no disponible en esta busqueda | no disponible en esta busqueda | gemma | modelo oficial de Google |

No hay datos publicados que permitan una comparativa de calidad frente a otros modelos de ~12 B.

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo del modelo de instrucciones: incrementa la probabilidad de respuestas daninas, sesgadas o inapropiadas ante contenido sensible; requiere politicas de uso y moderacion en producción.
- No es un modelo oficial de Google ni de huihui-ai: es una cuantizacion de terceros con validacion limitada a pruebas del autor en EN y KO.
- Alto riesgo de alucinacion: hereda el del modelo base y ademas la cuantizacion puede introducir degradacion, con una SQNR considerablemente menor en T4 (21,59 dB) que en T5 (26,92 dB).
- Soporte de idiomas en metadatos: no disponible; solo se ha verificado EN y KO en los benchmarks del autor.
- Formato cerrado: FITQ y el runtime `axd` no son estandar; el uso esta condicionado a ese stack, y no se documenta exportacion a llama.cpp, vLLM u otros.
- Licencia Gemma: hay restricciones de uso comercial y obligaciones de distribucion de la licencia; debe revisarse el texto antes de producción.
- El contexto recomendado en el comando de ejemplo es 32.768 tokens; no esta confirmada la ventana maxima real del modelo base en esta informacion.
- Conversión reciente (creada el 21 de diciembre de 2026) sin comunidad, con 0 likes y 2.164 descargas: poca validacion social.
- No se ha verificado soporte de tool calling, agentes ni multimodalidad en esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/AX-Gemma-4-12B-it-Uncensored-FITQ
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-abliterated
- Borrador especulativo DFlash: https://huggingface.co/z-lab/gemma4-12B-it-DFlash
- Runtime AmpereXceed-Dense (`axd`): https://github.com/wjsghk7664/AmpereXceed-Dense
