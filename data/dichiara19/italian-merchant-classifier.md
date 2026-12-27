# dichiara19/italian-merchant-classifier

## Resumen

Italian merchant classifier es un modelo de clasificación de texto extremadamente pequeño (262.926 parámetros en 8 bits, unos 263 KB) publicado por el usuario de Hugging Face `dichiara19`. Su función es inferir, a partir del nombre de un comercio italiano, qué tipo de producto o servicio vende, con el objetivo de sugerir una categoría de gasto en aplicaciones de finanzas personales sin enviar datos a ningún servidor.

El modelo emplea un enfoque de bolsa de n-gramas con hashing (*hashed-ngram-bag*), sin arquitectura transformer ni GPU, y clasifica en 46 etiquetas (45 categorías de gasto más `unknown`). Su relevancia radica en que permite categorización de transacciones en el dispositivo con latencia inferior a 0,1 ms por nombre y un tamaño de archivo de 263 KB, lo que lo hace viable en aplicaciones móviles o entornos con recursos muy limitados.

Está entrenado con nombres de lugares de OpenStreetMap y se distribuye con licencia MIT, lo que facilita su integración comercial. La model card incluye evaluación sobre conjuntos retenidos de nombres italianos y sobre una región nunca vista en entrenamiento (Ticino, Suiza), además de curvas de umbral de confianza para decidir cuándo rellenar automáticamente una categoría y cuándo solo sugerirla.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Bolsa de n-gramas con hashing (*hashed-ngram-bag*), sin transformer |
| Parámetros totales | 262.926 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificación sobre el nombre completo del comercio; se evalúa con nombres truncados a 14 y 22 caracteres) |
| Tipos de cuantización | 8 bits (pesos del modelo) |
| Idiomas soportados | Italiano (`it`) |
| Licencia | MIT |
| Formato de pesos | Safetensors, con implementaciones en Python (NumPy) y TypeScript sin dependencias |
| Tamaño del repositorio | 0.0 GB (archivo de pesos de 263 KB) |
| Número de clases | 46 (45 categorías de gasto más `unknown`) |
| Pipeline | `text-classification` |

## Arquitectura y entrenamiento

El modelo no es un transformer ni una red neuronal profunda convencional: utiliza una representación de bolsa de n-gramas con hashing (*hashed-ngram-bag*), citada en la model card en relación con el artículo arXiv 1607.01759, técnica clásica de clasificación de texto rápida y ligera. Los 262.926 parámetros se almacenan en 8 bits, dando un archivo de aproximadamente 263 KB. Existen dos implementaciones, una en Python con NumPy y safetensors, y otra en TypeScript con cuatro ficheros sin dependencias que incluyen los pesos; según el autor, ambas producen las mismas probabilidades sobre 24.464 nombres comparados.

El entrenamiento utiliza nombres de lugares de OpenStreetMap etiquetados con la categoría del comercio. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se empleó ajuste por refuerzo o optimización directa de preferencias, por lo que esos datos se consideran no disponibles.

## Capacidades

- Clasificación de nombres de comercios italianos en 45 categorías de gasto más `unknown`: supermercados (`groceries`), restaurantes, bares, combustible, aparcamiento, transporte público, mantenimiento de vehículo, ropa, cuidado personal, peluquería, tabaco, farmacia, médico, mobiliario, ferretería y hogar, jardinería, electrónica, telecomunicaciones, energía, entre otras.
- Devuelve probabilidades calibradas que pueden usarse directamente para decidir entre rellenar automáticamente la categoría o presentar una lista de sugerencias.
- Devuelve las tres primeras opciones, útil para interfaces de usuario que muestran una lista corta.
- Ejecución en el dispositivo (*on-device*) sin GPU ni red.
- Inferencia muy rápida: menos de 0,1 ms por nombre en Python sobre un PC.
- Integración en TypeScript con ficheros sin dependencias, adecuada para aplicaciones cliente.
- Soporte de nombres manipulados como `SUMUP *NAME` con prefijos de pasarela de pago.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agentes ni visión o audio.

## Casos de uso

