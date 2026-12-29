# atrezonator/Qwen4-35B-A3B-Russian-Fix-LoRA

## Resumen

Qwen4-35B-A3B-Russian-Fix-LoRA es un adaptador LoRA de rango 1 en formato GGUF (490 KiB, fp16) publicado por el usuario atrezonator para el modelo base Qwen/Qwen4-35B-A3B, un MoE de 35.000 millones de parametros totales y 3.000 millones activos segun la nomenclatura del identificador. Su proposito es corregir la contaminacion de idiomas en las respuestas en ruso: caracteres CJK, empalmes de cirilico con latin y palabras sueltas en ingles dentro de prosa rusa, un fallo especialmente visible en checkpoints abliterated o "uncensored".

El adaptador se deriva del detector de idioma `eu_cyrl` del LoRA multilingue de rango 37 LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (v3.1), pero aislado en un unico rango para eliminar la interferencia cruzada entre los otros 36 detectores. Aplica una mascara de tokens mas agresiva sobre `output.weight`: penalizaciones de -6,0 a caracteres CJK y U+FFFD, de -5,0 a -5,5 a cirilico no ruso y alfabetos extranjeros, y de -5,5 a -4,0 a palabras en ingles sueltas, dejando intactos el cirilico ruso, los acronimos tecnicos, las unidades, los comandos LaTeX y las variables matematicas.

Es relevante porque resuelve un problema recurrente en despliegues en produccion de un MoE grande que ha pasado por ediciones de pesos (abliteration), donde el propio ajuste de pesos desplaza las activaciones finales y provoca fugas de idioma. El adaptador no requiere reentrenamiento, se aplica en tiempo de inferencia con `--lora` en llama.cpp y pesa menos de 0,5 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 1 sobre Qwen4-35B-A3B (MoE, segun la nomenclatura del modelo base); el adaptador actua sobre `output.weight` |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen4-35B-A3B (35.000 millones indicados en el nombre, recuento sin verificar) |
| Parametros activos | No disponible (el modelo base es MoE con 3.000 millones indicados en el nombre, recuento sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en GGUF fp16 (490 KiB); el modelo base admite cuantizaciones GGUF como Q4_K_M |
| Idiomas soportados | Ruso (ru) y ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA para llama.cpp) |
| Libreria | llama.cpp |
| Tamano del repositorio | 0,0 GB |
| Fecha de creacion | 2026-12-29 |

## Arquitectura y entrenamiento

El adaptador no se entrena de forma convencional: se construye a partir de los pesos del detector `eu_cyrl` del LoRA multilingue v3.1 de LPFchan (rango 37, Apache-2.0), conservando unicamente ese rango. El resultado es un LoRA de rango 1 con alpha = rank = 1, por lo que la escala efectiva es 1,0 y no se necesita `--lora-scaled`. Sobre `output.weight` aplica una mascara de penalizaciones diferenciada por tipo de token: cirilico ruso `А-Яа-яЁё` sin penalizacion (0,0), acronimos tecnicos y unidades (`CPU`, `GPU`, `RAM`, `SSD`, `API`), comandos LaTeX (`frac`) y variables matematicas de una letra separadas (`v`, `x`) sin penalizacion; CJK, hanzi y U+FFFD literal con -6,0; cirilico no ruso y otros alfabetos extranjeros con -5,0 a -5,5; palabras inglesas sueltas con -5,5 en minuscula, -4,8 en capitalizacion inicial, -4,4 en mayusculas no reconocidas como acronimo y -4,0 en empalmes de 1 a 3 caracteres latinos adheridos.

El motivo de mantener el rango reduce a 1 es que, al escalar el adaptador multilingue completo a 1,6, la interferencia de los otros 36 detectores penaliza el cirilico y empuja al modelo a soluciones degradadas (mayusculas mezcladas, fragmentos, empalmes). El script `build_ru_lora.py`, incluido en el repositorio, permite reconstruir el adaptador con listas blancas y niveles de penalizacion personalizados. No se dispone de datos de entrenamiento por tokens, composicion del dataset ni uso de RLHF/DPO; el adaptador se describe como "training-free".

