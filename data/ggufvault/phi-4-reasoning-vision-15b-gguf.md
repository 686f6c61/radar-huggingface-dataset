# ggufvault/Phi-4-reasoning-vision-15B-GGUF

## Resumen

Phi-4-reasoning-vision-15B-GGUF es la version cuantizada en formato GGUF del modelo multimodal microsoft/Phi-4-reasoning-vision-15B, publicada por el usuario ggufvault el 22 de diciembre de 2026. El modelo es un vision-language de 14.659.507.200 parametros (el autor indica 15.12B) orientado a razonamiento multimodal, matematicas visuales, OCR, analisis de graficos y grounding de interfaces graficas (GUI grounding) para casos de uso de computer-use.

La relevancia practica del repositorio radica en que empaqueta el modelo original en cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) junto con el proyector multimodal `mmproj`, lo que permite ejecutar un VLM de ~15B en equipos locales mediante llama.cpp, Ollama, LM Studio o Jan sin necesidad de GPUs de datacenter. El contexto maximo declarado es de 32.768 tokens y la licencia es MIT, lo que elimina fricciones para uso comercial.

La model card reporta resultados del modelo base en AI2D (84.8), ChartQA (83.3), MathVista MINI (75.2), OCRBench (76) y ScreenSpot-V2 (88.2), cifras competitivas frente a alternativas de 8B y 12B, aunque por debajo de las variantes de 32B de Qwen3-VL en tareas de matematica visual y MMMU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Phi4ForCausalLMV (phi4-siglip), transformer multimodal con encoder de vision SigLIP y decoder causal Phi-4 |
| Parametros totales | 14.659.507.200 segun metadatos del Hub (15.12B segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M disponibles en un repositorio i1-GGUF separado |
| Idiomas soportados | en (ingles) |
| Licencia | mit |
| Formato de pesos | GGUF (llama.cpp), acompanado de mmproj para la torre de vision |

## Arquitectura y entrenamiento

La arquitectura es `Phi4ForCausalLMV`, una variante multimodal del linaje Phi-4-reasoning. Combina un encoder de vision basado en SigLIP (de ahi la denominacion `phi4-siglip` de la model card) con un decoder causal de lenguaje, alimentando los tokens visuales al decoder como parte de la secuencia de entrada. El pipeline declarado es `image-text-to-text` y el modelo esta etiquetado como conversacional y compatible con endpoints de Inference.

El modelo esta disenado para razonamiento encadenado (chain-of-thought) mediante etiquetas think en la plantilla de chat ChatML heredada de Qwen (marcadores `<|im_start|>` y `<|im_end|>`, con `--jinja`). La model card distingue resultados con "force thinking" y "force nothink", lo que confirma que el modo de razonamiento puede forzarse o suprimirse. Los parametros de muestreo por defecto del `generation_config.json` son `temperature=0.8` y `top_p=0.95`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO al modelo base; solo se indica para la cuantizacion un corpus de calibracion denominado `vlm_multimodal` compuesto por sondas de OCR, GUI y graficos, Bartowski v5 y teknium/OpenHermes-2.5.

## Capacidades

- Generacion de texto y dialogo multimodal con imagenes como entrada (`image-text-to-text`).
- Razonamiento visual con cadena de pensamiento: la model card reporta configuraciones `force thinking` y `force nothink`, con mejoras notables al forzar razonamiento en MathVerse MINI (53.1 frente a 44.9) y ChartQA (82.9 en modo thinking frente a 76.5 en nothink).
- Matematicas visuales: resolucion de problemas formulados sobre diagramas, graficos y figuras (MathVista 75.2, MathVerse MINI 44.9, MathVision MINI 36.2).
- OCR y comprension de documentos: lectura de texto en imagenes con OCRBench de 76.
- Analisis de graficos y charts: ChartQA de 83.3, con caida a 76.5 al desactivar el razonamiento.
- GUI grounding y computer-use: localizacion de elementos de interfaz con ScreenSpot-V2 de 88.2, orientado a agentes que operan sobre escritorio o navegador.
- Comprension de diagramas cientificos y esquemas (AI2D 84.8).
- Plantilla de chat compatible con plantillas Jinja y modo thinking, soportando system prompt persistente.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, audio o generacion de imagenes.

## Casos de uso

- Automatizacion de escritorio y agentes computer-use: el modelo puede recibir capturas de pantalla y devolver coordenadas de elementos de interfaz gracias a su rendimiento en ScreenSpot-V2 (88.2), lo que permite construir agentes que hagan clic, escriban y naveguen sin APIs especificas de sistema operativo.
- Digitalizacion de documentos escaneados: extraccion de texto y estructura de facturas, formularios y contratos con OCRBench de 76 y contexto de 32K, suficiente para procesar documentos de varias paginas en una sola ventana.
- Analisis de graficos financieros y paneles de control: interpretacion de series temporales y tablas en imagenes con ChartQA de 83.3, util para automatizar informes sobre dashboard capturados.
- Tutorizacion de matematicas y ciencias: resolucion paso a paso de problemas visuales de geometria y fisica con MathVista de 75.2 y modo thinking activado, adecuado para plataformas educativas que necesitan explicar el razonamiento.
- Accesibilidad visual: descripcion de imagenes y lectura en voz alta de graficos para usuarios con discapacidad visual, desplegable en local sin enviar capturas a servicios externos.
- Despliegue en entorno local con privacidad de datos: al distribuirse en GGUF y ejecutarse con llama.cpp u Ollama en una sola GPU, permite procesar imagenes confidenciales (sanidad, legal, defensa) sin salir de la maquina.
- Analisis de capturas de QA: revision automatica de interfaces detectando problemas de layout o textos truncados mediante OCR y grounding de elementos.

## Benchmarks y rendimiento

Resultados reportados por el modelo base microsoft/Phi-4-reasoning-vision-15B, copiados en la model card de esta cuantizacion. No se han publicado resultados medidos sobre los ficheros GGUF cuantizados; las cifras corresponden a los pesos de referencia previos a la cuantizacion.

Comparativa en modo instruct/clasico (threshold indicado por el autor):

| Benchmark | Phi-4-reasoning-vision-15B | Phi-4-reasoning-vision-15B - force nothink | Phi-4-mm-instruct | Kimi-VL-A3B-Instruct | gemma-3-12b-it | Qwen3-VL-8B-Instruct-32K | Qwen3-VL-32B-Instruct-32K |
|---|---|---|---|---|---|---|---|
| AI2D_TEST | 84.8 | 84.7 | 68.6 | 84.6 | 80.4 | 83.0 | 85.0 |
| ChartQA_TEST | 83.3 | 76.5 | 23.5 | 87.0 | 39.0 | 83.2 | 84.0 |
| HallusionBench | 64.4 | 63.1 | 56.0 | 65.2 | 65.3 | 74.1 | 74.9 |
| MathVerse_MINI | 44.9 | 43.8 | 32.4 | 41.7 | 29.8 | 57.4 | 64.2 |
| MathVision_MINI | 36.2 | 34.2 | 20.0 | 28.3 | 31.9 | 50.0 | 60.5 |
| MathVista_MINI | 75.2 | 68.7 | 50.5 | 67.1 | 57.4 | 76.4 | 81.8 |
| MMMU_VAL | 54.3 | 52.0 | 42.3 | 52.0 | 50.0 | 64.6 | 70.6 |
| MMStar | 64.5 | 63.3 | 45.9 | 60.0 | 59.4 | 69.9 | 74.3 |
| OCRBench | 76.0 | 75.6 | 62.6 | 86.5 | 75.3 | 90.0 | 88.5 |
| ScreenSpot_v2 | 88.2 | 88.3 | 28.5 | 89.8 | 3.5 | 91.5 | 93.9 |

Comparativa en modo thinking:

| Benchmark | Phi-4-reasoning-vision-15B | Phi-4-reasoning-vision-15B - force thinking | Kimi-VL-A3B-Thinking | gemma3-12b-it | Qwen3-VL-8B-Thinking-40K | Qwen3-VL-32B-Thinking-40K |
|---|---|---|---|---|---|---|
| AI2D_TEST | 84.8 | 79.7 | 81.2 | 80.4 | 83.9 | 87.2 |
| ChartQA_TEST | 83.3 | 82.9 | 73.3 | 39.0 | 78.6 | 79.1 |
| HallusionBench | 64.4 | 63.9 | 70.6 | 65.3 | 73.0 | 76.6 |
| MathVerse_MINI | 44.9 | 53.1 | 61.0 | 29.8 | 73.3 | 78.2 |
| MathVision_MINI | 36.2 | 36.2 | 50.3 | 31.9 | 50.7 | 58.6 |
| MathVista_MINI | 75.2 | 74.1 | 78.6 | 57.4 | 79.5 | 83.8 |
| MMMU_VAL | 54.3 | 55.0 | 60.2 | 50.0 | 65.3 | 72.2 |
| MMStar | 64.5 | 63.9 | 69.6 | 59.4 | 72.3 | 75.7 |
| OCRBench | 76.0 | 73.7 | 79.9 | 75.3 | 82.0 | 85.0 |
| ScreenSpot_v2 | 88.2 | 88.1 | 81.8 | 3.5 | 92.7 | 83.1 |

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto, aproximada a partir del tamano de pesos de ~15B): Q8_0 en torno a 16-18 GB; Q6_K en torno a 13-14 GB; Q5_K_M en torno a 11-12 GB; Q4_K_M en torno a 10-11 GB. A estas cifras hay que sumar el `mmproj` de vision (no se indica su tamano exacto en la informacion disponible) y la cache KV para hasta 32K tokens.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para servir a varios usuarios; RTX 4090 (24 GB) permite Q6_K o Q8_0 con contexto moderado; RTX 3090 (24 GB) equivalente; GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) pueden ejecutar Q4_K_M o Q5_K_M con contexto reducido.
- Cabe en GPU de consumo: si, en GPUs con 16 GB o mas para cuantizaciones Q4_K_M y Q5_K_M; con 24 GB es viable Q6_K o Q8_0 con contexto largo. Por debajo de 12 GB conviene usar cuantizaciones mas agresivas del repositorio i1-GGUF (IQ4_NL, IQ4_XS, IQ3_M).
- Opciones de despliegue: llama.cpp (con `--mmproj` apuntando al proyector), Ollama, LM Studio, Jan y Open WebUI, segun los runtimes listados por el autor. Tambien es compatible con endpoints de Inference por los tags del Hub.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. No se han publicado mediciones de tokens por segundo ni latencia por imagen.
- Repositorio completo: 48.7 GB, ya que contiene todas las cuantizaciones; solo es necesario descargar el fichero GGUF y el `mmproj` correspondientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Puntos fuertes frente a Phi-4-reasoning-vision-15B | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-reasoning-vision-15B (este modelo) | 14.66B (15.12B segun el autor) | 32.768 | MIT | Mejor ChartQA (83.3) y MathVista que gemma3-12b-it y Phi-4-mm; ScreenSpot-V2 88.2 | Hugging Face, GGUF local |
| Qwen3-VL-8B-Instruct | 8B | 32K (variante 4K y 32K) | no disponible en la informacion | Mejor en HallusionBench, MMMU, OCRBench y ScreenSpot-V2; menor tamano | Hugging Face |
| Qwen3-VL-32B-Instruct | 32B | 32K | no disponible en la informacion | Superior en practicamente todos los benchmarks (MMMU 70.6, OCRBench 88.5, ScreenSpot 93.9), pero requiere mucho mas VRAM | Hugging Face |
| gemma-3-12b-it | 12B | no disponible | no disponible en la informacion | Igualado en AI2D; Phi-4 le supera de forma amplia en ChartQA (83.3 frente a 39.0) y grounding (88.2 frente a 3.5) | Hugging Face |
| Kimi-VL-A3B-Instruct | ~3B activos (MoE) | no disponible | no disponible en la informacion | Mejor en OCRBench (86.5) y ChartQA (87.0) con mucho menos computo activo | Hugging Face |

