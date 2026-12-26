# hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-KQ-GGUF

## Resumen

Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-KQ-GGUF es una redistribucion cuantizada en formato GGUF del modelo base hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated, una variante derivada de la familia Gemma 4 de Google con modificaciones de tipo "abliterated" y "heretic" (eliminacion de direcciones de rechazo). El autor, hf92739, aplica una asignacion de tipos de cuantizacion por tensor bajo restriccion de presupuesto de bytes mediante la herramienta knapquant, siguiendo la metodologia de ISTA-DASLab para GSQ + RCO.

El modelo cuenta con 7.463.013.674 parametros segun los metadatos del Hub y se distribuye en un repositorio de 8,0 GB. Su interes principal reside en la tecnica de cuantizacion: en lugar de aplicar un tipo uniforme, se elige un tipo GGUF por tensor (de IQ2_XXS a Q8_0) minimizando el dano KL predicho frente al modelo de precision completa, lo que permite comprimir con calidad superior a la cuantizacion homogenea. El archivo principal disponible es Q8_0 (7,97 GB), orientado a equipos con 6 GB de VRAM o mas.

La licencia es la de Gemma (terminos de uso de Google), lo que condiciona el uso comercial. El modelo no publica datos de idiomas, pipeline ni benchmarks en la informacion disponible, y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), segun el modelo base; detalles de configuracion no disponibles |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS a Q8_0 (asignacion per-tensor bajo presupuesto); archivo publicado Q8_0 |
| Idiomas soportados | no disponibles |
| Licencia | gemma (terminos de uso de Gemma) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF del modelo base hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated, que a su vez deriva de la arquitectura Gemma 4 con modificaciones de tipo abliteration (eliminacion de direcciones de rechazo en los pesos) y "heretic". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original, ni si se aplico RLHF o DPO en la variante abliterated.

La innovacion tecnica relevante reside en el proceso de cuantizacion implementado con knapquant: (1) cuantizacion de cada tensor en todos los tipos de IQ2_XXS a Q8_0 con una matriz de importancia usando llama-quantize; (2) evaluacion del modelo en precision completa y guardado de logits; (3) medicion de tasas KL de cada tensor cuantizado frente al modelo full precision; (4) generacion de mapas de asignacion bajo distintos presupuestos de bytes mediante un solver de mochila mkcp; y (5) ensamblado de los tensores en un GGUF segun el mapa coste-calibrado. Segun la model card, no se aplica RCO ni GSQ. Los datasets citados para la matriz de importancia son OpenIntelligenceNet/Uncensored-Imatrix-Calibration-Mixed-Data, SaladTechnologies/fiction-1b y Salesforce/wikitext.

## Capacidades

- Generacion de texto conversacional (etiqueta conversational en el Hub).
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Razonamiento y generacion de codigo: se infiere por su herencia de la familia Gemma 4, si bien no hay documentacion explicita en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (modo pensamiento, vision, audio): no documentadas.
- Ejecucion en llama.cpp y servidores compatibles GGUF (Ollama, vLLM con backend GGUF, TGI si soporta GGUF).

## Casos de uso

- Despliegue en equipos de consumo con 6-8 GB de VRAM: el archivo Q8_0 (7,97 GB) esta pensado para tarjetas con 6 GB de VRAM o mas, permitiendo ejecutar inferencia local de un modelo de 7,4 B parametros sin depender de servicios en la nube.
- Investigacion sobre cuantizacion selectiva: el repositorio publica tambien el archivo imatrix.gguf (8,87 MB), util para reproducir el proceso y generar nuevas asignaciones per-tensor con knapquant.
- Generacion de ficcion y texto creativo: el dataset de calibracion SaladTechnologies/fiction-1b sugiere que la matriz de importancia se ajusto para preservar calidad en dominios narrativos.
- Comparativa de calidad frente a cuantizaciones homogeneas: el metodo permite estudiar la perdida KL frente al modelo full precision y validar la asignacion coste-calibrada en tareas de evaluacion propias.
- Prototipado de asistentes conversacionales: el formato GGUF y la etiqueta conversational permiten integrar el modelo en demos locales con llama.cpp u Ollama.
- Experimentacion con modelos sin filtros de rechazo (abliterated): util en investigacion sobre alineacion y comportamiento de modelos, siempre respetando la licencia Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 (7,97 GB) requiere aproximadamente 6 GB de VRAM segun la model card, lo que implica margen para el contexto y overhead de llama.cpp.
- GPU recomendadas: RTX 3090/4090 (24 GB), A10G (24 GB), A100/H100 para servidor; en consumo, tarjetas con 8 GB o mas (RTX 3070/4060 Ti) son suficientes para Q8_0.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM o mas para Q8_0. Para cuantizaciones mas agresivas (IQ2_XXS a Q4) no se han publicado archivos, pero el metodo knapquant permitiria generarlos con presupuestos menores.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (backend GGUF), y cualquier servidor compatible con formato GGUF y etiqueta endpoints_compatible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-KQ-GGUF (este) | 7,46 B | no disponible | no disponible | gemma | GGUF en HF, 8,0 GB |
| hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated (modelo base) | no disponible | no disponible | no disponible | gemma | HF (punto de partida de esta cuantizacion) |
| Gemma 4 E4B original (familia Google) | no disponible en la informacion | no disponible | no disponible | gemma | no disponible en la informacion |

No se dispone de datos adicionales sobre modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una variante "abliterated" y "heretic": se ha eliminado o reducido el mecanismo de rechazo, por lo que puede generar contenido inapropiado, ofensivo o inseguro sin las salvaguardas habituales de la familia Gemma.
- Riesgo de alucinacion inherente a modelos de 7 B; no hay benchmarks publicados que cuantifiquen su fiabilidad.
- La cuantizacion GGUF introduce perdida de precision: aunque el metodo busca minimizar el dano KL, no existe evaluacion publicada de la degradacion frente al modelo base.
- Licencia Gemma: existen restricciones y obligaciones de uso comercial (prohibiciones de uso, politica de uso aceptable de Google); debe revisarse antes de produccion.
- Idiomas soportados y longitud de contexto no disponibles; no se recomienda asumir capacidades multilingues o de contexto largo.
- No hay documentacion sobre tool calling ni soporte de agentes; no debe asumirse su disponibilidad en pipelines automatizados.
- Modelo con 0 descargas y 0 likes: sin evidencia de uso comunitario ni validacion externa.
- La model card indica explicitamente que no se aplica RCO ni GSQ; cualquier comparacion con releases GSQ+RCO de ISTA-DASLab debe hacerse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-KQ-GGUF
- Modelo base: https://huggingface.co/hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated
- Archivo GGUF Q8_0: https://huggingface.co/hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-KQ-GGUF/resolve/main/gemma-4-e4b-nightcap-heretic-kq-q8_0.gguf
- Archivo imatrix: https://huggingface.co/hf92739/Gemma-4-E4B-Nightcap-Heretic-BERT-Abliterated-KQ-GGUF/resolve/main/imatrix.gguf
- Herramienta knapquant: https://github.com/MissingPackage/knapquant
- Dataset de calibracion: OpenIntelligenceNet/Uncensored-Imatrix-Calibration-Mixed-Data (Hugging Face)
- Dataset de calibracion: SaladTechnologies/fiction-1b (Hugging Face)
- Dataset de calibracion: Salesforce/wikitext (Hugging Face)
