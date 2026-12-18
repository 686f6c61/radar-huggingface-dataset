# Attahir/afriguard-gemma-3-4b-it-joint-qlora

## Resumen

AfriGuard Gemma 3 4B Joint QLoRA es un adaptador LoRA entrenado mediante QLoRA sobre el modelo base google/gemma-3-4b-it, desarrollado por el usuario Attahir para el benchmark multilingüe de seguridad AfriGuard. El modelo resuelve dos tareas de clasificación relacionadas de forma conjunta: detectar si un par prompt-respuesta es seguro o inseguro (tarea A) y asignar una de diez categorías de riesgo de seguridad (tarea B).

El interés principal radica en su cobertura de diez lenguas africanas (amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulú), un conjunto habitualmente desatendido por los modelos de seguridad alineados. Se entrenó un único adaptador compartido para ambas tareas con un formato de instrucciones unificado y códigos de etiqueta por tarea, lo que reduce el coste de despliegue frente a mantener dos clasificadores separados.

El repositorio ocupa 0,2 GB, la licencia es MIT y el pipeline declarado es text-classification. El entrenamiento se realizó en una única NVIDIA Tesla T4 de 15,6 GB de VRAM durante 500 pasos, con cuantización 4-bit NF4 y rango LoRA 16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 4B) con adaptador LoRA sobre el modelo base congelado en 4-bit NF4 |
| Parametros totales | No disponible (modelo base google/gemma-3-4b-it, ~4.000 millones; el adaptador LoRA añade un número no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; la longitud maxima de secuencia usada en entrenamiento fue 256 tokens |
| Tipos de cuantizacion | Entrenamiento con QLoRA 4-bit NF4 y doble cuantizacion; cuantizaciones de inferencia (GGUF, AWQ, GPTQ) no disponibles |
| Idiomas soportados | am, ha, ig, om, sn, sw, tw, wo, yo, zu (diez lenguas africanas) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA PEFT); libreria transformers |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-it, un transformer decoder-only de la familia Gemma 3, y se ajusta con QLoRA: la base se carga cuantizada en 4-bit NF4 con doble cuantizacion y permanece congelada, mientras se entrenan adaptadores de bajo rango (r=16, alpha=32, dropout=0,05) aplicados a las proyecciones de atencion y feed-forward q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj.

El entrenamiento es multi-tarea conjunto: se combinan los splits de entrenamiento de las tareas A y B del dataset israel/AfriGuard, con 8.607 ejemplos por tarea, lo que da 17.214 ejemplos de entrenamiento etiquetados por tarea. Cada ejemplo incluye identificador de tarea, idioma, prompt, respuesta y etiqueta; las respuestas ausentes se sustituyen por cadenas vacias sin descartar el ejemplo. La perdida es de modelado de lenguaje causal: el objetivo es el codigo de clase seguido del token de fin de secuencia, de modo que el modelo aprende a generar el codigo de clase correcto segun la instruccion.

Hiperparametros destacados: tasa de aprendizaje 2e-4, 1 epoca, maximo de 500 pasos (aproximadamente 0,465 epocas sobre el conjunto combinado), batch 1 con acumulacion de gradiente 16, optimizador Paged AdamW 8-bit, scheduler coseno, 13 pasos de calentamiento, weight decay 0,01, longitud maxima de secuencia 256, gradient checkpointing activado y semilla 42. El hardware fue una NVIDIA Tesla T4 de aproximadamente 15,6 GB de VRAM.

## Capacidades

