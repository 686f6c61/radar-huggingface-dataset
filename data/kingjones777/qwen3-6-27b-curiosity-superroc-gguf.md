# kingjones777/Qwen3.6-27B-Curiosity-SuperRoc-GGUF

## Resumen

Qwen3.6-27B-Curiosity-SuperRoc-GGUF es una cuantizacion GGUF en formato ROCmFP4 de 4 bits del modelo Bioaligned/Qwen3.6-27B-Curiosity, publicada por el usuario kingjones777. El paquete esta optimizado para el motor de inferencia local Super Roc sobre la APU Strix Halo (Ryzen AI Max+ 395, gfx1151), una plataforma con hasta 128 GB de memoria unificada que permite cargar modelos de ~27.000 millones de parametros en local sin GPU discreta. La build contiene un unico archivo GGUF de 15,05 GB con 4,48 bits por peso de media y una perplexity de 6,43 (contexto 4096, documento tecnico ingles de 11.000 tokens), ligeramente por encima del Q4_K_M estandar del mismo modelo (6,34).

El interes practico es la combinacion de tamano, precision y velocidad: el motor Super Roc declara 604,5 tok/s de prompt processing y 14,34 tok/s de generacion en p1k sobre Strix Halo, con contexto configurable hasta 131.072 tokens y soporte de modo thinking activable por peticion. La licencia es Apache 2.0 y el formato GGUF permite usarlo tambien desde Lemonade o, con limitaciones, en otras GPUs AMD RDNA 3, RDNA 3.5 y RDNA 4 mediante una build de previsualizacion.

La model card no detalla la arquitectura interna ni los datos de entrenamiento del modelo base, por lo que buena parte de las especificaciones figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer de Qwen3.6-27B usado como base; detalles internos no publicados) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (contexto cargado en la medicion del autor) |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits/peso) en capas feed-forward, atencion y recurrentes; Q6_K (6,56 bits/peso) en embedding de entrada y cabecera de salida; Q8_0 y FP32 en capas recurrentes, normas y escalas; media 4,48 bits/peso |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico Qwen3.6-27B-Curiosity-Q4_0-ROCmFP4-FAST-imatrix.gguf) |

## Arquitectura y entrenamiento

No hay informacion publicada en la model card sobre la arquitectura del transformer base, el corpus de entrenamiento, el numero de tokens procesados ni si se emplearon tecnicas de alineacion como RLHF o DPO. El modelo del que deriva es Bioaligned/Qwen3.6-27B-Curiosity, un modelo de ~27.000 millones de parametros de la familia Qwen 3.6, por lo que cabe esperar un transformer denso, aunque la ficha del autor no lo confirma. La citada tabla de precision menciona "capas recurrentes", lo que sugiere algun componente hibrido o recurrente en el modelo base, sin que se especifique su naturaleza.

La contribucion tecnica de este repositorio es la cuantizacion: ROCmFP4 es un formato de 4 bits desarrollado para GPUs AMD (proyecto ROCmFPX) con 4,25 bits por peso y una escala compartida cada 32 pesos. El archivo se genero con calibracion imatrix (etiqueta FAST-imatrix) y reserva mayor precision (Q6_K) para el embedding y la cabecera, lo cual explica la perplexity cercana al Q4_K_M convencional pese a usar menos bits en el cuerpo del modelo. El motor Super Roc implementa cache de prompt, decodificacion especulativa opcional (desactivada por defecto) y soporte de tool calling.

## Capacidades

- Generacion de texto conversacional de proposito general con contexto de hasta 131.072 tokens.
- Modo thinking activable por peticion mediante chat_template_kwargs.enable_thinking; el modo por defecto en el ejemplo es off.
- Tool calling / function calling: la medicion del autor registra 7/8 llamadas correctas en modo required y 7/8 en modo auto.
- Generacion de codigo, con un throughput medido de 13,8 tok/s de media sobre dos prompts de codigo.
- Razonamiento multi-turno con cache de prompt (6.961 de 6.985 tokens reutilizados en el segundo turno).
- Capacidades multilingues: no disponible (los idiomas no estan documentados).
- No se documenta soporte de vision, audio ni otras modalidades.

## Casos de uso

- Inferencia local en estaciones Strix Halo: equipos con Ryzen AI Max+ 395 y 128 GB pueden ejecutar un modelo de ~27B a 14 tok/s sin GPU discreta, ideal para desarrolladores que trabajan con datos sensibles fuera de la nube.
- Asistente de codigo en local: el throughput de 13,8 tok/s en generacion de codigo y el soporte de tool calling permiten integrarlo en editores o agentes de CLI que invocan herramientas locales.
- Analisis de documentos tecnicos extensos: con 131.072 tokens de contexto cabe un manual, un repositorio o un expediente completo; la cache de prompt acelera turnos sucesivos sobre el mismo material.
- Agentes con tool calling: la tasa de 7/8 llamadas correctas en pruebas manuales es un punto de partida razonable para prototipos de agentes locales, aunque requiere validacion adicional antes de produccion.
- Prototipado y evaluacion de cuantizaciones: investigadores en compresion de modelos pueden comparar ROCmFP4 frente a Q4_K_M usando la metrica de perplexity publicada y la receta imatrix del autor.
- Despliegue en entornos OEM con AMD: la integracion con Lemonade (lemonade pull y lemonade chat) ofrece una via rapida para demos en hardware AMD sin escribir infraestructura de servidor.
- Chat conversacional de un solo usuario: la latencia y los 14 tok/s son suficientes para uso interactivo individual, con penalizacion de presencia desactivada y prompt-lookup activado segun el comando recomendado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la informacion disponible. El autor publica solo metricas de perplexity y de rendimiento de inferencia:

