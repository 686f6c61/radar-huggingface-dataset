# cybort/Muse-Glimmer-1.5-30B-Unbound-Creative-Fusion

## Resumen

Muse-Glimmer-1.5-30B-Unbound-Creative-Fusion es un modelo de lenguaje de 27.854.794.240 parametros (etiquetado como 30B) publicado por el usuario cybort en Hugging Face el 27 de diciembre de 2026. No es un entrenamiento desde cero, sino una fusion mediante `task_arithmetic` de tres derivados de la familia Muse-Glimmer-1.5-30B: Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16 (ancla), Amuse-Glummer-30B-v1-heretic y DavidAU/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x.

El modelo esta orientado a escritura creativa y roleplay sin restricciones de rechazo ("unbound"), con capacidades multilinguies en ingles, chino y japones, y conserva la torre de vision del ancla. Se distribuye exclusivamente en formato GGUF para llama.cpp, con cuantizaciones Q4_K_M (16 GB), Q8_0 (28 GB) y f16 (52 GB), lo que permite ejecutarlo en GPU de consumo de gama alta.

Su relevancia practica reside en que combina un perfil de rendimiento alto en benchmarks con un despliegue sencillo en local: MMLU del 88,0% y GSM8K del 95,5% sobre muestras reducidas, con soporte de decodificacion especulativa sin perdida mediante un drafter de la comunidad. La licencia no esta declarada en la informacion disponible, lo que supone un riesgo legal relevante para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decoder de texto + torre de vision + proyector de vision); derivada de la familia Muse-Glimmer-1.5-30B |
| Parametros totales | 27.854.794.240 (~27,85 mil millones) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la model card (el ejemplo de despliegue usa `-c 16384`, pero no se declara la ventana nativa) |
| Tipos de cuantizacion | Q4_K_M (16 GB), Q8_0 (28 GB), F16 (52 GB, dividida en 3 shards); proyector de vision mmproj en f16 (3,6 GB) |
| Idiomas soportados | Ingles (en), chino (zh), japones (ja) |
| Licencia | No disponible |
| Formato de pesos | GGUF (generado con llama.cpp build b13710, compilacion Metal); el merge se realizo en bfloat16 |

## Arquitectura y entrenamiento

La arquitectura de texto es un transformer decoder de la familia Muse-Glimmer-1.5-30B, complementado con un componente de vision (`vision_tower` y `vision_projector`) heredado del modelo ancla. No hay datos publicados sobre numero de capas, dimensiones de atencion, tipo de atencion o vocabulario.

El punto diferencial es el metodo de construccion: no hay entrenamiento con datos nuevos, sino una fusion `task_arithmetic` ejecutada con mergekit. La receta exacta aplicada al `text_decoder` es `anchor + 0,35 · (Amuse-Glummer-30B-v1-heretic − anchor) + 0,20 · (Dystopia-2-Turbo − anchor)`, con `normalize: false` y sin esparsificacion. Los modulos `text_head`, `vision_tower` y `vision_projector` se copian directamente del ancla sin modificacion. El ancla es SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16.

Segun la model card, el vector de tareas de Amuse aporta fluidez de prosa y el de Dystopia aporta creatividad y adherencia a la longitud solicitada, con coeficientes bajos para no degradar el comportamiento "unbound" ya presente en el ancla. El autor indica que la fusion se valido a nivel de token contra los tres progenitores y se sondeo de forma adversarial en ingles, chino y japones sin detectar cambios en la tasa de rechazos. No se especifican datos de entrenamiento (numero de tokens, composicion del dataset) ni fases de RLHF o DPO, ya que el proceso no incluye entrenamiento adicional.

## Capacidades

