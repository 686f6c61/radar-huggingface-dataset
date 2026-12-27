# lavendercomputing/LFM2.5-24B-A2B-Heretic-GSQ-RCO-GGUF

## Resumen
LFM2.5-24B-A2B-Heretic-GSQ-RCO-GGUF es una coleccion de cuatro builds GGUF cuantizados en precision mixta del modelo MoE LFM2.5-24B-A2B de LiquidAI, previamente sometido a un proceso de abliteracion (eliminacion del mecanismo de rechazo) mediante la herramienta Heretic y publicado por OS-Software. El repositorio lo mantiene lavendercomputing y esta pensado para su uso directo con llama.cpp.

El modelo subyacente es un transformer de mezcla de expertos de aproximadamente 24B parametros totales con unos 2B parametros activos por token, 131.072 tokens de contexto y vocabulario de 128.000 tokens. Al eliminar la direccion de rechazo de las matrices de pesos, el modelo reduce sus negativas a responder, algo relevante para casos de investigacion sobre alineacion y para aplicaciones que requieren menor filtrado previo del modelo.

Los cuatro archivos GGUF ocupan entre 6,99 y 9,78 GiB (2,50 a 3,50 bits por peso) gracias a una escalera de cuantizacion por expertos en la que los expertos enrutados, que concentran el 95,7% de los parametros, soportan la mayor parte de la compresion. Esto permite ejecutar un modelo de ~24B en GPU de consumo o incluso en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con bloques de convolucion corta y bloques de atencion completa (familia lfm2_moe) |
| Parametros totales | 23.971.587.712 (~24B) |
| Parametros activos | ~2B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ2_XS (2,50 BPW, 6,99 GiB), IQ2_S (2,70 BPW, 7,56 GiB), IQ3_XXS (3,01 BPW, 8,39 GiB), IQ3_S (3,50 BPW, 9,78 GiB); precision mixta por tensor (embeddings y router Q8_0, atencion Q6_K/Q8_0, shortconv Q6_K, MLP denso Q6_K, normas fp32) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (nombre de licencia: lfm1.0) |
| Formato de pesos | GGUF (tambien disponible el maestro BF16 y el Q8_0 en repositorios relacionados) |

## Arquitectura y entrenamiento
El modelo base es un MoE de 40 bloques: 38 bloques MoE con 64 expertos cada uno de dimensiones 1536x2048, 30 bloques con una pila de convolucion corta (shortconv.in_proj, shortconv.out_proj y shortconv.conv) y 10 bloques con atencion completa (K/V de 2048x512). Los embeddings estan ligados (no existe output.weight), el vocabulario es de 128.000 tokens y los expertos enrutados representan el 95,7% de todos los parametros. El repositorio es solo texto: no incluye bloque draft MTP/NextN, torre de vision, proyector ni archivo mmproj.

La variante Heretic se obtuvo mediante abliteracion sin entrenamiento: un proceso estima la direccion de rechazo del modelo, la proyecta fuera de matrices de pesos seleccionadas y acepta las iteraciones que cumplen una cota de divergencia KL junto con comprobaciones de comportamiento. La cadena de procedencia es BF16 del proveedor, abliteracion conservada en BF16 (OS-Software), un GGUF Q8_0 practicamente sin perdida y, por ultimo, los cuatro builds IQ2/IQ3 del presente repositorio. La cuantizacion se realizo con una matriz de importancia que cubre 516 de las 517 matrices 2-D significativas (la unica ausencia es token_embd.weight, fijada en Q8_0).

## Capacidades
- Generacion de texto conversacional y de razonamiento, segun el model card se comprueba salida de razonamiento en las pruebas de humo.
- Modelo solo texto en esta distribucion: sin torre de vision, audio ni proyector multimodal.
- No se documentan en la informacion disponible capacidades de tool calling, function calling ni uso como agente.
- Capacidades multilingues: no disponible (los idiomas del modelo base no constan en la ficha).
- Sin filtrado de rechazo: la abliteracion reduce las negativas a responder respecto al modelo original.
- Compatible con el ecosistema llama.cpp (familia lfm2_moe soportada de forma nativa).

