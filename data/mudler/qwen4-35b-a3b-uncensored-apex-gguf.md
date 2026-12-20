# mudler/Qwen4-35B-A3B-Uncensored-APEX-GGUF

## Resumen

`mudler/Qwen4-35B-A3B-Uncensored-APEX-GGUF` es una recopilación de cuantizaciones GGUF, generadas con el método APEX, del checkpoint `OpenUncensored/Qwen4-35B-A3B-Uncensored`, una modificación de terceros del modelo `Qwen/Qwen4-35B-A3B` de Alibaba. El modelo es un Mixture-of-Experts (MoE) de aproximadamente 56.376 millones de parámetros totales, de los cuales unos 3.000 millones estarían activos por token segun la nomenclatura A3B, con capacidad multimodal de entrada de imagen y texto.

El trabajo lo firma el equipo de LocalAI (mudler) dentro del proyecto APEX (`localai-org/apex-quant`), que asigna precisiones distintas por rol de tensor y por capa en lugar de aplicar un unico formato de cuantizacion a todos los pesos. Se distribuyen siete niveles (tiers) que cubren desde Q3_K hasta Q6_K, con variantes guiadas por matriz de importancia (imatrix) que llevan el prefijo `I-`.

La relevancia inmediata es practica: permite ejecutar un MoE multimodal de clase 35B en hardware de consumo o en estaciones con memoria unificada (el autor menciona un DGX Spark de 122 GB) usando llama.cpp. Conviene señalar que la propia model card indica que se trata de un preview sin evaluar, solo sometido a pruebas de humo, sin resultados de perplejidad, divergencia KL ni calidad de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con bloque MTP (`blk.40`) y proyector multimodal |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | No disponible de forma explicita; la nomenclatura A3B sugiere ~3B activos por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K (imatrix), Q5_K (imatrix), Q5_K, Q4_K (imatrix), IQ4_XS, Q3_K, Q3_K (imatrix); proyector en BF16; tensores MTP y block-40 fijados a Q8_0; `blk.1.ple_conv1d.weight` en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Detalle de ficheros disponibles (tamaños en GB decimales):

| Tier | GB | Tipo |
|---|---:|---|
| I-Quality | 50,60 | Q6_K, imatrix-guided |
| I-Balanced | 40,39 | Q5_K, imatrix-guided |
| Balanced | 38,01 | Q5_K |
| I-Compact | 35,52 | Q4_K, imatrix-guided |
| Quality | 35,43 | IQ4_XS |
| Compact | 29,28 | Q3_K |
| I-Mini | 28,52 | Q3_K, imatrix-guided |

Fichero adicional para entrada de imagen: `mmproj-Qwen4-35B-A3B-Uncensored-BF16.gguf` (0,90 GB), no utilizable como modelo de lenguaje autonomo.

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts con 40 bloques de tronco (bloques 0-39) y un bloque adicional de prediccion multi-token (`blk.40`, seis tensores `nextn`) que permite decodificacion especulativa con borrador MTP en llama-server (`--spec-type draft-mtp`). El checkpoint base incorpora ademas un proyector multimodal, lo que habilita la pipeline `image-text-to-text`.

APEX no es un metodo de entrenamiento sino de cuantizacion: asigna precisiones por rol de tensor y por capa, y en los tiers `I-` usa estadisticas de matriz de importancia calculadas sobre este mismo checkpoint, cubriendo los bloques 0-39. En los bloques 9 y 11, uno de los 256 slots de experto por matriz de expertos enrutados no recibio muestras. El bloque MTP (`blk.40`) no tiene cobertura de imatrix, por lo que sus proyecciones (`eh_proj`, `hc_head_down`, `hc_head_up`) y las matrices de atencion, expertos y mezcla del bloque 40 se fijan a Q8_0. Los tiers `I-` excluyen `blk.1.ple_conv1d.weight` del uso de imatrix (no del GGUF), quedando en F16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se publica el conjunto de datos de calibracion usado para las estadisticas de imatrix. El autor indica que no ha evaluado el comportamiento de rechazo (refusal) del checkpoint sin censura.

## Capacidades

- Generacion de texto conversacional en formato chat (`--jinja` en llama.cpp).
- Razonamiento y respuesta a instrucciones de proposito general, segun la naturaleza del modelo base Qwen4-35B-A3B.
- Entrada de imagen junto con texto mediante el proyector `mmproj` en BF16 (pipeline `image-text-to-text`).
- Decodificacion especulativa con borrador MTP integrado (`--spec-type draft-mtp`).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo "thinking": no disponible (la model card no menciona etiquetas think).
- Comportamiento sin censura: el checkpoint base es una modificacion de terceros orientada a eliminar rechazos, pero el autor declara no haberlo verificado.

## Casos de uso

