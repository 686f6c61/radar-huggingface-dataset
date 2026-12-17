# moteml/spend

## Resumen

MoteML label-spend 0.3.0 es un modelo de clasificación de texto en inglés desarrollado por MoteML, especializado en categorizar líneas de compra y gasto (spend classification) en 25 categorías estándar de procurement y finanzas. Se construye sobre el modelo base sentence-transformers/all-MiniLM-L12-v2 (33 millones de parámetros) y se distribuye en formato ONNX con un tamaño de repositorio de 40 MB, lo que permite ejecutarlo en CPU de portátil con latencias de aproximadamente 3,5 ms por línea en modo batch.

El modelo resuelve un problema concreto de software financiero y de cuentas a pagar: ordenar automáticamente descripciones de compras (como "BRG BALL 6204-2RS 20X47X14" o "HP LASERJET TONER CARTRIDGE BLACK") en categorías de gasto, devolviendo una puntuación de confianza y una marca de revisión humana para los casos dudosos. Es relevante porque ofrece una alternativa local, sin coste por línea ni claves de API, con licencia Apache 2.0, orientada a pipelines de análisis de gasto que no quieren enviar datos de compras a servicios externos.

El modelo declara una precisión del 89,6 % en la categoría exacta (de 25) sobre 1.618 líneas reales de compras del estado de California, y del 76,4 % en líneas de estilo empresarial de industrias no vistas durante el entrenamiento, con un mecanismo de umbral (`review_below`) que deriva a revisión humana las predicciones de baja confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de sentence-transformers/all-MiniLM-L12-v2, con cabeza de clasificación de 25 categorías |
| Parametros totales | 33 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribución en ONNX; el modelo base está etiquetado como cuantizado) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tamano del repositorio | 40 MB (0.0 GB reportado por Hugging Face) |
| Libreria | onnx |
| Pipeline | text-classification |
| Modelo base | sentence-transformers/all-MiniLM-L12-v2 |

## Arquitectura y entrenamiento

El modelo parte de sentence-transformers/all-MiniLM-L12-v2, un transformer encoder de 12 capas y 33 millones de parámetros diseñado para generar embeddings de frases, y le añade una cabeza de clasificación de texto con 25 categorías de gasto. La distribución se realiza en formato ONNX, lo que permite ejecución en CPU sin dependencias de GPU y con tiempos medidos de unos 11 ms por línea en modo individual y unos 4 ms por línea en batch (3,5 ms por línea en las pruebas comparativas declaradas).

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset de entrenamiento, ni si se emplearon técnicas de RLHF o DPO. La model card indica que el modelo se evaluó sobre líneas de compras del estado de California, líneas de contratos federales y líneas de estilo empresarial generadas por distintos modelos de lenguaje para industrias no vistas durante el entrenamiento, lo que sugiere un conjunto de entrenamiento basado en datos reales de procurement público. El modelo incorpora un mecanismo de umbral de confianza (`review_below`) que permite ajustar el equilibrio entre automatización y revisión humana.

## Capacidades

- Clasificación de texto en inglés en 25 categorías de gasto (spend classification) para líneas de compra y facturas.
- Devuelve una puntuación de confianza por predicción y una marca de revisión humana (`flagged for review`) cuando la confianza cae por debajo del umbral configurable `review_below`.
- Ejecución local en CPU con latencias de milisegundos, sin claves de API ni coste por línea.
- Procesamiento por lotes de ficheros CSV mediante la interfaz de línea de comandos de `moteml` (`moteml label spend purchases.csv --column description --out labeled.csv`).
- Integración mediante la librería `moteml` (`moteml.load("label-spend")` y `model.predict([...])`).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo: es un clasificador discriminativo, no un modelo generativo.
- Capacidad de generalización limitada a industrias no vistas, con precisión declarada del 76,4 % en líneas de estilo empresarial de sectores no presentes en el entrenamiento.

## Casos de uso

- Clasificación automática de líneas de compra en software de cuentas a pagar: el modelo recibe la descripción de cada línea (por ejemplo, "HP LASERJET TONER CARTRIDGE BLACK") y la asigna a una de las 25 categorías de gasto con una confianza asociada, lo que permite automatizar el etiquetado de facturas y pedidos sin intervención manual en los casos de alta confianza.
- Análisis de gasto (spend analysis) en finanzas: al procesar ficheros CSV completos con la CLI de `moteml`, el modelo categoriza miles de líneas de compra en milisegundos, lo que facilita informes de gasto por categoría sin enviar datos sensibles a servicios externos.
- Enrutamiento de facturas a revisión humana: el umbral `review_below` permite derivar a un revisor las líneas de baja confianza (por ejemplo, "MISC" o "PO 77812 LINE 3", con confianzas de 0,12 y 0,27), de modo que el equipo de cuentas a pagar solo revisa los casos dudosos y la precisión entre las líneas no revisadas alcanza el 98,7 % en las pruebas declaradas.
- Integración en pipelines de procurement para administraciones públicas: el modelo se evaluó sobre líneas de compras del estado de California y contratos federales, con precisiones del 89,6 % y 89,8 % respectivamente, lo que lo hace adecuado para entornos de contratación pública que necesitan categorizar compras con trazabilidad local.
- Clasificación de compras en industrias no vistas: con una precisión del 76,4 % en líneas de estilo empresarial de sectores no presentes en el entrenamiento, el modelo sirve como primera pasada en empresas de sectores nuevos, siempre que se combine con el mecanismo de revisión humana para las predicciones de baja confianza.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en CPU de portátil con 40 MB de pesos y sin claves de API, el modelo permite que los datos de compras permanezcan en la máquina del cliente, lo que encaja en entornos con restricciones de soberanía de datos.
- Prototipado rápido de clasificadores de gasto: la interfaz de `moteml` y la distribución ONNX permiten integrar el modelo en notebooks o scripts de análisis en pocas líneas de código, sin infraestructura de GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card:

