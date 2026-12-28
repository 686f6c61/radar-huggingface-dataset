# experimentalmachines/Qwen3-4B-Instruct-2507-q8kv-ExecuTorch

## Resumen

Qwen3-4B-Instruct-2507-q8kv-ExecuTorch es una version cuantizada y empaquetada para despliegue en dispositivo del modelo base Qwen/Qwen3-4B-Instruct-2507, publicada por experimentalmachines. Se distribuye en formato `.pte` de ExecuTorch con pesos a 4 bits y cache KV a 8 bits, pensada para ejecucion en CPU via XNNPACK en Android y en x86.

El empaquetado resulta relevante porque reduce la cache KV de 32 a 8 bits, lo que en el estudio previo del autor mejoro la velocidad de escritura de respuestas entre 1,2 y 3,4 veces con la ventana casi llena, y redujo el consumo de memoria. La cuantizacion del cache se fija por archivo, con variantes para ventanas de 2k, 4k, 8k, 16k y 32k tokens, con tamanos entre 2,66 y 2,72 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Instruct-2507, cuantizado para ExecuTorch XNNPACK) |
| Parametros totales | ~4B (modelo base; no se reporta el recuento exacto en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 o 32.768 tokens segun el archivo |
| Tipos de cuantizacion | Pesos 4 bits GPTQ (8da4w) y cache KV 8 bits (q8kv); cache 32 bits en la variante previa |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` (XNNPACK) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer del modelo base Qwen3-4B-Instruct-2507 y se entrega como derivado cuantizado. Los pesos a 4 bits coinciden exactamente con los de la version previa de cache de 32 bits del mismo autor. La innovacion principal es el almacenamiento del cache KV en 8 bits, con un ancho de cache fijado dentro de cada archivo `.pte`.

No se dispone de datos sobre el entrenamiento del modelo base, el detalle de la cuantizacion GPTQ ni metodologias de ajuste como RLHF o DPO en la informacion disponible. Los archivos se compilaron con ExecuTorch 1.5.1, requieren esa version o superior, las custom ops de LLM (`llama::custom_quantized_sdpa`) y los kernels cuantizados; cinco archivos de cache 8 bits de cinco familias de modelos tambien se ejecutaron en 1.6.0 y 1.7.0 en x86.

## Capacidades

- Generacion de texto en castellano y otros idiomas segun el modelo base (idiomas no listados en la ficha).
- Razonamiento, comprension y generacion de contenido conversacional del modelo Instruct.
- No se documentan en la informacion disponible soporte de tool calling, agentes, vision ni audio; estas capacidades dependen del modelo base.
- Ejecucion on-device en Android y x86 mediante ExecuTorch y apps como openweights y ExecuServe.
- Soporte de ventanas de contexto seleccionables de 2k a 32k tokens segun archivo.
- Cache KV a 8 bits para menor consumo de memoria y mayor velocidad de decodificacion con ventana llena.

## Casos de uso

- Asistente conversacional en Android: el archivo de 4k a 8k permite conversaciones multi-turno en dispositivo sin nube, con cierre de ventana configurable y cache KV de 8 bits para reducir uso de memoria.
- Generacion de texto offline en telefonos: el modelo de 2,66 GB cabe en almacenamiento de moviles de gama media-alta y funciona sin conexion mediante ExecuTorch y XNNPACK.
- Aplicaciones de accesibilidad y dictado: respuestas locales de baja latencia en CPU x86 o ARM, con soporte de hasta 32k tokens para documentos largos.
- Prototipado de asistentes embebidos en PCs sin GPU: inferencia CPU con XNNPACK y ventanas de 2k a 16k, usando ExecuServe u openweights.
- Resumen y extraccion de informacion en documentos: la ventana de 32k permite procesar documentos largos en un unico pase en dispositivo.
- Evaluacion de cuantizacion: el modelo sirve como referencia para comparar cache KV de 8 frente a 32 bits con las metricas reportadas de KL y retencion de token.
- Despliegue en entornos con restricciones de privacidad: todo el procesamiento ocurre localmente, sin envio de datos a servicios externos.

## Benchmarks y rendimiento

Medido en el archivo de 2k frente al modelo original en fp32, en x86 con ExecuTorch 1.5.1, con 141 prompts held-out y 1872 tokens a lo largo de respuestas del original. Un KL mas bajo es mejor.

| Metrica | Cache 8 bits | Cache 32 bits |
|---|---|---|
| Held-out: primer token del original conservado | 83,7 % | 84,4 % |
| Held-out: KL medio | 0,273 | 0,285 |
| A lo largo de respuestas: token del original conservado | 89,7 % | 90,1 % |
| A lo largo de respuestas: KL medio | 0,147 | 0,154 |
| Velocidad de escritura (estudio previo, 4 modelos) | 1,2–3,4x mas rapido | referencia |
| Memoria | menor | referencia |

Nota del autor: se trata de mediciones de primera eleccion y distribucion, no de precision en tareas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/tamano en disco: archivos entre 2,66 GB (2k y 4k) y 2,72 GB (32k); repo completo de 13,4 GB.
- Ejecucion prevista en CPU via XNNPACK, no en GPU; no se reportan requisitos de VRAM.
- Compatible con Android y x86; requiere ExecuTorch 1.5.1 o superior, custom ops de LLM y kernels cuantizados.
- No hay tiempos medidos en telefono; la latencia no esta cuantificada en la informacion disponible.
- Opciones de despliegue: ExecuTorch con apps Android (openweights, ExecuServe, donde el nombre corto termina en `-q8kv`); no se documenta vLLM, llama.cpp, Ollama ni TGI para este formato.
- Estudio previo en cuatro modelos: la cache 8 bits escribio respuestas 1,2 a 3,4 veces mas rapido que la de 32 bits con la ventana casi llena, y la lectura del prompt fue similar o algo menor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / ejecucion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-q8kv-ExecuTorch | ~4B | 2k-32k segun archivo | ExecuTorch `.pte`, CPU XNNPACK | Apache 2.0 | Cache KV 8 bits, pesos 4 bits GPTQ |
| Qwen3-4B-Instruct-2507-ExecuTorch (mismo autor) | ~4B | 2k-32k segun archivo | ExecuTorch `.pte` | Apache 2.0 | Mismos pesos 4 bits, cache KV 32 bits |
| Qwen/Qwen3-4B-Instruct-2507 (original) | ~4B | No disponible en la informacion | Safetensors (fp16/bf16) | Apache 2.0 | Modelo base sin cuantizar; requiere GPU o CPU con mayor memoria |
| Qwen3-4B-Instruct | ~4B | No disponible en la informacion | Safetensors | Apache 2.0 | Variante anterior de la familia Qwen3-4B |

## Limitaciones y advertencias

- No se han publicado benchmarks de tareas; las metricas del autor miden retencion del primer token y KL, no precision de tareas.
- Ventana fijada por archivo: para contextos mayores hay que usar el archivo de 16k o 32k, que ocupa algo mas de disco.
- No se reportan tiempos en dispositivo movil; el rendimiento en telefono es estimado.
- Requiere ExecuTorch 1.5.1 o superior con custom ops de LLM y kernels cuantizados; las versiones 1.6 y 1.7 solo se verificaron en cinco archivos de cache 8 bits de cinco familias en x86.
- Idiomas soportados y sesgos no estan documentados en la informacion disponible; el riesgo de alucinacion del modelo base no se cuantifica aqui.
- El modelo es un derivado cuantizado de Qwen3-4B-Instruct-2507 bajo Apache 2.0; el uso comercial esta permitido segun esa licencia, aunque conviene revisar los archivos de licencia originales incluidos.
- Cuantizacion a 4 bits de pesos y 8 bits de cache introducen perdida de calidad leve pero medible frente al modelo fp32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/Qwen3-4B-Instruct-2507-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante previa con cache 32 bits: https://huggingface.co/experimentalmachines/Qwen3-4B-Instruct-2507-ExecuTorch
- Estudio del autor sobre cache KV: https://experimentalmachines.org/experiments/kv-cache-apps/
- Repositorio openweights: https://github.com/alpharomercoma/openweights
- Licencia upstream: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