- Generacion de texto conversacional y de escritura creativa (relatos, roleplay, ficcion) con estilo heredado de los progenitores.
- Razonamiento y conocimiento general: MMLU del 88,0% en muestra aleatoria de 342 preguntas (5-shot).
- Aritmetica y resolucion de problemas matematicos: GSM8K del 95,5% en 200 preguntas con cadena de pensamiento de 8 ejemplos y coincidencia numerica estricta.
- Capacidad de vision: soporte de entrada de imagenes mediante el proyector `mmproj-f16.gguf` y el flag `--mmproj` de llama.cpp; el uso solo de texto no requiere el proyector.
- Multilinguismo en ingles, chino y japones, con linaje creativo heredado de los modelos base.
- Modo conversacional: el tag `conversational` y la opcion `--jinja` de llama-server indican soporte de plantillas de chat.
- Decodificacion especulativa: compatible con el drafter DFlash de la comunidad para la familia Muse-Glimmer (fermentedDairy/Muse-Glimmer-1.5-30B-GGUF-Text-Only-MTP), con verificacion sin perdida: las salidas greedy con y sin drafter son identicas byte a byte en la cuantizacion Q4_K_M.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Escritura creativa y ficcion interactiva en local: el modelo esta ajustado especificamente para prosa fluida y roleplay sin rechazos, por lo que es adecuado para generar narrativa larga y mantener personajes coherentes en conversaciones multi-turno, con la ventaja de ejecutarse integramente en hardware propio.
- Asistente multilingue para comunidades de habla china y japonesa: el modelo declara soporte de en, zh y ja con linaje creativo en los tres idiomas, lo que permite atender consultas y generar contenido en esos idiomas sin pasar por APIs de terceros.
- Procesamiento de documentos con imagenes: gracias al proyector de vision `mmproj-f16.gguf`, puede describir capturas, extraer informacion de fotografias o resumir contenido visual en un flujo local con llama-server.
- Evaluacion comparativa de tecnicas de fusion de modelos: investigadores que estudian `task_arithmetic` y mergekit pueden usar este modelo como caso reproducible, ya que la receta de fusion, los coeficientes y los progenitores estan documentados de forma explicita.
- Despliegue en estaciones de trabajo con GPU de consumo: con la cuantizacion Q4_K_M de 16 GB cabe en tarjetas de 24 GB, lo que permite servir el modelo con llama.cpp en un equipo individual sin infraestructura de centro de datos.
- Aceleracion mediante decodificacion especulativa: en entornos de produccion con requisitos de latencia, el drafter DFlash reduce el coste de generacion manteniendo salidas identicas a las del modelo completo en modo greedy, un requisito util en pipelines que necesitan reproducibilidad.
- Analisis de sentimiento y perplexidad en corpus informales: la model card reporta perplexidad sobre un segmento de ChnSentiCorp (resenas cortas de comercio electronico y cine), lo que sugiere uso como base para evaluar o generar texto informal en chino.

## Benchmarks y rendimiento

Evaluado sobre la cuantizacion Q4_K_M, decodificacion greedy, llama.cpp build b13710 en Mac con Metal.

| Benchmark | Configuracion | Resultado |
|---|---|---|
| MMLU | 5-shot, muestra aleatoria de 342 preguntas del conjunto de test | 88,0% (STEM 81,1; Humanidades 93,3; Ciencias Sociales 90,0; Otros 89,2) |
| GSM8K | 8-shot con cadena de pensamiento, muestra de 200 preguntas, coincidencia numerica estricta | 95,5% |
| Perplexidad WikiText-2 (en) | Contexto 4096, conjunto de test completo | 5,72 ± 0,04 |
| Perplexidad en chino (segmento ChnSentiCorp, ~1 M de caracteres) | Contexto 4096 | 27,92 ± 0,14 |

Advertencias del propio autor: MMLU y GSM8K usan subconjuntos muestreados en decodificacion greedy, por lo que deben tratarse como indicativos con ±2 puntos porcentuales y no como cifras de leaderboard. El autor senala que los modelos de esta familia suelen reportar MMLU en los ochenta bajos sobre el conjunto completo de 14.000 preguntas, rango consistente con el perfil por categorias mostrado. La perplexidad en chino se incluye solo para comparacion relativa dentro de la familia, porque el corpus ChnSentiCorp contiene resenas informales y su valor absoluto no es comparable con WikiText-2.

No hay comparacion directa con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB con Q4_K_M (opcion recomendada por el autor), 28 GB con Q8_0 y 52 GB con F16. Si se usa vision, anadir unos 3,6 GB del proyector mmproj en f16.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por volumen de pesos, Q4_K_M encaja en GPU de consumo de 24 GB (gama RTX 4090 o equivalente) y, con margen ajustado, en tarjetas de 16-20 GB segun la longitud de contexto configurada. Q8_0 requiere GPU profesional de 40-80 GB (A100 80 GB, H100) o reparto entre varias tarjetas.
- Cabe en GPU de consumo: si, en la cuantizacion Q4_K_M sobre tarjetas de 24 GB; el autor verifico el modelo en un Mac con Metal, lo que confirma que tambien funciona con memoria unificada en Apple Silicon.
- Opciones de despliegue: llama.cpp (llama-server, con los flags `--mmproj`, `--jinja`, `-ngl 99`, `-c 16384`); el tag `endpoints_compatible` indica compatibilidad con endpoints tipo OpenAI. No se documentan otras opciones como vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles como cifras. La model card solo indica que la decodificacion especulativa con el drafter DFlash acelera la generacion sin alterar la salida; no se publican tokens por segundo.
- Almacenamiento: el repositorio ocupa 106,1 GB en total, incluyendo todos los ficheros GGUF; para el despliegue solo hay que descargar la cuantizacion elegida (mas el mmproj si se usa vision). El conjunto F16 esta dividido en tres shards y hay que apuntar `-m` al fichero `-00001-of-00003.gguf` manteniendo los demas en la misma carpeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| cybort/Muse-Glimmer-1.5-30B-Unbound-Creative-Fusion (este) | ~27,85B | No disponible (ejemplo a 16384) | GGUF (Q4_K_M, Q8_0, F16) | No disponible | Fusion `task_arithmetic` de tres derivados; vision intacta; MMLU 88,0% y GSM8K 95,5% en muestras |
| SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16 | ~30B (familia) | No disponible | BF16 | No disponible | Modelo ancla del merge; comportamiento "unbound" y vision heredados por el modelo evaluado |
| coder3101/Amuse-Glummer-30B-v1-heretic | ~30B (familia) | No disponible | No disponible | No disponible | Progenitor que aporta fluidez de prosa con coeficiente 0,35 |
| DavidAU/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x | ~30B (familia) | No disponible | No disponible | No disponible | Progenitor que aporta creatividad y adherencia a longitud con coeficiente 0,20 |
| fermentedDairy/Muse-Glimmer-1.5-30B-GGUF-Text-Only-MTP (drafter DFlash Q4_K_M) | No disponible | No disponible | GGUF | No disponible | No es un modelo alternativo, sino el drafter de decodificacion especulativa verificado contra este modelo |

