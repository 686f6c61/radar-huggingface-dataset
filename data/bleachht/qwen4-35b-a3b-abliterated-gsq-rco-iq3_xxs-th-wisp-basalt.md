# bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt

## Resumen

Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt es un empaquetado en formato Basalt v2 del modelo Qwen4-35B-A3B (arquitectura MoE, 35.000 millones de parámetros totales y 3.000 millones activos), derivado de una cadena de cuantizaciones y ajustes realizados por terceros: ablación de rechazos (SC117), cuantización GSQ-RCO IQ3_XXS, y una cabeza específica para tailandés denominada Wisp (versión 3.7, de centillex). El autor del repositorio, bleachht, no ha entrenado ni fusionado pesos: ha convertido el GGUF original a un único fichero `.basalt` de 28,45 GiB destinado a las bifurcaciones de Basalt para GPUs Ada Lovelace (RTX 40, `sm_89`).

El interés de esta ficha radica en que el pack es autocontenido: incluye la torre de visión (`vision`/`mmproj`) y la tabla de n-gramas (IQ4_NL) dentro del mismo archivo, de modo que no requiere el shard 2 ni el mmproj del repositorio GGUF. Con 4.678 descargas en unos 18 días desde su creación (11 de diciembre de 2026), se ha convertido en una referencia práctica para ejecutar modelos MoE de gran tamaño en tarjetas consumer de 12 GB mediante decodificación especulativa (`dflash2`, `mtp/*`) y atención con KV cache cuantizado.

