# icitech/posta-kodu-mini

## Resumen

Posta-kodu-mini es un modelo de clasificación de texto en turco desarrollado por icitech, concebido como un reranker cross-encoder de tipo BERT para el análisis de direcciones postales y la resolución de códigos postales en Turquía. No es un modelo generativo: se integra en un sistema de dos etapas donde una capa basada en reglas genera hasta 10 candidatos a partir de la lista oficial de códigos postales de PTT y de datos de calles de OpenStreetMap, y el modelo puntúa la compatibilidad entre la dirección libre y cada candidato para seleccionar el más adecuado.

El modelo parte de `ytu-ce-cosmos/turkish-mini-bert-uncased` y se distribuye en dos variantes: `mini` (11,6 millones de parámetros, 45 MB) y `tiny` (4,6 millones de parámetros, 18 MB). Su relevancia reside en que resuelve un problema práctico de normalización de direcciones sin memorizar códigos postales: al apoyarse en la lista PTT externa, las actualizaciones de códigos no requieren reentrenar el modelo. Está pensado para ejecución en CPU con latencias de milisegundos, lo que lo hace apto para entornos de producción ligeros.

La licencia es "other" con uso interno corporativo (repositorio privado), lo que condiciona su adopción fuera de la organización. El modelo se publicó en diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni interacciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder BERT (base: ytu-ce-cosmos/turkish-mini-bert-uncased) |
| Parametros totales | 11,6 M (variante mini); 4,6 M (variante tiny) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona un futuro ONNX, sin cuantizaciones publicadas) |
| Idiomas soportados | turco (tr) |
| Licencia | other (uso interno corporativo, repositorio privado) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en BERT en miniatura, afinado sobre el checkpoint turco `ytu-ce-cosmos/turkish-mini-bert-uncased`. Recibe pares de dirección y candidato y produce una puntuación de compatibilidad; el sistema selecciona el candidato mejor puntuado, pero solo entre aquellos que quedan a menos de 2 puntos del mejor candidato según la etapa de reglas, de modo que la región geográfica la determina el componente determinista y el modelo solo desempata dentro de ese conjunto restringido.

El entrenamiento se realizó en una GPU T4 de Google Colab durante 2 épocas con tasa de aprendizaje 1e-4 y función de pérdida listwise cross-entropy. El conjunto de entrenamiento ronda las 317 000 filas, compuestas por direcciones sintéticas generadas a partir de los datos de PTT y por la mitad reservada para entrenamiento de direcciones reales, con los números de portal enmascarados. La innovación principal no está en la arquitectura sino en el diseño híbrido: el modelo no memoriza códigos postales y la lista PTT puede actualizarse sin reentrenar.

## Capacidades

- Análisis de direcciones postales en turco libre: extrae provincia, distrito, barrio, calle, número de portal, piso y código postal.
- Resolución de códigos postales con puntuación de confianza entre 0 y 1.
- Reranking de candidatos generados por reglas a partir de datos PTT y OpenStreetMap.
- Tolerancia a errores ortográficos en la etapa de reglas (hasta 10 candidatos por dirección).
- Funcionamiento en CPU con latencias de milisegundos.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso; es un clasificador de texto especializado.
- Capacidad multilingüe limitada al turco.

## Casos de uso

- Normalización de direcciones en comercio electrónico: antes de generar una etiqueta de envío, el modelo valida y completa la dirección introducida por el cliente, extrayendo provincia, distrito y código postal con una puntuación de confianza que permite derivar a revisión manual los casos dudosos.
- Enriquecimiento de bases de datos de clientes: procesar en lote direcciones históricas mal formateadas para segmentarlas por provincia y distrito, aprovechando el rendimiento en CPU (unos 11 ms por dirección en la etapa de reglas más unos pocos milisegundos de modelo).
- Validación en formularios web: integrar el sistema en el frontend o backend para detectar direcciones incompletas o incoherentes en el momento de la introducción y sugerir la corrección con los candidatos mostrados al usuario.
- Logística y reparto de última milla: asignar códigos postales correctos a pedidos para enrutar paquetes a la delegación adecuada, con la ventaja de que la actualización de la lista PTT no exige reentrenar el modelo.
- Geolocalización aproximada de registros: combinar la salida del modelo con las coordenadas de OpenStreetMap para situar direcciones en un mapa cuando no se dispone de geocodificación directa.
- Sistemas de atención al cliente: interpretar direcciones dictadas en lenguaje natural por teléfono o chat y devolver los componentes estructurados con nivel de confianza para confirmar con el usuario.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 2 882 direcciones reales no vistas en entrenamiento (81 provincias, la mitad de Estambul). La métrica es el porcentaje de acierto del código postal en la primera predicción.