No se dispone de datos publicados sobre estos modelos comparables (rendimiento, contexto o licencia) mas alla de su papel en la receta de fusion, por lo que no es posible establecer comparativas cuantitativas.

## Limitaciones y advertencias

- Licencia no disponible: al no declararse licencia en el repositorio ni en la model card, no hay autorizacion explicita de uso comercial. Conviene tratar el modelo como no apto para produccion comercial hasta obtener confirmacion del autor.
- Modelo fusionado, no entrenado: los merges por aritmetica de tareas heredan los defectos de sus progenitores y el propio autor advierte de "los tipicos problemas de modelos fusionados". No hay garantia de coherencia entre la calidad de prosa y la de razonamiento.
- Orientado a contenido sin filtros ("uncensored", "heretic", "unbound" en los nombres de los progenitores): es previsible una tasa reducida de rechazos ante peticiones sensibles, lo que traslada al operador la responsabilidad de moderacion en cualquier despliegue publico.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad factual (por ejemplo, TruthfulQA o evaluaciones de hallucination). Los benchmarks disponibles (MMLU, GSM8K) miden conocimiento y aritmetica en muestras reducidas, no fiabilidad de citas ni hechos.
- Cifras de benchmarks poco robustas: MMLU se evaluo sobre 342 preguntas y GSM8K sobre 200, con decodificacion greedy; el autor recomienda un margen de ±2 puntos porcentuales. No son cifras comparables con resultados de leaderboard sobre conjuntos completos.
- Idiomas limitados a en, zh y ja: no hay soporte declarado de castellano ni de otras lenguas, lo que descarta el modelo para tareas en espanol sin evaluacion previa.
- Longitud de contexto no declarada: la model card no indica la ventana nativa. El ejemplo de despliegue usa `-c 16384`, pero no se confirma que sea el maximo soportado ni como se degrada la calidad por encima de cierta longitud.
- Vision sin evaluacion publicada: el proyector mmproj esta incluido, pero no se reportan resultados en benchmarks multimodales, por lo que la calidad de las capacidades visuales es desconocida.
- Sin datos de tool calling ni agentes: no hay documentacion de soporte de function calling ni de razonamiento multi-paso con herramientas, lo que limita su uso en pipelines agenticos.
- Perplexidad en chino elevada (27,92): atribuible al corpus de resenas informales empleado, pero indica que el comportamiento en chino puede diferir del de ingles.
- Requiere llama.cpp reciente: los ficheros se generaron con la build b13710 y la decodificacion especulativa necesita soporte de `--spec-type draft-dflash2`, disponible solo en versiones recientes del runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cybort/Muse-Glimmer-1.5-30B-Unbound-Creative-Fusion
- Modelo ancla (SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16): https://huggingface.co/SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Unbound-BF16
- Progenitor Amuse (coder3101/Amuse-Glummer-30B-v1-heretic): https://huggingface.co/coder3101/Amuse-Glummer-30B-v1-heretic
- Progenitor Dystopia (DavidAU/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x): https://huggingface.co/DavidAU/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x
- Drafter DFlash para decodificacion especulativa (fermentedDairy/Muse-Glimmer-1.5-30B-GGUF-Text-Only-MTP): https://huggingface.co/fermentedDairy/Muse-Glimmer-1.5-30B-GGUF-Text-Only-MTP
- mergekit (herramienta de fusion): https://github.com/arcee-ai/mergekit
- No se han encontrado en la informacion disponible papers, blogs o demos adicionales.
