# Delysidz/gemma-4-12b-it-companion-Q4_K_M

## Resumen
`Delysidz/gemma-4-12b-it-companion-Q4_K_M` es una cuantizacion en formato GGUF (Q4_K_M) de un fine-tuning de `google/gemma-4-12B-it` orientado a conversacion de tipo "companion" o roleplay, con ajustes de tipo abliterated/uncensored. Lo publica el usuario Delysidz en Hugging Face y se distribuye bajo licencia Apache 2.0. El modelo base tiene 11.907.350.576 parametros (11,9 B), arquitectura densa Gemma 4 y una ventana de contexto declarada de 131,1K tokens.

El objetivo del fine-tuning es producir una personalidad extrovertida con lo que el autor denomina contexto "sticky" (persistencia de persona y memoria conversacional), pensada para uso en entornos de chat como LM Studio. El archivo cuantizado Q4_K_M ocupa 7,38 GB, lo que permite ejecutarlo en GPU de consumo con suficiente VRAM o en CPU mediante llama.cpp.

Es relevante ahora porque combina un modelo base reciente de Google (Gemma 4 de 12 B) con una cuantizacion de 4 bits lista para usar en local, algo atractivo para desarrolladores que quieren un asistente conversacional sin censura y sin depender de APIs. Conviene senalar que se trata de un fine-tuning de terceros, no oficial de Google, y que la model card no aporta datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4), 48 capas |
| Parametros totales | 11.907.350.576 (11,9 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131,1K tokens (segun model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF v3); otras cuantizaciones no disponibles |
| Idiomas soportados | en, de, fr, it, es, uk, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3) |
| Tamano del archivo | 7,38 GB |
| Embedding | 3,8K |
| Tamano FFN | 15,4K |
| Cabezas de atencion | 16 |
| Cabezas KV | Patron variable 8/1 por capa (mayoria 8, algunas 1) |
| Dimension de cabeza | 240 |
| Vocabulario | 262,1K tokens |
| RoPE base | 1,0M |

## Arquitectura y entrenamiento
El modelo es un transformer denso de la familia Gemma 4, con 48 capas, 16 cabezas de atencion y un patron de cabezas KV que combina bloques de 8 y capas con 1 cabeza KV (atencion con comparticion de KV en determinadas capas). La dimension de cabeza es 240, el tamano de embedding 3,8K, el FFN 15,4K y el vocabulario 262,1K tokens. Usa RoPE con base 1,0M, coherente con la ventana de contexto declarada de 131,1K tokens.

El fine-tuning se presenta como "companion", orientado a conversacion y roleplay, con etiquetas que indican abliterated y uncensored (eliminacion de direcciones de rechazo en los pesos). La model card no documenta el dataset de entrenamiento, el numero de tokens utilizados, ni si hubo RLHF, DPO u otra fase de alineamiento. Tampoco se describe el proceso tecnico de abliteration ni la metodologia de cuantizacion mas alla de indicar Q4_K_M y GGUF v3. No hay informacion sobre decodificacion especulativa, atencion lineal u otras innovaciones.

