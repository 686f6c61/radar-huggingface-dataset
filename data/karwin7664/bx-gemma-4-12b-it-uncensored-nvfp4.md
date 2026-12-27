# karwin7664/BX-Gemma-4-12B-it-Uncensored-NVFP4

## Resumen

BX-Gemma-4-12B-it-Uncensored-NVFP4 es una cuantización nativa en NVFP4 de huihui-ai/Huihui-gemma-4-12B-it-abliterated, una variante de Gemma 4 12B IT a la que se ha aplicado "abliteration" para eliminar de forma deliberada las capas de rechazo y censura del modelo original. El artefacto concreto publicado por karwin7664 se empaqueta en GGUF con precisión FP4 E2M1 y microescalas FP8 E4M3, más un borrador de decodificación especulativa DFlash de 5 capas y bloque 16 también en NVFP4.

La relevancia práctica del repositorio es doble: por un lado ofrece un modelo de 11.907.350.649 parámetros (unos 11,91 mil millones) que cabe íntegro en VRAM de GPUs de consumo, y por otro incorpora un flujo de decodificación especulativa propio del ecosistema BlackwellXceed-Dense (bxd), con un borrador de 390 MiB que permite acelerar la generación sin pérdida de calidad según el autor. La ventana de contexto declarada en el ejemplo de arranque es de 32768 tokens.

El repositorio tiene 7,1 GB de tamaño y 1279 descargas en el momento de la consulta, con 0 likes, y se publicó el 21 de diciembre de 2026 con actualizaciones hasta el 26 del mismo mes. No se incluyen idiomas declarados ni datos de pipeline en los metadatos del Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta `blackwellxceed-dense`); borrador especulativo DFlash de 5 capas, bloque 16 |
| Parámetros totales | 11.907.350.649 (11,91 B) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de arranque del README) |
| Tipos de cuantización | NVFP4 nativo: FP4 E2M1 con microescalas FP8 E4M3; formato GGUF |
| Idiomas soportados | no disponible (el README menciona verificación de generación coherente en inglés y coreano) |
| Licencia | gemma |
| Formato de pesos | GGUF (`gemma4_12b_it_uncensored_nvfp4.gguf`, 6,25 GiB; `gemma4_12b_it_dflash_nvfp4.gguf`, 390 MiB) |
| Modelo base | huihui-ai/Huihui-gemma-4-12B-it-abliterated |
| Tamaño del repositorio | 7,1 GB |
| Librería | `blackwellxceed-dense` (motor `bxd`) |

## Arquitectura y entrenamiento

El modelo principal es una variante de Gemma 4 12B instruct en arquitectura transformer densa, destilada de la familia Gemma y posteriormente sometida a abliteration para retirar las direcciones de activación asociadas al comportamiento de rechazo. Sobre ese checkpoint, el autor del repositorio ha convertido los pesos a NVFP4 mediante la librería BlackwellXceed-Dense, generando un GGUF con cuantización FP4 E2M1 y microescalas FP8 E4M3 de 6,25 GiB.

