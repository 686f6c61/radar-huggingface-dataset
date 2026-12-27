# Mihirt10/Llama-3.1-8B-Instruct-Vedic-GGUF

## Resumen

Llama-3.1-8B-Instruct-Vedic-GGUF es una distribucion de pesos pre-cuantizados en formato GGUF del modelo base meta-llama/Llama-3.1-Instruct-8B, publicada por el usuario Mihirt10 el 27 de diciembre de 2026. La ficha corresponde a una cuantizacion experimental orientada a inferencia en equipos con recursos limitados (portatiles con 4-8 GB de VRAM y 8 GB de RAM), generada especificamente para el fork vedic-llama.cpp v1.0.0.

El modelo parte de Llama-3.1-8B-Instruct de Meta, un transformer decoder-only denso de 8.030.261.312 parametros con licencia llama3.1 y ventana de contexto de 128.000 tokens segun las especificaciones del modelo original. La contribucion de esta distribucion no es arquitectonica sino de cuantizacion: aplica matrices de importancia (imatrix) para reducir el tamano de los pesos a 2,78-3,07 GiB manteniendo una perplejidad en WikiText-2 competitiva con cuantizaciones estandar como Q2_K.

Es relevante ahora porque propone una alternativa concreta al compromiso habitual entre calidad y huella de memoria en modelos de 8B: el archivo etiquetado como "laptop-8gb" pesa 2,78 GiB, obtiene una perplejidad de 9.33 frente a 9.45 de Q2_K estandar y reporta 49.72 tok/s en generacion, un 32,3 % mas que la linea base Q2_K. El repositorio ocupa 6,5 GB en total y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Llama 3.1 8B Instruct) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | 128.000 tokens (segun especificaciones del modelo base) |
| Tipos de cuantizacion | GGUF; dos variantes propietarias: vedic-laptop-8gb (2,78 GiB) y vedic-laptop-16gb (3,07 GiB), construidas con imatrix |
| Idiomas soportados | No disponible en la informacion proporcionada (segun el modelo base, 8 idiomas oficiales) |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (+ imatrix) |
| Tamano del repositorio | 6,5 GB |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |
| Runtime objetivo | vedic-llama.cpp v1.0.0 (fork de llama.cpp) |
| Pipeline declarado | No disponible |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base: un transformer decoder-only denso de 8.030.261.312 parametros. Esta distribucion no modifica el modelo, sino que produces cuantizaciones GGUF del mismo. La ficha del autor no detalla datos de entrenamiento, tokens vistos, composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde al modelo original de Meta y no se replica aqui.

La innovacion tecnica declarada es el metodo de cuantizacion denominado "vedic" e implementado en vedic-llama.cpp v1.0.0. Incluye el uso de imatrix (matrices de importancia por capa) y soporte en el comando de ejemplo para cache KV cuantizada con los parametros `-ctk kv_nq4_h` y `-ctv kv_nq4_h`. El autor reporta mediciones comparativas frente a dos lineas base de llama.cpp: la linea "vedic-laptop-8gb" (2,78 GiB) alcanza una perplejidad en WikiText-2 de 9.33 frente a 9.45 de Q2_K estandar y una velocidad `tg128` de 49.72 tok/s frente a 37.59 tok/s; la linea "vedic-laptop-16gb" (3,07 GiB) obtiene perplejidad 8.48 y 47.20 tok/s. Como referencia, el autor incluye Q4_K_M estandar (4.58 GiB, PPL 7.08, 44.32 tok/s) como linea base que desborda 4 GB de VRAM.

## Capacidades

- Generacion de texto conversacional en varios turnos, heredada del modelo Instruct de Llama 3.1.
- Razonamiento de un solo turno y multi-turno en el rango típico de un modelo de 8B.
- Instrucciones en formato chat de Llama 3.1 Instruct.
- Inferencia en GPU con offload completo (`-ngl 99`) y flash attention (`-fa on`) segun el comando de ejemplo.
- Cache KV cuantizada a 4 bits (parametros `kv_nq4_h` en el runtime vedic-llama.cpp).
- Capacidades de tool calling, agentes omulti-step reasoning: no verificables en la ficha del autor; se heredan de las capacidades del modelo base segun Meta, pero no se documentan pruebas en esta model card.
- Capacidades multilenguaje: no documentadas en la model card; el modelo base Llama 3.1 soporta oficialmente 8 idiomas.

## Casos de uso

- Despliegue en portatiles con 4 GB de VRAM y 8 GB de RAM: la variante "vedic-laptop-8gb" (2,78 GiB) cabe en dichos equipos, segun las mediciones del autor, mientras que Q4_K_M (4.58 GiB) desborda la VRAM y provoca swapping en portatiles de 8 GB.
- Prototipado local de asistentes conversacionales: el modelo puede servir como asistente de chat en una maquina de escritorio economica o en un mini-PC con 8 GB de RAM, usando la variante 8gb y el runtime vedic-llama.cpp.
- Evaluacion de cuantizaciones en entornos de investigacion: este repositorio permite reproducir las metricas de perplejidad WikiText-2 y throughput `tg128` del autor, y comparar con Q2_K y Q4_K_M estandar.
- Inferencia con contexto largo en equipos modestos: la ventana del modelo base (128.000 tokens) permite tareas de resumen de documentos extensos siempre que la memoria disponible soporte el coste adicional del cache KV; el autor incluye cuantizacion KV a 4 bits para mitigar el consumo.
- Despliegue en entornos de edge AI con runtime llama.cpp personalizado: los tags incluyen "edge-ai" y "endpoints_compatible", lo que apunta a uso en servidores de inferencia compatibles con la API de endpoints.
- Generacion de codigo asistida en estaciones de desarrollo sin GPU dedicada: el modelo 8B Instruct de Llama 3.1 gestiona tareas de autocompletado y explicacion de codigo; al no haber benchmarks de codigo en la ficha, la idoneidad debe validarse empiricamente.
- Desarrollo y pruebas de chat offline en terminal mediante `llama-completion` con el prompt indicado por el autor.

