# John7654321/LFM2.5-230M-QAD-Research-d271313d6e5d-GGUF

## Resumen

LFM2.5-230M QAD Research es una variante experimental del modelo LFM2.5-230M de Liquid AI, publicada por el usuario John7654321 en Hugging Face. Se trata de un fine-tune con adaptador LoRA consciente de cuantizacion (QAD) sobre una version podada por residuos del modelo base, distribuido en formato GGUF con pesos Q4_0 en el cuerpo y un tensor de salida Q6_K. El modelo conserva el tokenizador y los identificadores de tokens del original, e incorpora omisiones de ramas residuales en las capas 8 y 11, heredadas del modelo padre.

El modelo resuelve un caso de investigacion muy acotado: explorar tecnicas de cuantizacion consciente del entrenamiento y poda de residuos sobre un transformer pequeno de 296,8 millones de parametros. No es un modelo de proposito general ni un lanzamiento oficial de Liquid AI, sino un artefacto derivado con fines de experimentacion. Su relevancia es limitada fuera de ese contexto, ya que no cuenta con descargas ni validacion de la comunidad en el momento de la ficha.

La arquitectura subyacente corresponde a la familia LFM2.5 de Liquid AI, si bien la model card no detalla la composicion exacta de capas ni el regimen de entrenamiento. El contexto maximo, los idiomas soportados y los datos de entrenamiento no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de LFM2.5 (detalle de capas no disponible) |
| Parametros totales | 296.802.048 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (cuerpo), Q6_K (tensor de salida) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de un fine-tune QAD de LFM2.5-230M que fue sometido a poda de residuos. Sobre esa base se aplico un adaptador LoRA consciente de cuantizacion que actualiza las proyecciones del cuerpo, y los pesos publicados combinan las actualizaciones de dos checkpoints guardados. El adaptador esta fusionado dentro del GGUF, de modo que la inferencia no emplea tablas de consulta ni respuestas almacenadas. El cuerpo usa pesos Q4_0 y se preserva la embedding de entrada completa de 65.536 filas.

El tensor de salida es un Q6_K separado que mantiene el subconjunto fijo de 8.192 filas del modelo padre, con el resto de filas a cero. Los identificadores de tokens y el tokenizador no cambian. Las ramas residuales de salida del mixer y del feed-forward en las capas 8 y 11 (indexadas desde cero) tienen escalas a cero y pueden omitirse en cualquier entrada con un runtime compatible. Tanto el subconjunto de salida fijo como las omisiones residuales se heredan del modelo padre. El alcance de entrenamiento y evaluacion se documenta en `provenance.json`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Razonamiento basico y generacion de texto general, limitado por el tamano de 296,8 M de parametros.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el tokenizador es el del modelo padre, pero no se documentan idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Inferencia optimizada mediante omision de ramas residuales en capas 8 y 11 en runtimes compatibles.

## Casos de uso

- Investigacion en cuantizacion consciente del entrenamiento: el modelo sirve como banco de pruebas para medir el impacto de QAD y LoRA fusionado sobre un transformer pequeno en formato GGUF, comparando la perplejidad frente al modelo padre.
- Estudio de poda de residuos: las capas 8 y 11 con escalas a cero permiten analizar como afecta la omision de ramas residuales a la calidad de generacion en un runtime compatible.
- Validacion de pipelines GGUF: util para comprobar que un runtime (llama.cpp, Ollama) maneja correctamente tensores de salida parciales con filas a cero y omisiones de capas.
- Prototipado de chat ligero en local: al ocupar 0,2 GB, puede ejecutarse en CPU o GPU de gama baja para demos de conversacion sin requisitos de hardware.
- Pruebas de regresion de tokenizadores: al conservar tokenizador e IDs del modelo padre, sirve para verificar compatibilidad de tokenizacion entre variantes.
- Educacion y experimentacion: ejemplo didactico de como se compone un artefacto derivado (poda, LoRA, cuantizacion) a partir de un modelo base publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con cuantizacion Q4_0; el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM; tambien viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1050, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF que soporten omision de ramas residuales; vLLM y TGI no soportan GGUF de forma nativa en este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-230M QAD Research (este) | 296,8 M | No disponible | LFM Open License v1.0 | GGUF | Hugging Face, 0 descargas |
| LiquidAI/LFM2.5-230M-GGUF (padre) | ~230 M (nominal) | No disponible | LFM Open License v1.0 | GGUF | Hugging Face, oficial |
| Otros transformers pequenos (~300 M) | ~300 M | No disponible | Variable | Safetensors/GGUF | Hugging Face |

La comparacion con alternativas de la misma categoria no esta disponible con datos verificables en la informacion proporcionada. El unico comparable directo documentado es el modelo padre, del que este deriva mediante poda y QAD.

## Limitaciones y advertencias

- Modelo experimental de investigacion: no es un lanzamiento oficial de Liquid AI y no cuenta con validacion de la comunidad (0 descargas, 0 likes).
- El tensor de salida solo conserva 8.192 filas de las 65.536 de la embedding de entrada, con el resto a cero; esto puede degradar la generacion para tokens fuera del subconjunto fijo.
- Las ramas residuales de las capas 8 y 11 estan anuladas; un runtime que no las omita puede producir resultados incorrectos.
- Riesgo de alucinacion elevado por el tamano reducido (296,8 M de parametros) y por el proceso de poda y cuantizacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- Licencia LFM Open License v1.0: es necesario revisar sus terminos antes de cualquier uso comercial, ya que impone restricciones especificas.
- No se documentan datos de entrenamiento ni evaluacion mas alla de `provenance.json`; la trazabilidad del fine-tune es limitada.
- No apto para produccion sin una evaluacion previa exhaustiva frente al modelo padre.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/John7654321/LFM2.5-230M-QAD-Research-d271313d6e5d-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M-GGUF
