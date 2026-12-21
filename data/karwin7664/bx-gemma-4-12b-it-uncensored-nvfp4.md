# karwin7664/BX-Gemma-4-12B-it-Uncensored-NVFP4

## Resumen

BX-Gemma-4-12B-it-Uncensored-NVFP4 es una cuantizacion nativa en NVFP4 de Gemma 4 12B Instruct en su variante "abliterated" (sin censura), publicada por el usuario karwin7664 bajo el formato propietario BlackwellXceed-Dense (`bxd`). El modelo parte de `huihui-ai/Huihui-gemma-4-12B-it-abliterated`, una version de Gemma 4 12B IT a la que se ha aplicado la tecnica de abliteration para eliminar la direccion de rechazo en el espacio de activaciones, y la convierte a pesos FP4 E2M1 con micro-escalas FP8 E4M3.

El objetivo del repositorio es ofrecer un paquete listo para inferencia en GPUs Blackwell (sm_120a) con decodificacion especulativa integrada: incluye un drafter DFlash de 5 capas y bloque 16 (`z-lab/gemma4-12B-it-DFlash`) cuantizado tambien en NVFP4, lo que permite ejecutar el modelo completo en VRAM de tarjetas consumer de 12-16 GB. Con 11.907.350.649 parametros totales y un peso de 6,25 GiB en el fichero principal, la propuesta encaja en el segmento de modelos densos de ~12B orientados a despliegue local con latencia reducida.

