# ashutoshkbharti27/SHIVO_adapter

## Resumen

SHIVO_adapter es un adaptador LoRA de clasificación de texto publicado por el usuario ashutoshkbharti27 en Hugging Face. No es un modelo generativo autónomo, sino un cabezal de clasificación de 24 clases entrenado sobre el modelo base TinyLlama/TinyLlama-1.1B-Chat-v1.0. Su función concreta es actuar como enrutador de temas (topic router) en un flujo de trabajo de astrología védica: recibe una pregunta escrita en lenguaje natural por un usuario sobre su carta natal y devuelve una de 24 etiquetas temáticas que determinan qué partes de la carta (casas, planetas, karakas, arudha padas, cartas divisionales) debe leer el sistema aguas abajo.

El adaptador se entrena con PEFT y LoRA de rango 8 sobre las proyecciones de atención (q_proj, k_proj, v_proj, o_proj) del modelo base, con task_type SEQ_CLS, lo que añade un cabezal de clasificación de 24 vías que se guarda junto al adaptador. El resultado es un artefacto de 9 MB frente a los 4,4 GB del modelo base, entrenado en 106 segundos en una Colab T4. La relevancia de esta ficha es acotada: se trata de un componente de nicho, no de un modelo de propósito general, y su interés técnico reside en el enfoque de enrutamiento ligero y en la evaluación con un split deliberadamente difícil.

La model card reporta una precisión del 90,5 % sobre 221 preguntas reservadas, frente al 91,4 % de GPT-OSS 120B con prompting y sin entrenamiento. Esa comparación, junto con el bajo coste computacional y la ejecución local sin enviar datos de nacimiento a terceros, es el argumento principal del autor. No hay información sobre licencia efectiva del adaptador, idiomas declarados ni pipeline en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (TinyLlama-1.1B-Chat) con cabezal de clasificación de 24 clases (task_type SEQ_CLS) |
| Parametros totales | 1,1 mil millones (modelo base congelado) + adaptador LoRA de 9 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base TinyLlama, no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; los datos de entrenamiento incluyen algunas palabras en hindi (naukri, shaadi, bhagya) |
| Licencia | apache-2.0 según la model card; no disponible en los metadatos de Hugging Face |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre TinyLlama/TinyLlama-1.1B-Chat-v1.0, un transformer decoder de 1,1 mil millones de parámetros. El entrenamiento es LoRA puro: los pesos del modelo base permanecen congelados y se entrenan matrices de rango 8 (alpha 16, dropout 0,05) junto a las proyecciones q_proj, k_proj, v_proj y o_proj. Con task_type SEQ_CLS se añade y entrena un cabezal de clasificación de 24 vías que se guarda con el adaptador. Hiperparámetros: 3 épocas, batch size 8, learning rate 2e-4, optimizador AdamW, 106 segundos en una Colab T4.

Los datos de entrenamiento son propios del proyecto, no un dataset público: 1.485 preguntas en total, de las cuales 1.264 para entrenamiento y 221 reservadas para test, con 36 a 56 ejemplos por tema en entrenamiento y 9 o 10 por tema en test. Las preguntas imitan lo que escribe la gente, incluyendo formulaciones cortas, agramaticales y algunas palabras en hindi. El split de test se construyó deliberadamente difícil: entrenamiento y test usan conjuntos disjuntos de plantillas de pregunta y, en su mayoría, palabras de sujeto que no aparecen en entrenamiento; el solapamiento medio de palabras entre una pregunta de test y su vecina más cercana en entrenamiento es 0,32 y ninguna supera el 70 % de similitud. Un split aleatorio anterior daba 99,0 % de precisión con el mismo modelo y ajustes, y la caída de 8,5 puntos hasta el 90,5 % mide cuánto de aquella puntuación era la plantilla y no el tema. No se menciona RLHF ni DPO.

## Capacidades

- Clasificación de texto en 24 temas cerrados a partir de una pregunta en lenguaje natural sobre una carta natal.
- Enrutamiento de flujo: la etiqueta selecciona una receta que determina qué casas, planetas, karakas, arudha padas y cartas divisionales lee el sistema posterior.
- Detección de fuera de alcance: la clase out_of_scope bloquea preguntas sobre muerte, diagnóstico médico, decisiones legales o económicas y apuestas.
- Reglas de prioridad: las preguntas de tipo "cuándo" se enrutan a timing_when con independencia del tema, y las preguntas sobre cómo ven los demás a la persona se enrutan a image_reputation.
- Manejo de entradas cortas, agramaticales y con léxico hindi mezclado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es un clasificador de una sola etiqueta, no un generador.
- Capacidades multilingües: no declaradas formalmente; el entrenamiento incluye solo algunas palabras sueltas en hindi.

## Casos de uso

