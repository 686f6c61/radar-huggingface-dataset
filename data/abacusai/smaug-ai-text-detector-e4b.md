# abacusai/Smaug-AI-Text-Detector-E4B

## Resumen

Smaug-AI-Text-Detector-E4B es un modelo de deteccion de texto generado por IA desarrollado por Abacus.AI. Se trata de un fine-tuning del modelo multimodal google/gemma-4-E4B-it, adaptado especificamente para la tarea de clasificacion por tokens (token-classification) orientada a identificar que fragmentos de un texto han sido escritos por humanos, generados por IA o asistidos por IA. El modelo etiqueta cada frase del texto de entrada y, ademas, emite un veredicto global.

La relevancia del modelo radica en su enfoque granular: no se limita a clasificar un documento completo como humano o artificial, sino que localiza las porciones sospechosas, lo que resulta util para auditoria editorial, verificacion academica y moderacion de contenido. Con 7.463.059.474 parametros y un contexto de lectura de 12.000 tokens, ofrece una alternativa de pesos abiertos (licencia Apache 2.0) frente a detectores propietarios como Pangram.

Abacus.AI publica tambien una variante de mayor tamano, Smaug-AI-Text-Detector-35B-A3B, orientada a una mayor precision. El modelo E4B esta pensado para despliegues con requisitos de hardware mas moderados y para integraciones en pipelines de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de google/gemma-4-E4B-it (fine-tuning para token-classification) |
| Parametros totales | 7.463.059.474 |
| Parametros activos | no disponible |
| Longitud de contexto | 12.000 tokens (limite de lectura declarado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 15,0 GB |
| Pipeline | token-classification |
| Libreria | transformers (>=5.23) |
| Requiere trust_remote_code | si (custom_code) |
| Descargas / likes | 158 / 2 |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer preentrenado e instruido por Google, y se somete a un fine-tuning supervisado para una tarea de etiquetado por tokens con tres clases: humano, generado por IA y asistido por IA. La salida se estructura en segmentos con offsets de caracteres sobre un texto normalizado (saltos de linea y espacios repetidos colapsados, comillas tipograficas y guiones largos convertidos a caracteres ASCII), lo que permite mapear cada etiqueta a su fragmento original.

El veredicto global se deriva por reglas de agregacion: se etiqueta como humano si al menos el 90 % del texto es humano, como IA si al menos el 80 % es generado por IA, y como mixto en el resto de casos. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible. El modelo se distribuye con codigo personalizado (custom_code), por lo que la carga requiere trust_remote_code.

## Capacidades

- Deteccion de texto generado por IA a nivel de frase, con etiquetas humano, generado por IA y asistido por IA.
- Veredicto global agregado del documento (humano, IA o mixto) con proporciones por clase.
- Localizacion de segmentos mediante offsets de caracteres (start/end) sobre el texto normalizado.
- Procesamiento de textos de hasta 12.000 tokens.
- Marca de texto corto: activa result["short"] cuando la entrada tiene menos de 50 palabras, advirtiendo de fiabilidad reducida.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Verificacion editorial: revisar articulos o manuscritos antes de publicacion, localizando parrafos sospechosos de generacion automatica mediante las etiquetas por frase y el reparto porcentual.
- Integridad academica: analizar ensayos y trabajos de estudiantes para detectar secciones generadas por IA, apoyandose en los benchmarks del modelo sobre corpus como PERSUADE, PELIC y ELLIPSE.
- Moderacion de contenido en plataformas: clasificar envios de usuarios y marcar automaticamente los textos con alta proporcion de contenido generado para revision humana.
- Auditoria de resenas y opiniones: detectar resenas sinteticas en marketplaces o plataformas de opiniones procesando lotes de textos cortos y agregando los veredictos.
- Control de calidad en generacion de contenido: verificar que los textos producidos por redaccion asistida mantienen la proporcion deseada de contenido humano frente a generado.
- Investigacion sobre deteccion de IA: usar los pesos abiertos como linea base reproducible en estudios sobre deteccion, sesgo y robustez de clasificadores, al estar bajo licencia Apache 2.0.
- Filtrado de datos de entrenamiento: descartar o marcar porciones de corpus web que presenten alta probabilidad de generacion por IA antes de usarlos en el entrenamiento de otros modelos.

## Benchmarks y rendimiento

La model card reporta tasas de falsos positivos (FPR) en porcentaje; valores mas bajos indican mejor rendimiento.

| Benchmark | Textos | Smaug-AI-Text-Detector-E4B | Pangram (4 o 4.1) |
|---|---:|---:|---:|
| FineWeb (paginas web, 2015-2021) | 132.617 | 0,010 | 0,009 |
| PERSUADE (ensayos de estudiantes) | 25.994 | 0,004 | 0,00 |
| PELIC (ensayos de aprendices de ingles) | 15.000 | 0,23 | 0,01 |
| ELLIPSE (ensayos escolares de aprendices) | 3.909 | 0,00 | 0,00 |
| Liang et al., TOEFL (no nativos) | 91 | 0,00 | 0,00 |
| UChicago (Jabarian e Imas) | 1.992 | 0,05 | 0,00 |
| Epoch AI Style Imitation | 495 | 0,00 | 0,00 |
| Saha Peer Review | 468 | 0,0 | 0,0 |

No se han publicado en la informacion disponible resultados de benchmarks de precision, recall, MMLU, HumanEval ni GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 15 GB solo para pesos, mas memoria para activaciones y cache KV; en la practica se recomienda al menos 18-24 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para precision completa; GPUs con 16 GB requeririan cuantizacion, no documentada oficialmente.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) en BF16; en GPUs de 16 GB no hay variantes cuantizadas publicadas.
- Despliegue: transformers (>=5.23) con trust_remote_code; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-AI-Text-Detector-E4B | 7,46 B | 12.000 tokens | Apache 2.0 | Deteccion por frase y global | Pesos abiertos en HF |
| Smaug-AI-Text-Detector-35B-A3B | no disponible | no disponible | no disponible | Deteccion, mayor precision segun el autor | Pesos abiertos en HF |
| Pangram 4 / 4.1 | no disponible | no disponible | Propietaria | Deteccion de texto IA | Servicio comercial |

