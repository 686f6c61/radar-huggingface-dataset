# mradermacher/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x-i1-GGUF es una colección de cuantizaciones GGUF con método imatrix (i1) del modelo base DavidAU/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x, publicada por mradermacher. El modelo original es un fine-tune de tipo dense/MoE, sin censura (uncensored/abliterated), orientado a usos creativos, razonamiento, programación y agentes, con 27.854.794.240 parámetros en el checkpoint completo y licencia Apache-2.0.

La relevancia de esta publicación radica en que ofrece 25 variantes GGUF (desde i1-IQ1_S de 6,6 GB hasta i1-Q6_K), lo que permite ejecutar un modelo de aproximadamente 28.000 millones de parámetros en hardware de consumo y servidores con llama.cpp y derivados, sin necesidad de GPU de datacenter. La model card declara 54 modos instruct, 54 modos de razonamiento low/high/Xhigh y etiquetas de «AI Constructs»/«AGI Constructs», además de etiquetas think para activar cadenas de razonamiento.

El contexto, la arquitectura exacta (dense o MoE, número de expertos, parámetros activos), los datos de entrenamiento y los benchmarks no están documentados en la información disponible, por lo que se indican como «no disponible» en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer; la model card mezcla etiquetas «dense» y «Mixture of Experts»/«MOE» sin detallar número de expertos; arquitectura exacta no disponible |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M (resto de la lista truncada en la información disponible) |
| Idiomas soportados | Inglés (la model card declara `language: en`); no se documentan otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); repositorio estático GGUF adicional y modelo original en safetensors/bfloat16 |
| Tamano del repositorio | 303,4 GB (todas las cuantizaciones) |
| Cuantizacion base | imatrix / weighted quants del modelo base |
| Soporte multimodal | La model card indica que es un modelo de visión; los mmproj están en el repositorio estático |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Muse-Glimmer 1.5 de 30B, con 27.854.794.240 parámetros totales según los metadatos del Hub. La model card etiqueta simultáneamente «dense» y «Mixture of Experts / MOE», sin especificar número de expertos, nivel de activación ni configuración de capas de atención, por lo que la arquitectura interna exacta no está disponible.

El máster DavidAU/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x se presenta como un fine-tune «uncensored» y «abliterated» sobre Muse-Glimmer 1.5-30B, con etiquetas de Turbo-Brilliance V2.0, 54 modos instruct, 54 modos low/high/Xhigh reasoning y constructs específicos (Agent, Coder, Universal Teacher, Brainstorm). No se informan número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas específicas. La cuantización actual la ha realizado mradermacher con el método i1 (imatrix ponderada), generando un fichero imatrix.gguf de 0,1 GB para permitir la creación de cuantizaciones propias.

## Capacidades

- Generación de texto en inglés y conversación multi-turno (etiqueta `conversational`).
- Modos de razonamiento: la model card declara 54 modos low, 54 high y 54 Xhigh reasoning, además de etiquetas think para activar cadenas de razonamiento explícitas.
- Modos instruct (54 variantes) y etiquetas `coder`, `tools`, `agents` y `harness`.
- Capacidades creativas: etiqueta `creative writing`, ficción, guiones y roleplaying con todos los géneros declarados.
- Soporte de tool calling y function calling (según etiquetas `tools` y `agents`, sin documentación adicional).
- Capacidades de visión: la model card indica que es un modelo de visión y remite los ficheros mmproj al repositorio estático GGUF.
- Construcciones especializadas declaradas por el autor: 15 AI Constructs, 5 Super AI Constructs, 21 AGI Constructs, Brainstorm AI Construct, Brainstorm Business AI Construct, Universal Teacher AI Construct, Agent AI Construct y Coder AI Construct.
- Multilingüismo limitado: la model card solo declara inglés (`en`).
- Compatibilidad declarada con endpoints inferiores: `endpoints_compatible`.

## Casos de uso

