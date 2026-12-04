# mvdelibas/tr-isletme-adi-tur-siniflandirici

## Resumen

El modelo `tr-isletme-adi-tur-siniflandirici` es un clasificador de texto en turco desarrollado por el usuario mvdelibas que predice el tipo de lugar (118 categorías posibles) a partir únicamente del nombre de un negocio o institución. Por ejemplo, "Yıldız Eczanesi" se clasifica como farmacia. Está entrenado sobre 162.390 pares únicos de nombre y tipo extraídos de OpenStreetMap en Turquía, y su propósito es servir como primera respuesta rápida en tareas de geocodificación, búsqueda de direcciones y limpieza de datos de puntos de interés (POI).

Técnicamente no es un modelo neuronal: se trata de un pipeline clásico de scikit-learn compuesto por una vectorización TF-IDF de n-gramas de caracteres (2 a 5, con `char_wb`, hasta 400.000 características) y una regresión logística con pesos de clase (C=4). El modelo solo mira el texto del nombre, no utiliza coordenadas ni contexto geográfico. Los pesos se serializan en formato joblib y el artefacto ocupa aproximadamente 0,1 GB en el repositorio (unos 400 MB en memoria al cargarlo).

Su relevancia es acotada pero práctica: ofrece una línea base rápida y ligera para enriquecer datos OSM, con una precisión de test del 71,4% y un macro F1 de 0,60 sobre 15.062 nombres, con una partición que mantiene juntas las sucursales de una misma cadena para no medir memorización. La licencia es ODbL 1.0, derivada de los datos de OpenStreetMap.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: TF-IDF de n-gramas de caracteres (2-5, `char_wb`) + regresión logística con pesos de clase (C=4) |
| Parametros totales | no disponible (modelo lineal; hasta 400.000 características TF-IDF) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de nombres cortos; no es un modelo generativo) |
| Tipos de cuantizacion | No aplica en el artefacto principal; la demo usa poda a las 20.000 características más influyentes y cuantización a int8 |
| Idiomas soportados | Turco (tr) |
| Licencia | ODbL 1.0 (atribución: © colaboradores de OpenStreetMap) |
| Formato de pesos | joblib (`poi_tur_siniflandirici.joblib`), guardado con scikit-learn 1.9.1 |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal clásico, no un transformer. La entrada de texto se normaliza (normalización Unicode NFC, conversión de "İ" a "i" y "I" a "ı", minúsculas y colapso de espacios) y se vectoriza con TF-IDF de n-gramas de caracteres de longitud 2 a 5 usando el analizador `char_wb`, limitado a 400.000 características. Sobre esa representación se entrena una regresión logística con pesos de clase (C=4), lo que compensa el desequilibrio entre las 118 categorías.

El conjunto de entrenamiento procede del dataset `mvdelibas/tr-osm-isletme-turu`, con 162.390 pares únicos de nombre y tipo. La partición de test (15.062 nombres) se construyó agrupando por las dos primeras palabras significativas del nombre, de modo que las sucursales de una misma cadena caen en el mismo split y no se mide memorización. No se emplearon técnicas de RLHF ni ajuste por preferencias; es un ajuste supervisado convencional. La innovación destacable es la propia disciplina del split y la poda del modelo para la demo web (20.000 características en int8, con precisión del 70,9% frente al 71,4% del modelo completo).

## Capacidades

- Clasificación de texto multietiqueta restringida a una sola etiqueta por nombre: asigna uno de 118 tipos de lugar a un nombre de negocio o institución en turco.
- Predicción basada exclusivamente en el texto del nombre; no usa ubicación, categorías previas ni metadatos.
- Devuelve probabilidades por clase, lo que permite consultar las cinco mejores predicciones cuando el nombre es ambiguo.
- Rendimiento alto en tipos cuyo nombre contiene la palabra de la categoría (F1 entre 0,93 y 0,99): mezquita, farmacia, notaría, óptica, bomberos, abogado, veterinario.
- Rendimiento bajo en tipos que el nombre no revela (F1 por debajo de 0,2): tienda de bricolaje, cafetería, tienda, menaje del hogar, asociación, discoteca.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al turco; no se ha evaluado en otros idiomas.

## Casos de uso