El componente diferencial es el borrador de decodificación especulativa: `gemma4_12b_it_dflash_nvfp4.gguf`, un modelo DFlash de 5 capas con tamaño de bloque 16 y 390 MiB en NVFP4, que se ejecuta junto al modelo principal en el mismo motor `bxd`. El README indica verificación de extremo a extremo en hardware GPU real, con generación coherente en inglés y coreano, verificación sin pérdida de la decodificación especulativa y sumas de comprobación disponibles en `SHA256SUMS.txt`. No se especifican el número de tokens de entrenamiento, la composición del dataset original de Gemma ni las fases de ajuste fino (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto en inglés y coreano verificada de extremo a extremo;
- Uso instructivo (`it`) heredado del modelo base Gemma 4 12B IT;
- Salida sin las capas de rechazo del modelo original (abliterated), lo que amplía los temas que el modelo acepta conversar frente a la versión censurada;
- Decodificación especulativa acelerada mediante el borrador DFlash incluido, con bloques de 16 tokens y longitud esperada de aceptación E[τ] de 7,73 en código y 10,20 en estructuras según los datos del autor;
- Cuantización NVFP4 nativa pensada para Tensor Cores de Blackwell;
- Tool calling, agentes o razonamiento multi-paso: no disponible en la documentación proporcionada (no se declara soporte explícito);
- Capacidades de visión, audio o modo de razonamiento extenso: no disponible en la documentación proporcionada.

## Casos de uso

- Generación de código local en estaciones de trabajo: el modelo de 11,91 B en NVFP4 ocupa 6,25 GiB, por lo que cabe completo en una RTX 5060 Ti de 16 GB o RTX 5080 y emplea el borrador DFlash con E[τ] de 7,73 en código para reducir la latencia frente a decodificación autoregresiva clásica.
- Asistente conversacional sin filtros editoriales: el abliteration permite abordar preguntas sobre temas sensibles o bloqueadas por los filtros de seguridad del modelo Gemma original, útil en entornos de investigación editorial o redacción creativa adulta con revisión humana posterior.
- Investigación sobre alineación y comercio de seguridad: comparar las respuestas de este modelo abliterated con las de Gemma 4 12B IT para medir la deriva de comportamiento, el rechazo residual y la calidad tras la eliminación de direcciones de seguridad.
- Generación de estructuras y salida JSON: los datos del autor reportan E[τ] de 10,20 en tareas de estructura, lo que lo hace adecuado para pipelines locales de extracción de datos.

- Servicio autohospedado de inferencia mediante el motor `bxd`: el README muestra el arranque con `bxd serve --model gemma4_12b_it_uncensored_nvfp4.gguf --drafter gemma4_12b_it_dflash_nvfp4.gguf --ctx 32768 --port 8080`, lo que permite exponer una API HTTP compatible con clientes de chat para entornos con requisitos de soberanía de datos.
- Evaluación de cuantización NVFP4: sirve como referencia reproducible para medir degradación de calidad y latencia en FP4 E2M1 frente a cuantizaciones de menor precisión (FP8, INT8, Q4_K_M) sobre el mismo checkpoint base.
- Prototipado de decodificación especulativa en Blackwell: los E[τ] publicados permiten validar configuraciones de bloque 16 y 5 capas en GPUs `sm_120a/121a` antes de trasladar la técnica a modelos mayores.

## Benchmarks y rendimiento

Los únicos datos de rendimiento aportados por el autor son de decodificación especulativa y throughput en su propia configuración:

| Configuración | Suite | Temp. | Throughput (tok/s) | Notas |
|---|---|---|---|---|
| Blackwell sm_120a, NVFP4 nativo + DFlash | Full-VRAM 6,25 GiB + DFlash 391 MiB | 0,0 / 0,7 | no disponible (el README indica "Full-VRAM" sin cifra numérica) | E[τ] = 7,73 (código) / 10,20 (estructuras), verificado en V100 |
| Precisión base (huihui-ai/Huihui-gemma-4-12B-it-abliterated) | no disponible | no disponible | no disponible | Sin benchmarks MMLU, HumanEval ni GSM8K publicados en el repositorio |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 6,25 GiB del modelo NVFP4 más 390 MiB del borrador DFlash, aproximadamente 6,5-7 GiB en total sin contar caché KV; con 32.768 tokens de contexto la memoria de KV crece de forma apreciable, pero no se ha publicado una medición concreta.
- GPUs recomendadas por el autor: RTX 5060 Ti 16 GB, RTX 5070 12 GB, RTX 5080 y RTX 5090 para ajuste 100 % en VRAM con DFlash; RTX PRO 6000 y DGX Spark en el caso de Blackwell profesional (`sm_120a/121a`).
- Compatibilidad con otras arquitecturas: los pesos NVFP4 pueden ejecutarse en Ada Lovelace (RTX 40, L40S, RTX 6000 Ada, `sm_89`) mediante una pasada de conversión NVFP4 → FP8 con QMMA ("NVFP4 -> FP8 QMMA bridge") en los repositorios AdaXceed / AdaXceed-Dense.
- ¿Cabe en GPU de consumo? Sí: el modelo principal de 6,25 GiB y el borrador de 390 MiB permiten ejecutarlo en GPUs de 8-12 GB si se limita el contexto.
- Opciones de despliegue: motor `bxd` (BlackwellXceed-Dense) con subcomando `bxd serve`, disponible en CUDAXceed como hub unificado y en los forks compatibles BlackwellXceed, AdaXceed y sus variantes Dense. No se documenta en la ficha el soporte de vLLM, llama.cpp, Ollama o TGI, aunque el formato de pesos es GGUF.
- Latencia y throughput: no se publica un número de tokens por segundo; el autor denuncia latencia reducida por decodificación especulativa con E[τ] de 7,73 en código y 10,20 en estructuras, verificado además en un V100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|---|
| BX-Gemma-4-12B-it-Uncensored-NVFP4 | 11,91 B | 32.768 (config. README) | NVFP4 nativo + GGUF, borrador DFlash incluido | gemma | Hugging Face (karwin7664), motor bxd; 1279 descargas | Versión abliterated y cuantizada en NVFP4 |
| huihui-ai/Huihui-gemma-4-12B-it-abliterated | no disponible en la ficha | no disponible | pesos originales sin cuantizar | no disponible en la ficha | Hugging Face (huihui-ai) | Modelo base, sin cuantización NVFP4 ni DFlash |
| Gemma 4 12B IT original | 12 B | no disponible en la ficha | bf16/fp16, quantizaciones de terceros | gemma | Google / Hugging Face | Versión censurada; rechaza contenido sensible |
| z-lab/gemma4-12B-it-DFlash | no disponible | no disponible | borrador DFlash 5L bloque 16 NVFP4 | no disponible en la ficha | Hugging Face (z-lab) | Borrador de decodificación especulativa usado con este modelo |
| llama.cpp / Ollama (motor alternativo) | aplica a modelos GGUF | según runtime | GGUF Q4/Q8 etc. | según modelo | Open source | Compatible con el formato GGUF, no se documenta en el README del autor |

## Limitaciones y advertencias

- Al ser un modelo "abliterated", se han eliminado capas de rechazo y filtros de seguridad: generará contenido sensible, ofensivo o peligroso que la versión Gemma original bloquearía, lo que exige controles posteriores en cualquier despliegue.
- Riesgo de alucinación estándar de los modelos de 12 B; el abliteration no elimina ni reduce este problema y puede alterar ligeramente el estilo y la coherencia factual.
- La verificación lingüística documentada del autor es solo inglés y coreano; no hay evaluación publicada en castellano ni en otros idiomas.
- La licencia `gemma` impone las condiciones de uso de Google para la familia Gemma: no es una licencia permisiva tipo Apache y pueden existir restricciones de uso comercial, redistribución y atribución que deben revisarse antes de producción.
- El repositorio no incluye datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni métricas de throughput numéricas, por lo que el rendimiento solo se conoce por datos del autor.
- El motor `bxd` (BlackwellXceed-Dense) es un runtime pequeño y comunitario: la ruta de despliegue está fuera de los stacks habituales (vLLM, TGI, llama.cpp) y puede carecer de soporte a largo plazo.
- El soporte de decodificación especulativa está verificado por el autor en Blackwell `sm_120a/121a`; en Ada Lovelace se requiere la pasada de conversión NVFP4 → FP8 con posibles diferencias de rendimiento.
- La cuantización NVFP4 (FP4 E2M1) puede inducir degradación de calidad frente al checkpoint original en tareas numéricas o de razonamiento complejo; el autor no publica medidas de la merma.
- El modelo tiene 0 likes y 1279 descargas: su uso en producción y su soporte comunitario son todavía muy reducidos.

## Enlaces

- Repositorio del modelo: https://huggingface.co/karwin7664/BX-Gemma-4-12B-it-Uncensored-NVFP4
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-abliterated
- Borrador especulativo DFlash: https://huggingface.co/z-lab/gemma4-12B-it-DFlash
- Hub unificado del motor CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Motor BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Forks compatibles: https://github.com/wjsghk7664/AdaXceed-Dense y https://github.com/wjsghk7664/BlackwellXceed y https://github.com/wjsghk7664/AdaXceed
- Simulador y guía de instalación GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta de X del autor: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
