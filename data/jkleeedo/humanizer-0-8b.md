# jkleeedo/Humanizer-0.8B

## Resumen

Humanizer-0.8B es un modelo de reescritura de texto especializado en eliminar marcas estilisticas asociadas a la escritura generada por maquinas, reformulando el texto de forma mas natural sin alterar los hechos ni el idioma original. Lo desarrolla el autor independiente jkleeedo y es la version ligera de su modelo Humanizer-2B, del que hereda el mismo conjunto de evaluacion y la misma arquitectura de referencia. Se trata de un ajuste fino completo (full fine-tune) sobre Qwen/Qwen3.5-0.8B-Base, con 752.393.024 parametros reales segun safetensors y un tamano de repositorio de 1,5 GB.

El modelo resuelve un problema concreto: reescribir parrafos que suenan a maquina (por ejemplo, con giros hinchados o formulas repetitivas) para que lean como escritos por una persona, manteniendo placeholders, enlaces, etiquetas, numeros y nombres intactos, y sin superar la longitud del original. Su interes practico esta en que ofrece, con la mitad de peso que la version 2B, una puntuacion equivalente en el benchmark del autor cuando se usa junto al guard incluido en el repositorio (85,9 frente a 85,4) y una velocidad de generacion mayor (1.582 tokens por segundo frente a 1.036 en una sola peticion).

