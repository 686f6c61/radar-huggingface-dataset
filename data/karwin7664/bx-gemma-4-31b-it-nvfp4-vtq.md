# karwin7664/BX-Gemma-4-31B-it-NVFP4-VTQ

## Resumen

BX-Gemma-4-31B-it-NVFP4-VTQ es una conversion cuantizada de los pesos oficiales de `google/gemma-4-31B-it` realizada por el usuario karwin7664 para el runtime BlackwellXceed-Dense (`bxd`), un motor de inferencia orientado a GPUs Blackwell (arquitectura sm_120a). El repositorio distribuye pesos GGUF en formato FP4 nativo (NVFP4, E2M1) y una variante hibrida denominada Win16G que combina NVFP4 en atencion, FFN global y cabeza de salida con VTQ_T3P5 en la FFN local, pensada para caber en GPUs consumer de 16 GB.

La relevancia del paquete radica en que incluye, ademas del modelo principal de 30.697.345.751 parametros, un drafter de decodificacion especulativa de 5 capas con bloque 16 (`z-lab/gemma-4-31B-it-DFlash`), empaquetado en dos precisiones (NVFP4 y VTQ_T4), lo que permite acelerar la generacion sin cambiar el modelo objetivo. El repositorio ocupa 34,0 GB e incluye sumas de verificacion SHA256 de todos los artefactos.