La comparacion cuantitativa con Pangram se limita a las tasas de falsos positivos de la tabla de benchmarks; no se dispone de datos de precision ni de recall para ninguno de los modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado.
- Textos de menos de 50 palabras producen etiquetas poco fiables (result["short"] se activa).
- Solo se procesan los primeros 12.000 tokens; el contenido posterior no se evalua.
- La tasa de falsos positivos en PELIC (0,23 %) es notablemente superior a la de Pangram (0,01 %), lo que indica mayor riesgo de marcar como IA textos de aprendices de ingles.
- Riesgo de clasificacion erronea en textos humanos con estilo formulaico o muy uniforme, y en textos de IA editados manualmente.
- No se documentan sesgos especificos ni evaluaciones de robustez frente a ataques adversariales o parafraseo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma puede imponer condiciones adicionales de uso que deben revisarse antes de desplegar en produccion.
- Requiere trust_remote_code, lo que implica ejecutar codigo del autor del modelo; conviene auditar el repositorio antes de usarlo en entornos sensibles.
- Un veredicto de deteccion no debe usarse como prueba concluyente en contextos disciplinarios o legales sin revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abacusai/Smaug-AI-Text-Detector-E4B
- Demo (Space): https://huggingface.co/spaces/abacusai/Smaug-AI-Text-Detector-E4B
- Blog tecnico: https://blog.abacus.ai/blog/2026/11/24/smaug-ai-text-detector
- Modelo mayor (35B-A3B): https://huggingface.co/abacusai/Smaug-AI-Text-Detector-35B-A3B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Pagina de Abacus.AI: https://abacus.ai
- Organizacion en Hugging Face: https://huggingface.co/abacusai