- Ejecucion local de un MoE multimodal en estaciones con memoria unificada: con el tier `I-Compact` (35,52 GB) o `Compact` (29,28 GB) el modelo cabe en un DGX Spark de 122 GB o en una GPU de 48 GB con cuantizacion Q4, permitiendo chat multimodal sin depender de la nube.
- Asistente de escritorio con vision: usando `llama-mtmd-cli` o `llama-server` con el proyector BF16 se pueden describir imagenes, leer capturas de pantalla o interpretar diagramas en local, util en entornos con requisitos de privacidad.
- Servidor compatible con API de chat: la etiqueta `endpoints_compatible` y el uso de `llama-server --jinja` permiten exponer el modelo como endpoint conversacional para integrarlo en aplicaciones existentes.
- Generacion acelerada con decodificacion especulativa: el bloque MTP integrado permite usar `--spec-type draft-mtp`; en la prueba de humo sobre `Compact` se aceptaron 107 de 270 tokens borrador en una peticion, lo que sugiere un ahorro potencial en generacion larga (sin medicion formal de speedup).
- Experimentacion con cuantizacion selectiva: los siete tiers permiten comparar el efecto de Q3_K frente a Q6_K y de la calibracion imatrix en un mismo MoE, util para investigacion sobre calidad frente a huella de memoria.
- Despliegue en pipelines de investigacion sobre modelos sin censura: el checkpoint base esta pensado para estudiar comportamiento de rechazo y seguridad en modelos abiertos, aunque el autor advierte de que no ha evaluado ese aspecto.
- Prototipado de aplicaciones image-text-to-text en local: descripcion de imagenes, OCR asistido o respuesta a preguntas visuales en entornos sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los ficheros son un "unevaluated preview": solo se han sometido a pruebas de humo, sin resultados de perplejidad, divergencia KL, calidad en tareas ni comparativas de velocidad. Los nombres de los tiers no son rankings de calidad.

Unica medicion reportada (prueba de humo, no benchmark):

| Prueba | Resultado |
|---|---|
| Aceptacion de tokens borrador MTP (`Compact`) | 107 de 270 tokens en una peticion |
| Vision (`Compact` + proyector BF16) | Descripcion correcta de un cuadrado rojo arriba a la izquierda y un circulo azul abajo a la derecha |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del fichero GGUF mas el contexto y los buffers. Rangos: 28,52 GB (`I-Mini`) hasta 50,60 GB (`I-Quality`); para vision, añadir 0,90 GB del proyector BF16.
- GPU recomendadas: no disponibles de forma explicita. El autor menciona un NVIDIA DGX Spark (122 GB de memoria unificada) para MoEs de 30-50B, y H100/H200/Blackwell para cuantizaciones de modelos de 200B o mas.
- Cabe en GPU de consumo: los tiers Q3_K (28,52-29,28 GB) pueden caber en GPUs de 32 GB o superiores; los tiers Q4 (35,43-35,52 GB) requieren al menos 48 GB; los Q5/Q6 (38-50,6 GB) necesitan 48-64 GB. No se especifican modelos concretos como RTX 4090 (24 GB), que no seria suficiente para ningun tier.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`, `llama-mtmd-cli`), con soporte de `--jinja` y `--spec-type draft-mtp`. Los ficheros v2 `I-` se generaron con llama.cpp `467be7e23`. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles. No se han publicado mediciones de velocidad.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales y de licencia. Los modelos alternativos citados son los propios eslabones de la cadena de derivacion.

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mudler/Qwen4-35B-A3B-Uncensored-APEX-GGUF | 56.376.690.560 totales (~3B activos por nomenclatura) | No disponible | GGUF (7 tiers) | Apache 2.0 | Cuantizacion APEX con y sin imatrix; preview sin evaluar |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | No disponible | No disponible | No disponible (checkpoint BF16 y GGUF propios) | No disponible | Checkpoint base sin censura; origen del proyector BF16 |
| Qwen/Qwen4-35B-A3B | No disponible | No disponible | No disponible | No disponible | Modelo original de Alibaba; base de la cadena |

No se han identificado en la informacion proporcionada otros modelos comparables de terceros con datos verificables.

## Limitaciones y advertencias

- Preview sin evaluar: no existen resultados de perplejidad, divergencia KL, calidad en tareas ni velocidad. Las pruebas de humo no establecen precision general, ni de vision, ni ganancia real de la decodificacion especulativa.
- Los nombres de los tiers (`Quality`, `Balanced`, `Compact`, `Mini`) no son rankings de calidad.
- El bloque MTP (`blk.40`) carece de cobertura de imatrix; sus tensores se fijan a Q8_0, lo que puede afectar a la calidad de la decodificacion especulativa.
- El tier `I-Nano` (IQ2_XXS) fue retirado porque la cuantizacion aborto por falta de matriz de importancia para `output_hc_down.weight`.
- En los bloques 9 y 11, uno de los 256 slots de experto por matriz no recibio muestras durante el calculo de imatrix.
- El conjunto de datos de calibracion de APEX v2 no se publica, lo que limita la reproducibilidad.
- El checkpoint base es una modificacion sin censura de terceros; el autor no ha verificado el comportamiento de rechazo. No hay garantia sobre sesgos, contenido inapropiado ni cumplimiento de politicas de uso en produccion.
- No hay informacion sobre idiomas soportados, longitud de contexto, soporte de tool calling ni capacidad de agentes.
- La licencia Apache 2.0 se aplica a esta cuantizacion; conviene verificar las condiciones del checkpoint base y del modelo original antes de uso comercial.
- El repositorio ocupa 666,6 GB en total por incluir todos los tiers; es necesario descargar un unico fichero de lenguaje mas, opcionalmente, el proyector BF16.
- Verificar la integridad de la descarga con `SHA256SUMS` antes de usar los ficheros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mudler/Qwen4-35B-A3B-Uncensored-APEX-GGUF
- Checkpoint base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Checkpoint base (revision fijada): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/0b86787a3396095bc19ab2746ac58040ee53cc01
- GGUF del publicador (proyector BF16): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF/tree/81a0b3d826fcfb27cdc3a04ee91df94218a451d7
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto APEX: https://github.com/localai-org/apex-quant
- LocalAI: https://github.com/mudler/LocalAI
- Licencia Apache 2.0: https://www.apache.org/license