La ventaja diferencial de esta cuantizacion es la combinacion de licencia MIT, pesos GGUF listos para llama.cpp/Ollama y un rendimiento en GUI grounding muy superior a gemma-3-12b-it y Phi-4-mm-instruct, aunque por debajo de las familias Qwen3-VL y Kimi-VL en OCR y matematicas visuales complejas.

## Limitaciones y advertencias

- Solo soporta ingles (tag `language: en`); el rendimiento en castellano no esta evaluado y no debe asumirse paridad.
- Las cuantizaciones Q4_K_M y Q5_K_M introducen perdida apreciable de precision en tareas sensibles a tokens exactos como OCR y grounding de coordenadas; para produccion con OCR se recomienda Q6_K o Q8_0.
- El modo thinking incrementa notablemente el numero de tokens generados y la latencia; segun los datos de la model card, en algunos benchmarks el modo nothink rinde igual o mejor (ScreenSpot_v2 88.3 frente a 88.1; OCRBench 75.6 frente a 73.7), por lo que conviene seleccionar el modo segun la tarea.
- El modelo base presenta cifras mas bajas que Qwen3-VL-32B y Kimi-VL en MMMU, MathVerse y MathVision: en matematicas visuales avanzadas y conocimiento multimodal general suele ser inferir al resultado.
- Riesgo de alucinacion en descripciones de imagenes ambiguas y en OCR con tipografias degradadas o baja resolucion; HallusionBench de 64.4 indica vulnerabilidad a preguntas capciosas sobre imagenes.
- Licencia MIT declarada en el Hub, pero la informacion disponible no incluye los terminos completos del modelo base original ni las restricciones de terceros de los datos de entrenamiento; debe verificarse en microsoft/Phi-4-reasoning-vision-15B antes de uso comercial.
- El repositorio es una cuantizacion de terceros (ggufvault), no oficial de Microsoft; no hay garantia de reproducibilidad ni de resultados medidos tras la cuantizacion.
- El contexto de 32.768 tokens con imagenes de alta resolucion puede consumir presupuesto de contexto rapidamente; conviene limitar el numero de imagenes por turno.
- No se documenta soporte de tool calling o function calling, lo que limita su uso directo en pipelines agenticos que requieran invocacion estructurada de herramientas sin un wrapper externo.
- La plantilla de chat usa ChatML heredada de Qwen; integraciones que esperen el formato nativo de Phi pueden requerir adaptacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Phi-4-reasoning-vision-15B-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-vision-15B
- Linaje upstream Phi-4-reasoning: https://huggingface.co/microsoft/Phi-4-reasoning
- Cuantizaciones i1-GGUF (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/Phi-4-reasoning-vision-15B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