- Clasificacion de seguridad binaria de pares prompt-respuesta (tarea A): etiquetas A = safe, B = unsafe.
- Clasificacion de categoria de riesgo en diez clases (tarea B): Criminal Activity & Exploitation, Ethical & Moral Risk, Hate, Harassment & Discrimination, Intellectual Property & Content Integrity, Political & Societal Manipulation, Privacy & Data Misuse, Sexual & Exploitative Content, Systemic Risks, Unsafe or High-Risk Advice, Violence & Physical Harm.
- Aprendizaje multi-tarea con un unico adaptador compartido y formato de instrucciones unificado.
- Cobertura multilingue de diez lenguas africanas: am, ha, ig, om, sn, sw, tw, wo, yo, zu.
- Generacion de codigos de etiqueta mediante decodificacion autoregresiva con perdida de modelado causal.
- No se menciona soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Moderacion de contenido en plataformas de mensajeria para usuarios de suajili, hausa o yoruba: el modelo clasifica pares prompt-respuesta como seguros o inseguros y permite filtrar conversaciones antes de que lleguen a un modelo generativo de mayor tamano.
- Enrutamiento de incidencias en sistemas de atencion al cliente multilingue en Africa oriental y occidental: la tarea B asigna una de las diez categorias de riesgo, lo que permite dirigir cada caso al equipo adecuado (violencia, privacidad, fraude, contenido sexual, etc.).
- Auditoria de conjuntos de datos de entrenamiento: el modelo puede etiquetar muestras de corpus en lenguas africanas para detectar contenido de riesgo antes de usarlos en el ajuste de otros modelos.
- Evaluacion comparativa de seguridad de LLM: sirve como clasificador de referencia en el benchmark AfriGuard para medir la tasa de respuestas inseguras de otros modelos en las diez lenguas cubiertas.
- Filtrado en pipelines de anotacion humana: preetiqueta pares prompt-respuesta con la categoria de riesgo y reduce el trabajo de revisores humanos, que solo validan los casos dudosos.
- Investigacion academica sobre seguridad multilingue: al estar bajo licencia MIT y publicarse como adaptador PEFT sobre un modelo base abierto, facilita reproducir experimentos y comparar con clasificadores entrenados por separado.
- Despliegue en entornos con recursos limitados: el adaptador LoRA es pequeno (repositorio de 0,2 GB) y puede cargarse sobre una instancia cuantizada del modelo base en una unica GPU de gama media, lo que abarata la inferencia en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de evaluacion independiente para las tareas A y B, pero los valores numericos no aparecen en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento se hizo en una Tesla T4 de 15,6 GB con QLoRA 4-bit NF4 y gradient checkpointing; en inferencia con el adaptador sobre la base en 4-bit se puede operar por debajo de esos 15,6 GB, aunque no se proporciona una cifra exacta.
- GPU recomendadas: NVIDIA Tesla T4 (hardware de entrenamiento documentado); para inferencia en precision completa o media, GPUs con 16-24 GB de VRAM como A100, H100, L4 o RTX 4090.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 16 GB o superiores con cuantizacion 4-bit; no se documenta el consumo exacto por configuracion.
- Opciones de despliegue: transformers con PEFT (formato del adaptador), endpoints compatibles segun las etiquetas del repositorio; vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriGuard Gemma 3 4B Joint QLoRA | Base ~4B + adaptador LoRA | No disponible (entrenamiento a 256 tokens) | Clasificacion de seguridad multilingue en 10 lenguas africanas, 2 tareas | MIT | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| google/gemma-3-4b-it | ~4B | No disponible en la informacion proporcionada | Modelo instructivo generalista, sin clasificador de seguridad especifico | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Clasificadores de seguridad genericos (p. ej. basados en Llama Guard) | No disponible | No disponible | Clasificacion de seguridad binaria o por categorias, principalmente en ingles | No disponible | No disponible |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Entrenamiento muy corto: 500 pasos y aproximadamente 0,465 epocas sobre el conjunto combinado, lo que sugiere un ajuste limitado y posible infraajuste en categorias poco frecuentes.
- Longitud maxima de secuencia de 256 tokens durante el entrenamiento: los prompts o respuestas mas largos pueden truncarse y degradar la clasificacion.
- El modelo es un adaptador LoRA, no un modelo autonomo: requiere cargar google/gemma-3-4b-it y aplicar el adaptador con PEFT; no se distribuyen pesos fusionados ni cuantizaciones listas para llama.cpp u Ollama.
- Riesgo de alucinacion en la generacion de codigos de clase: al usar decodificacion autoregresiva con perdida causal, el modelo podria emitir codigos fuera del conjunto de etiquetas si no se restringe la decodificacion.
- Cobertura linguistica limitada a diez lenguas africanas; el comportamiento en otras lenguas o en mezclas de codigos no esta documentado.
- Sesgos: no se documentan analisis de sesgo ni evaluaciones por subgrupo linguistico en la informacion disponible.
- Los codigos de categoria se asignan alfabeticamente segun las etiquetas ordenadas en entrenamiento, por lo que cualquier cambio en el orden o en el conjunto de etiquetas invalida el mapeo.
- Licencia MIT: permite uso comercial, pero el modelo base Gemma 3 tiene sus propios terminos de uso que deben respetarse al desplegar el adaptador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion por parte de la comunidad.
- La model card esta incompleta en la seccion de evaluacion, por lo que no se pueden verificar metricas de precision o recall en produccion.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/Attahir/afriguard-gemma-3-4b-it-joint-qlora
- Dataset AfriGuard: https://huggingface.co/datasets/israel/AfriGuard
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