## Capacidades
- Generacion de texto conversacional multi-turno con persona definida ("companion" extrovertido).
- Ventana de contexto larga (131,1K tokens declarados), util para mantener historial extenso de conversacion.
- Soporte multilingue en ingles, aleman, frances, italiano, espanol, ucraniano y ruso.
- Comportamiento "uncensored"/abliterated: menor probabilidad de rechazos en contenido sensible, segun las etiquetas del autor.
- Roleplay y simulacion de personalidad, con persistencia de contexto ("sticky context").
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Chat conversacional local en LM Studio: el formato GGUF Q4_K_M de 7,38 GB se carga directamente en LM Studio, que aparece etiquetado en el modelo, permitiendo conversaciones privadas sin enviar datos a la nube.
- Roleplay y narrativa interactiva: la personalidad "companion" y el contexto "sticky" del fine-tuning estan disenados para mantener coherencia de personaje en sesiones largas de escritura creativa o juegos de rol.
- Asistente personal con memoria de sesion: los 131,1K tokens de contexto permiten arrastrar historial extenso de conversaciones sin truncar, adecuado para seguimiento de proyectos o diarios personales.
- Prototipado de chatbots con personalidad: desarrolladores que necesitan un modelo base conversacional sin filtros restrictivos para experimentar con diseno de personas antes de pasar a produccion.
- Evaluacion de fine-tunings abliterated: investigadores que comparan el efecto de la abliteration sobre calidad conversacional y tasas de rechazo frente al Gemma 4 base.
- Despliegue en entornos con recursos limitados: al ser Q4_K_M, puede ejecutarse en GPU de consumo o CPU via llama.cpp para demos offline, entornos aislados o sin conexion.
- Soporte multilingue en europa del este: la inclusion de ucraniano y ruso junto con las principales lenguas europeas lo hace util para prototipos de atencion conversacional en esos idiomas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica comparativa.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 7,4 GB solo para los pesos en Q4_K_M; con overhead de contexto KV para 131,1K tokens la VRAM necesaria crece de forma significativa (los requisitos exactos no estan documentados).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, encaja en GPU consumer de 8-12 GB con contexto moderado; para contexto cercano a 131K se requerira GPU con mas VRAM (por ejemplo, 24 GB o superior) o tecnicas de offload.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM para contexto corto (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: llama.cpp, LM Studio (etiquetado por el autor), Ollama (compatible con GGUF), y servidores GGUF compatibles con endpoints; vLLM y TGI no estan documentados para este archivo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Delysidz/gemma-4-12b-it-companion-Q4_K_M | 11,9 B | 131,1K | Apache 2.0 | GGUF Q4_K_M | Fine-tuning companion/abliterated de terceros |
| google/gemma-4-12B-it | 11,9 B | 131,1K (segun base) | Apache 2.0 | safetensors (oficial) | Modelo base oficial, alineado y con rechazos |
| Otras cuantizaciones GGUF de Gemma 4 12B | 11,9 B | 131,1K | Apache 2.0 | GGUF | Sin fine-tuning companion; comportamiento estandar |

La comparativa se limita al modelo base oficial y a cuantizaciones estandar del mismo, ya que no se dispone de datos de rendimiento para contrastar con otros fine-tunings de la misma categoria.

## Limitaciones y advertencias
- Fine-tuning de terceros no oficial de Google: el comportamiento puede divergir del Gemma 4 base y no esta respaldado por el equipo de Google.
- Abliterated/uncensored: la eliminacion de direcciones de rechazo reduce las salvaguardas, lo que incrementa el riesgo de generar contenido inapropiado, ofensivo o inseguro; no es adecuado para aplicaciones expuestas a usuarios sin moderacion.
- Riesgo de alucinacion: no hay datos de evaluacion que cuantifiquen la fiabilidad factual tras el fine-tuning y la cuantizacion Q4_K_M.
- Sin benchmarks publicados: no se puede verificar el rendimiento en tareas de codigo, matematicas o razonamiento frente al modelo base.
- Contexto declarado de 131,1K tokens: no se documenta la calidad de recuperacion en ventanas muy largas ni el coste de VRAM asociado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no detalla condiciones adicionales del fine-tuning ni del proceso de abliteration.
- Idiomas: aunque se listan siete idiomas, no hay evaluacion de calidad por idioma; el espanol y el ucraniano pueden tener un rendimiento inferior al ingles.
- Model card con contenido generado y afirmaciones no verificables ("Verified by an Architect", analisis sintetico): tratar la informacion de la card con cautela.
- Cuantizacion Q4_K_M: introduce perdida de precision respecto a los pesos originales; el impacto en calidad no esta medido.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Delysidz/gemma-4-12b-it-companion-Q4_K_M
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Imagen de portada de la model card: https://cdn-uploads.huggingface.co/production/uploads/6accf10eea7d4e851d395883/ikEf6LQDq4ykb_me19OK7.jpeg
- Imagen "Architect approved" de la model card: https://cdn-uploads.huggingface.co/production/uploads/6accf10eea7d4e851d395883/Rf8cS71SXqeAVKtNd0IcZ.jpeg
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