La relevancia actual del modelo es doble: por un lado, es un ejemplo de compresion de un fine-tune especializado a un tamano de 0,8B manteniendo calidad con el envoltorio adecuado; por otro, documenta con honestidad sus limites, como que sin el guard rinde por debajo de no tocar el texto (65,1 frente a 73,1). Soporta once idiomas (en, pt, es, fr, de, pl, ru, tr, ja, ko, zh) y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-0.8B-Base, tag `qwen3_5_text`) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no detalla cuantizaciones publicadas) |
| Idiomas soportados | en, pt, es, fr, de, pl, ru, tr, ja, ko, zh (etiquetas de entrenamiento: `en`, `pt-BR`, `es`, `fr`, `de`, `pl`, `ru`, `tr`, `ja`, `ko`, `zh-Hans`, `zh-Hant`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Qwen/Qwen3.5-0.8B-Base, un transformer decoder-only de aproximadamente 0,75 mil millones de parametros. No emplea mezcla de expertos ni atencion lineal: es una arquitectura densa convencional. El entrenamiento se realizo durante tres epocas con una tasa de aprendizaje de 2e-5 sobre 12.012 pares, con el mismo numero de ejemplos para cada uno de los doce idiomas. Los datos proceden del conjunto de entrenamiento de Humanizer-2B: parrafos humanos (Wikipedia, volcado de noviembre de 2023) en los que Qwen3.8-27B inserto habitos de escritura maquinica, usando el parrafo humano original como respuesta, mas textos con voz propia y frases humanas cortas cuya respuesta es el propio texto.

El formato de entrada es fijo: una linea de sistema ("Rewrite the text as a careful human writer would..."), seguida de la etiqueta de idioma y el texto, con decodificacion greedy y modo de razonamiento desactivado. El `generation_config.json` del repositorio incluye `<|im_end|>` como token de parada, algo necesario porque el modelo base 0.8B no se detiene al final de su turno. El autor documenta ademas el experimento de compresion del que este modelo es la linea de control: la otra linea, un 0.8B entrenado sobre salidas verificadas de Humanizer-2B, obtenia mejor puntuacion en solitario (77,7) pero peor con el guard (81,1), y no se ha publicado.

## Capacidades

- Reescritura de texto para eliminar habitos de escritura maquinica manteniendo el idioma, los hechos y la longitud (nunca mas largo que el original).
- Preservacion estricta de placeholders `{...}`, enlaces con formato `[[link|text]]` y etiquetas `<tag>`.
- Generacion de texto multilingue en once idiomas, con etiquetas especificas para portugues de Brasil y chino simplificado y tradicional.
- Modo conversacional y de estilo: reescribe textos con voz propia (dirigidos a "tu", chats, chistes, etiquetas) aunque la recomendacion del autor es no invocarlo en esos casos.
- Sin soporte documentado de tool calling ni de function calling.
- Sin soporte documentado de agentes ni de razonamiento multi-paso.
- Sin capacidades de vision, audio ni modo de pensamiento (el autor indica "thinking off").
- Integracion con el guard del repositorio (`runtime/guard.py`), que decide si conviene reescribir y valida la salida antes de devolverla.

## Casos de uso

- Limpieza de textos generados por IA en flujos editoriales: el modelo reescribe parrafos con giros hinchados para que lean de forma natural, y el guard evita que se toquen textos que ya tienen voz propia. Es adecuado porque su entrenamiento se basa precisamente en pares de parrafos con habitos plantados y su version humana.
- Localizacion de software: las 332 cadenas cortas del benchmark y las 21 lineas de un informe de errores muestran que el modelo respeta placeholders, numeros y nombres, lo que permite integrarlo en pipelines de traduccion o pulido de cadenas sin romper el formato.
- Postprocesado de respuestas de asistentes conversacionales: dado que soporta once idiomas y mantiene el idioma de entrada, puede aplicarse como capa final sobre las respuestas de otro modelo para reducir el tono artificial antes de mostrarlas al usuario.
- Normalizacion de documentacion tecnica: reescribe parrafos de manuales o notas de version que suenan a plantilla, conservando enlaces y etiquetas, con un coste de 1,5 GB de disco que permite desplegarlo en el mismo nodo que otros servicios.
- Filtrado y curaduria de corpus: combinado con el guard, puede servir para detectar y suavizar habitos de escritura maquinica en conjuntos de datos destinados a entrenamiento, devolviendo intactos los textos que no presentan esos patrones.
- Despliegue en entornos con recursos limitados: con 752 millones de parametros y 1,5 GB en disco, es viable en una sola GPU consumer para procesos por lotes de reescritura, algo que su hermano de 2B (3,6 GB) no permite con la misma holgura.
- Generacion de variantes de estilo en marketing o comunicacion: el modelo puede reformular eslóganes o descripciones manteniendo los hechos, aunque en textos muy breves el autor advierte que cambia poco.

## Benchmarks y rendimiento

El autor publica resultados sobre 2.033 textos de prueba en doce idiomas, con el mismo juez que Humanizer-2B: 480 parrafos humanos con uno a tres habitos plantados por un modelo mayor, 480 con cinco a siete (hinchados), 240 textos escritos por un modelo desde cero, 332 cadenas cortas de localizacion de software, 480 textos con voz propia y 21 lineas de un informe de errores. La puntuacion otorga 100 si un texto con voz propia o sin habitos detectados vuelve intacto; en caso contrario, 0 si rompe alguna compuerta, y si no, 60% por habitos eliminados, 25% por significado conservado y 15% por frases limpias respetadas. La medicion se hizo en una NVIDIA RTX PRO 6000 Blackwell con vLLM 0.34 y prompt lookup activado.

| Sistema | Disco | Puntuacion en solitario | Puntuacion con guard | Hinchados, con guard | Tokens por segundo, una peticion |
|---|---|---|---|---|---|
| Texto sin tocar | - | 73,1 | - | 42 | - |
| Humanizer-2B (checkpoint 9) | 3,6 GB | 66,6 | 85,4 | 73 | 1.036 |
| Humanizer-0.8B | 1,5 GB | 65,1 | 85,9 | 74 | 1.582 |

Con el guard, por idioma: coreano 91, chino 90-91, japones 89, aleman y turco 86, portugues 85, polaco y ruso 84, frances 83, espanol 82, ingles 79. En solitario, devolvio intactas las 21 lineas del informe de errores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 752 millones de parametros, en precision FP16 rondaria 1,5-2 GB de pesos, y en cuantizaciones de 8 o 4 bits seria inferior, aunque el autor no publica cifras.
- GPU recomendadas: el autor valida el modelo en una NVIDIA RTX PRO 6000 Blackwell con vLLM 0.34; por tamano, deberia caber en GPUs consumer con suficiente VRAM, pero no hay lista oficial de modelos probados.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 1,5 GB en disco, aunque no se documentan pruebas en tarjetas concretas.
- Opciones de despliegue: vLLM mediante `runtime/serve.sh` (compatible con la API de OpenAI, puerto 8000); tambien transformers por ser la libreria declarada. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.582 tokens por segundo con una sola peticion en la configuracion de benchmark indicada, frente a 1.036 de Humanizer-2B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion con guard | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Humanizer-0.8B | 752.393.024 | no disponible | 85,9 | Apache 2.0 | Hugging Face |
| Humanizer-2B (checkpoint 9) | no disponible (3,6 GB en disco) | no disponible | 85,4 | no disponible en la informacion | Hugging Face |
| Linea alternativa 0.8B del experimento de compresion | ~0,8B | no disponible | 81,1 | no publicada | No publicada |

No se dispone de datos de otros modelos de reescritura comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados proceden de una sola ejecucion de entrenamiento; la ventaja de medio punto sobre Humanizer-2B es un empate, no una victoria.
- Sin el guard, la puntuacion (65,1) queda por debajo de no tocar el texto (73,1): reescribe textos en los que el juez no detecta habitos y cerca de una cuarta parte de sus salidas rompe alguna compuerta. El autor recomienda usar siempre el guard.
- Los textos hinchados solo se limpian en parte (74 sobre 100).
- En cadenas cortas y concisas cambia poco.
- El ingles es el idioma mas debil del benchmark (79 con guard).
- El juez detecta formas y listas cortas de palabras; una puntuacion alta no prueba que el texto lea como humano.
- No hace indetectable un texto frente a detectores de IA y no fue entrenado ni probado para ello.
- Riesgo de sesgos y de alucinacion: no documentado en la informacion proporcionada; el guard incluye una compuerta de "no contenido inventado" que mitiga parcialmente este ultimo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen3.5-0.8B-Base, que no se detallan en la informacion.
- Para produccion, es imprescindible conservar `<|im_end|>` como token de parada si se copian los pesos a otro entorno, ya que el modelo base no se detiene al final del turno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jkleeedo/Humanizer-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Humanizer-2B: https://huggingface.co/jkleeedo/Humanizer-2B
