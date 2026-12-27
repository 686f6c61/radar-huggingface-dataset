# gmstechmaster/aurdio-ai-models

## Resumen
Aurdio AI models es un conjunto de clasificadores de intenciones de texto derivados por ajuste fino de la familia E5 de intfloat (e5-small-v2, e5-large-v2 y multilingual-e5-large). Los publica el usuario gmstechmaster en el repositorio gmstechmaster/aurdio-ai-models con el propósito de alimentar «Ask Aurdio», la función de peticiones en lenguaje natural del reproductor de música Aurdio para Android. El modelo reconoce peticiones cortas del tipo «more bass» o «save this as Car» y está pensado para ejecutarse íntegramente en el teléfono, sin enviar las peticiones a ningún servidor.

El repositorio (7,0 GB, con fecha de creación 2026-12-24 y última actualización 2026-12-26) se organiza en diez carpetas: una variante lite en inglés, una smart en inglés y ocho variantes smart multilingües por regiones (Europa Occidental, Europa del Norte, Europa del Este, Asia Oriental, Sudeste Asiático, India, Oriente Medio y África). Cada carpeta contiene un modelo ONNX cuantizado a int8, sus etiquetas y su vocabulario, junto con un fichero SHA256SUMS de sumas de comprobación.

La relevancia de la publicación es acotada: no es un modelo generativo, sino una librería de clasificación de intenciones bajo una licencia de uso restringido (aurdio-app-only), por lo que su interés técnico resida en la estrategia de reducir el vocabulario por grupo de idiomas para miniaturizar un encoder multilingüe de 560 millones de parámetros hasta hacerlo viable en inferencia local móvil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (E5: family e5-small-v2 / e5-large-v2 / multilingual-e5-large) exportado a ONNX |
| Parametros totales | no disponible (repo de 7,0 GB en int8; tres modelos base distintos) |
| Parametros activos | no se aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (unico formato ofrecido) |
| Idiomas soportados | Variantes por carpeta: lite y smart_en (en); west_europe (en, de, fr, es, it, nl, pt, ca, gl, af); north_europe (en, sv, da, no, fi, et, lv, lt); east_europe (en, pl, cs, sk, hu, ro, hr, sl, sr, bg, ru, uk, el); east_asia (en, ja, ko, zh); se_asia (en, th, vi, id, ms, fil, km, lo, my); india (en, hi, ta, te, bn, gu, kn, ml, mr, or, pa, as, ne, si, ur); middle_east (en, ar, fa, he, tr, az, hy, ka, kk, uz); africa (en, sw, ha, yo, zu, am) |
| Licencia | aurdio-app-only (etiqueta license: other); uso exclusivamente dentro de la app Aurdio, otro uso requiere permiso escrito previo; los modelos base E5 originales eran MIT |
| Formato de pesos | ONNX int8, con etiquetas y vocabulario por carpeta y SHA256SUMS |

## Arquitectura y entrenamiento
Cada variante es un clasificador de intenciones obtenido por ajuste fino de un encoder de la familia E5: la variante lite parte de intfloat/e5-small-v2, la smart en inglés de intfloat/e5-large-v2 y los ocho grupos de idiomas de intfloat/multilingual-e5-large, presumiblemente aplicando una capa de clasificación sobre las representaciones del encoder. El material publicado no detalla número de capas, dimensión oculta, cabezas de atención ni la cabeza de clasificación final.

En cuanto al entrenamiento, la informacion disponible solo indica que hay ajuste fino sobre los modelos E5; no se publican tamaños de dataset, número de tokens, composición de las muestras ni procedimientos de RLHF o DPO. La innovación técnica declarada es operativa: una reducción de vocabulario por grupo de idiomas aplicada al modelo multilingüe, lo que diminuye el tamaño de la matriz de embeddings y permite generar artefactos ONNX int8 adecuados para ejecución en el dispositivo. El objetivo declarado de privacidad es que las peticiones no salgan del teléfono.

## Capacidades
- Clasificación de intenciones sobre peticiones cortas de control de un reproductor de música (por ejemplo, ajustes de ecualización o guardar configuraciones).
- Reconocimiento de comandos textuales muy breves («more bass», «save this as Car»), no de instrucciones largas.
- Cobertura multilingüe mediante variantes regionales separadas: hasta 9 idiomas en Europa Occidental, 14 en Europa del Este, 20 en la India y 8 en Oriente Medio, siempre con inglés incluido.
- Ejecución local en Android mediante ONNX, sin llamadas a servidor.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: el modelo es un clasificador, no un generador.
- No se documentan modos especiales (thinking, audio, multimodalidad).