Es importante senalar que se trata de una cuantizacion de terceros, no de un modelo entrenado desde cero: las capacidades, el contexto y la licencia heredan las del modelo base de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Gemma 4 31B IT); cuantizacion nativa Blackwell NVFP4 / VTQ |
| Parametros totales | 30.697.345.751 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de arranque usa `--ctx 32768` |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1) nativo; Win16G hibrido NVFP4 + VTQ_T3P5; drafter en NVFP4 y VTQ_T4 |
| Idiomas soportados | No disponibles en metadatos; la model card cita verificacion de generacion en ingles y coreano |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (libreria `blackwellxceed-dense`) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-31B-it`, un transformer denso de aproximadamente 30,7 mil millones de parametros en su variante instruction-tuned. Este repositorio no entrena ningun modelo: convierte los pesos oficiales a formatos de baja precision para el motor `bxd` y anade un drafter de decodificacion especulativa de 5 capas con bloque de 16 tokens (`gemma-4-31B-it-DFlash`, de z-lab), empaquetado en dos precisiones.

La innovacion tecnica principal es la cuantizacion nativa FP4 E2M1 (NVFP4) orientada a las unidades tensor de Blackwell (sm_120a), junto con la variante Win16G: atencion, FFN global y cabeza de salida en NVFP4, y FFN local en VTQ_T3P5, lo que reduce el peso a 13,98 GiB para encajar en GPUs de 16 GB bajo WDDM. El drafter habilita decodificacion especulativa con verificacion sin perdida; la model card reporta valores esperados de aceptacion E[tau] de 7,50 en codigo y 13,42 en salida estructurada, medidos en una V100. No se detallan datos de entrenamiento, composicion del dataset ni fases de RLHF o DPO, que corresponden al modelo base y no se documentan aqui.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo instruction-tuned, heredadas de Gemma 4 31B IT.
- Razonamiento y generacion de codigo (la model card reporta E[tau]=7,50 en un suite de codigo, lo que implica uso intensivo de codigo como caso de prueba).
- Salida estructurada: E[tau]=13,42 en el suite estructurado, indicativo de generacion de JSON o formatos reglados.
- Decodificacion especulativa con drafter DFlash de 5 capas y bloque 16, con verificacion sin perdida.
- Inferencia en baja precision FP4 nativa sobre GPUs Blackwell (sm_120a) mediante el runtime `bxd`.
- Multilingue: verificacion citada en ingles y coreano; el resto de idiomas no esta documentado en la informacion disponible.
- Tool calling, function calling, modo thinking, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat en GPU consumer de 16 GB: la variante Win16G (13,98 GiB) permite cargar el modelo completo en VRAM en una RTX 5070 Ti o RTX 5080 con 16 GB, sirviendo conversaciones multi-turno con el drafter DFlash para reducir la latencia por token.
- Generacion de codigo asistida en estacion de trabajo: con E[tau]=7,50 en el suite de codigo, la decodificacion especulativa acelera la autocompletacion y generacion de funciones en editores o CLIs locales sin salida a la nube.
- Generacion de salida estructurada (JSON, esquemas): el E[tau]=13,42 en el suite estructurado indica que el drafter acierta muchos tokens consecutivos en este tipo de salida, adecuado para pipelines de extraccion de datos y rellenado de formularios.
- Inferencia local con `bxd serve`: el ejemplo de arranque (`bxd serve --model ... --drafter ... --ctx 32768 --port 8080`) expone una API HTTP compatible con endpoints, util para prototipos y entornos de desarrollo interno.
- Despliegue en servidor Blackwell de 32 GB (RTX 5090): la variante NVFP4 completa (16,10 GiB) deja espacio para el drafter, 64K de KV cache y margen de activaciones, pensada para cargas de mayor contexto.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye checksums SHA256 y verificacion end-to-end en hardware fisico, lo que facilita reproducir pruebas de precision frente a los pesos originales en BF16.
- Investigacion sobre decodificacion especulativa: los dos drafters empaquetados (NVFP4 y VTQ_T4) permiten medir tasas de aceptacion y throughput en distintos presupuestos de VRAM.

## Benchmarks y rendimiento

| Configuracion | Suite | Temp | Throughput (tok/s) | E[tau] / Notas |
|---|---|---|---|---|
| Blackwell sm_120a (NVFP4 + Win16G NVFP4-VTQ + DFlash) | sparkDash EN + sparkDash-KO, best-of-3 | 0,0 / 0,7 | No se reporta cifra numerica de tok/s | E[tau]=7,50 (codigo) y 13,42 (estructurado), verificados en V100 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo aporta metricas de aceptacion del drafter y una descripcion cualitativa del throughput, sin cifras de tokens por segundo.

## Requisitos de hardware

- VRAM para el modelo principal: 16,10 GiB en NVFP4 completo; 13,98 GiB en la variante Win16G NVFP4-VTQ.
- VRAM para el drafter: 824 MiB en NVFP4; 756 MiB en VTQ_T4.
- GPU recomendadas segun la model card: RTX 5090 32 GB (NVFP4 completo + DFlash + KV de 64K), RTX 5070 Ti 16 GB y RTX 5080 16 GB (variante Win16G + DFlash).
- Cabe en GPU consumer: si, en RTX 5070 Ti y RTX 5080 de 16 GB con la variante Win16G, y en RTX 5090 de 32 GB con la variante completa.
- Requisito de arquitectura: GPUs Blackwell (sm_120a) para la ruta NVFP4 nativa; la verificacion del drafter se realizo tambien en V100.
- Opciones de despliegue: runtime `bxd` (BlackwellXceed-Dense) con subcomandos `serve`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras numericas de tok/s; solo las metricas E[tau] del drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Gemma-4-31B-it-NVFP4-VTQ | 30,7 B | No disponible (ejemplo con 32K) | GGUF NVFP4 / VTQ | gemma | Hugging Face, runtime `bxd` |
| google/gemma-4-31B-it (base) | 30,7 B | No disponible | BF16 original | gemma | Hugging Face |
| z-lab/gemma-4-31B-it-DFlash | Drafter de 5 capas | No disponible | NVFP4 / VTQ_T4 | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otras cuantizaciones (GGUF Q4/Q8, AWQ, GPTQ) ni frente a modelos de tamano similar, por lo que la comparativa se limita a los artefactos citados en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion de terceros: la precision FP4 y VTQ puede degradar la calidad frente a los pesos BF16 originales, y no se publican evaluaciones de perplexity ni de benchmarks que cuantifiquen esa perdida.
- Dependencia de hardware: la ruta NVFP4 nativa requiere GPUs Blackwell (sm_120a); en otras arquitecturas el rendimiento y la compatibilidad no estan garantizados.
- Dependencia de software: el paquete esta pensado para el runtime `bxd`, con soporte no documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita su integracion en stacks estandar.
- Contexto: no se documenta la longitud maxima soportada; el ejemplo usa 32K, pero el modelo base podria admitir mas.
- Idiomas: solo se cita verificacion en ingles y coreano; el comportamiento en castellano u otros idiomas no esta validado en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se aportan evaluaciones de fidelidad ni de tasas de alucinacion.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use, que incluyen condiciones de uso prohibido y obligaciones de atribucion; debe revisarse antes de desplegar en produccion.
- Repositorio con 0 likes y autor individual: no hay evidencia de mantenimiento comunitario ni de soporte a largo plazo.
- La model card incluye secciones en coreano y referencias a verificacion en V100; parte de las afirmaciones de rendimiento no van acompanadas de cifras reproducibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/BX-Gemma-4-31B-it-NVFP4-VTQ
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Drafter de decodificacion especulativa: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- Runtime BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