## Capacidades

- Eliminacion de fugas de caracteres CJK y hanzi en texto en ruso.
- Eliminacion de empalmes circulo-latinos como `Полsecondого` en prosa no correspondiente a codigo.
- Eliminacion de palabras inglesas sueltas incrustadas en ruso (`Its job`, `aesthetics`, `suddenly`, `front`).
- Preservacion del cirilico ruso sin modificaciones (porcentaje de penalizacion 0,0).
- Preservacion de acronimos tecnicos (`CPU`, `GPU`, `RAM`, `SSD`, `API`), unidades, comandos LaTeX y variables matematicas de una letra.
- Preservacion de bloques de codigo Python y C++ y de respuestas en ingles, segun la evaluacion del autor.
- Compatibilidad con checkpoints abliterated/uncensored y con cuantizaciones GGUF estandar del modelo base.
- Uso mediante `--lora` en llama.cpp, con `--jinja`, `--reasoning on` y `--reasoning-effort low` en los comandos de ejemplo.
- Capacidad de razonamiento (modo thinking) heredada del modelo base; el adaptador no la altera.
- Capacidad de tool calling, agentes y multilingue amplia: no disponible para este adaptador; depende del modelo base.

## Casos de uso

- Atencion al cliente en ruso sobre un modelo abliterated: el adaptador elimina las palabras en ingles y los caracteres CJK que aparecen en respuestas largas de conversacion, manteniendo la prosa rusa limpia en turnos multi-turno; es adecuado porque la mascara actua solo en la capa de salida y no degrada el resto del comportamiento del modelo base.
- Generacion de documentacion tecnica en ruso: al no penalizar acronimos, unidades ni comandos LaTeX, el modelo puede redactar explicaciones tecnicas con notacion matematica y siglas de infraestructura sin conversiones a texto corrupto.
- Traduccion y localizacion inversa (en a ru) en pipelines de contenido: la correccion de empalmes de 1 a 3 caracteres latinos adheridos y de palabras sueltas en ingles reduce la tasa de retrabajo de revisores humanos.
- Generacion de codigo con comentarios y docstrings en ruso: el adaptador preserva bloques de Python y C++ y las respuestas en ingles, de modo que puede integrarse en un asistente que alterna codigo y explicaciones en ruso.
- Despliegue self-hosted con llama.cpp en servidor: el adaptador pesa 490 KiB y se carga con `--lora` sin cambios de infraestructura, lo que permite parchear un checkpoint ya cuantizado en Q4_K_M sin volver a cuantizar.
- Evaluacion de calidad multilingue en investigacion: disponible como base para comparar tasas de fuga de idioma (CJK, empalmes, ingles) entre el modelo base y variantes abliterated, con 8 prompts rusos y 1 prompt de control en ingles.
- Personalizacion por dominio: el script `build_ru_lora.py` permite reajustar listas blancas y niveles de penalizacion para dominios concretos (legal, medico, industrial) sin reentrenar.

## Benchmarks y rendimiento

Evaluados por el autor sobre `dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF` (Q4_K_M, llama.cpp, T=0,7, top_p=0,95, top_k=20, reasoning_effort=low, seed=42) con 8 prompts en ruso (relato, explicacion tecnica, dialogo, guia, filosofia, fisica/LaTeX, comparativa estructurada, codigo Python con explicaciones en ruso) y 1 prompt de control en ingles:

