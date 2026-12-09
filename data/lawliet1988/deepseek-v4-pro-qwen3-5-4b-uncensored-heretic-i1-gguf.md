# lawliet1988/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF es una cuantizacion en formato GGUF del modelo xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic, publicada por el usuario lawliet1988. Se trata de un modelo de lenguaje de aproximadamente 4.326 millones de parametros (4,3B) derivado de la familia Qwen3.5, con tecnicas de destilacion de DeepSeek y un proceso de "abliteration" o decensurado que elimina las capas de rechazo alineadas del modelo original. La model card indica que es un modelo de vision, con archivos mmproj disponibles en el repositorio estatico del cuantizador.

El modelo esta pensado para generacion de texto y razonamiento, con enfasis en matematicas, STEM y capacidades de razonamiento explicito (tags de reasoning). Soporta seis idiomas: ingles, chino, coreano, japones, espanol y ruso. Su licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que combina tres tendencias actuales: modelos pequenos (4B) con capacidades de razonamiento destiladas, cuantizacion agresiva con imatrix para despliegue en hardware modesto, y la variante "uncensored/heretic" que elimina las salvaguardas de contenido. El repositorio ocupa 56,2 GB e incluye un amplio espectro de cuantizaciones desde IQ1_S (1,7 GB) hasta Q5_K_M, lo que permite ejecutarlo desde dispositivos con muy poca memoria hasta GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, con destilacion de DeepSeek; detalles exactos no disponibles) |
| Parametros totales | 4.326.350.848 (4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, Q3_K_S, IQ3_S, IQ3_M, IQ3_XS, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ4_NL, entre otras (cuantizaciones i1 con imatrix) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado con llama.cpp; repositorio estatico adicional con quants no-imatrix) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas de la model card, que indican `qwen3_5`, `distillation`, `deepseek`, `sft` y `mtp`. Esto sugiere un transformer decoder-only de la familia Qwen3.5, entrenado mediante supervised fine-tuning (SFT) y destilacion de un modelo DeepSeek de mayor tamano, con posible uso de multi-token prediction (MTP). El tag `reasoning` indica que el modelo esta entrenado para producir cadenas de razonamiento explicitas mediante etiquetas think.

El proceso "heretic/uncensored/abliterated" implica la eliminacion de las direcciones de activacion asociadas al rechazo de contenido, una tecnica conocida como abliteration. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La cuantizacion se ha realizado con llama.cpp usando tecnicas de imatrix (importance matrix) para preservar la calidad en cuantizaciones de baja precision.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito mediante etiquetas think (modo de pensamiento).
- Razonamiento matematico y tareas STEM (tags `math`, `stem`).
- Capacidades de vision: la model card indica que es un modelo de vision, con archivos mmproj en el repositorio estatico.
- Soporte multilingue en ingles, chino, coreano, japones, espanol y ruso.
- Destilacion de conocimiento desde modelos DeepSeek de mayor tamano.
- Comportamiento "uncensored": ausencia de rechazo ante peticiones que el modelo base rechazaria.
- No se confirma soporte de tool calling ni function calling en la informacion disponible.
- No se confirma soporte explicito de agentes o multi-step reasoning mas alla del modo de razonamiento.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de algebra, calculo y estadistica paso a paso gracias a su modo de razonamiento explicito, util para herramientas educativas o de verificacion de calculos.
- Generacion de codigo y explicaciones tecnicas: con 4,3B parametros y cuantizacion Q4_K_S (2,7 GB), puede ejecutarse en portatiles para autocompletado y explicacion de fragmentos de codigo en entornos de desarrollo locales.
- Investigacion sobre alineacion y seguridad: la variante uncensored permite estudiar el comportamiento de modelos sin salvaguardas, util para auditorias de seguridad y analisis de sesgos en entornos controlados.
- Procesamiento multilingue: con soporte para seis idiomas, puede usarse en traduccion asistida o atencion al cliente en espanol, ingles, chino, coreano, japones y ruso.
- Prototipado rapido en dispositivos de bajos recursos: las cuantizaciones IQ2 e IQ3 (1,9-2,3 GB) permiten desplegar el modelo en Raspberry Pi, moviles de gama alta o CPUs sin GPU dedicada.
- Analisis de documentos con vision: si se cargan los archivos mmproj, el modelo puede procesar imagenes junto con texto, util para extraccion de informacion de capturas o diagramas.
- Fine-tuning ligero y experimentacion: al ser Apache 2.0 y tener 4,3B parametros, sirve como base para LoRA o adaptadores en tareas especificas sin grandes requisitos de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB con IQ3_S, 2,7 GB con Q4_K_S, 3,2-3,5 GB con Q5_K_M y 4,5-5 GB con Q6_K (estimacion basada en el tamano de los archivos GGUF).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues concurrentes; cualquier GPU con al menos 4 GB de VRAM puede ejecutar las cuantizaciones bajas.
- Cabe en GPU de consumo: si, en practicamente todas las GPUs modernas con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF (llama-server). No se recomienda vLLM ni TGI para GGUF puro sin conversion.
- Latencia y throughput estimados: no disponibles; dependeran del hardware y de la cuantizacion elegida. En una RTX 4090 con Q4_K_S se puede esperar un throughput alto (decenas de tokens por segundo), aunque no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF (este) | 4,3B | no disponible | Apache 2.0 | GGUF | Destilado de DeepSeek, uncensored, vision, 6 idiomas |
| Qwen2.5-3B-Instruct | 3,1B | 32K (tipico) | Apache 2.0 | safetensors, GGUF | Modelo base de referencia de la familia Qwen, sin destilacion DeepSeek |
| Llama-3.2-3B-Instruct | 3,2B | 128K | Llama 3.2 Community | safetensors, GGUF | Multilingue limitado, no uncensored |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | safetensors, GGUF | Fuerte en razonamiento y codigo, sin variante uncensored oficial |

La comparativa es orientativa: no se dispone de benchmarks del modelo evaluado para contrastar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- El proceso de abliteration/uncensored elimina las salvaguardas de contenido: el modelo puede generar contenido toxico, ilegal o danino sin rechazo. No es apto para produccion orientada al publico sin capas de moderacion externas.
- Riesgo elevado de alucinacion: al ser un modelo de 4,3B destilado, su capacidad de facto-checking es limitada y puede inventar datos con seguridad aparente.
- La longitud de contexto no esta documentada; no se debe asumir una ventana grande sin verificacion previa.
- El soporte de tool calling y function calling no esta confirmado; conviene validarlo antes de integrarlo en pipelines de agentes.
- La calidad de las cuantizaciones muy bajas (IQ1, IQ2) es notablemente inferior; la propia model card advierte "very low quality" en Q2_K_S y "for the desperate" en IQ1_S.
- Aunque la licencia es Apache 2.0, el modelo base y los datos de destilacion pueden tener restricciones adicionales no declaradas; se recomienda revisar la licencia del modelo base xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se dispone de informacion sobre sesgos especificos, pero al derivar de un modelo entrenado principalmente en ingles y chino, el rendimiento en espanol, coreano, japones y ruso puede ser desigual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lawliet1988/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Repositorio estatico de cuantizaciones (mradermacher): https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
