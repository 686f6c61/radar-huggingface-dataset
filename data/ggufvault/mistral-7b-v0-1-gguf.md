# ggufvault/Mistral-7B-v0.1-GGUF

## Resumen

Repositorio de cuantizaciones GGUF estáticas de Mistral-7B-v0.1, el modelo base de 7.240 millones de parámetros publicado por Mistral AI. Lo mantiene el usuario ggufvault y ofrece los formatos Q8_0, Q6_K, Q5_K_M y Q4_K_M generados con llama.cpp, listos para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo subyacente es un transformer causal de tipo MistralForCausalLM con una ventana de contexto de 32.768 tokens, entrenado por Mistral AI y publicado con licencia Apache 2.0. Al tratarse de un modelo base (pretrained, sin ajuste instructivo), su función principal es la continuación de texto y el punto de partida para fine-tuning aplicado.

La relevancia de esta cuantización reside en el equilibrio entre huella de memoria y calidad: el archivo Q4_K_M ocupa 4,47 GB (unos 4,85 bits por peso) y requiere aproximadamente 5,5 GB de RAM o VRAM, lo que permite ejecutar un modelo de 7B en GPU de consumo con aceleración completa. El proceso de calibración emplea un corpus híbrido de chat, tool calling, código y cadena de pensamiento de aproximadamente 20.480 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (MistralForCausalLM) |
| Parámetros totales | 7.241.732.096 (7,24B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base original está en safetensors/PyTorch |
| Tamaño del repositorio | 23,4 GB (todos los archivos) |
| Librería | transformers (metadatos), ejecución vía llama.cpp |
| Descargas | 988 |
| Likes | 0 |
| Fecha de creación | 14 de diciembre de 2026 |
| Última actualización | 28 de diciembre de 2026 |

Tamaños de archivo por cuantización:

| Cuantización | Archivo | Tamaño | RAM/VRAM mínima |
|---|---|---|---|
| Q8_0 | Mistral-7B-v0.1-Q8_0.gguf | 7,70 GB | ~9,4 GB |
| Q6_K | Mistral-7B-v0.1-Q6_K.gguf | 6,01 GB | ~7,3 GB |
| Q5_K_M | Mistral-7B-v0.1-Q5_K_M.gguf | 5,21 GB | ~6,3 GB |
| Q4_K_M | Mistral-7B-v0.1-Q4_K_M.gguf | 4,47 GB | ~5,5 GB |

## Arquitectura y entrenamiento

El modelo base Mistral-7B-v0.1 es un transformer causal denso de 7.240 millones de parámetros con una ventana de contexto nativa de 32.768 tokens. Esta ficha corresponde exclusivamente a la conversión a GGUF mediante llama.cpp con cuantización K-Quant estática; no se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset del modelo original ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas del modelo base más allá de la arquitectura y la longitud de contexto.

El proceso de cuantización de ggufvault v6 Hybrid emplea un corpus de calibración compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca, con fines estratificados en chat multi-turno, function/tool calling, matemáticas con cadena de pensamiento y fragmentos de código. Los parámetros de calibración son --chunks 40 y --chunk 512, equivalentes a 20.480 tokens. El repositorio incluye además una referencia a una edición separada con cuantizaciones ponderadas iMatrix (IQ4_NL, IQ4_XS, IQ3_M) en ggufvault/Mistral-7B-v0.1-i1-GGUF.

## Capacidades

- Generación de texto autorregresiva, continuación de secuencias y prompting de tipo base (completion), sin plantilla instructiva entrenada.
- Ventana de contexto de 32.768 tokens, útil para documentos largos y conversaciones extensas.
- El modelo base está entrenado principalmente en inglés, acorde a la etiqueta de idioma "en".
- Soporte de function calling no entrenado de forma nativa en el modelo base; la calibración incluye ejemplos de tool calling, pero no convierte al modelo en un asistente instructivo.
- Capacidad de razonamiento y matemáticas inherente a un modelo base de 7B, sin modo thinking explícito ni etiquetas think.
- No dispone de capacidades de visión ni audio.
- Con el formato de prompt Mistral indicado en la model card (etiquetas SYSTEM_PROMPT e INST, con tokens de parada [/INST] y </s>), puede utilizarse en modo instructivo superficial, aunque no se garantiza comportarse como un modelo ajustado.

## Casos de uso

- Generación de texto en local en equipos con GPU de consumo: el archivo Q4_K_M de 4,47 GB se ejecuta en tarjetas de 8 GB de VRAM con descarga total de capas a GPU (ngl 99), permitiendo prototipos sin depender de API externas.
- Fine-tuning y ajuste posterior: el modelo base es un punto de partida habitual para LoRA/QLoRA en tareas de dominio específico; se usa el script de ajuste de Mistral AI o frameworks sobre el modelo original en safetensors, no el GGUF.
- Servidor de inferencia local mediante llama-server: la model card incluye un comando de arranque en el puerto 8080 con contexto 32768, adecuado para exponer una API compatible con OpenAI a aplicaciones internas.
- Relleno y autocompletado de documentos técnicos largos: los 32.768 tokens de contexto permiten pasar informes o contratos completos y pedir resúmenes o continuaciones.
- Base para evaluación y experimentación académica: investigadores que comparan calidad de cuantizaciones (Q8_0 frente a Q4_K_M) sobre el mismo modelo base pueden usar los cuatro formatos publicados en este repositorio.
- Integración en flujos de escritorio: distribution vía LM Studio, Jan, Ollama y Open WebUI permite a desarrolladores incorporar generación de texto a aplicaciones de escritorio sin infraestructura de servidor.
- Pipeline de generación de código de bajo coste: los archivos están calibrados con código Python y chain-of-thought matemático, lo que degrada menos estas tareas en cuantizaciones bajas, aunque sin ajuste instructivo el uso práctico se limita a completado de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye puntuaciones de MMLU, HumanEval, GSM8K ni otros conjuntos de evaluación para el modelo base ni para las cuantizaciones.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (cifras de la model card): Q8_0 unos 9,4 GB, Q6_K unos 7,3 GB, Q5_K_M unos 6,3 GB y Q4_K_M unos 5,5 GB.
- GPU recomendadas: por debajo de 8 GB de VRAM conviene Q4_K_M o menor; con 12-16 GB caben Q5_K_M y Q6_K; con 24 GB o más (RTX 4090, RTX 3090) cabe Q8_0 sin problemas. En entornos de servidor, A100 y H100 sobran para cualquiera de estos archivos y permiten servir contexto completo de 32K.
- GPU de consumo: sí cabe en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060 Ti) con Q4_K_M; en 16 GB (RTX 4070 Ti Super, RTX 4080) caben Q5_K_M y Q6_K con expandir contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server, llama serve), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI. La model card incluye comandos de una línea para llama.cpp y Ollama.
- Latencia y throughput: no se han publicado cifras de tokens por segundo en la información disponible.
- Consejos de ejecución de la model card: usar full GPU offload (--ngl 99) y Flash Attention (--fa auto). Con --c 32768 se puede aprovechar toda la ventana, aunque el consumo de memoria KV aumenta con la longitud del contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Cuantización en GGUF |
|---|---|---|---|---|---|
| Mistral-7B-v0.1-GGUF (esta ficha) | 7,24B | 32.768 | Apache 2.0 | Hugging Face (ggufvault) | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Mistral-7B-Instruct-v0.1 / v0.2 | 7,24B | 32.768 (v0.2) | Apache 2.0 | Hugging Face (mistralai) | Disponibles cuantizaciones de terceros |
| Llama 2 7B | 6,74B | 4.096 | Llama 2 Community | Hugging Face (Meta) | Disponibles cuantizaciones de terceros |
| Zephyr-7B-beta | 7,24B (base Mistral) | 32.768 | MIT | Hugging Face (HuggingFaceH4) | Disponibles cuantizaciones de terceros |

