# gmstechmaster/aurdio-ai-models

## Resumen

Aurdio AI models es una colección de clasificadores de intenciones en formato ONNX int8 pensados para ejecutarse íntegramente en dispositivos Android. Los publica el usuario gmstechmaster bajo el paraguas del reproductor de música Aurdio, y su función es reconocer peticiones cortas del tipo "more bass" o "save this as Car" para activar acciones de la aplicación sin enviar datos a ningún servidor. Se construyen mediante ajuste fino supervisado de dos modelos de embeddings de la familia E5 de intfloat: `intfloat/e5-small-v2` para la variante Lite (solo inglés) y `intfloat/multilingual-e5-large` para las variantes Smart, con un vocabulario reducido específico por grupo lingüístico.

La relevancia práctica del proyecto radica en su enfoque de privacidad y despliegue en el borde: en lugar de un LLM generativo, emplea encoders tipo transformer para clasificación cerrada de intenciones, lo que reduce drásticamente el coste computacional y permite inferencia local en un móvil. El repositorio se organiza en nueve carpetas regionales (`lite`, `west_europe`, `north_europe`, `east_europe`, `east_asia`, `se_asia`, `india`, `middle_east`, `africa`), cada una con su modelo ONNX cuantizado a int8, sus etiquetas y su vocabulario, más un fichero `SHA256SUMS` con las sumas de verificación. La información pública disponible es escasa: no se detallan hiperparámetros de entrenamiento, métricas ni tamaño exacto de cada submodelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer basado en E5 (fine-tuned de `intfloat/e5-small-v2` y `intfloat/multilingual-e5-large`) |
| Parametros totales | No disponible (el repo pesa 2,9 GB en total, repartido entre 9 submodelos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no especificada en la model card) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Lite: inglés. Smart: por grupo (west_europe: en, de, fr, es, it, nl, pt, ca, gl, af; north_europe: en, sv, da, no, fi, et, lv, lt; east_europe: en, pl, cs, sk, hu, ro, hr, sl, sr, bg, ru, uk, el; east_asia: en, ja, ko, zh; se_asia: en, th, vi, id, ms, fil, km, lo, my; india: en, hi, ta, te, bn, gu, kn, ml, mr, or, pa, as, ne, si, ur; middle_east: en, ar, fa, he, tr, az, hy, ka, kk, uz; africa: en, sw, ha, yo, zu, am) |
| Licencia | MIT |
| Formato de pesos | ONNX (int8), con vocabulario y etiquetas por carpeta |

## Arquitectura y entrenamiento

Los modelos son adaptaciones de los encoders E5 de intfloat, que originalmente están entrenados para generar embeddings de frases con recuperación contrastiva. En este proyecto se reutilizan como backbone y se ajustan para una tarea de clasificación de intenciones cortas orientadas al reproductor Aurdio. La variante Lite deriva de `intfloat/e5-small-v2`, mientras que las variantes Smart parten de `intfloat/multilingual-e5-large` y aplican una reducción de vocabulario por grupo lingüístico, lo que permite mantener el modelo compacto en cada región sin perder cobertura idiomática. Los pesos se exportan a ONNX y se cuantizan a int8 para su ejecución en Android.

No se ha publicado información sobre el conjunto de datos de entrenamiento, el número de ejemplos, la composición del dataset, si hubo técnicas de alineación como RLHF o DPO, ni hiperparámetros concretos. Tampoco se documentan innovaciones técnicas adicionales más allá de la cuantización int8 y la reducción de vocabulario por grupo. Es razonable inferir que el entrenamiento consistió en ajuste fino supervisado sobre pares de petición corta y etiqueta de intención, pero este extremo no está confirmado en la información disponible.

## Capacidades

- Clasificación de intenciones cortas en inglés y en múltiples idiomas según la carpeta regional seleccionada.
- Reconocimiento de peticiones habituales en un reproductor de música: ajustes de sonido ("more bass"), gestión de listas o ajustes ("save this as Car"), y similares.
- Ejecución completamente local en el dispositivo Android, sin envío de datos a servidores.
- Cobertura multilingüe amplia mediante paquetes regionales (Europa occidental, norte, este, Asia oriental, sudeste asiático, India, Oriente Medio y África).
- Despliegue ligero en formato ONNX int8, adecuado para entornos con recursos limitados.
- No se ha documentado soporte de tool calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.

