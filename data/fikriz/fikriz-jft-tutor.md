# fikriz/fikriz-jft-tutor

## Resumen

`fikriz-jft-tutor` es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-4B para responder preguntas de practica de japones de nivel A2 (JFT-Basic) en indonesio. Lo desarrolla el usuario fikriz y se distribuye como adaptador PEFT con licencia Apache 2.0, con un tamano de repositorio de 0,1 GB.

El adaptador no es un modelo autonomo: requiere cargar Qwen/Qwen3-4B y aplicar el adaptador mediante PEFT. Su proposito es generar respuestas con una estructura fija de cinco bloques (respuesta central, ejemplo en japones con furigana, significado del ejemplo, trampas habituales y un ejercicio breve) para preguntas de tipo test con opciones A a D.

Es relevante como ejemplo de especializacion con LoRA de bajo coste (rank 16, alpha 32) sobre un modelo de 4B parametros, y porque su model card documenta de forma inusual resultados de evaluacion y limitaciones verificadas, incluido un fallo demostrado en preguntas libres fuera del formato de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-4B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | indonesio (id), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT en subcarpeta `adapter/`) |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA mediante PEFT sobre Qwen/Qwen3-4B, con rank 16, alpha 32 y dropout 0,05. El conjunto de entrenamiento en la version 3 contiene 1.027 ejemplos originales en indonesio y japones, orientados a preguntas de practica de japones nivel A2 con una secuencia de respuesta fija. El conjunto de prueba esta congelado desde la version 1 y consta de 300 ejemplos.

Existe un postprocesado obligatorio mediante el script `bersih_furigana.py`, incluido en el repositorio, que elimina furigana duplicada en las respuestas generadas. La model card indica que este defecto no se corrige con el entrenamiento y se cierra unicamente con el postprocesado. No se mencionan detalles de RLHF, DPO ni composicion detallada del dataset.

## Capacidades

- Generacion de texto en indonesio con ejemplos en japones, orientada a tutoria de nivel A2.
- Respuesta estructurada en cinco bloques: respuesta central, ejemplo en japones con furigana, significado, trampas comunes y ejercicio breve.
- Resolucion de preguntas de opcion multiple con opciones A a D, que es el formato mas alineado con los datos de entrenamiento.
- Generacion de lecturas de kanji con furigana, con una tasa de acierto por palabra del 91,47 por ciento en la evaluacion de la version 3.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- No se documenta modo de razonamiento explicito; la model card menciona etiquetas think en el ejemplo de uso, que se eliminan con una expresion regular antes de mostrar la respuesta.

## Casos de uso

- Practica de preguntas tipo test JFT-Basic A2: el adaptador genera respuestas con la estructura fija de cinco bloques para preguntas de opcion multiple, que es el formato con mayor tasa de acierto (89,8 por ciento en la evaluacion).
- Generacion de ejercicios de repaso: a partir de una pregunta del usuario, el modelo produce un ejemplo en japones con furigana y un ejercicio breve adicional, util para materiales de estudio.
- Apoyo a estudiantes indonesios de japones: responde en indonesio sobre vocabulario y expresiones concretas, como el uso de ちょっと para rechazar con cortesia, aunque el ejemplo generado puede no ajustarse al contexto pedido.
- Explicacion de lecturas de kanji: con el postprocesado `bersih_furigana.py`, puede generar lecturas de kanji para palabras de uso comun, con una tasa de acierto del 91,47 por ciento por palabra.
- Deteccion de trampas frecuentes: el bloque de "trampas comunes" de la respuesta puede usarse como material de refuerzo en sesiones de estudio guiadas.
- Integracion en pipelines de generacion de contenido educativo: el adaptador se puede cargar con PEFT y transformers en un script de generacion por lotes para producir respuestas de practica, siempre con revision humana.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de prueba congelado de 300 ejemplos, con generacion greedy. La precision de clave se mide sobre 127 preguntas de opcion multiple del conjunto de prueba.

| Metrica | Version 1 | Version 2 | Version 3 (repo) |
|---|---|---|---|
| Ejemplos de entrenamiento | 500 | 730 | 1.027 |
| Precision de clave en opcion multiple | 111/127 = 87,4 % | 115/127 = 90,6 % | 114/127 = 89,8 % |
| Formato completo | 299/300 | 297/300 | 299/300 |
| Furigana duplicada antes de postprocesado | 8 respuestas | 10 respuestas | 11 respuestas |
| Lectura de kanji por palabra | 87,92 % | no medido por separado | 91,47 % |
| Guion largo en respuestas | 0 | 0 | 0 |

La lectura de kanji de la version 3 se midio sobre 996 pares de palabra y lectura en 300 respuestas de prueba: 911 correctas y 85 incorrectas. Los errores restantes se concentran en palabras compuestas de administracion, salud y finanzas, como 身分証明書, 会員証, 残高, 退職年金 y 電池残量. El umbral de calidad planificado del 99 por ciento por palabra no se alcanza, con una diferencia de 7,53 puntos porcentuales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al tratarse de un adaptador LoRA sobre Qwen/Qwen3-4B, los requisitos son los del modelo base en bfloat16; la model card no publica cifras de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada. La model card menciona una demo en Google Colab con GPU Tesla T4.
- GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: transformers con peft y accelerate, segun el ejemplo de la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia estructural, el adaptador se apoya en Qwen/Qwen3-4B (Apache 2.0), pero la model card no ofrece datos comparativos frente a otros adaptadores o modelos de tutoria.

## Limitaciones y advertencias

- Preguntas libres fuera del patron de entrenamiento: la model card documenta que la pregunta "Apa beda partikel は dan が?" no se respondio; el modelo repitio la frase はとがのべんきょう tres veces con etiquetas de nivel y sin explicacion.
- Errores en opcion multiple: en la demo del 30 de diciembre de 2026, una pregunta de conversacion sobre un jersey se respondio con la clave incorrecta (eligio B cuando la correcta era A, これにします) y el significado del ejemplo fue incoherente, pese a que el propio ejemplo mostraba la opcion correcta.
- Ejemplos mal contextualizados: la pregunta sobre el significado de ちょっと se respondio correctamente en lo esencial, pero el ejemplo generado era una oferta de te y no un rechazo cortes.
- Furigana duplicada: el defecto persiste tras el entrenamiento (11 respuestas en la version 3) y solo se corrige con el postprocesado `bersih_furigana.py`, que es obligatorio.
- Lectura de kanji: tasa del 91,47 por ciento por palabra, por debajo del umbral planificado del 99 por ciento; los errores se concentran en palabras compuestas de administracion, salud y finanzas.
- Alcance limitado: la model card indica explicitamente que el modelo no es apto como tutor libre autonomo y que las respuestas a preguntas libres deben revisarse por una persona.
- Restricciones de licencia: Apache 2.0, heredada del modelo base; no se mencionan restricciones adicionales para uso comercial.
- Afiliacion: la model card indica que el proyecto no esta afiliado a Japan Foundation ni a Prometric y que no utiliza preguntas oficiales de examen.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fikriz/fikriz-jft-tutor
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- No se han encontrado otros enlaces (papers, blogs, demos o repositorios) en la informacion proporcionada.
