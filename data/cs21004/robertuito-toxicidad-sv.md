# cs21004/robertuito-toxicidad-sv

## Resumen

RoBERTuito-Toxicidad-SV v3.6.0 es un clasificador de toxicidad y discurso de odio especializado en publicaciones de X y Facebook en el contexto salvadoreño. Lo desarrolla el equipo formado por Cristian Antonio Escalante Hernández, Julio Enrique De La Quadra Mata y Willian Alexander Chávez Servellón como trabajo de graduación del Curso de Especialización en Machine Learning de la Universidad de El Salvador (2026). Se construye mediante destilación de un ensamble de tres modelos sobre una única instancia de RoBERTuito base (109 M parámetros), lo que permite desplegarlo con un coste computacional muy bajo.

El problema que resuelve es concreto: los clasificadores de toxicidad genéricos en español fallan con la jerga, el sarcasmo y las convenciones comunicativas propias de El Salvador, y tienden a marcar como ofensivas expresiones afectivas como «qué onda maje». El modelo define cuatro clases con una jerarquía de precedencia explícita (Amenazas/Violencia > Discurso de Odio > Lenguaje Ofensivo > No Tóxico) y aplica una normalización específica que preserva mayúsculas y tildes, convierte emojis a texto y sustituye menciones y URLs por marcadores.

Es relevante ahora porque ofrece un rendimiento comparable a XLM-R Large en la misma tarea con cinco veces menos parámetros y una tasa de falsos positivos menor (0,089 frente a 0,119), además de probabilidades calibradas por temperatura, algo poco habitual en clasificadores de toxicidad publicados en abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTuito, derivado de RoBERTa-base) |
| Parametros totales | 108.790.276 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max_length de inferencia recomendado); longitud nativa del backbone no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | es (español, con enfasis en español salvadoreño) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo RoBERTuito, el checkpoint `pysentimiento/robertuito-base-cased` afinado para clasificacion de secuencias con cuatro etiquetas de salida. RoBERTuito es un RoBERTa-base entrenado sobre un corpus masivo de tuits en español, lo que le da una tokenizacion y una representacion adaptadas al registro informal de redes sociales: abreviaturas, faltas de ortografia deliberadas, jerga y emojis. La cabeza de clasificacion produce logits sobre las cuatro clases y el autor recomienda aplicar una temperatura de calibracion T = 1,415 ajustada en validacion para obtener probabilidades bien calibradas (ECE de 0,024 tras calibrar frente a 0,071 sin calibrar).

El entrenamiento parte de un dataset propietario de 20.028 textos: 8.914 No Toxico, 5.453 Ofensivo, 2.876 Odio y 2.785 Amenazas. La composicion combina publicaciones reales de X y Facebook de la Etapa I del proyecto, respuestas de hilos publicos de X etiquetadas por consenso de anotadores segun una guia v2.0 y textos sinteticos dirigidos a cubrir ofuscacion, emojis y otras formas de evasion. El modelo final es el resultado de destilar un ensamble de tres modelos en una sola instancia de RoBERTuito. El pipeline de preprocesado es parte del artefacto: normalizacion Unicode NFC, sustitucion de menciones y URLs por marcadores, conversion de emojis a texto en español, y preservacion de mayusculas y tildes (no se pasa a minusculas ni se eliminan diacriticos).

## Capacidades

- Clasificacion de texto en cuatro categorias con precedencia jerarquica: No Toxico, Lenguaje Ofensivo, Discurso de Odio y Amenazas/Violencia.
- Deteccion de discurso de odio dirigido a grupos protegidos, diferenciandolo del insulto interpersonal sin grupo de por medio.
- Deteccion de amenazas, incitacion y celebracion de daño fisico, tanto explicitas como implicitas.
- Discriminacion de groserias afectivas: en la sonda publicada, 17 de 20 expresiones como «que onda maje» se clasifican como No Toxico y 18 de 18 insultos reales se detectan.
- Probabilidades calibradas por temperatura, aptas para umbrales operativos y para priorizacion por riesgo.
- Manejo de texto informal de redes sociales: emojis convertidos a texto, menciones y URLs enmascaradas, jerga salvadorena.
- No soporta tool calling, function calling, generacion de texto ni razonamiento multi-paso: es exclusivamente un clasificador.
- Capacidad multilingue limitada al español; no se declaran otros idiomas.