La relevancia actual es doble: por un lado, demuestra una vía de despliegue de modelos MoE de 35B en hardware de consumo con contexto de hasta 262.144 tokens; por otro, incluye una cabeza calibrada para tailandés (script-guard) que reduce la fuga de caracteres latinos en respuestas tailandesas. Debe tenerse en cuenta que el modelo está *abliterated* y que su licencia declarada es Apache 2.0, lo que traslada la responsabilidad del uso indebido al operador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) Transformer, modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 262.144 tokens (configurado con `--max-context 262144`; pruebas de needle a 233K) |
| Tipos de cuantizacion | IQ3_XXS (pesos de expertos GSQ-RCO mixed i-quants); tabla de n-gramas en IQ4_NL; KV cache `int8` o `k8v4` (K int8 / V 4-bit) |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt model file v2 (unico `.basalt`, 19 secciones: tokenizer, `dense`, `experts`, `gguf`, `mtp/*`, `dflash2`, `vision/*`, `hc8`, `meta`); origen GGUF |
| Tamano del fichero | 30.546.932.385 bytes (28,45 GiB) |
| SHA-256 | `de5f85b2559e8c8c239c3e1b2f24fc15ed39a79b06d06fc7288197330734bef3` |
| Tensor count | 1.022 tensores verificados (`eval/verify-vs-gguf.log`) |
| Modelo base | Qwen/Qwen4-35B-A3B; bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF; centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF |
| Motor recomendado | Basalt-RTX40 `main` (tras PR #9) o Basalt-Ada v0.7.2-ada.6 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de tipo mixture of experts con 35.000 millones de parámetros totales y 3.000 millones activos por token. Sobre ese base se ha aplicado una ablación de direcciones de rechazo: según la model card, SC117 proyectó fuera una dirección de rechazo en 78 matrices de pesos, lo que da como resultado un modelo *abliterated* que responde a peticiones que el original rechaza. No se ha realizado ningún entrenamiento adicional, fusión ni recuantización por parte de bleachht, salvo la copia byte a byte de 20 tensores pequeños correspondientes a la cabeza Wisp v3.7 de centillex.

La innovación técnica del pack es el formato Basalt v2, que integra en un único fichero el tokenizador, los pesos densos, los expertos cuantizados en GSQ-RCO mixed i-quants, la tabla de n-gramas IQ4_NL dentro de la sección `gguf`, las secciones de decodificación especulativa (`mtp/*`, `dflash2`), la torre de visión (`vision/*`) y una sección `hc8`. La conversión se realizó con el convertidor de Basalt-RTX40 v0.3.12 usando las opciones `--compat-bf16 --ignore-meta wisp`, y se validó con `--verify`. La cabeza Wisp v3.7 añade un canal anti-espiral contra el pensamiento repetitivo que llena el contexto; la v3.8 se probó y se descartó por permitir más fugas de inglés y malayo en frases tailandesas (459 frente a 492 sobre 500 en el test de script-guard completo).

## Capacidades

- Generación de texto y razonamiento en tailandés e inglés, con modo de pensamiento (etiquetas think) y control de bucles repetitivos mediante la cabeza Wisp v3.7.
- Capacidades multimodales de visión: la torre de visión está incluida en el propio fichero (se invoca con `--vision dynamic`); no se han re-testado tras el cambio de cabeza, pero la torre no ha cambiado.
- Generación de código Python: entre 9 y 11 aciertos sobre 12 tareas con el pensamiento desactivado, según el motor.
- Tool calling / function calling: 87/90 en la comparativa de la cabeza v3.8 (mismo resultado que v3.7).
- Tareas agénticas: 14/16 en el conjunto difícil y 12/12 en el conjunto normal con v3.7.
- Seguimiento de instrucciones en tailandés: 17/18 en instrucciones, 10/12 en código y 0/8 en rechazos (es decir, no rechaza).
- Contexto largo: 12/12 en la prueba needle a 233.000 tokens con 12 códigos (8 en inglés y 4 en tailandés) distribuidos entre el 3 % y el 97 % de profundidad.
- Protección de escritura tailandesa (script-guard): 487/500 en el conjunto completo, 97/100 en el de pensamiento y 118/120 en fuzz.
- Ejecución de flujos agénticos con contexto largo: prueba de estrés con Hermes sobre un espacio de trabajo de novela tailandesa de 30 capítulos (~173.000 tokens de lectura, esfuerzo medio), 6/6 ejecuciones sin bucles de pensamiento.

## Casos de uso

- Atención al cliente en tailandés con contexto largo: el modelo atiende conversaciones multi-turno con hasta 262.144 tokens de ventana y un script-guard que evita mezclar caracteres latinos en respuestas tailandesas (487/500). Adecuado para operadores que necesitan contexto de historial extenso sin saltos de idioma.
- Asistente agéntico sobre repositorios o documentos extensos: con decodificación a 131-149 tok/s a 233K de contexto y 14/16 en tareas agénticas duras, permite iterar sobre espacios de trabajo de cientos de miles de tokens en una RTX 4070 Ti de 12 GB.
- Procesamiento de novela o documentación en tailandés: la prueba Hermes con 30 capítulos y ~173K tokens (6/6 sin bucles) demuestra viabilidad para resúmenes, extracción de entidades y reescritura coherente a lo largo de todo el texto.
- Generación de código Python en pipelines de CI/CD: 9-11/12 en tareas de código y soporte de tool calling (87/90), integrable como paso de revisión o generación de pruebas mediante la decodificación especulativa del pack.
- Extracción de información multimodal: al incluir la torre de visión en el mismo fichero, se pueden pasar imágenes junto con texto sin dependencias adicionales, útil para digitalización de documentos escaneados en inglés o tailandés.
- Evaluación de seguridad y red-teaming: al ser un modelo abliterated que responde a peticiones rechazadas por el original, es útil como banco de pruebas para estudiar respuestas no filtradas y calibrar salvaguardas propias antes de exposiciones públicas.
- Búsqueda de aguja en documentos largos (needle in a haystack): 12/12 de acierto a 233K tokens lo hace apto para localización de códigos o referencias en corpus muy extensos, con temperatura 0 y preguntas repetidas.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí aporta mediciones de rendimiento del propio pack en RTX 4070 Ti 12 GB, comparando la cabeza Wisp v3.7 (este fichero) frente a la v3.3, con 2 ejecuciones por prueba:

| Prueba | v3.7 (este fichero) | v3.3 (anterior) |
|---|---|---|
| Prefill, prompt de 233K tokens | 6.189 / 6.149 tok/s (37,8 / 38,1 s) | 5.952 / 5.893 tok/s (39,5 / 40,3 s) |
| Decode a 233K, seguimientos en caliente | 149,4 / 146,7 tok/s | 144,2 / 123,0 tok/s |
| Needle a 233K (12 códigos) | 12/12, 12/12 | 12/12, 12/12 |
| Instrucciones tailandés (18) / código (12) / rechazos (8) | 17 / 10 / 0 | 18 / 10 / 0 |
| Tareas agénticas, conjunto difícil (16) / normal (12) | 14 / 12 | 13 / 12 |
| Script-guard tailandés: completo 500 / think 100 / fuzz 120 | 487 / 97 / 118 | no ejecutado |

Comparativa de motores con el mismo fichero (los datos de esta tabla proceden del fichero v3.3 y versiones de motor anteriores, según la model card):

| Motor | Carga | Gen corta (8 prompts) | Decode @ ~233K ctx |
|---|---:|---:|---:|
| Basalt-RTX40 `main` tras PR #9 | Sí | 157 tok/s | 131 tok/s |
| Basalt-RTX40 v0.3.6 | Sí | 122 tok/s | 112 tok/s |
| Basalt-Ada v0.7.2-ada.6 `--kv int8` | Sí | 119 tok/s | 104 tok/s |
| Basalt-Ada v0.7.2-ada.6 `--kv k8v4` | Sí | 127 tok/s | 121 tok/s |

Todas las filas usan `--max-context 262144 --vision dynamic --vram-reserve-mib 1536 --ple-io ram --kv-resident 20480` y 2 ejecuciones intercaladas, por lo que la model card advierte de que las comparaciones son aproximadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero ocupa 28,45 GiB en disco; en la RTX 4070 Ti de 12 GB funciona con `--vram-reserve-mib 1536`, `--ple-io ram` y `--kv-resident 20480`, de modo que parte del modelo y la cache residen en RAM del sistema. No se indica el consumo máximo de VRAM en la información disponible.
- GPU recomendadas: RTX 40 (Ada Lovelace, `sm_89`) es la familia destinada por el propio nombre del pack; se ha probado en RTX 4070 Ti 12 GB. Los motores Basalt-RTX40 y Basalt-Ada están orientados a esta arquitectura. No se ha probado en upstream Basalt ni en Blackwell.
- Cabe en GPU consumer: sí, en tarjetas Ada Lovelace de 12 GB o más, con el reparto a RAM descrito. No hay datos sobre otras consumer GPU (Ampere, RDNA) en la información disponible.
- Opciones de despliegue: Basalt-RTX40 (recomendado, con PR #9 para el MoE tail device-planned) y Basalt-Ada v0.7.2-ada.6. El descargo advierte de que el motor upstream Basalt y Blackwell no se han probado. El formato `.basalt` no es GGUF directo, aunque el fichero incluye una sección `gguf` interna; no se documenta uso con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: prefill de 37,8-38,1 s para un prompt de 233.000 tokens a ~6.150-6.190 tok/s; decode de 146,7-149,4 tok/s a esa longitud; generación corta de hasta 157 tok/s con Basalt-RTX40 `main` tras PR #9.
- Formatos de cache KV: `int8` (119 tok/s corto, 104 tok/s a 233K) o `k8v4` (127 tok/s corto, 121 tok/s a 233K); la documentación de Basalt-Ada indica que `k8v4` no funciona con `kv-resident`, pero en ada.6 sí carga y se ejecuta (issue #38).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Qwen4-35B-A3B abliterated GSQ-RCO IQ3_XXS TH-Wisp Basalt) | 35B totales / 3B activos | 262.144 tokens | 12/12 needle a 233K; 17/18 instrucciones tailandés; 149 tok/s decode a 233K en RTX 4070 Ti | apache-2.0 | Hugging Face, 4.678 descargas, 2 likes |
| bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF | 35B / 3B activos | No disponible en la información proporcionada | Base directa de este pack; motor GGUF | apache-2.0 (según modelo base) | Hugging Face |
| centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF | 35B / 3B activos | No disponible en la información proporcionada | Origen de la cabeza Wisp (v3.7 y v3.8) | apache-2.0 (según modelo base) | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos | No disponible en la información proporcionada | Modelo original sin ablación ni parche tailandés | Apache 2.0 (según información del repo) | Hugging Face |

Los modelos comparables disponibles en la información proporcionada pertenecen todos a la misma familia Qwen4-35B-A3B; no se ofrecen datos de benchmarks de terceros ni de otras familias competidoras.

## Limitaciones y advertencias

- Modelo abliterated: SC117 proyectó una dirección de rechazo en 78 matrices de pesos, por lo que responde a peticiones que el original rechaza. El 0/8 en el test de rechazos tailandeses lo confirma. El operador debe añadir sus propias salvaguardas antes de exponerlo a terceros.
- Riesgo de alucinación: no se han publicado benchmarks de conocimiento (MMLU, GSM8K), de modo que no hay medición objetiva de fidelidad factual más allá de las pruebas needle y de script-guard.
- Limitaciones de idioma: el pack está orientado a tailandés e inglés. Los tokens en malayo o inglés pueden colarse en frases tailandesas (la versión v3.8 empeoró la tasa, por eso no se adoptó). No hay soporte documentado de castellano.
- Cuantización agresiva: IQ3_XXS con GSQ-RCO mixed i-quants degrada la precisión respecto al modelo BF16 original; la model card no aporta comparativa de calidad frente al Qwen4-35B-A3B sin cuantizar.
- Plataforma: probado exclusivamente en RTX 4070 Ti 12 GB con Basalt-RTX40 v0.3.12 y Windows 11; el fichero v3.7 no se ha re-testado en Basalt-Ada (sí la v3.3) ni en upstream Basalt o Blackwell.
- Requisito de motor específico: el fichero `.basalt` depende de los forks Basalt-RTX40 o Basalt-Ada; sin PR #9 en Basalt-RTX40 se emite el aviso `the device-planned MoE tail is off` y el rendimiento baja (122 frente a 157 tok/s en generación corta).
- Licencia: se declara apache-2.0, pero al ser una modificación derivada de un modelo base con pesos cuantizados y ablacionados, conviene verificar los términos del licenciante original antes de uso comercial productivo.
- Visión no re-testada: tras el cambio de cabeza a v3.7, la torre de visión no se volvió a validar (la model card indica que la torre no ha cambiado).
- Dependencia de flags de despliegue: el rendimiento medido depende de `--max-context 262144 --vision dynamic --vram-reserve-mib 1536 --ple-io ram --kv-resident 20480`; sin ellos las cifras no son extrapolables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt
- GGUF origen: https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF
- Repositorio de la cabeza Wisp: https://huggingface.co/centillex/Qwen4-35B-A3B-GSQ-RCO-TH-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Basalt (upstream): https://github.com/jesdga95/basalt
- Basalt-RTX40: https://github.com/FahadAlAlawi/basalt-RTX40
- Basalt-RTX40 PR #9: https://github.com/FahadAlAlawi/basalt-RTX40/pull/9
- Basalt-Ada: https://github.com/KurrynDev13/Basalt-Ada
- Basalt-Ada issue #38 (k8v4 con kv-resident): https://github.com/KurrynDev13/Basalt-Ada/issues/38
- Informes de evaluación referenciados en el repo: `eval/verify-vs-gguf.log`, `eval/v37-vs-v33.txt`, `eval/v37-thai-script-guard.txt`, `eval/v38-not-adopted.md`