El modelo base comparte arquitectura con otros 7B de la familia Mistral; la ventaja de este repositorio frente a cuantizaciones genéricas es el corpus de calibración híbrido documentado y la disponibilidad simultánea de cuatro niveles K-Quant estáticos. No hay datos de rendimiento comparativos disponibles para cuantificar diferencias frente a modelos similares.

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta el dataset de entrenamiento del modelo original, por lo que no se puede detallar la composición ni los sesgos asociados; los modelos base en inglés tienden a reflejar sesgos de los corpus web empleados.
- Riesgo de alucinación: presente, como en cualquier modelo de lenguaje de 7B; al ser un modelo base sin alineamiento instructivo, el riesgo de respuestas incorrectas o incoherentes en formatos de pregunta-respuesta es mayor que en versiones ajustadas.
- Limitaciones de idioma: etiquetado solo para inglés; el rendimiento en castellano u otros idiomas no está garantizado ni evaluado.
- Limitaciones de contexto: la ventana nativa es de 32.768 tokens; usos por encima de esta longitud requieren técnicas de extensión no documentadas aquí. El consumo de memoria KV crece con la longitud de contexto.
- Restricciones de licencia: el modelo base es Apache 2.0, permisivo para uso comercial; la model card no indica restricciones adicionales para las cuantizaciones.
- Es un modelo base, no instructivo: no incluye entrenamiento RLHF, DPO ni ajuste instructivo, así que no se recomienda usarlo directamente como asistente conversacional sin ajuste o few-shot prompting.
- La cuantización introduce degradación: Q4_K_M es la opción más popular y ligera, pero los Q8_0 y Q6_K representan una fidelidad mayor al modelo original.
- La etiqueta de librería "transformers" en los metadatos no implica que los archivos GGUF se carguen con AutoModel; el runtime previsto es llama.cpp/Ollama/LM Studio.
- Los archivos pueden estar divididos en shards con sufijo 00001-of-0000N; hay que descargar todos los fragmentos antes de ejecutar.
