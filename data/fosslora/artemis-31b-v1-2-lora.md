# fosslora/Artemis-31B-v1.2-LoRA

## Resumen

Artemis-31B-v1.2-LoRA es un adaptador LoRA de rango 64 publicado por el usuario fosslora que recupera, en forma de adaptador PEFT, el ajuste fino que TheDrummer realizó sobre gemma-4-31B-it para dar lugar a Artemis-31B-v1.2. El repositorio no contiene pesos completos: solo distribuye la diferencia aprendida respecto al modelo base, lo que permite reproducir el modelo afinado cargando el adaptador sobre Google gemma-4-31B-it en lugar de descargar un checkpoint completo de 31.000 millones de parámetros.

El adaptador se ha obtenido ajustando la diferencia entre los dos checkpoints BF16 (base y ajustado), de modo que absorbe el redondeo del merge original. Cubre las 205 matrices de proyección de atención y MLP de las capas 30 a 59, que son exactamente las que modificó el ajuste fino de TheDrummer. El resto de pesos de la release es idéntico al modelo base.

Su relevancia práctica es doble: por un lado, ahorra almacenamiento y ancho de banda (el adaptador ocupa 979 MB en float32 frente a decenas de gigabytes de un checkpoint completo de 31B); por otro, permite aplicar y retirar el comportamiento de rol mediante PEFT o llama.cpp sin duplicar el modelo. El uso previsto declarado es roleplay.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer gemma-4-31B-it; rango 64, alpha = rank, aplicado a proyecciones de atención y MLP de las capas 30 a 59 (205 matrices) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 31B segun su denominacion (recuento de parametros del repo sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; los tests del autor se limitaron a textos de hasta 1.280 tokens |
| Tipos de cuantizacion | Adaptador en float32 (safetensors, 979 MB) y float16 (GGUF, 490 MB); probado sobre base GGUF Q4_K_S; otras cuantizaciones no probadas |
| Idiomas soportados | No disponibles (no declarados en la model card) |
| Licencia | No disponible para el ajuste fino (la model card del base es Apache 2.0; la pagina del finetune no nombra licencia) |
| Formato de pesos | adapter_model.safetensors + adapter_config.json (PEFT/transformers) y Artemis-31B-v1.2-LoRA-F16.gguf (llama.cpp) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 con alpha igual al rango, extraido del checkpoint afinado TheDrummer/Artemis-31B-v1.2 y destinado a acoplarse a gemma-4-31B-it. No es el archivo de adaptador original: se ha ajustado a la diferencia entre los dos checkpoints BF16 para compensar el redondeo del merge original, con un error medido de entre el 0,07 % y el 0,24 % en pruebas con respuestas conocidas. El adaptador cubre las 205 matrices de proyección de atención y MLP de las capas 30 a 59, que son las únicas modificadas por el ajuste fino.

En cuanto a fidelidad de la reconstrucción, al fusionar el adaptador en el modelo base en BF16 se reproducen el 99,94 % de los valores almacenados en esas matrices respecto a la release original. Comparado con la release en float32 sobre 4.033 tokens de WikiText-2 y respuestas de roleplay, el siguiente token mas probable coincide en el 99,3 % de las posiciones sin fusionar y en el 100 % al fusionar; sin el adaptador la coincidencia cae al 53,3 %. No se detallan en la informacion disponible los datos de entrenamiento originales de TheDrummer (número de tokens, composición del dataset, si hubo RLHF o DPO).

## Capacidades

- Generación de texto orientada a conversación y roleplay, que es el uso declarado del ajuste fino.
- Ajuste de estilo y comportamiento conversacional mediante la modificación de las capas 30 a 59, sin alterar el resto de la red.
- Compatible con la plantilla de chat del modelo base gemma-4-31B-it, con el modo think activado o desactivado; el autor indica que la plantilla de la release es la misma que la del base.
- Capacidad de razonamiento y conocimiento heredada integramente de gemma-4-31B-it, al no modificarse las capas 0 a 29 ni ninguna otra matriz fuera de las 205 citadas.
- Despliegue dual: como adaptador PEFT en transformers o como adaptador GGUF en llama.cpp con la flag `--lora`.
- Soporte de tool calling, agentes, visión o audio: no disponible en la informacion proporcionada; el autor indica explícitamente que no se ha probado con imágenes.

## Casos de uso

- Personajes de rol en linea: cargar el adaptador sobre gemma-4-31B-it en transformers con PEFT 0.22.0 permite obtener el comportamiento conversacional de Artemis sin almacenar un checkpoint de 31B; el adaptador se puede alternar o desactivar por sesión.
- Despliegue en llama.cpp sobre hardware con memoria limitada: usar el GGUF F16 de 490 MB junto a una cuantizacion Q4_K_S del base reduce el coste de almacenamiento frente a un checkpoint afinado cuantizado aparte, y el autor lo probó específicamente en esa combinación.
- Control de versiones de personajes: al ser un adaptador de rango 64, el coste de versionar o distribuir variantes de rol es de cientos de megabytes en lugar de decenas de gigabytes, lo que facilita compartir ajustes entre equipos.
- Servicios de chat de nicho con memoria de contexto moderada: los tests del autor cubren hasta 1.280 tokens, rango suficiente para conversaciones cortas de rol en escenarios de ficha de personaje con historial limitado.
- Experimentacion academica sobre adaptadores: el repositorio documenta con precisión cómo extraer un LoRA de la diferencia entre checkpoints y con qué fidelidad se reconstruye el modelo fusionado (99,94 % de valores reproducidos en BF16), lo que sirve de referencia metodológica.
- Comparativa de tuning: permite medir el efecto aislado de un ajuste fino sobre las capas 30 a 59 activando y desactivando el adaptador sobre el mismo modelo base, con la garantía de que el resto de pesos es idéntico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

SI hay datos de validacion técnica del adaptador (no son benchmarks estandar):

| Metrica | Resultado | Condiciones |
|---|---|---|
| Error de ajuste del adaptador | 0,07 % - 0,24 % | Tests con respuestas conocidas |
| Reproduccion de valores de la release tras fusion en BF16 | 99,94 % | En las 205 matrices afectadas |
| Coincidencia del siguiente token con la release float32 | 99,3 % sin fusionar; 100 % fusionado; 53,3 % sin adaptador | 4.033 tokens de WikiText-2 y respuestas de roleplay |
| Matrices enganchadas por PEFT | 205 | PEFT 0.22.0 + transformers 5.27.1 |
| Efecto del adaptador GGUF en Q4_K_S | ~0,88 veces el del finetune en float32 | Medido token a token |

## Requisitos de hardware

- El adaptador por si solo ocupa 979 MB en float32 (safetensors) o 490 MB en float16 (GGUF); requiere cargar ademas el modelo base gemma-4-31B-it, cuyos requisitos de memoria no se detallan en la informacion disponible.
- No se proporcionan estimaciones de VRAM para inferencia del modelo combinado; el autor indica que el recuento de parametros del repo no esta verificado y no debe inferirse tamaño de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue soportadas: PEFT 0.22.0 con transformers 5.27.1 (comprobado en la estructura del modelo y en tres capas completas, no con el modelo completo cargado) y llama.cpp mediante `--lora` sobre un GGUF del base.
- Cuantizaciones probadas: solo GGUF Q4_K_S del base. No probado con vLLM, ni con otras cuantizaciones, ni con imagenes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| fosslora/Artemis-31B-v1.2-LoRA | Adaptador LoRA rango 64 | gemma-4-31B-it | 31B (base) | No disponible | No disponible (base Apache 2.0) | Hugging Face, PEFT y GGUF |
| TheDrummer/Artemis-31B-v1.2 | Checkpoint completo afinado | gemma-4-31B-it | 31B | No disponible | No indicada en su pagina | Hugging Face |
| google/gemma-4-31B-it | Modelo base instruct | - | 31B | No disponible | Apache 2.0 | Hugging Face (incluida release QAT) |

La ventaja del adaptador frente al checkpoint completo es el tamaño de almacenamiento y la posibilidad de alternar el ajuste; su desventaja es que exige gestionar dos artefactos (base y adaptador) y versiones concretas de PEFT y transformers.

## Limitaciones y advertencias

- La licencia del ajuste fino no esta declarada en la pagina de TheDrummer, por lo que el uso comercial del comportamiento aprendido debe verificarse antes de producción.
- El modelo esta orientado a roleplay y no declara capacidades ni idiomas oficiales; el rendimiento fuera de ese dominio no esta documentado.
- El adaptador se extrajo por ajuste de la diferencia entre checkpoints BF16, no es el archivo original del autor; aunque la fidelidad es alta (99,3 % de coincidencia de token, 99,94 % de valores reproducidos), no es una copia bit a bit.
- La validación se limito a textos de hasta 1.280 tokens; el comportamiento en ventanas de contexto mas largas no se ha probado.
- No se ha probado con imagenes, ni con vLLM, ni con cuantizaciones distintas de Q4_K_S; no debe asumirse compatibilidad.
- La release QAT de Google tiene pesos distintos y no fue probada; el autor recomienda usar un GGUF cuantizado desde los pesos BF16.
- Al fusionar o cuantizar, el efecto del adaptador puede verse atenuado (aproximadamente 0,88 veces en Q4_K_S respecto al finetune en float32).
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; son los heredados del modelo base.
- La version comprobada de dependencias es concreta (PEFT 0.22.0 y transformers 5.27.1); otras versiones pueden no enganchar exactamente las 205 matrices.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/fosslora/Artemis-31B-v1.2-LoRA
- Modelo base del adaptador: https://huggingface.co/google/gemma-4-31B-it
- Modelo afinado original: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- GGUF del modelo base: https://huggingface.co/bartowski/google_gemma-4-31B-it-GGUF
- Adaptador en safetensors: https://huggingface.co/fosslora/Artemis-31B-v1.2-LoRA/resolve/main/adapter_model.safetensors
- Configuracion del adaptador: https://huggingface.co/fosslora/Artemis-31B-v1.2-LoRA/resolve/main/adapter_config.json
- Adaptador en GGUF: https://huggingface.co/fosslora/Artemis-31B-v1.2-LoRA/resolve/main/Artemis-31B-v1.2-LoRA-F16.gguf
- Patreon del autor del ajuste fino: https://www.patreon.com/TheDrummer