- Enriquecimiento de datos OpenStreetMap: dado un POI con nombre pero sin etiqueta de categoría, el modelo propone un tipo probable como primer paso antes de la revisión manual. Es adecuado por su bajo coste y su entrenamiento específico sobre OSM de Turquía.
- Geocodificación y búsqueda de direcciones: al recibir una consulta como "Yıldız Eczanesi", el clasificador restringe la búsqueda a la categoría farmacia y reduce el espacio de candidatos en el índice geográfico.
- Limpieza y normalización de bases de datos de puntos de interés: permite detectar etiquetas incoherentes (por ejemplo, un nombre de farmacia etiquetado como restaurante) y priorizar registros para revisión.
- Deduplicación y agrupación de registros: al asignar una categoría consistente, facilita agrupar entradas del mismo tipo y detectar duplicados entre fuentes.
- Análisis urbano y estudios de distribución comercial: clasificar grandes volúmenes de nombres permite estimar la composición de tipos de negocio por zona sin depender de etiquetas ya existentes.
- Preetiquetado en flujos de anotación humana: el modelo genera una categoría sugerida con sus cinco mejores candidatos, y el anotador solo confirma o corrige, acelerando la curación de datasets.
- Filtrado en pipelines de ingesta de datos: descartar o marcar registros con nombres que no encajan en ninguna categoría esperada antes de pasarlos a un sistema más costoso.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud (test, 15.062 nombres) | 71,4% |
| Macro F1 (test) | 0,60 |
| Exactitud de la demo podada (20.000 características, int8) | 70,9% |

No se han publicado resultados comparativos con otros modelos en la información disponible. Los datos de rendimiento por clase indican F1 entre 0,93 y 0,99 en categorías con la palabra clave en el nombre (mezquita, farmacia, notaría, óptica, bomberos, abogado, veterinario) y por debajo de 0,2 en categorías sin señal textual (tienda de bricolaje, cafetería, tienda, menaje del hogar, asociación, discoteca).

## Requisitos de hardware

- Inferencia en CPU: el modelo es un pipeline lineal de scikit-learn; no requiere GPU y funciona en cualquier CPU moderna.
- Memoria RAM: aproximadamente 400 MB al cargar el artefacto completo en memoria; la demo podada a 20.000 características e int8 reduce sustancialmente ese consumo.
- GPU recomendadas: no aplica; no se beneficia de aceleración por GPU en su forma actual.
- Cabe en cualquier equipo de consumo, incluidos portátiles básicos.
- Opciones de despliegue: carga directa con `joblib` y scikit-learn 1.9.1; servicio HTTP ligero (FastAPI, Flask); exportación a ONNX no documentada en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo (vectorización TF-IDF y regresión logística) se espera baja latencia por consulta, pero no se han publicado cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, alternativas habituales para esta tarea serían clasificadores basados en transformers multilingües (por ejemplo, XLM-R o BERT turco) o modelos de embeddings con cabecera de clasificación, pero no se han publicado comparaciones directas con este modelo en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tr-isletme-adi-tur-siniflandirici | no disponible (lineal) | no aplica | ODbL 1.0 | Hugging Face |
| Alternativas transformer | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cobertura de OSM varía entre ciudades: las grandes urbes y las zonas turísticas están sobrerrepresentadas, lo que puede sesgar las predicciones hacia esas categorías.
- Las etiquetas de entrenamiento provienen de contribuciones de voluntarios de OSM y pueden contener errores; el modelo hereda esos sesgos.
- Nombres ambiguos o que pertenecen a varias categorías (por ejemplo, un apellido) no tienen una única respuesta correcta; conviene revisar las cinco mejores predicciones.
- El modelo solo usa el texto del nombre: no aprovecha ubicación, idioma del entorno ni metadatos, lo que limita su precisión en categorías sin señal textual.
- La licencia ODbL 1.0 impone obligaciones de atribución (© colaboradores de OpenStreetMap) y condiciones de compartición derivada; conviene revisar su compatibilidad con el uso comercial previsto.
- Dependencia de una versión concreta de scikit-learn (1.9.1) y de la función de normalización `norm` definida en `__main__`; es necesario reproducirla exactamente al cargar el modelo.
- No es un modelo generativo: no admite instrucciones en lenguaje natural, tool calling ni razonamiento multi-paso.
- Solo se ha evaluado en turco; su uso con nombres en otros idiomas no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mvdelibas/tr-isletme-adi-tur-siniflandirici
- Dataset de entrenamiento: https://huggingface.co/datasets/mvdelibas/tr-osm-isletme-turu
- Demo interactiva: https://huggingface.co/spaces/mvdelibas/isletme-adi-tur-demo
- OpenStreetMap: https://www.openstreetmap.org
- Licencia ODbL 1.0: https://opendatacommons.org/licenses/odbl/1-0/