## Casos de uso

- Moderacion de comentarios en comunidades y paginas de Facebook salvadorenas: el modelo clasifica cada publicacion en las cuatro categorias y devuelve probabilidades calibradas, lo que permite fijar umbrales distintos para ocultar automaticamente amenazas y para encolar en revision humana el discurso de odio.
- Triaje de reportes en plataformas de X: con 109 M parametros y contexto de 128 tokens, se puede ejecutar sobre lotes grandes de respuestas de un hilo en CPU o en una sola GPU consumer, priorizando los mensajes con mayor probabilidad de Amenazas/Violencia.
- Monitorizacion de discurso de odio en periodos electorales o crisis sociales: el modelo esta entrenado sobre hilos reales de politica, futbol y migracion, y distingue el ataque a un grupo protegido del insulto suelto, lo que reduce el ruido en paneles de seguimiento.
- Filtrado previo en pipelines de anotacion: al tener una tasa de falsos positivos del 8,9 % y un AUROC de 0,952, sirve para preetiquetar grandes volumenes de texto y reservar el esfuerzo humano para los casos ambiguos de Discurso de Odio, que es la clase con menor F1 (0,577).
- Investigacion academica sobre toxicidad en español centroamericano: el repositorio incluye el normalizador, la temperatura de calibracion y las particiones de evaluacion descritas, lo que facilita reproducir la comparacion con XLM-R Large y mBERT.
- Moderacion en foros de videojuegos, deportes o comunidades de fans donde abunda la jerga y el sarcasmo: la preservacion de mayusculas y tildes y la conversion de emojis a texto ayudan a no perder señal en mensajes cortos y ruidosos.
- Enrutado de contenido en herramientas de escucha social para marcas: se puede integrar como microservicio de clasificacion detras de un endpoint compatible con text-embeddings-inference y agregar los resultados por hilo o por cuenta.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente).

| Metrica | v3.6.0 | v3.4.0 (anterior) |
|---|---|---|
| F1-macro, test principal (n = 3.366) | 0,752 [0,728; 0,774] | 0,708 [0,683; 0,731] |
| F1-macro, bootstrap por hilo | [0,668; 0,772] | [0,599; 0,740] |
| Exactitud | 0,859 | 0,835 |
| F1 por clase (NT / OF / OD / AM) | 0,916 / 0,812 / 0,577 / 0,705 | 0,902 / 0,783 / 0,566 / 0,581 |
| Recall por clase (NT / OF / OD / AM) | 0,911 / 0,827 / 0,595 / 0,679 | 0,903 / 0,786 / 0,614 / 0,539 |
| Falsos positivos (No Toxico marcado toxico) | 0,089 | 0,097 |
| Toxicos no detectados | 0,141 | 0,177 |
| AUROC toxico vs. no toxico | 0,952 | 0,940 |
| ECE tras calibrar (sin calibrar) | 0,024 (0,071) | 0,043 |
| Brier multiclase tras calibrar (sin calibrar) | 0,215 (0,226) | no disponible |

La mejora frente a v3.4.0 es significativa: delta F1 de +0,044 con intervalo pareado por texto [+0,025; +0,064] y por hilo [+0,020; +0,090], McNemar p = 1,2e-6.

Comparacion con los otros modelos oficiales del proyecto sobre la misma prueba:

| Modelo | F1-macro | FPR | Delta F1 de RoBERTuito [IC 95 %] |
|---|---|---|---|
| RoBERTuito v3.6.0 (este) | 0,752 | 0,089 | no aplica |
| XLM-R Large HatEval (TheArbite/xlmr-large-hateval-hate-speech-sv) | 0,735 | 0,119 | +0,017 [-0,006; +0,040], no significativa |
| mBERT v2 (caeher/mbert-toxicidad-sv-v2) | 0,642 | 0,157 | +0,110 [+0,086; +0,134] |

