# arbo-team/gemma-4-e2b-makna-gandul-gguf

## Resumen

`arbo-team/gemma-4-e2b-makna-gandul-gguf` es un ajuste fino (fine-tuning) del modelo base `google/gemma-4-E2B-it` orientado a tareas de traduccion y analisis gramatical del arabe clasico al javanes de pesantren (makna gandul) y al indonesio, con desglose de sintaxis arabe (nahwu/i'rab). Lo desarrolla el equipo `arbo-team` y se distribuye en formato GGUF cuantizado en `Q4_K_M` para su uso con `llama.cpp`. El modelo cubre tres modos de operacion: traduccion completa con desglose nahwu, analisis de texto arabe vocalizado y reproduccion de makna gandul puro.

El modelo resuelve un nicho muy especifico: la lectura asistida de kitab kuning (textos clasicos arabes usados en la tradicion pesantren de Java e Indonesia), donde se requiere simultaneamente traduccion al javanes, traduccion al indonesio y analisis de i'rab. Su relevancia radica en que expone una capacidad linguistica especializada (arabe clasico sin vocalizar, terminologia gramatical arabe, javanes pesantren) que los modelos generalistas no cubren con precision. El repositorio contiene cuatro variantes GGUF de 3,24 GB cada una (v3 a v6), siendo la v6 la recomendada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E2B-it); detalles internos no disponibles |
| Parametros totales | No disponible (el autor indica "clase 2B" como referencia al modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF), Q6_K (en el modelo alternativo de 1B) |
| Idiomas soportados | Arabe (ar), javanes (jv), indonesio (id) |
| Licencia | Gemma (licencia de Google) |
| Formato de pesos | GGUF (llama.cpp); el repo tambien incluye safetensors segun los tags |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un modelo de la familia Gemma 4 en su variante E2B (entrenada para eficiencia en dispositivos de baja capacidad, segun la nomenclatura de la familia). Sobre esa base, `arbo-team` aplico un ajuste fino supervisado con datasets propios centrados en tres tareas: makna gandul javanes, traduccion al indonesio y desglose nahwu/i'rab.

Segun la model card, la version v6 se entreno con 1.347 frases de nahwu en un estilo indonesio uniforme, 360 pares de numeros y textos de Ihya, y datos de replay limpios, alcanzando un `val_loss` de 0,2490 (frente a 0,2518 en v5). El autor indica que estandarizo todo el conjunto de entrenamiento a indonesio descriptivo compacto, eliminando la mezcla de codigo javanes/arabe, para mejorar la coherencia del modo `[BEDAH NAHWU]`. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica destacable es el diseno de tres modos de inferencia controlados por etiquetas en el prompt (`[MODE: FULL]`, `[MODE: PARSE]` y replay de makna gandul), con un system prompt en javanes que fija el rol de "kiai y experto en nahwu-sharaf". El autor recomienda desactivar el modo thinking mediante `chat_template_kwargs: {"enable_thinking": false}` en `llama-server --jinja` para evitar que la salida se filtre al formato Markdown del modelo base.

## Capacidades

- Traduccion de arabe clasico (matan sin vocalizar o vocalizado) a javanes de pesantren (makna gandul) y a indonesio.
- Analisis gramatical arabe (nahwu/i'rab) con identificacion de funciones sintacticas como `isim inna manshub` o kasrah muqaddarah.
- Conversion de numeros y expresiones de tiempo en arabe a javanes (`بألفي عام` a `rong ewu taun`, `مائتي حديث` a `rong atus hadis`).
- Terminologia de aqidah y textos clasicos (`بائن عن خلقه` a `kang pisah saking makhluke`, `لا يحل` a `ora manggon`).
- Tres modos de operacion: FULL (matan a makna + traduccion + nahwu), PARSE (texto vocalizado + makna OCR a traduccion + nahwu) y replay de makna gandul puro.
- Capacidad conversacional (pipeline `text-generation`, tag `conversational`).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- **Lectura asistida de kitab kuning en pesantren**: un estudiante introduce un matan arabe sin vocalizar en modo FULL y obtiene simultaneamente la makna gandul javanes, la traduccion al indonesio y el desglose i'rab, lo que acelera la comprension de textos como Jurumiyah o Mutammimah.
- **Digitalizacion de textos arabes vocalizados**: en modo PARSE, el modelo recibe texto arabe con harakat junto con la makna gandul producida por OCR y devuelve la traduccion al indonesio y el analisis nahwu, integrandose en pipelines de digitalizacion de manuscritos.
- **Generacion de material didactico de nahwu**: el modo `[BEDAH NAHWU]` con estilo indonesio uniforme permite producir explicaciones gramaticales consistentes para fichas de estudio o apuntes de clase.
- **Traduccion de textos de aqidah y fiqh**: el modelo maneja terminologia clasica (`حملة القرآن` a `wong kang nggawa Al-Qur'an`, `عبدة الأوثان` a `para abdahe berhala`), util para traducir fragmentos de Ihya o textos de aqidah.
- **Conversion de cifras y fechas en textos arabes**: los 5/5 probes de numeros y tiempo documentados (`ثلاثة آلاف` a `telung ewu`, `سبعين سنة` a `pitung puluh taun`) lo hacen apto para extraer datos numericos de textos historicos o biograficos.
- **Reproduccion de makna gandul clasica**: el modo 3 permite generar makna gandul pura con el system prompt clasico, util para comparar o completar anotaciones existentes.
- **Asistencia a traductores de javanes pesantren**: como borrador inicial que un ustadz o santri revisa, especialmente en vocabulario poco frecuente donde el modelo puede fallar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta metricas internas de validacion:

| Metrica | Valor |
|---|---|
| `val_loss` v6 | 0,2490 |
| `val_loss` v5 | 0,2518 |
| Probes de numeros y tiempo (v6) | 5/5 |
| Frases de entrenamiento nahwu (v6) | 1.347 |
| Pares numeros/Ihya (v6) | 360 |

## Requisitos de hardware

- **VRAM estimada para inferencia**: el archivo `gemma4_e2b_nahwu_v6_q4_k_m.gguf` ocupa 3,24 GB en disco; en inferencia con `llama.cpp` se necesita aproximadamente esa cantidad mas el overhead de contexto (estimacion orientativa, no confirmada en la informacion disponible).
- **GPU recomendadas**: no se especifican en la model card. Por tamano del archivo, cabe en GPU consumer con 4-6 GB de VRAM (por ejemplo, RTX 3050, RTX 3060, RTX 4060); el autor menciona un modelo alternativo de 1B para GPU de 2 GB (`arbo-team/gemma-3-1b-makna-gandul-gguf`, 973 MB).
- **Opciones de despliegue**: `llama.cpp` y `llama-server --jinja` (recomendado por el autor); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API. No se documentan vLLM, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.
- **Nota de inferencia**: el autor exige enviar `"chat_template_kwargs": {"enable_thinking": false}` en las peticiones a `/v1/chat/completions` para evitar fugas al formato Markdown del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `arbo-team/gemma-4-e2b-makna-gandul-gguf` (v6) | Clase 2B (base) | No disponible | ar, jv, id | Gemma | GGUF Q4_K_M (3,24 GB) | Especializado en makna gandul y nahwu |
| `arbo-team/gemma-3-1b-makna-gandul-gguf` | Clase 1B (base) | No disponible | ar, jv, id | Gemma | GGUF Q6_K (973 MB) | Alternativa ligera para GPU de 2 GB |
| `google/gemma-4-E2B-it` | Clase 2B | No disponible | Multilingue (segun base) | Gemma | safetensors | Modelo base generalista, sin especializacion en pesantren |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- **Clase 2B**: el propio autor advierte que en reglas avanzadas de Mutammimah (`تعجب`, `المعتل الآخر المجزوم`, `الاسم الممدود`) el modelo aun comete errores de etiquetado de i'rab.
- **Homografos y vocabulario raro**: `رُبّ تالٍ` y terminos muy poco frecuentes (`طوبى`, `أجواف`, `الزبانية`) requieren revision por un santri o ustadz.
- **Riesgo de alucinacion**: al ser un modelo pequeno especializado en un dominio cerrado, puede generar analisis gramaticales plausibles pero incorrectos; se recomienda verificacion humana en produccion.
- **Idiomas limitados**: solo arabe, javanes e indonesio; no se documenta soporte para castellano ni otras lenguas.
- **Licencia Gemma**: el uso comercial esta sujeto a los terminos de la licencia de Google para la familia Gemma; es necesario revisar las restricciones aplicables.
- **Configuracion de inferencia obligatoria**: sin `enable_thinking: false` la salida puede filtrarse al formato Markdown del modelo base, lo que rompe el formato esperado por los modos.
- **Dependencia de system prompt**: los modos FULL, PARSE y replay dependen de un system prompt en javanes especifico; usarlo con otro prompt degrada el comportamiento.
- **Alcance del recuento de parametros**: la informacion de Hugging Face advierte que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arbo-team/gemma-4-e2b-makna-gandul-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset: https://huggingface.co/datasets/arbo-team/makna-gandul-jawa-pesantren
- Modelo alternativo ligero: https://huggingface.co/arbo-team/gemma-3-1b-makna-gandul-gguf
- Repositorio de `llama.cpp`: https://github.com/ggerganov/llama.cpp
