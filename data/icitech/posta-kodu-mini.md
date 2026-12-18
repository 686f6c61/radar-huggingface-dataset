# icitech/posta-kodu-mini

## Resumen

`icitech/posta-kodu-mini` es un modelo de tipo cross-encoder basado en BERT, desarrollado por icitech, especializado en el análisis de direcciones postales turcas y la resolución de códigos postales. Se apoya en el modelo base `ytu-ce-cosmos/turkish-mini-bert-uncased` y funciona como reranker dentro de un sistema de dos etapas: un generador de candidatos basado en reglas (que consulta la lista oficial de códigos postales de PTT y datos de calles de OpenStreetMap) y el propio modelo, que puntúa cada candidato para seleccionar el mejor.

El sistema extrae componentes detallados de una dirección en texto libre (provincia, distrito, barrio, calle, número de portal, número de piso, código postal y una puntuación de confianza entre 0 y 1). Su relevancia radica en que no memoriza códigos postales: cuando la lista de PTT se actualiza, los nuevos códigos pueden utilizarse sin reentrenar el modelo, lo que simplifica el mantenimiento en producción.

El repositorio incluye dos variantes del modelo (`mini` con 11,6 M de parámetros y 45 MB, y `tiny` con 4,6 M de parámetros y 18 MB), una exportación a ONNX con cuantización int8 (11,8 MB), un servicio REST en FastAPI con imagen Docker preconstruida y ejemplos de cliente en Python, Go, C# y Flutter/Dart.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder BERT (basado en `ytu-ce-cosmos/turkish-mini-bert-uncased`) |
| Parametros totales | 11,6 M (`mini`); 4,6 M (`tiny`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el servicio rechaza direcciones de más de 1000 caracteres con error 422) |
| Tipos de cuantizacion | fp32 (46 MB en ONNX) e int8 (11,8 MB en ONNX) |
| Idiomas soportados | Turco (`tr`); la model card declara también `en` en metadatos |
| Licencia | `other` (licencia personalizada; consultar términos del repositorio) |
| Formato de pesos | safetensors, ONNX (`model.onnx`, `model_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en BERT que recibe pares de texto (dirección de entrada y candidato generado por reglas) y produce una puntuación de afinidad. Forma parte de un pipeline de dos etapas: primero, `adres.py` escanea la lista de códigos postales de PTT y los datos de calles de OpenStreetMap (229 mil calles de 81 provincias) y genera como máximo 10 candidatos tolerando erratas; después, `model.py` puntúa cada candidato y selecciona el mejor, restringiéndose a aquellos que estén a menos de 2 puntos del candidato con mayor puntuación de reglas (las reglas fijan el área geográfica).

El modelo base es `ytu-ce-cosmos/turkish-mini-bert-uncased`, un BERT mini entrenado para turco. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es la separación entre el conocimiento geográfico (en datos externos actualizables) y el modelo de puntuación, que evita el reentrenamiento ante cambios en la lista de códigos postales.

## Capacidades

- Análisis de direcciones en texto libre en turco: extrae provincia (il), distrito (ilçe), barrio (mahalle), calle, número de portal, número de piso y código postal.
- Generación de puntuación de confianza (0-1) para cada resolución.
- Tolerancia a erratas en la entrada gracias a la etapa de reglas con generación de candidatos.
- Funcionamiento como reranker de candidatos (cross-encoder) restringido al área geográfica fijada por las reglas.
- Devolución de hasta 3 candidatos alternativos (provincia, distrito, barrio, código postal).
- Aceptación opcional de la provincia como parámetro para mejorar la precisión.
- Actualización de códigos postales sin reentrenamiento (los datos de PTT se cargan desde CSV).
- Despliegue como servicio REST (FastAPI) con endpoint `POST /v1/parse` y `GET /health`.
- Clientes de ejemplo en Python, Go, C# y Flutter/Dart.
- No dispone de capacidades de generación de texto, razonamiento general, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Normalización de direcciones en formularios de comercio electrónico: el sistema convierte direcciones escritas libremente por el usuario (con erratas y abreviaturas) en campos estructurados y un código postal, usando el reranker para desambiguar entre candidatos de PTT y OpenStreetMap.
- Enrutamiento logístico y cálculo de zonas de reparto: a partir de la dirección de entrega se obtiene el código postal y el barrio, que alimentan la asignación de rutas y la validación de cobertura.
- Validación de direcciones en altas de clientes: el servicio REST puede integrarse en el backend para verificar que la dirección existe y devolver la confianza de la resolución, marcando para revisión manual las que tengan confianza baja.
- Enriquecimiento de bases de datos existentes: procesar por lotes direcciones históricas almacenadas como texto libre y completar los campos de provincia, distrito y código postal mediante llamadas al endpoint `POST /v1/parse`.
- Aplicaciones móviles en Flutter: el ejemplo en Dart permite consumir el servicio desde una app móvil para autocompletar direcciones durante el registro de usuarios.
- Servicios de atención al cliente: parsear direcciones mencionadas en conversaciones o tickets para recuperar el código postal y dirigir la incidencia al centro logístico correspondiente.
- Integración en pipelines de otras plataformas: los clientes de ejemplo en Go y C# permiten incorporar la resolución de direcciones en servicios escritos en esos lenguajes sin dependencias de Python en el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo fue probado sobre 2.882 casos (el texto se corta en "2,882 re"), pero no se proporcionan métricas completas ni comparativas.

## Requisitos de hardware

- VRAM estimada: muy baja. El modelo `mini` ocupa 45 MB en fp32 y el `tiny` 18 MB; la versión ONNX int8 ocupa 11,8 MB. Cabe en cualquier GPU consumer y también puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier modelo consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en todas, y también en CPU y dispositivos con recursos limitados.
- Opciones de despliegue: servicio REST con FastAPI y uvicorn (`MODEL=mini uvicorn servis:app --port 8000`), imagen Docker preconstruida (`docker run -p 8000:8000 icobani/posta-kodu:mini`), inferencia directa con PyTorch (`torch` + `transformers`) o con ONNX Runtime (`onnxruntime` + `transformers`, sin necesidad de torch).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos en la información proporcionada. Como referencia estructural:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `icitech/posta-kodu-mini` | 11,6 M (`mini`) / 4,6 M (`tiny`) | No disponible | Reranker de direcciones turcas y códigos postales | `other` | Hugging Face, Docker, ONNX |
| `ytu-ce-cosmos/turkish-mini-bert-uncased` | No disponible | No disponible | Modelo base BERT turco | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Ámbito geográfico restringido a Turquía: el sistema depende de la lista de códigos postales de PTT y de los datos de calles de OpenStreetMap de las 81 provincias turcas; no es aplicable a otros países.
- Dependencia de la etapa de reglas: el modelo solo elige entre los candidatos generados por `adres.py` (máximo 10) y dentro de los 2 puntos del mejor candidato de reglas; si las reglas no generan el candidato correcto, el modelo no puede recuperarlo.
- Riesgo de resolución incorrecta en direcciones ambiguas o incompletas: la puntuación de confianza (0-1) debe usarse para filtrar o marcar casos dudosos en producción.
- Límite de longitud: el servicio rechaza direcciones de más de 1000 caracteres con error 422, así como provincias desconocidas o direcciones vacías.
- Licencia `other`: es necesario revisar los términos concretos del repositorio antes de un uso comercial.
- Idiomas: el modelo está orientado al turco; aunque los metadatos declaran `en`, no hay información sobre su rendimiento en inglés.
- Sesgos conocidos: no disponibles en la información proporcionada.
- No es un modelo generativo: no puede redactar respuestas, razonar ni ejecutar herramientas; su única función es puntuar candidatos de dirección.

## Enlaces

- Hugging Face: https://huggingface.co/icitech/posta-kodu-mini
- Modelo base: https://huggingface.co/ytu-ce-cosmos/turkish-mini-bert-uncased
- Imagen Docker: `icobani/posta-kodu:mini` (referenciada en la model card)
- Datos de PTT y OpenStreetMap: incluidos en el repositorio (`veri/ptt_posta_kodlari_2026-09-30.csv`, `veri/osm_sokaklar.csv`)