## Casos de uso
- Investigacion sobre alineacion y refusal: el modelo permite estudiar como la abliteracion afecta a las trayectorias de activacion y a la coherencia general, con un maestro BF16 y un Q8_0 de referencia para comparar.
- Experimentacion local en equipos sin GPU dedicada: los builds IQ2/IQ3 caben en 7-10 GiB de RAM y se han probado con llama.cpp en CPU, con 8-11 t/s como senal de humo, suficiente para pruebas interactivas.
- Prototipos de chat conversacional en portatiles o estaciones de trabajo con una GPU de consumo de 8-16 GB: la cuantizacion IQ3_S reduce el peso a 9,78 GiB manteniendo el contexto de 131.072 tokens.
- Evaluacion comparativa de recetas de cuantizacion: los cuatro niveles (IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S) con la misma escalera por expertos permiten medir la curva calidad-tamano en un MoE de ~24B y 2B activos.
- Despliegue de bajo coste con llama.cpp en contenedores o servidores CPU: al estar orientado a llama.cpp y ser text-only, el pipeline de servicio se simplifica sin mmproj ni componentes adicionales.
- Generacion creativa sin rechazos en contextos de investigacion o contenido controlado: el modelo mantiene coherencia (comprobada en pruebas de humo) y reduce negativas frente al modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El model card solo menciona una prueba de humo con llama.cpp en CPU con 8-11 t/s y se aclara que esa cifra no es un dato de servicio.

## Requisitos de hardware
- VRAM/RAM estimada de pesos: 6,99 GiB (IQ2_XS), 7,56 GiB (IQ2_S), 8,39 GiB (IQ3_XXS) y 9,78 GiB (IQ3_S).
- GPU de consumo: los cuatro builds caben en tarjetas de 8-16 GB (por ejemplo, RTX 4060 Ti de 16 GB o RTX 4070/4080); el IQ3_S es el ajuste mas holgado. En tarjetas de 8 GB solo caben IQ2_XS e IQ2_S con poca holgura para la cache KV.
- GPU profesionales: A100, H100 y L40S sobran en capacidad; el repositorio no ofrece datos de rendimiento en estas GPU.
- Despliegue: llama.cpp (llama-cli, llama-server) es el entorno probado; no se documenta soporte en vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 8-11 t/s en CPU como senal de humo, no como dato de servicio; no hay cifras de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| lavendercomputing/LFM2.5-24B-A2B-Heretic-GSQ-RCO-GGUF (este) | ~24B totales, ~2B activos | 131.072 | LFM Open License v1.0 | Cuatro builds GGUF IQ2/IQ3 con abliteracion |
| LiquidAI/LFM2.5-24B-A2B | ~24B totales, ~2B activos | 131.072 | LFM Open License v1.0 | Modelo original de LiquidAI, sin abliterar |
| OS-Software/LFM2.5-24B-A2B-Uncensored-Heretic | ~24B totales, ~2B activos | 131.072 | no disponible en la informacion proporcionada | Maestro BF16 abliterado del que derivan estos GGUF |
| OS-Software/LFM2.5-24B-A2B-Uncensored-Heretic-GGUF | ~24B totales, ~2B activos | 131.072 | no disponible en la informacion proporcionada | Variante Q8_0 practicamente sin perdida |

## Limitaciones y advertencias
- La abliteracion no es una modificacion neutra: puede degradar la coherencia y aumentar la generacion de contenido sensible en comparacion con el modelo base, algo que el model card solo comprueba mediante pruebas de carga, ejecucion y coherencia.
- El suite de pruebas de comportamiento de Heretic pertenece al trabajo comunitario, no a este repositorio; no se garantiza el cumplimiento de un conjunto de pruebas de refusal.
- Los niveles IQ2/IQ3 heredan perdida de cuantizacion; el propio autor recomienda usar el Q8_0 o el BF16 de OS-Software para comparativas de calidad estrictas.
- Licencia LFM Open License v1.0: uso local e investigacion libre; el uso comercial solo esta permitido para entidades con ingresos anuales inferiores a 10 millones de dolares. Verificar antes de desplegar en produccion.
- El repositorio no incluye vision, audio, MTP/NextN, tool calling documentado ni informacion de idiomas soportados.
- Riesgo de alucinacion no evaluado en la informacion disponible; aplicar las salvaguardas habituales de generacion de texto.
- Las cifras de 8-11 t/s corresponden a CPU y a una prueba de humo, no deben interpretarse como rendimiento de servicio.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/lavendercomputing/LFM2.5-24B-A2B-Heretic-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Maestro BF16 abliterado: https://huggingface.co/OS-Software/LFM2.5-24B-A2B-Uncensored-Heretic
- Fuente Q8_0: https://huggingface.co/OS-Software/LFM2.5-24B-A2B-Uncensored-Heretic-GGUF/blob/main/LFM2.5-24B-A2B-Uncensored-Heretic-Q8_0.gguf
- Matriz de importancia: https://huggingface.co/mradermacher/LFM2.5-24B-A2B-Uncensored-Heretic-i1-GGUF/blob/main/LFM2.5-24B-A2B-Uncensored-Heretic.imatrix.gguf
- Heretic (herramienta de abliteracion): https://github.com/p-e-w/heretic
- Paper GSQ: https://huggingface.co/papers/2604.18556
- Paper RCO: https://huggingface.co/papers/2605.00649