| Test | Lineas | Precision global | Etiquetadas sin revision | Correctas entre las no revisadas |
|---|---|---|---|---|
| Lineas de estilo empresarial, industrias no vistas (media de 4 ficheros) | 1.917 | 76,4 % | 43,2 % | 95,1 % |
| Lineas reales de compras del estado de California | 1.618 | 89,6 % | 59,1 % | 98,7 % |
| Lineas reales de contratos federales, etiquetas limpias | 1.649 | 89,8 % | 57,6 % | 99,4 % |
| Lineas federales revisadas una a una | 266 | 81,2 % | 48,9 % | 96,2 % |

Desglose por generador de las líneas de estilo empresarial:

| Generado por | Lineas | Precision global | Etiquetadas sin revision | Correctas entre las no revisadas | Lineas basura marcadas |
|---|---|---|---|---|---|
| ChatGPT | 510 | 70,6 % | 26,3 % | 98,5 % | 97,5 % de 40 |
| DeepSeek | 491 | 81,5 % | 54,4 % | 95,5 % | 100,0 % de 16 |
| Gemini | 510 | 77,5 % | 44,9 % | 92,6 % | 100,0 % de 40 |
| Grok | 406 | 76,1 % | 47,3 % | 93,8 % | 100,0 % de 24 |

Comparativa con alternativas gratuitas (mismas líneas, misma máquina, solo CPU, medida el 2026-12-04):

| Modelo | Tamano | Criterio de puntuacion | Estilo empresarial | California | Federal | ms por linea |
|---|---|---|---|---|---|---|
| label-spend 0.3.0 | 40 MB, 33M parametros | categoria exacta de 25 | 76,4 % | 89,6 % | 89,8 % | 3,5 |
| label-spend 0.3.0 | 40 MB, 33M parametros | tolerante, 14 grupos amplios | 91,0 % | 94,6 % | 94,8 % | 3,5 |
| spendcoder-distilroberta | 82M parametros | tolerante, 14 grupos amplios | 57,0 % | 60,4 % | 57,4 % | 10,6 |
| GLiNER2.5-small, sin entrenamiento | 74M parametros | categoria exacta de 25 | 37,3 % | 29,5 % | 34,4 % | 59,4 |
| GLiNER2.5-Decide, sin entrenamiento | 340M parametros | categoria exacta de 25 | 53,7 % | 48,8 % | 48,1 % | 189,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU de portátil. No se han publicado requisitos específicos de GPU.
- Cabe en consumer GPU: sí, aunque no es necesario; el modelo de 40 MB puede cargarse en cualquier dispositivo.
- Opciones de despliegue: librería `moteml` (`pip install moteml`), formato ONNX ejecutable con runtime ONNX en CPU, e interfaz de línea de comandos `moteml label spend` para ficheros CSV. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es generativo.
- Latencia y throughput estimados: aproximadamente 11 ms por línea en modo individual y 4 ms por línea en batch según la model card; 3,5 ms por línea en las pruebas comparativas declaradas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (categoria exacta de 25, lineas California) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| label-spend 0.3.0 | 33M | no disponible | 89,6 % | Apache 2.0 | ONNX en Hugging Face, libreria moteml |
| spendcoder-distilroberta | 82M | no disponible | 60,4 % (criterio tolerante de 14 grupos) | no disponible | no disponible |
| GLiNER2.5-small, sin entrenamiento | 74M | no disponible | 29,5 % | no disponible | no disponible |
| GLiNER2.5-Decide, sin entrenamiento | 340M | no disponible | 48,8 % | no disponible | no disponible |

Nota: spendcoder-distilroberta tiene 14 grupos amplios propios, por lo que se puntuó con un criterio tolerante; bajo ese mismo criterio, label-spend 0.3.0 obtiene un 94,6 % en líneas de California. GLiNER2.5 se usó tal cual, sin entrenamiento, con los 25 nombres de categoría.

## Limitaciones y advertencias

- Solo soporta inglés; las descripciones de compra en otros idiomas no están cubiertas.
- La precisión en industrias no vistas durante el entrenamiento cae al 76,4 %, y solo el 43,2 % de las líneas se etiquetan sin revisión en ese escenario, por lo que en sectores nuevos es imprescindible mantener el flujo de revisión humana.
- Las líneas basura o sin información útil (como "MISC" o "PO 77812 LINE 3") reciben predicciones de baja confianza (0,12 y 0,27 en los ejemplos de la model card) y se marcan para revisión; no deben interpretarse como clasificaciones fiables.
- El umbral `review_below` por defecto (0,4214) puede ajustarse; subirlo reduce errores a costa de más trabajo manual, y bajarlo reduce la revisión a costa de más errores. No se han publicado curvas completas de calibración en la información disponible.
- No se han publicado detalles sobre sesgos conocidos, composición del dataset de entrenamiento ni riesgos de alucinación específicos; al ser un clasificador discriminativo, el riesgo de alucinación se manifiesta como etiquetas incorrectas en lugar de texto inventado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base sentence-transformers/all-MiniLM-L12-v2 tiene su propia licencia que debe verificarse antes de redistribuir.
- No se ha publicado información sobre la longitud máxima de contexto soportada; las descripciones de compra muy largas podrían truncarse.
- El modelo tiene 43 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica una adopción muy limitada y poca validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/spend
- Dataset de benchmark: https://huggingface.co/datasets/moteml/label-spend-bench
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2