- Atención al cliente multi-turno: el modelo admite conversaciones prolongadas y modos instruct diferenciados; la longitud de contexto no está documentada, por lo que conviene validar la ventana real antes de desplegarlo en producción.
- Generación de código con herramientas: gracias a las etiquetas `coder`, `tools` y `agents`, puede integrarse en pipelines que invocan funciones externas, ejecutores de tests o linters.
- Agentes autónomos multi-paso: los modos reasoning low/high/Xhigh permiten ajustar el coste computacional según la profundidad de planificación necesaria.
- Asistentes de escritura y roleplaying: la etiqueta `uncensored`/`abliterated` y los modos creativos resultan adecuados para ficción y personajes sin restricciones de contenido habituales; requiere moderación propia.
- Procesamiento de documentos con imagen: al ser un modelo de visión, puede emplearse en tareas de lectura y extracción de información a partir de capturas o escaneos si se descarga el mmproj del repositorio estático.
- Investigación sobre desbloqueo de modelos: útil para estudiar el impacto de técnicas de abliteration y de la retirada de capas de seguridad sobre el rendimiento en benchmarks.
- Despliegue local en estaciones de trabajo: las cuantizaciones i1 permiten ejecutar el modelo con llama.cpp u Ollama en GPU de consumo (ver sección de hardware).
- Ajuste fino adicional: el fichero imatrix.gguf y la variante estática permiten generar cuantizaciones propias con parámetros adaptados al dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (con GGUF Q4_K_M ≈ 16-18 GB; IQ3_M ≈ 12,9 GB; IQ2_M ≈ 9,9 GB; IQ1_S ≈ 6,6 GB). Estos tamaños son orientativos y dependen de la longitud de contexto y del batch.
- GPU de datacenter recomendadas: A100 40/80 GB o H100 para contexto prolongado y bfloat16 completo; L40S/RTX 6000 Ada para cuantizaciones medias.
- GPU de consumo: las variantes IQ3_S (12,6 GB) e inferiores caben en RTX 4090 (24 GB), RTX 4080 (16 GB) e incluso RTX 4060 Ti 16 GB; las variantes IQ2_XS/IQ2_S son compatibles con GPU de 8-12 GB. Las cuantizaciones IQ1 y Q2 tienen pérdida de calidad notable según la propia model card.
- Despliegue: llama.cpp, Ollama, llama-cpp-python, vLLM (con soporte GGUF limitado), LM Studio y cualquier runtime compatible con GGUF; los endpoints pueden apuntar a servidores compatibles OpenAI.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantización elegida.
- Para visión es necesario descargar el fichero mmproj del repositorio estático GGUF correspondiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer 1.5-30B Dystopia Turbo-Brilliance V2.0 (este) | 27,85 B totales | No disponible | Apache-2.0 | Hugging Face (GGUF i1 y estático) |
| Versión original en safetensors/bfloat16 (DavidAU) | 27,85 B | No disponible | Apache-2.0 | Hugging Face |
| Repositorio estático GGUF de mradermacher | 27,85 B | No disponible | Apache-2.0 | Hugging Face |
| Otras cuantizaciones comunitarias de 30B sin censura | No disponible | No disponible | Apache-2.0 | No disponibles en la información |

No hay información pública en la búsqueda sobre modelos comparables de características equivalentes (30B, uncensored, MoE/dense, Apache-2.0). Se recomienda evaluar frente a los modelos base de la familia Muse-Glimmer 1.5 o a la versión original de DavidAU.

## Limitaciones y advertencias

- Arquitectura y contexto no documentados: la model card mezcla etiquetas dense y MOE, y no indica longitud de contexto ni parámetros activos. Es imprescindible verificar la configuración con `config.json` del modelo base antes de producción.
- Ausencia total de benchmarks publicados: no hay métricas MMLU, HumanEval, GSM8K ni comparativas. Cualquier evaluación previa a despliegue debe realizarse internamente.
- Riesgo de alucinación elevado: las cuantizaciones IQ1/IQ2 tienen pérdida de calidad reconocida por el propio cuantizador («very low quality» en Q2_K_S, «for the desperate» en IQ1_S). Se recomienda IQ3_S o superior para tareas serias.
- Modelo «uncensored/abliterated»: se han retirado o debilitado las salvaguardas de contenido. No es adecuado para aplicaciones orientadas al usuario final sin filtros propios, ni para entornos regulados (salud, educación infantil, finanzas).
- Multilingüismo limitado: la model card solo declara inglés; el rendimiento en castellano no está verificado.
- Licencia Apache-2.0: permite uso comercial, pero los modelos derivados deben incluir el aviso de licencia y la atribución correspondiente; conviene revisar los términos del modelo base DavidAU.
- Etiquetas de constructos y números («54 modos», «21 AGI Constructs», «5 Super AI Constructs») son afirmaciones del autor sin verificación independiente; deben tratarse como marketing y validarse con tests propios.
- Compatibilidad de visión: los ficheros mmproj no se incluyen en este repositorio i1 y deben descargarse del repositorio estático; algunos runtimes GGUF no soportan mmproj junto con ciertas cuantizaciones.
- Repositorio muy grande (303,4 GB): conviene descargar solo la cuantización necesaria; los archivos individuales son de varios GB y pueden requerir descargas reanudables.
- No se recomienda desplegar sin pruebas de seguridad y de calidad: el modelo no dispone de informes de red teaming ni de tarjetas de evaluación.

## Enlaces

- Hugging Face (esta cuantización i1): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x-i1-GGUF
- Repositorio estático GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x-GGUF
- Página de resumen del cuantizador: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x-i1-GGUF
- Modelo base (DavidAU): https://huggingface.co/DavidAU/Muse-Glimmer-1.5-30B-Dystopia-2-UNCENSORED-Turbo-Brilliance-V2.0-200x
- Referencia de concatenación de ficheros multi-part GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