Su relevancia es acotada pero concreta: es una de las pocas conversiones verificadas en hardware real de un Gemma 4 12B abliterated a NVFP4 con drafter especulativo incluido, y el autor declara verificacion end-to-end en GPU fisica con generacion coherente en ingles y coreano y sumas SHA256 publicadas. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el runtime `bxd` no es un estandar de la industria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4); cuantizacion nativa NVFP4 (FP4 E2M1 + micro-escalas FP8 E4M3) |
| Parametros totales | 11.907.350.649 (~11,9B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de arranque con `--ctx 32768`; no se declara el maximo oficial) |
| Tipos de cuantizacion | NVFP4 nativo (FP4 E2M1 con micro-escalas FP8 E4M3); no se ofrecen GGUF clasicos Q4/Q5/Q8 pese a la etiqueta `gguf` |
| Idiomas soportados | no disponibles en metadatos; la model card menciona verificacion en ingles y coreano |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF contenedor con cuantizacion NVFP4 nativa (fichero principal 6,25 GiB) + drafter DFlash NVFP4 (390 MiB) |
| Drafter especulativo | DFlash 5 capas, bloque 16, NVFP4 (`z-lab/gemma4-12B-it-DFlash`) |
| Tamano del repo | 7,1 GB |
| Libreria / runtime | blackwellxceed-dense (`bxd`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Gemma 4 en version 12B Instruct, posteriormente sometido a abliteration por huihui-ai para eliminar la direccion de rechazo en las activaciones residuales. Sobre esa base, karwin7664 aplica una conversion directa a NVFP4 nativo para el runtime BlackwellXceed-Dense: pesos en FP4 E2M1 con micro-escalas FP8 E4M3 por bloque, un esquema de cuantizacion de baja precision disenado especificamente para las unidades tensor de las GPUs Blackwell (sm_120a).

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo original. La innovacion tecnica destacable del paquete es la decodificacion especulativa integrada: se incluye un drafter DFlash de 5 capas y bloque 16 cuantizado en NVFP4, que el autor reporta con una longitud media de aceptacion E[tau] de 7,73 en codigo y 10,20 en salidas estructuradas, verificado en una V100. El autor afirma que todos los artefactos estan verificados end-to-end en GPU fisica con generacion coherente en ingles y coreano y verificacion sin perdidas de la decodificacion especulativa, con sumas SHA256 en `SHA256SUMS.txt`.

## Capacidades

- Generacion de texto en ingles y coreano (verificados por el autor); el resto de idiomas no esta confirmado.
- Razonamiento y generacion de codigo, con metricas de aceptacion especulativa reportadas especificamente para codigo y salidas estructuradas.
- Salidas estructuradas (JSON y similares), donde el drafter alcanza E[tau]=10,20.
- Decodificacion especulativa sin perdidas mediante el drafter DFlash incluido.
- Comportamiento "uncensored": el proceso de abliteration reduce los rechazos del modelo base.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se declara soporte explicito de tool calling, function calling, capacidades de agente, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia local en GPU consumer Blackwell: el paquete completo (6,25 GiB de modelo + 390 MiB de drafter) cabe en una RTX 5060 Ti de 16 GB, 5070 de 12 GB, 5080 o 5090, permitiendo ejecutar un modelo de ~12B en FP4 con decodificacion especulativa sin descarga a CPU.
- Generacion de codigo asistida de baja latencia: el drafter DFlash alcanza E[tau]=7,73 en codigo, lo que reduce el numero de pasos de verificacion del modelo objetivo y mejora el throughput en tareas de autocompletado o generacion de funciones.
- Produccion de salidas estructuradas: con E[tau]=10,20 en el conjunto de pruebas estructurado, el modelo es adecuado para generar JSON, registros o respuestas con esquema fijo donde la latencia por token es critica.
- Investigacion sobre cuantizacion FP4: el repositorio sirve como referencia reproducible de conversion NVFP4 (FP4 E2M1 + micro-escalas FP8 E4M3) con checksums y verificacion en silicio real, util para estudiar el impacto de la cuantizacion en modelos densos de ~12B.
- Evaluacion de decodificacion especulativa: al incluir el drafter y los valores E[tau] medidos, permite reproducir y comparar estrategias de speculative decoding en GPUs Blackwell.
- Experimentacion con modelos abliterated: para proyectos de investigacion que necesitan estudiar el efecto de la abliteration sobre el comportamiento del modelo, este paquete ofrece una variante cuantizada y lista para servir via `bxd serve`.
- Despliegue en entornos con restricciones de memoria: el peso de 6,25 GiB frente a los ~24 GB en BF16 de un 12B reduce a menos de un tercio el requisito de VRAM, habilitando despliegues en estaciones de trabajo modestas.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados son los del autor, medidos en hardware Blackwell sm_120a con el conjunto de pruebas `sparkDash` (EN) y `sparkDash-KO`, best-of-3, a temperaturas 0,0 y 0,7:

| Configuracion | Suite | Temp | Throughput (tok/s) | Notas |
|---|---|---|---|---|
| Blackwell sm_120a, NVFP4 nativo + DFlash | Full-VRAM 6,25 GiB + 391 MiB DFlash | 0,0 / 0,7 | no se reporta cifra numerica de tok/s | Target E[tau]=7,73 (codigo) / 10,20 (estructurado), verificado en V100 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La tabla de la model card no incluye una cifra concreta de throughput en tok/s, solo la indicacion de ejecucion "Full-VRAM" y los valores de aceptacion del drafter.

## Requisitos de hardware

- VRAM estimada: 6,25 GiB para el modelo principal en NVFP4 y 390 MiB para el drafter DFlash; en total unos 6,7 GiB de pesos, mas la cache KV para el contexto configurado (32.768 tokens en el ejemplo de arranque).
- GPU recomendadas por el autor: RTX 5060 Ti 16 GB, RTX 5070 12 GB, RTX 5080 y RTX 5090 (arquitectura Blackwell, sm_120a). El soporte de NVFP4 nativo depende de las unidades tensor FP4 de Blackwell; no se declara compatibilidad con Ampere, Ada ni Hopper.
- Cabe en GPU consumer: si, en las tarjetas Blackwell citadas; el autor indica ejecucion 100% en VRAM con el drafter incluido.
- Opciones de despliegue: runtime `bxd` (BlackwellXceed-Dense) mediante el comando `bxd serve --model gemma4_12b_it_uncensored_nvfp4.gguf --drafter gemma4_12b_it_dflash_nvfp4.gguf --ctx 32768 --port 8080`. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al ser una cuantizacion NVFP4 propietaria en contenedor GGUF, el uso de herramientas estandar no esta garantizado.
- Latencia y throughput: no se reporta una cifra numerica de tok/s en la informacion disponible; solo los valores E[tau] del drafter (7,73 en codigo, 10,20 en estructurado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Gemma-4-12B-it-Uncensored-NVFP4 | ~11,9B denso | 32.768 (configurado) | NVFP4 nativo, GGUF propietario | gemma | Hub, runtime `bxd` |
| huihui-ai/Huihui-gemma-4-12B-it-abliterated | ~12B denso | no disponible | pesos completos (safetensors) | gemma | Hub, estandar |
| z-lab/gemma4-12B-it-DFlash | drafter 5L | no disponible | NVFP4 | no disponible | Hub, drafter especulativo |
| Gemma 4 12B IT (oficial) | ~12B denso | no disponible | pesos completos | gemma | Hub, ecosistema amplio |

La comparativa se limita a los modelos referenciados en la propia model card, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas de la misma categoria en la informacion proporcionada. Frente al modelo abliterated original, la version NVFP4 reduce el peso a 6,25 GiB y anade decodificacion especulativa, a cambio de depender de un runtime no estandar y de hardware Blackwell.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo del modelo base, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado sin filtros; no es adecuado para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion propio de un modelo de ~12B en FP4: la cuantizacion a 4 bits puede degradar la precision en tareas de razonamiento y matematicas respecto al modelo en BF16; no se publican evaluaciones que cuantifiquen esa perdida.
- Idiomas: solo se verifica ingles y coreano; el soporte multilingue del modelo base no esta confirmado en este paquete.
- Contexto: el ejemplo de arranque usa 32.768 tokens, pero no se declara el maximo oficial ni el comportamiento mas alla de esa ventana.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use, que incluyen obligaciones de atribucion y una politica de uso prohibido; la variante abliterated no exime de esas obligaciones.
- Dependencia de hardware: NVFP4 nativo requiere GPUs Blackwell (sm_120a); en arquitecturas anteriores el modelo no es ejecutable con el runtime declarado.
- Dependencia de software: el runtime `bxd` es un proyecto del propio autor, no un estandar consolidado; no hay soporte declarado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad a produccion.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo dia (21 de diciembre de 2026), sin pipeline declarado ni historial de mantenimiento.
- Verificacion: las pruebas de integridad y rendimiento son declaraciones del autor; no hay evaluaciones independientes publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/BX-Gemma-4-12B-it-Uncensored-NVFP4
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-abliterated
- Drafter especulativo DFlash: https://huggingface.co/z-lab/gemma4-12B-it-DFlash
- Repositorio del runtime BlackwellXceed-Dense: https://github.com/karwin7664/BlackwellXceed-Dense