## Casos de uso

- Control por voz o texto de un reproductor de música en Android: el modelo clasifica peticiones cortas como "more bass" o "save this as Car" y dispara la acción correspondiente en la app, funcionando sin conexión y sin enviar la petición a ningún servidor.
- Privacidad por diseño en aplicaciones de consumo: al ejecutarse íntegramente en el dispositivo, encaja en productos donde el usuario no quiere que sus comandos salgan del teléfono, como reproductores, asistentes domésticos o apps de accesibilidad.
- Aplicaciones multilingües regionalizadas: el paquete `west_europe` cubre diez idiomas (en, de, fr, es, it, nl, pt, ca, gl, af) con un único modelo int8, útil para apps que se distribuyen en varios países europeos sin multiplicar el tamaño de la app.
- Integración en apps Android con recursos limitados: el formato ONNX int8 y el vocabulario reducido por grupo permiten embeber el modelo en el APK y ejecutarlo en CPU sin GPU ni aceleradores dedicados.
- Clasificación de comandos en asistentes de dispositivos de bajo consumo: el mismo enfoque sirve para reconocer intenciones cerradas en wearables, altavoces o sistemas empotrados donde no cabe un LLM generativo.
- Filtrado y enrutado previo en pipelines de voz: el modelo puede actuar como primera etapa que decide si una transcripción corresponde a una intención conocida antes de invocar un componente más costoso, reduciendo el consumo energético.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 2,9 GB, pero cada submodelo int8 es sustancialmente menor y está pensado para ejecutarse en un teléfono Android.
- Al derivar de `e5-small-v2` (variante Lite) y `e5-large` (variante Smart), el modelo Lite es apto para dispositivos de gama baja y media; la variante Smart requiere más memoria, aunque la cuantización int8 reduce el consumo.
- No se especifican cifras de VRAM ni de RAM necesaria por submodelo en la información disponible.
- Despliegue previsto mediante runtime ONNX en Android; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo de clasificación.
- No se han publicado datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aurdio AI models (Lite) | No disponible (base `e5-small-v2`) | No disponible | Clasificación de intenciones en inglés | MIT | Hugging Face, ONNX int8 |
| Aurdio AI models (Smart) | No disponible (base `multilingual-e5-large`) | No disponible | Clasificación de intenciones multilingüe por región | MIT | Hugging Face, ONNX int8 |
| `intfloat/e5-small-v2` | ~33 M | 512 tokens (según documentación pública del modelo base) | Embeddings de frases | MIT | Hugging Face |
| `intfloat/multilingual-e5-large` | ~560 M | 512 tokens (según documentación pública del modelo base) | Embeddings multilingües | MIT | Hugging Face |

No se dispone de comparativas de rendimiento publicadas frente a otros clasificadores de intenciones para apps Android.

## Limitaciones y advertencias

- El alcance es muy restringido: está entrenado para peticiones cortas relacionadas con el reproductor Aurdio, no como asistente general ni como modelo de generación.
- No hay métricas publicadas de precisión, cobertura ni evaluación por idioma, por lo que el rendimiento real en cada región es desconocido.
- La reducción de vocabulario por grupo lingüístico puede degradar la calidad en idiomas con menor representación dentro de cada paquete.
- Riesgo de alucinación no aplica en sentido estricto al ser un clasificador, pero sí existe riesgo de clasificación errónea cuando la petición está fuera de las intenciones cubiertas o es ambigua.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación externa o uso contrastado.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones de los modelos base (`intfloat/e5-small-v2` y `intfloat/multilingual-e5-large`), también MIT según la model card.
- No se detalla la longitud máxima de entrada admitida ni el comportamiento ante textos largos o fuera de dominio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gmstechmaster/aurdio-ai-models
- Modelo base Lite: https://huggingface.co/intfloat/e5-small-v2
- Modelo base Smart: https://huggingface.co/intfloat/multilingual-e5-large