Test oficial (n = 460, solo Etapa I): F1-macro 0,827 [0,791; 0,861], con 0,857 en X y 0,757 en Facebook.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB para los pesos (109 M parametros) mas activaciones; en la practica cabe holgadamente en cualquier GPU con 2 GB o mas.
- En fp16 el peso del modelo ronda los 0,22 GB, por lo que se puede ejecutar en GPU integradas o en CPU con latencias de decenas de milisegundos por lote pequeno.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; para despliegues de alto throughput, una A100 o H100 permite procesar lotes muy grandes, aunque el modelo esta sobredimensionado para esas tarjetas.
- Cabe en GPU consumer sin problema, incluidas tarjetas de gama baja y portatiles.
- Opciones de despliegue: transformers con PyTorch, text-embeddings-inference (el repo declara endpoints compatibles), y servidores de inferencia estandar para modelos de clasificacion. No se publican variantes GGUF, por lo que llama.cpp y Ollama no estan soportados de forma nativa sin conversion manual.
- Latencia y throughput estimados: no disponibles de forma oficial. Por tamano y contexto de 128 tokens, se espera una latencia por peticion en el orden de milisegundos en GPU y de decenas de milisegundos en CPU, pero son estimaciones, no mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1-macro (misma prueba) | FPR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RoBERTuito-Toxicidad-SV v3.6.0 | 109 M | 128 tokens (recomendado) | 0,752 | 0,089 | Apache 2.0 | Hugging Face, 40 descargas |
| XLM-R Large HatEval (TheArbite) | no disponible (XLM-R Large, ~560 M) | no disponible | 0,735 | 0,119 | no disponible | Hugging Face |
| mBERT v2 (caeher) | no disponible (mBERT, ~178 M) | no disponible | 0,642 | 0,157 | no disponible | Hugging Face |

RoBERTuito y XLM-R Large no difieren de forma significativa en F1-macro, pero RoBERTuito logra resultados equivalentes con cinco veces menos parametros y una tasa de falsos positivos claramente inferior. Frente a mBERT v2 la ventaja es amplia y significativa (+0,110 de F1). Como referencia externa de clasificacion de toxicidad en español, el modelo base `pysentimiento/robertuito-base-cased` y sus derivados de analisis de sentimiento son los parientes mas directos, aunque no se dispone de una comparacion publicada sobre esta misma prueba.

## Limitaciones y advertencias

- La clase Discurso de Odio es la mas debil: F1 de 0,577 y recall de 0,595, lo que implica que aproximadamente el 40 % de los casos reales de odio pueden pasar sin detectar.
- El modelo esta entrenado especificamente para el contexto salvadoreno; su rendimiento fuera de El Salvador o con variantes de español muy distintas no esta validado.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente; el model-index marca las metricas como no verificadas.
- El contexto de 128 tokens trunca publicaciones largas o hilos completos; para mensajes extensos hay que segmentar y agregar.
- Existe riesgo de sesgo derivado del etiquetado humano: la guia de anotacion y el consenso de anotadores condicionan que se considera ofensivo, y el modelo puede reproducir esos criterios, incluidos posibles sesgos hacia ciertos grupos o registros.
- La deteccion de groserias afectivas se valido con una sonda de solo 20 expresiones y 18 insultos, una muestra muy pequena para extraer conclusiones robustas.
- La calibracion depende de aplicar la temperatura T = 1,415 y el normalizador incluido; usar el modelo sin ese preprocesado degrada las probabilidades y probablemente la clasificacion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; para produccion conviene validar con datos propios y monitorizar falsos negativos de la clase Odio.
- El repositorio tiene muy poca traccion (40 descargas, 1 like) y una unica version publica ademas de la v3.4.0, por lo que no hay un historial amplio de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cs21004/robertuito-toxicidad-sv
- Modelo base: https://huggingface.co/pysentimiento/robertuito-base-cased
- Version anterior (etiqueta v3.4.0): https://huggingface.co/cs21004/robertuito-toxicidad-sv/tree/v3.4.0
- Comparativa XLM-R Large HatEval: https://huggingface.co/TheArbite/xlmr-large-hateval-hate-speech-sv
- Comparativa mBERT v2: https://huggingface.co/caeher/mbert-toxicidad-sv-v2