| Método / modelo | Tamaño | Turquía completa (provincia desconocida) | Provincia correcta | Estambul* | Ankara* | Izmir* |
|---|---|---|---|---|---|---|
| Solo reglas | – | 80,2 % | 93,7 % | 88,5 % | 89,6 % | 87,9 % |
| mini | 45 MB | 85,8 % | 96,0 % | 91,2 % | 92,6 % | 89,4 % |
| tiny | 18 MB | 85,2 % | 95,5 % | 90,1 % | 93,0 % | 89,4 % |

\* Con la provincia proporcionada de antemano.

El autor indica además que la respuesta correcta entra en los 10 primeros candidatos de la etapa de reglas en el 88,1 % de los casos, lo que constituye el techo alcanzable del sistema. En velocidad, la etapa de reglas tarda unos 11 ms por dirección en CPU y la etapa de modelo unos pocos milisegundos.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para la variante mini (45 MB de pesos) y aún menor para tiny (18 MB); funciona sin GPU.
- GPU recomendadas: ninguna imprescindible; el autor entrenó en una T4 de Google Colab y la inferencia se ejecuta en CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: transformers con PyTorch; el autor planea una versión ONNX para ejecución offline en Flutter y Go.
- Latencia: aproximadamente 11 ms por dirección en la etapa de reglas más unos pocos milisegundos en la etapa de modelo, todo en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| posta-kodu-mini (mini) | Cross-encoder BERT | 11,6 M | no disponible | Resolución de códigos postales en turco | other (uso interno) | Hugging Face, repo privado |
| posta-kodu-mini (tiny) | Cross-encoder BERT | 4,6 M | no disponible | Resolución de códigos postales en turco | other (uso interno) | Hugging Face, repo privado |
| ytu-ce-cosmos/turkish-mini-bert-uncased | Encoder BERT | no disponible | no disponible | Modelo base turco | no disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables de resolución de códigos postales en turco en la documentación proporcionada.

## Limitaciones y advertencias

- El rendimiento cae cuando la dirección no incluye el nombre del barrio, hasta alrededor del 75 % en algunas provincias.
- Algunas aldeas figuran como "Mahallesi" en OpenStreetMap y como "KÖYÜ" en PTT, lo que puede provocar fallos de coincidencia de calles.
- Si no se indica la provincia, barrios con el mismo nombre en ciudades distintas pueden confundirse.
- El modelo no memoriza códigos postales: depende de la lista PTT y de los datos OSM, cuya calidad y actualización condicionan el resultado.
- Cuando la puntuación de confianza es baja, el autor recomienda mostrar los candidatos y dejar la decisión final al usuario.
- Licencia "other" con uso interno corporativo (repositorio privado): el uso comercial externo requiere contacto con el autor.
- Los datos de calles están bajo ODbL (OpenStreetMap) y los códigos postales provienen de la lista oficial de PTT, con las obligaciones de atribución correspondientes.
- No es un modelo generativo ni conversacional; no admite tool calling ni razonamiento multi-paso.
- No se han publicado datos sobre sesgos ni sobre comportamiento fuera del dominio de direcciones turcas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/icitech/posta-kodu-mini
- Modelo base: https://huggingface.co/ytu-ce-cosmos/turkish-mini-bert-uncased
- OpenStreetMap (datos de calles, ODbL): https://www.openstreetmap.org
- PTT (lista oficial de códigos postales): https://www.ptt.gov.tr
