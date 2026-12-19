# Bayernator/horst-mini

## Resumen

HORST Mini es un modelo seq2seq de tipo transformer encoder-decoder entrenado desde cero para la correccion de errores gramaticales y ortograficos en aleman. Lo desarrolla el usuario Bayernator como variante pequena y rapida de su modelo HORST, con el objetivo de ofrecer una herramienta ligera de correccion automatica de texto aleman que pueda ejecutarse en CPU.

El modelo cuenta con 6 capas de encoder y 2 de decoder, dimension de 384, FFN de 1536 y 6 cabezas de atencion, sumando 21,5 millones de parametros. Utiliza un vocabulario propio de 16.000 tokens generado con SentencePiece (`spm.model`) y una longitud maxima de secuencia de 1024 tokens. Los pesos se distribuyen en fp16 con un tamano aproximado de 43 MB.

Su relevancia radica en que es un modelo extremadamente pequeno (21,5 M de parametros) entrenado en tres fases (sintetica, mixta y datos reales de errores) y publicado con licencia Apache 2.0, lo que permite integrarlo en pipelines de correccion de texto en produccion sin requisitos de hardware significativos. No obstante, el repositorio no registra descargas ni likes y el propio autor reporta metricas modestas en el conjunto de evaluacion Falko-MERLIN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq) |
| Parametros totales | 21,5 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`max_len`) |
| Tipos de cuantizacion | fp16 (pesos publicados en fp16, 43 MB); no se documentan otras |
| Idiomas soportados | Aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) y SentencePiece (`spm.model`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer encoder-decoder clasica con 6 capas en el encoder y 2 en el decoder, dimension de modelo de 384, capa feed-forward de 1536 y 6 cabezas de atencion. Emplea un vocabulario propio de 16.000 tokens construido con SentencePiece. La longitud maxima de entrada y salida es de 1024 tokens y los pesos se almacenan en fp16 (aproximadamente 43 MB).

El entrenamiento se realizo en tres etapas segun la model card: una primera fase con datos sinteticos, una segunda fase mixta y una tercera fase con datos reales de errores. No se especifica el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. La metrica de evaluacion declarada es F0,5, orientada a priorizar la precision sobre el recall en la deteccion y correccion de errores.

## Capacidades

- Correccion de errores gramaticales en aleman (grammatical error correction).
- Correccion ortografica en aleman (spelling correction).
- Generacion de texto seq2seq a partir de una secuencia de entrada con errores.
- Ejemplo documentado en la model card: transforma "ich weis nicht das es so ist" en "Ich weiß nicht, dass es so ist."
- Procesamiento de secuencias de hasta 1024 tokens.
- Ejecucion en CPU gracias a su tamano reducido (21,5 M de parametros, 43 MB en fp16).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (thinking).

## Casos de uso

- Correccion ortografica en formularios y textos de usuario: el modelo puede procesar entradas de hasta 1024 tokens y devolver la version corregida en aleman, integrándose como paso de preprocesado antes de almacenar o analizar texto introducido por usuarios.
- Revision de borradores en editores de texto: al ser un modelo de 43 MB en fp16, puede desplegarse en el cliente o en un servidor modesto para sugerir correcciones gramaticales en tiempo real sobre parrafos cortos.
- Limpieza de corpus alemanes: util para normalizar texto extraido de fuentes ruidosas (OCR, transcripciones, foros) antes de usarlo en tareas posteriores de NLP, corrigiendo errores ortograficos y gramaticales frecuentes.
- Preprocesado en pipelines de traduccion o analisis de sentimiento: corregir el texto aleman de entrada reduce el ruido y puede mejorar la calidad de modelos posteriores que consuman ese texto.
- Herramienta de apoyo en ensenanza de aleman: el modelo puede mostrar la forma corregida de una frase erronea, sirviendo como base para ejercicios interactivos de correccion.
- Filtrado de calidad en plataformas de contenido: detectar y corregir automaticamente errores en comentarios o publicaciones en aleman antes de su publicacion o indexacion.
- Prototipado rapido en entornos con recursos limitados: su reducido tamano permite ejecutarlo en CPU para experimentos de investigacion sobre correccion gramatical sin necesidad de GPU.

## Benchmarks y rendimiento

La model card reporta las siguientes mediciones obtenidas durante el entrenamiento (300 frases, decodificacion greedy):

| Conjunto de evaluacion | Precision | Recall | F0,5 |
|---|---|---|---|
| Falko-MERLIN-Dev | 0,62 | 0,35 | 0,53 |
| Hard-Benchmark-Dev | no disponible | no disponible | 0,89 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (pesos de 43 MB mas overhead de activaciones y runtime); ejecutable en CPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente, y el modelo esta pensado para funcionar en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, e incluso en CPU.
- Opciones de despliegue: el ejemplo de la model card usa `huggingface_hub.snapshot_download` junto con los modulos `evaluate` y `prepare` incluidos en el repositorio, cargando el modelo con `load_model` en CPU. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo se posiciona como una variante reducida del propio HORST del mismo autor, pero no se ofrecen cifras de este ultimo para una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HORST Mini | 21,5 M | 1024 tokens | Apache 2.0 | Hugging Face (Bayernator/horst-mini) |
| HORST (modelo base) | no disponible | no disponible | no disponible | Hugging Face (Bayernator/horst-ai) |
| Alternativas de correccion gramatical en aleman | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Metricas modestas en el conjunto Falko-MERLIN-Dev: precision 0,62 y recall 0,35 (F0,5 = 0,53), lo que indica que el modelo deja sin corregir una proporcion importante de errores reales.
- Entrenado exclusivamente para aleman; no soporta otros idiomas.
- Ventana de contexto limitada a 1024 tokens, adecuada para frases o parrafos cortos pero no para documentos largos sin fragmentacion.
- Repositorio sin descargas ni likes registrados y creado recientemente, por lo que no hay evidencia de uso en produccion ni validacion independiente.
- No se documenta el dataset de entrenamiento ni el numero de tokens, lo que dificulta evaluar sesgos o cobertura.
- Riesgo de alucinacion o de introducir cambios no deseados en el texto al tratarse de un modelo generativo seq2seq; conviene validar las correcciones en produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero deben respetarse las condiciones de la licencia.
- El pipeline declarado es `other`, no una tarea estandar de Hugging Face, por lo que las herramientas automaticas de inferencia pueden no reconocerlo directamente.

## Enlaces

- Hugging Face: https://huggingface.co/Bayernator/horst-mini
- Modelo base HORST: https://huggingface.co/Bayernator/horst-ai