| Configuracion | Fugas CJK | Empalmes hibridos (no codigo) | Palabras inglesas sueltas | Ejemplos observados |
|---|---:|---:|---:|---|
| Baseline (sin LoRA) | 2 | 1 | 9 | `Полsecondого`, `fall`, `ограниченностью-choice`, `Один裁员`, `commuting` |
| LPFchan v3.1 (escala 1,0) | 0 | 0 | 5 | `Its job`, `aesthetics`, `suddenly`, `front` |
| LPFchan v3.1 (escala 1,6) | 0 | 10 | 18 | `STUDентка`, `КакаяMETAфора`, `приёмникMOVE`, `Tиканье`, `Vaши` |
| `qwen4-35b-a3b-ru-fix.gguf` (rango 1) | 0 | 0 | 0 | Ruso limpio (`Полтретьего ночи`), codigo Python valido, control en ingles limpio |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 490 KiB en fp16, por lo que su coste de VRAM es despreciable frente al del modelo base.
- La VRAM requerida para inferencia depende del checkpoint Qwen4-35B-A3B que se cargue: en Q4_K_M sobre un MoE de 35.000 millones de parametros totales, el peso de los pesos cuantizados es el factor dominante; no se dispone de cifras verificadas en el repository.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras) en la informacion disponible.
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible; la viabilidad dependera del checkpoint base, que segun el tag `qwen4-moe` es un MoE de 35.000 millones de parametros totales y 3.000 millones activos, pero el recuento no esta verificado.
- Opciones de despliegue: llama.cpp, en particular `llama-server` con `--lora`; el ejemplo del autor usa `-m Qwen4-35B-A3B-Q4_K_M.gguf --lora qwen4-35b-a3b-ru-fix.gguf --jinja --reasoning on --reasoning-effort low`.
- No se necesita `--lora-scaled`; la escala efectiva es 1,0 (alpha = rank = 1).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Adaptador | Rango | Tamano | Idiomas objetivo | Penalizacion CJK | Empalmes | Ingles suelto | Licencia |
|---|---|---:|---|---:|---:|---:|---|
| Baseline sin LoRA | n/a | 0 | ru, en | 2 | 1 | 9 | Apache-2.0 |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA v3.1 (escala 1,0) | 37 | No disponible | 37 idiomas | 0 | 0 | 5 | Apache-2.0 |
| LPFchan v3.1 (escala 1,6) | 37 | No disponible | 37 idiomas | 0 | 10 | 18 | Apache-2.0 |
| `atrezonator/Qwen4-35B-A3B-Russian-Fix-LoRA` | 1 | 490 KiB | ru, en | 0 | 0 | 0 | Apache-2.0 |

## Limitaciones y advertencias

- El adaptador esta calibrado y evaluado especificamente en rusо y sobre checkpoints abliterated/uncensored; no hay evaluacion sobre otros idiomas, aunque el control en ingles se reporta limpio.
- El recuento de parametros del modelo base (35B-A3B) procede del identificador y esta marcado como sin verificar; no se debe inferir tamano de pesos ni VRAM a partir de el.
- La evaluacion se realizo con un unico conjunto de 8 prompts rusos y 1 de control en ingles, con temperatura y semilla fijas; no constituye una validacion exhaustiva ni reproducible a gran escala.
- Las penalizaciones sobre `output.weight` pueden suprimir palabras inglesas legitimas en textos que alternan idiomas de forma intencionada (por ejemplo, citas o terminologia sin traduccion) que no esten en la lista blanca de acronimos, unidades, LaTeX y variables.
- No se dispone de informacion sobre sesgos, tasa de alucinacion del modelo base ni comportamiento con tool calling o agentes tras aplicar el adaptador.
- La licencia Apache-2.0 permite uso comercial, pero las obligaciones y condiciones concretas deben consultarse en el LICENSE del repositorio del modelo base y en el del adaptador.
- Los tags `uncensored` y `abliterated` indican que el checkpoint base probado tiene controles de seguridad modificados; el adaptador no restaura dichos controles y hereda el comportamiento del checkpoint sobre el que se aplique.
- El adaptador requiere un modelo base compatible con Qwen4-35B-A3B en GGUF; no es transferible a otras arquitecturas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/atrezonator/Qwen4-35B-A3B-Russian-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- LoRA multilingue de origen: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Checkpoint abliterated probado: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