- Enrutamiento de preguntas en un asistente de astrología védica: el adaptador recibe la pregunta del usuario y devuelve el tema que selecciona la receta de lectura de la carta; es el primer paso tras calcular la carta y todo el sistema aguas abajo depende de esta etiqueta.
- Filtro de seguridad temático: la clase out_of_scope permite rechazar consultas sobre muerte, diagnóstico médico, decisiones legales o económicas y apuestas antes de que lleguen al motor astrológico, evitando respuestas inapropiadas.
- Desambiguación de preguntas de timing: cualquier pregunta sobre cuándo ocurrirá algo se enruta a timing_when, lo que permite al sistema consultar el dasha en curso en lugar de leer una casa, algo que una clasificación por tema simple no resolvería.
- Clasificación de imagen y reputación: preguntas sobre cómo perciben a la persona se enrutan a image_reputation para leer el Arudha Lagna en lugar de la casa correspondiente, corrigiendo un error habitual en sistemas de este tipo.
- Despliegue local con privacidad de datos: al ejecutarse sobre un modelo de 1,1 mil millones de parámetros en local, los datos de nacimiento del usuario no salen del dispositivo, lo que es relevante para un dominio con datos personales sensibles.
- Prototipado rápido de clasificadores de nicho: el patrón (LoRA rango 8, SEQ_CLS, 106 segundos en T4, adaptador de 9 MB) sirve como plantilla para construir enrutadores de temas de bajo coste en otros dominios verticales.
- Evaluación de generalización en clasificación de intenciones: el split con plantillas disjuntas y solapamiento léxico controlado (0,32 de media, máximo 70 %) es un método reutilizable para medir si un clasificador aprende el tema o la plantilla.

## Benchmarks y rendimiento

| Metrica | SHIVO_adapter | GPT-OSS 120B (prompting) |
|---|---|---|
| Precision en 221 preguntas reservadas | 90,5 % | 91,4 % |
| Precision con split aleatorio (version anterior) | 99,0 % | no disponible |
| Perdida de entrenamiento (epoca 1) | 1,661 | no aplica |
| Perdida de entrenamiento (epoca 2) | 0,048 | no aplica |
| Perdida de entrenamiento (epoca 3) | 0,007 | no aplica |
| Tamano del artefacto | 9 MB (adaptador) | no disponible |
| Tiempo de entrenamiento | 106 s en Colab T4 | no aplica |

La model card indica que el par de temas mas confundido se lee de la matriz de confusion de la seccion 8, pero el texto proporcionado no incluye esa seccion ni los valores, por lo que no se puede reproducir aqui. Tampoco se detalla el resultado en las doce preguntas escritas a mano que no aparecen en ninguno de los dos splits; el texto se interrumpe.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 1,1 mil millones de parametros (4,4 GB en precision completa), por lo que en fp16 ronda los 2,2 GB y en cuantizacion de 4 bits alrededor de 0,7-1 GB, aunque no se publican mediciones.
- GPU recomendadas: el entrenamiento se hizo en una Colab T4, lo que sugiere que la inferencia cabe holgadamente en GPUs consumer.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM; no se confirma con datos publicados.
- Opciones de despliegue: la libreria declarada es peft con transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un adaptador de clasificacion con cabezal SEQ_CLS no es directamente compatible con runners de generacion.
- Latencia y throughput: no disponibles; solo se publica el tiempo de entrenamiento (106 s en T4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SHIVO_adapter | 1,1 mil millones (base) + 9 MB adaptador | no disponible | 90,5 % en 221 preguntas | apache-2.0 (segun model card) | Hugging Face, 127 descargas |
| GPT-OSS 120B | 120 mil millones | no disponible | 91,4 % con prompting, sin entrenamiento | no disponible en esta ficha | no disponible en esta ficha |
| TinyLlama-1.1B-Chat-v1.0 sin adaptador | 1,1 mil millones | no disponible | no disponible | apache-2.0 | Hugging Face |

La comparativa relevante es la que ofrece el propio autor: un modelo de 1,1 mil millones con un adaptador de 106 segundos de entrenamiento queda a menos de un punto de un modelo mas de cien veces mayor usado solo con prompting. No se dispone de comparaciones con otros clasificadores de intenciones del mismo tamano.

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica preguntas de astrologia védica en 24 temas; fuera de ese dominio su salida carece de sentido.
- No es un modelo generativo: no produce texto, solo una etiqueta; no debe presentarse como un chatbot ni como un asistente.
- Sobreajuste al conjunto de entrenamiento: la perdida cae a 0,007 en la tercera epoca, lo que indica ajuste completo del train; los errores restantes se atribuyen a solapamiento real entre temas, no a falta de entrenamiento.
- Sensibilidad a la formulacion: el split dificil muestra una caida de 8,5 puntos frente al split aleatorio, lo que evidencia que parte del rendimiento depende de la plantilla de la pregunta.
- El par de temas mas confundido no se puede verificar porque la matriz de confusion no esta en la informacion disponible.
- Licencia: la model card declara apache-2.0, pero los metadatos de Hugging Face no la recogen; conviene verificar antes de uso comercial.
- Idiomas: no hay declaracion formal de idiomas soportados; el entrenamiento incluye solo palabras sueltas en hindi, no cobertura multilingue.
- Riesgo de clasificacion erronea en preguntas ambiguas o muy cortas, con impacto directo en todo el flujo posterior porque la etiqueta selecciona la receta de lectura.
- Sin datos publicados de sesgos, robustez ante entradas adversarias, latencia ni throughput en produccion.
- El repositorio tiene 0,0 GB de tamano reportado y 127 descargas, con 0 likes: es un artefacto de proyecto personal, sin senales de mantenimiento ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/ashutoshkbharti27/SHIVO_adapter
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Libreria PEFT: https://huggingface.co/docs/peft
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales.