## Casos de uso
- Clasificación de órdenes musicales en la app Aurdio: el modelo asigna una etiqueta a frases cortas como «realza los graves» o «guarda esta configuración como Coche», y el reproductor actúa en consecuencia; es la aplicación para la que fue entrenado y la única permitida por su licencia.
- Procesamiento en el dispositivo con privacidad: al ejecutarse sobre ONNX int8 en el teléfono, ninguna consulta del usuario sale del terminal, lo que encaja con escenarios de control por voz o texto sin infraestructura de servidor.
- Cobertura internacional de la app: la disponibilidad de variantes regionales permite ofrecer la misma función de comandos en lenguas europeas, asiáticas, indias, de Oriente Medio y africanas seleccionadas, reduciendo el tamaño de cada paquete frente a un único modelo multilingüe completo.
- Enrutado ligero de comandos en interfaces táctiles: dentro de Aurdio, la variante lite (int8 de e5-small) sirve para identificar intenciones simples en dispositivos de gama baja con poca memoria disponible.
- Base de experimentación para desarrolladores de apps de música: estudiar cómo un encoder E5 con vocabulario reducido rinde en clasificación de frases cortas, siempre tramitando permiso escrito por la licencia.
- Integración en un pipeline móvil con verificación de integridad: el repositorio incluye SHA256SUMS, útil para comprobar que los artefactos ONNX, etiquetas y vocabularios desplegados en la app son los esperados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de manera exacta por variante; el repo completo pesa 7,0 GB. Los modelos están cuantizados a int8 y el autor indica que se ejecutan íntegramente en teléfonos Android.
- GPU recomendadas: no se publican recomendaciones; el despliegue objetivo es CPU/NPU móvil con ejecución ONNX, no GPU de servidor.
- Cabe en GPU de consumo: no es necesario para el caso de uso, pero los artefactos int8 podrían ejecutarse en CPU; no hay datos sobre compatibilidad con aceleración GPU.
- Opciones de despliegue: runtime ONNX (ONNX Runtime Mobile) en Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un clasificador de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Aurdio AI models (gmstechmaster) | Clasificador de intenciones ONNX int8 sobre E5 | no disponible | no disponible | no disponible | aurdio-app-only (uso restringido) | Hugging Face, repo de 7,0 GB |
| intfloat/e5-small-v2 | Encoder de embeddings | ~118 M | no disponible en la informacion | no disponible | MIT | Abierto en Hugging Face |
| intfloat/e5-large-v2 | Encoder de embeddings | ~335 M | no disponible en la informacion | no disponible | MIT | Abierto en Hugging Face |
| intfloat/multilingual-e5-large | Encoder de embeddings multilingüe | ~560 M | no disponible en la informacion | no disponible | MIT | Abierto en Hugging Face |

## Limitaciones y advertencias
- Licencia restrictiva: la licencia aurdio-app-only impide cualquier uso fuera de la app Aurdio sin permiso escrito previo, incluido el uso comercial o la redistribución; la nota MIT de los modelos base no levanta esta restricción sobre los artefactos derivados.
- Ámbito funcional muy limitado: es un clasificador de intenciones, no un modelo general; no genera texto ni razona, y docenas de otras tareas no tienen soporte.
- Sin datos de evaluación: no hay benchmarks, métricas de precisión, cobertura de etiquetas ni matriz de confusión, de modo que el rendimiento real no puede verificarse.
- Alucinación: no se haya documentado expresamente, pero al ser un clasificador debe esperarse asignación errónea de etiquetas ante frases fuera de dominio o ambiguas; conviene añadir umbrales de confianza en la app.
- Idiomas: cada variante solo cubre la lista de lenguas de su carpeta; conviene validar el reparto exacto por nivel de calidad, que no se detalla; el inglés est presente en todas las variantes.
- Riesgo de sobreajuste a las expresiones de ejemplo («more bass», «save this as Car»): no hay información sobre datasets de entrenamiento ni sobre la variedad de frases usadas.
- Privacidad: el modelo no está pensado para enviar datos fuera del dispositivo, pero conviene verificar que la app integradora cumpla esa promesa; el repo no incluye información sobre el pipeline de voz a texto previo.
- Tamaño y vocabularios reducidos: el autor indica una reducción de vocabulario por grupo de idiomas, lo que puede degradar la cobertura de palabras raras o dialectos.
- Madurez: el repositorio es muy nuevo (creado el 24 de diciembre de 2026, sin descargas ni «likes» registrados) y no tiene pipeline declarado, por lo que su soporte futuro es incierto.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/gmstechmaster/aurdio-ai-models
- intfloat/e5-small-v2: https://huggingface.co/intfloat/e5-small-v2
- intfloat/e5-large-v2: https://huggingface.co/intfloat/e5-large-v2
- intfloat/multilingual-e5-large: https://huggingface.co/intfloat/multilingual-e5-large