| Metrica | Valor | Condiciones |
|---|---|---|
| Perplexity (ROCmFP4) | 6,43 | Documento tecnico en ingles de 11.000 tokens, contexto 4096 |
| Perplexity (Q4_K_M estandar) | 6,34 | Misma prueba con la cuantizacion estandar del mismo modelo |
| Prompt processing (p1k) | 604,5 tok/s | Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.2 |
| Prompt processing (p8k) | 613,4 tok/s | Misma configuracion |
| Generacion (p1k) | 14,34 tok/s | Misma configuracion |
| Generacion (p8k) | 48,91 tok/s | Misma configuracion |
| Generacion de codigo | 13,8 tok/s | Media de dos prompts |
| Tool calls correctas | 7/8 required; 7/8 auto | Misma configuracion |
| Cache de prompt turno 2 | 6.961 / 6.985 tokens | Descarte |
| Tiempo de carga | 18 s | Descarte |

## Requisitos de hardware

- Memoria: el archivo GGUF ocupa 15,05 GB; para contexto completo de 131.072 tokens hace falta memoria adicional para la cache KV, que solo puede estimarse cerca de 25-35 GB dependiendo de la configuracion (dato no publicado).
- GPU objetivo: Ryzen AI Max+ 395 (gfx1151, Strix Halo) con 128 GB de memoria unificada, donde se midieron todas las cifras.
- Otras GPU AMD en previsualizacion (sin velocidades publicadas): RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante la build AMD Preview 1 de Super Roc.
- Si la GPU tiene menos memoria que los 15 GB del modelo, el motor puede mantener capas en memoria del sistema con caida de rendimiento.
- GPUs NVIDIA/consumer: el formato ROCmFP4 esta disenado para AMD y no hay cifras sobre su uso en RTX 4090 u otras tarjetas NVIDIA; no disponible.
- Motores de despliegue: Super Roc (recomendado), Lemonade (configurando llama.cpp ROCm en el binario de Super Roc) y, en teoria, cualquier runtime basado en llama.cpp/ggml que reconozca los tipos ROCmFP4; no se confirma compatibilidad con vLLM, TGI ni la version estandar de Ollama.
- Latencia y throughput: los valores medidos arriba (604,5/613,4 tok/s de prompt y 14,34/48,91 tok/s de generacion) corresponden a una unica peticion; no hay datos de concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.6-27B-Curiosity-SuperRoc-GGUF | 26.896 M | 131.072 tokens | ROCmFP4 4,48 bpw, GGUF 15,05 GB | Perplexity 6,43; 14,34 tok/s gen; 604,5 tok/s prompt | Apache 2.0 | Hugging Face, optimizado para Strix Halo |
| Bioaligned/Qwen3.6-27B-Curiosity (base) | 26.896 M | no disponible | safetensors full precision (segun origen) | No disponible | Apache 2.0 | Hugging Face |
| Q4_K_M estandar del mismo modelo | 26.896 M | igual al base | Q4_K_M, 4-5 bpw | Perplexity 6,34 | Apache 2.0 | Hugging Face (referencia citada por el autor) |

No se dispone de informacion sobre modelos comparables de otros autores en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo base pertenece a una familia (Qwen 3.6) cuyo detalle de arquitectura y entrenamiento no se documenta en esta ficha; conviene consultar la model card original antes de confiar en capacidades especificas.
- La cuantizacion ROCmFP4 es un formato experimental reciente: Hugging Face no reconoce sus tipos de tensor y muestra cifras imprecisas en el repositorio, y solo un motor (Super Roc) lo ejecuta de forma fiable.
- La perplexity es casi identica a Q4_K_M (6,43 frente a 6,34) en una sola muestra de 11.000 tokens; no hay evaluaciones de calidad en benchmarks estandar.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera del ingles tecnico; la model card usa un documento en ingles para medir.
- Las tasas de tool calling (7/8) proceden de pruebas manuales del autor sin protocolo publico; no son garantia para uso en produccion.
- Los datos de rendimiento corresponden a una sola peticion en un chip concreto (Strix Halo); otras GPU AMD estan en previsualizacion y sin metricas.
- El modelo puede alucinar como cualquier LLM; no hay informacion sobre tecnicas de alineacion del base.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio no incluye informacion sobre responsabilidad ni garantias del autor; la cuantizacion es un trabajo derivado que puede heredar condiciones del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.6-27B-Curiosity-SuperRoc-GGUF
- Modelo base: https://huggingface.co/Bioaligned/Qwen3.6-27B-Curiosity
- Motor Super Roc (GitHub): https://github.com/kingjones30/superroc
- Build de previsualizacion AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reporte para otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
- Guia de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Proyecto ROCmFPX (formatos ROCm-FP4): https://github.com/charlie12345/ROCmFPX