- Categorización automática de transacciones en aplicaciones de presupuesto personal: el modelo recibe el nombre del comercio extraído del extracto bancario y devuelve la categoría de gasto probable, aplicando un umbral de confianza de 0,8 para autorrellenar y mostrando las tres primeras opciones en caso contrario.
- Preprocesado de extractos bancarios en servidores de fintech: al procesar miles de movimientos diarios con una latencia inferior a 0,1 ms por nombre, permite etiquetar volumétricamente antes de la intervención del usuario.
- Aplicaciones móviles con requisito de privacidad: al ejecutarse en el dispositivo con 263 KB y sin GPU, la categorización de gastos puede hacerse íntegramente en el terminal sin enviar nombres de comercios a la nube.
- Limpieza y fusión de nombres de comercio que incluyen prefijos de pasarelas de pago (`SUMUP *NAME`): la evaluación del autor muestra un 59,7 % de acierto en primera opción con nombres de 22 caracteres con ese formato.
- Enriquecimiento de directorios locales de comercios: a partir de datos de OpenStreetMap o registros propios, el modelo puede asignar provisionalmente categorías de gasto a fichas sin etiquetar antes de una revisión manual.
- Familiarización de gastos en tarjetas corporativas o tarjetas de empleado: categorización de compras por tipo de establecimiento para informes de gastos, con aprobación humana cuando la confianza es baja.
- Sistemas embebidos o widgets de escritorio con muy pocos recursos: la combinación de modelo de 263 KB y latencia sub-milisegundo permite integrarlo en herramientas ligeras de seguimiento de gastos sin dependencias de Python pesadas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Conjunto de evaluación | Nombres | Accuracy 1.ª opción | Accuracy 3 primeras | Macro F1 |
|---|---:|---:|---:|---:|
| Lugares italianos excluidos del entrenamiento | 19.499 | 62,2 % | 78,3 % | 56,7 |
| … cuyas palabras no aparecen en entrenamiento | 16.884 | 68,7 % | 83,1 % | 63,0 |
| … cuyas palabras aparecen en entrenamiento, mayoritariamente con otra etiqueta | 2.615 | 20,3 % | 47,5 % | 15,7 |
| … truncados a 14 caracteres | 19.498 | 59,1 % | 75,4 % | 53,4 |
| … escritos como `SUMUP *NAME`, 22 caracteres | 19.498 | 59,7 % | 76,0 % | 54,1 |
| Ticino (Suiza), área nunca presente en entrenamiento | 4.930 | 57,6 % | 75,9 % | 47,7 |

Referencia del autor: responder siempre la etiqueta más frecuente (`restaurant`) acertaría el 15,6 % de las veces.

Calibración del umbral sobre nombres excluidos del entrenamiento:

| Probabilidad mínima aceptada | Nombres respondidos (%) | Acierto (%) |
|---:|---:|---:|
| 0,5 | 58,1 | 85,3 |
| 0,6 | 51,2 | 88,0 |
| 0,7 | 44,4 | 90,0 |
| 0,8 | 36,3 | 91,5 |
| 0,9 | 25,0 | 93,4 |
| 0,95 | 16,1 | 93,8 |

La model card también desglosa precisión y exhaustividad por etiqueta; destacan `pharmacy` (exhaustividad 81,1 %, precisión 92,0 %), `parking` (83,0 % y 82,7 %) y `doctor` (75,9 % y 70,8 %), frente a `nightlife` (43,9 % y 18,5 %) o `telecom` (30,0 % y 16,7 %).

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ocupa 263 KB de pesos en 8 bits y la inferencia se hace en CPU.
- GPU recomendadas: ninguna; funciona en cualquier CPU, desde un PC de escritorio hasta un dispositivo móvil.
- Cabe en cualquier GPU de consumo, aunque no es necesaria.
- Opciones de despliegue: uso directo en Python con `numpy`, `safetensors` y `huggingface_hub` para la descarga; integración en TypeScript copiando los cuatro ficheros de `source/src/domain` del repositorio.
- Latencia y throughput estimados: menos de 0,1 ms por nombre en Python sobre PC, según la model card.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los clasificadores de texto italianos de tipo transformer (por ejemplo, variantes de BERT italianas) tienen órdenes de magnitud más parámetros y requisitos de cómputo, pero no se ofrecen datos concretos de comparación en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| italian-merchant-classifier | 262.926 (8 bits) | No disponible | MIT | Hugging Face | 62,2 % accuracy 1.ª opción (conjunto retenido) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El acierto en primera opción sobre nombres retenidos es del 62,2 % y el macro F1 del 56,7 %, cifras que limitan el uso como clasificador autónomo sin umbral de confianza ni confirmación del usuario.
- Los nombres de comercio son ambiguos por naturaleza: el mismo nombre puede ser un bar en una localidad y un hotel en otra; la model card reconoce errores inevitables.
- Rendimiento degradado cuando las palabras del nombre aparecen en entrenamiento asociadas a otra etiqueta: solo un 20,3 % de acierto en primera opción en ese subconjunto.
- Rendimiento inferior en áreas geográficas no vistas: 57,6 % en Ticino (Suiza) frente a 62,2 % en lugares italianos retenidos.
- Clases con datos escasos muestran métricas muy bajas: `telecom` (10 nombres, 16,7 % de precisión), `nightlife` (18,5 % de precisión) o `garden` (26,9 % de precisión).
- El modelo no explica sus decisiones (es un clasificador estadístico de n-gramas con hashing), por lo que auditar errores individuales es difícil.
- Solo soporta italiano; no se ha evaluado en otros idiomas ni en nombres con caracteres no latinos.
- Licencia MIT: permite uso comercial, pero conviene revisar la procedencia de los datos de OpenStreetMap utilizados en el entrenamiento y cumplir con la atribución correspondiente a OSM (ODbL) si se redistribuyen datos derivados de la base geográfica.
- La confianza devuelta debe tratarse como orientativa; la model card recomienda usar el umbral de 0,8 para autorrellenar y dejar que la confirmación del usuario prevalezca siempre.
- Los resultados de benchmark son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dichiara19/italian-merchant-classifier
- Artículo citado en los tags (hashed n-gram bag / fastText): https://arxiv.org/abs/1607.01759
- OpenStreetMap (fuente de los nombres de lugares): https://www.openstreetmap.org