## Benchmarks y rendimiento

El autor publica mediciones de perplejidad en WikiText-2 y velocidad de generacion en GPU (`tg128`, tokens por segundo) para las cuatro variantes comparadas:

| Archivo | Tamano | WikiText-2 PPL | tg128 (tok/s) | Dispositivo objetivo |
|---|---:|---:|---:|---|
| Q4_K_M estandar (referencia) | 4,58 GiB | 7.08 | 44.32 | Desborda 4 GB de VRAM; swapping en portatiles de 8 GB |
| Q2_K estandar (referencia) | 2,96 GiB | 9.45 | 37.59 | Linea base |
| Vedica laptop 8gb | 2,78 GiB | 9.33 | 49.72 | GPU de 4 GB de VRAM y portatiles de 8 GB de RAM |
| Vedica laptop 16gb | 3,07 GiB | 8.48 | 47.20 | GPU de 6 GB+ de VRAM y portatiles de 16 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras de PPL y throughput anteriores proceden de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM: la variante 8gb (2,78 GiB en disco) esta disenada para caber en GPU de 4 GB de VRAM; la variante 16gb (3,07 GiB) para GPU de 6 GB o mas. El consumo real de VRAM excede al tamano del archivo por el cache KV y otros búferes; la cuantizacion KV a 4 bits reduce ese consumo.
- GPU recomendadas: segun la ficha del autor, GPU con 4 GB de VRAM (categoria de portatiles economicos) para la variante 8gb y GPU con 6 GB o mas para la variante 16gb. No se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion proporcionada.
- Cabe en GPU de consumo: si, segun el autor cabe en equipos de 4 GB de VRAM (por ejemplo, GPUs de portatiles con esa memoria) y en portatiles con 8 GB o 16 GB de RAM.
- Opciones de despliegue: vedic-llama.cpp v1.0.0 con el binario `llama-completion`; el uso de flags `-ngl 99 -fa on -ctk kv_nq4_h -ctv kv_nq4_h` especificos del runtime es necesario para obtener el rendimiento y el uso de memoria reportados.
- Latencia y throughput: 49.72 tok/s (`tg128`) con la variante 8gb y 47.20 tok/s con la variante 16gb, medidos por el autor en GPU. No se documenta hardware exacto de medicion ni latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Llama-3.1-8B-Instruct-Vedic-GGUF (8gb) | 8,03 B | 128.000 tokens (base) | 9.33 | llama3.1 | Hugging Face, autor Mihirt10 |
| Llama-3.1-8B-Instruct Q2_K estandar | 8,03 B | 128.000 tokens (base) | 9.45 | llama3.1 | llama.cpp / GGUF de terceros |
| Llama-3.1-8B-Instruct Q4_K_M estandar | 8,03 B | 128.000 tokens (base) | 7.08 | llama3.1 | llama.cpp / GGUF de terceros |
| Llama-3.1-8B-Instruct (original, BF16) | 8,03 B | 128.000 tokens (base) | No disponible en la ficha | llama3.1 | meta-llama en Hugging Face |

La comparativa se limita a distintas cuantizaciones del mismo modelo base, ya que la ficha no contiene datos sobre modelos alternativos. La comparativa con modelos de otros proveedores en el rango de 8B: no disponible.

## Limitaciones y advertencias

- La cuantizacion agresiva a 2,78-3,07 GiB implica perdida de calidad frente a Q4_K_M: la PPL de 9.33 y 8.48 frente a 7.08 de Q4_K_M indica un aumento de perplejidad del 20-32 %, con mayor riesgo de degradacion en razonamiento, codigo y tareas multilingues.
- El repositorio no registra descargas ni likes en el momento de la consulta y esta vinculado a un runtime fork (vedic-llama.cpp v1.0.0) de un autor individual; no hay evidencia de validacion independiente de las mediciones.
- Las cuantizaciones GGUF de 2-3 GiB de un modelo de 8B tienden a sufrir alucinaciones y degradacion en contextos largos; el autor no publica evaluaciones de seguridad, sesgos ni toxicidad.
- No hay informacion sobre idiomas soportados en la ficha; debe asumirse el soporte del modelo base Llama 3.1 (8 idiomas oficiales) sin verificar con estas cuantizaciones.
- La licencia llama3.1 impone restricciones especificas de la Llama 3.1 Community License, incluida una clausula de uso aceptable y requisitos de atribucion; para uso comercial deben revisarse los terminos de la licencia del modelo base.
- Los parametros `-ctk kv_nq4_h` y `-ctv kv_nq4_h` son especificos de vedic-llama.cpp y pueden no ser compatibles con versiones estandar de llama.cpp, vLLM, Ollama o TGI.
- No hay datos sobre pipeline, benchmarks de tareas o rendimiento multilingue verificables; el modelo no debe usarse en produccion sin una evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mihirt10/Llama-3.1-8B-Instruct-Vedic-GGUF
- Runtime vedic-llama.cpp v1.0.0: https://github.com/mihirtailoraipm-ux/vedic-llama.cpp
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
