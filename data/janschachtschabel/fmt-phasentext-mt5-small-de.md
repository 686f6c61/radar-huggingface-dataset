# JanSchachtschabel/fmt-phasentext-mt5-small-de

## Resumen

fmt-phasentext-mt5-small-de es un modelo secuencia-a-secuencia en aleman, de 80,3 millones de parametros, desarrollado por JanSchachtschabel como parte de la aplicacion de investigacion Szenariobaukasten, basada en la Faceted Method Taxonomy (FMT). Su tarea es concreta: dado un conjunto estructurado de campos que describen una fase de una planificacion docente (metodo, tema, objetivos, nivel educativo, asignatura, duracion, forma social y material), genera un parrafo breve de 50 a 90 palabras que describe que hacen el docente y el alumnado en esa fase.

El modelo se presenta como alternativa sin LLM de gran tamano: puede ejecutarse en la CPU de un servidor pequeno, lo que lo hace util en entornos con recursos limitados. Esta construido sobre deutsche-telekom/mt5-small-sum-de-mit-v1, un mT5-small en aleman con vocabulario reducido a 35.406 tokens, y se distribuye con licencia MIT.

Es relevante porque ejemplifica un caso de uso muy especializado (redaccion de fases de planificacion docente en aleman) con un modelo pequeno, desplegable en CPU y con un formato de entrada bien definido. El propio autor lo califica como prototipo de investigacion y advierte de que su calidad es claramente inferior a los textos con los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq), derivado de mT5-small |
| Parametros totales | 80.317.824 (80,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrada hasta 1.024 tokens; salida hasta 256 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | Aleman (de) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | deutsche-telekom/mt5-small-sum-de-mit-v1 |
| Tamano del repositorio | 0,3 GB |
| Vocabulario | 35.406 tokens (reducido desde 250.112) |
| Libreria | transformers |
| Pipeline | text2text-generation |

## Arquitectura y entrenamiento

El modelo es un mT5-small ajustado (fine-tuning) sobre deutsche-telekom/mt5-small-sum-de-mit-v1, un modelo aleman de la familia mT5 con vocabulario recortado de 250.112 a los 35.406 tokens observados en los datos mas caracteres individuales en escritura latina. Segun el autor, este recorte mantiene las mismas salidas y acelera la generacion en CPU aproximadamente tres veces. El autor descarta GermanT5/t5-efficient-gc4-all-german-small-el32 porque su tokenizador carece de tokens para caracteres como `=`, `→`, `°`, `×`, `{`, `}`, letras griegas y muchas letras acentuadas, presentes en el 13 % de las entradas, y obtuvo un 73 % frente al 77 % de textos sin hallazgos automaticos en una comparacion sobre 10.000 fases.

Los datos de entrenamiento consisten en 80.597 fases de entrenamiento, 4.536 de validacion y 4.344 de test, divididas por tema para que ningun termino principal se comparta entre particiones. Alrededor del 5 % de las fases incluyen material. Las entradas tienen una mediana de 479 tokens (maximo 857) y se generaron ejecutando planes de clase sinteticos en aleman a traves de la aplicacion sin modelo de lenguaje. Los textos objetivo fueron escritos por Claude Haiku 5.5 bajo reglas fijas (usar solo lo que dice la entrada, incluir tema, objetivos y material dado, 50 a 90 palabras) y solo se conservaron los que pasaron comprobaciones automaticas. Las fases con material se muestrearon ocho veces por epoca. El dataset es privado.

Hiperparametros: 3 epocas, tasa de aprendizaje 5e-4, schedule lineal con 5 % de warm-up, tamano de lote efectivo 16 (8 x 2), weight decay 0,01, bf16, mejor checkpoint por perdida de validacion (0,693 tras la epoca 3). Entrenamiento con torch 2.11 y transformers 5.27, en una NVIDIA RTX 5060 Ti durante unas 4 horas. La decodificacion recomendada es greedy sin `no_repeat_ngram_size`: desactivar el bloqueo de repeticion de 4 tokens redujo las palabras nunca vistas en entrenamiento de 26,7 a 9,8 por cada 100 textos y mejoro la valoracion ciega de aleman de 3,2 a 3,9 (mejor en 33, peor en 1, igual en 26). Beam search con 4 haces menciona algo mas el material pero debilita el tema y es unas cinco veces mas lento.

## Capacidades

- Generacion de texto en aleman en formato secuencia-a-secuencia: transforma una lista estructurada de campos de una fase de planificacion docente en un parrafo de 50 a 90 palabras.
- Redaccion de fases de planificacion docente: describe que hacen el docente y el alumnado, integrando metodo, tema, objetivos, nivel, asignatura, duracion, forma social y material.
- Adaptacion de contenido dado: reescribe y concreta la informacion de entrada, sin anadir conocimiento de la materia.
- Manejo de campos opcionales: `Ziele`, `Davor` y `Danach` pueden faltar; sin material la linea se indica como `Material: keines`.
- Formato de entrada especifico: prefijo `phasentext: ` seguido de lineas unidas con ` | `, hasta 1.024 tokens de entrada y 256 de salida.
- Generacion en CPU: el recorte de vocabulario y el tamano de 80,3 M permiten inferencia sin GPU.
- No dispone de tool calling, function calling, modo de razonamiento explicito, vision, audio ni capacidades de agente multi-paso.

## Casos de uso

- Borrador de fases de planificacion docente: en la aplicacion Szenariobaukasten, el modelo recibe los campos de una fase y devuelve un parrafo redactado que el docente revisa y corrige. Es adecuado porque el formato de entrada esta fijado por la propia aplicacion y el modelo fue entrenado exactamente con ese esquema.
- Despliegue en servidores pequenos sin GPU: al caber en CPU y ocupar 0,3 GB en disco, permite ofrecer redaccion asistida en infraestructura modesta, con la generacion aproximadamente tres veces mas rapida gracias al vocabulario recortado.
- Generacion masiva de borradores para revision humana: con 80,6 M de parametros y decodificacion greedy, se pueden procesar lotes de fases y filtrar con comprobaciones automaticas (longitud, numeros, comillas, enlaces, material, palabras del tema) antes de que lleguen al docente.
- Integracion en pipelines educativos de bajo coste: el formato de entrada por lineas unidas con ` | ` facilita construir las entradas desde scripts (el autor cita `scripts/phasentexte/bausteine.mts`) y encadenar la salida con validadores.
- Prototipado e investigacion sobre taxonomias metodologicas: sirve como linea base sin LLM para comparar con modelos grandes en la tarea de redactar fases segun la Faceted Method Taxonomy.
- Evaluacion de tecnicas de decodificacion: el autor documenta el efecto de `no_repeat_ngram_size` y de beam search sobre calidad linguistica y mencion del material, lo que lo convierte en un banco de pruebas reproducible para estudiar decodificacion en modelos seq2seq pequenos.
- Filtrado y comprobacion de material educativo: en el 66 % de las fases con material aparece el titulo del material, lo que permite usar el modelo para redactar textos que citen recursos de WirLernenOnline (WLO) seleccionados por la aplicacion.

## Benchmarks y rendimiento

Evaluacion sobre las fases de test reservadas (4.344 fases), medida una sola vez tras fijar todas las decisiones en validacion:

| Metrica | Resultado |
|---|---|
| Textos sin hallazgos automaticos (388 fases, 100 con material) | 84,5 % |
| Aparicion del titulo del material en fases con material | 66 % |
| Textos con secuencia de 8 palabras de una descripcion de material WLO | 0 (ningun texto) |
| Perdida de validacion (mejor checkpoint, epoca 3) | 0,693 |
| Comparacion con GermanT5 small (10.000 fases, textos sin hallazgos automaticos) | 77 % (mt5) frente a 73 % (GermanT5) |
| Palabras nunca vistas en entrenamiento por 100 textos, con bloqueo de repeticion de 4 tokens | 26,7 |
| Palabras nunca vistas en entrenamiento por 100 textos, sin bloqueo de repeticion | 9,8 |
| Valoracion ciega de aleman (escala no especificada), con bloqueo / sin bloqueo | 3,2 / 3,9 (mejor en 33, peor en 1, igual en 26) |

Las comprobaciones automaticas cubren longitud, numeros, comillas, enlaces, material y palabras del tema. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 80,3 M de parametros en bf16 los pesos ocupan aproximadamente 0,16 GB y en fp32 unos 0,32 GB, mas las activaciones de la ventana de hasta 1.024 tokens de entrada.
- GPU recomendadas: no se especifican; el autor entreno en una NVIDIA RTX 5060 Ti durante unas 4 horas con 3 epocas y lote efectivo 16. Para inferencia, cualquier GPU consumer reciente es sobrada.
- Cabe en GPU consumer: si, en cualquier GPU con unos pocos GB de VRAM; el caso de uso previsto es incluso ejecucion en CPU.
- Opciones de despliegue: transformers (AutoModelForSeq2SeqLM y AutoTokenizer, como en el ejemplo de la model card). El repositorio esta marcado como endpoints_compatible. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no se publican cifras absolutas. El autor indica que el vocabulario recortado hace la generacion en CPU aproximadamente tres veces mas rapida y que beam search con 4 haces es unas cinco veces mas lento que greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fmt-phasentext-mt5-small-de | 80,3 M | Entrada 1.024 / salida 256 tokens | 84,5 % textos sin hallazgos automaticos en test; 77 % frente a GermanT5 en comparacion de 10.000 fases | MIT | Hugging Face |
| deutsche-telekom/mt5-small-sum-de-mit-v1 | No disponible en la informacion (mT5-small) | No disponible | No disponible | MIT | Hugging Face |
| GermanT5/t5-efficient-gc4-all-german-small-el32 | No disponible en la informacion | No disponible | 73 % textos sin hallazgos automaticos en la comparacion de 10.000 fases | No disponible | Hugging Face |
| Claude Haiku 5.5 (generador de los textos objetivo) | No disponible | No disponible | No disponible | No disponible | Servicio de Anthropic |

La comparativa se limita a los modelos citados por el autor; no se dispone de datos de otros modelos especializados en redaccion de fases de planificacion docente en aleman.

## Limitaciones y advertencias

- Prototipo de investigacion: el propio autor advierte de que es claramente mas debil que los textos con los que fue entrenado; la salida debe tratarse como borrador que un docente lee y corrige.
- Riesgo de alucinacion y de anadir contenido no presente: el modelo esta pensado para adaptar lo dado y no para aportar conocimiento de la materia, pero no hay garantia de que no introduzca informacion no contenida en la entrada.
- Cobertura de material baja: solo el 5 % de las fases de entrenamiento incluyen material, y el titulo del material aparece en el 66 % de las fases con material en test.
- Idioma unico: solo aleman; no se documenta soporte para otros idiomas.
- Longitud acotada: entradas de hasta 1.024 tokens y salidas de hasta 256 tokens; los textos objetivo tienen 50 a 90 palabras.
- Decodificacion sensible: usar `no_repeat_ngram_size` degrada la calidad (palabras nunca vistas de 9,8 a 26,7 por 100 textos y valoracion de aleman de 3,9 a 3,2); se recomienda greedy sin ese parametro.
- Licencia MIT, que permite uso comercial y modificacion, pero no se documentan avisos adicionales del autor sobre uso en produccion.
- Dataset de entrenamiento privado y no redistribuido, lo que limita la reproducibilidad del entrenamiento.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JanSchachtschabel/fmt-phasentext-mt5-small-de
- Modelo base: https://huggingface.co/deutsche-telekom/mt5-small-sum-de-mit-v1
- Modelo alternativo comparado: https://huggingface.co/GermanT5/t5-efficient-gc4-all-german-small-el32
- Repositorio de la taxonomia FMT: https://github.com/janschachtschabel/Facettierte-Methodentaxonomie
