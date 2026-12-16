# Daemons-Q/qsh-telecom-5g-nidd-federated-ckks

## Resumen

`qsh-telecom-5g-nidd-federated-ckks` es un clasificador tabular de intrusiones para redes 5G, publicado por el autor Daemons-Q como parte del proyecto QSMPC-QKD-QHE-AI-Hybrid. No es un modelo de lenguaje: es una regresion logistica multinomial de 333 parametros (matriz 9x36 mas vector de sesgo de 9) que clasifica flujos de red en 9 clases (Benign, UDPFlood, HTTPFlood, SlowrateDoS, TCPConnectScan, SYNScan, UDPScan, SYNFlood, ICMPFlood) a partir de 36 caracteristicas de flujo estandarizadas y recortadas.

Su interes no reside en el tamano, sino en el procedimiento: se entrena de forma federada con FedAvg entre las dos estaciones base del corpus 5G-NIDD, sin agregar los flujos en un unico sitio, usando mascaras por pares acordadas mediante X25519 como esquema de agregacion segura. El modelo se distribuye en formato ONNX y esta pensado para ejecutarse bajo cifrado homomorfico CKKS y en el navegador con onnxruntime-web, dentro de una demostracion de orquestacion quantum-safe.

El modelo alcanza un macro F1 de 0,9708 en el conjunto de evaluacion y una exactitud de 0,9861, pero el propio autor documenta que no supera a los modelos entrenados por separado en cada estacion (0,9847 y 0,9587) ni al entrenamiento con todos los flujos agregados (0,9739). Su valor es, por tanto, de demostracion de privacidad y de integracion con cifrado post-cuantico, no de rendimiento maximo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica multinomial (modelo lineal) |
| Parametros totales | 333 (matriz 9x36 mas sesgo de 9) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion tabular; 36 caracteristicas de entrada) |
| Tipos de cuantizacion | No disponible (formato ONNX; se evalua bajo CKKS) |
| Idiomas soportados | No disponible (modelo tabular, no textual) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |
| Pipeline | tabular-classification |
| Tamano del repositorio | 0,0 GB |
| Entrada | 36 caracteristicas de flujo estandarizadas y recortadas |
| Salida | 9 clases de trafico de red |

## Arquitectura y entrenamiento

El modelo es una regresion logistica multinomial con 36 entradas, 9 salidas y 333 parametros en total. No hay capas ocultas ni mecanismos de atencion: la prediccion es una transformacion lineal seguida de softmax sobre las 36 caracteristicas de flujo. Las caracteristicas se estandarizan y se recortan antes de la inferencia, y el modelo se exporta a ONNX para su ejecucion en onnxruntime-web y bajo CKKS.

El entrenamiento se realizo con FedAvg sobre el corpus 5G-NIDD, repartido entre las dos estaciones base que lo componen, sin centralizar los flujos. La agregacion de los mensajes de cada ronda se protege con mascaras por pares acordadas mediante X25519. Segun la model card, se ejecutaron 40 rondas con 20 iteraciones locales por ronda, 270 mensajes enmascarados, un valor de L2 de 1e-06 y una temperatura de 0,9313. El entrenamiento se hizo con las etiquetas del dataset y sin destilacion de un profesor.

El dataset 5G-NIDD contiene 1.215.890 flujos reales de red con 113 columnas y 9 clases. El cargador elimina filas duplicadas con etiquetas contradictorias (281.529 filas del mismo flujo etiquetadas de forma distinta en cada estacion base), dejando 934.361 filas, de las cuales 196.208 son Benign. Tambien descarta 67 de las 113 columnas por motivos documentados: etiquetas, identificadores de fila, huellas de host (direcciones, MAC, puertos), columnas redundantes respecto a `Dur`, la columna `IdleTime` (que aporta 22 puntos de exactitud porque identifica la sesion de captura) y 39 columnas constantes. Las 36 caracteristicas finales proceden de las columnas restantes. El dataset se distribuye bajo CC-BY-4.0.

## Capacidades

- Clasificacion de trafico de red en 9 clases: Benign, UDPFlood, HTTPFlood, SlowrateDoS, TCPConnectScan, SYNScan, UDPScan, SYNFlood e ICMPFlood.
- Inferencia sobre vectores tabulares de 36 caracteristicas estandarizadas y recortadas.
- Ejecucion en navegador mediante onnxruntime-web.
- Evaluacion bajo cifrado homomorfico CKKS, con reproduccion de la suma enmascarada de la ultima ronda.
- Entrenamiento federado con agregacion segura (FedAvg con mascaras por pares acordadas por X25519).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling, soporte de agentes ni capacidades multilingues.

## Casos de uso

- Deteccion de intrusiones en redes 5G en el borde: el modelo clasifica flujos de red en tiempo real con 36 caracteristicas y un coste computacional minimo (333 parametros), adecuado para ejecutarse en equipos de estacion base o gateways con recursos limitados.
- Evaluacion de privacidad federada entre operadores: dos estaciones base pueden entrenar conjuntamente un detector sin compartir sus flujos, usando FedAvg con mascaras por pares; es el escenario para el que se diseno el modelo.
- Clasificacion bajo cifrado homomorfico: el modelo puede evaluarse sobre datos cifrados con CKKS, de modo que el operador que realiza la inferencia no ve los flujos en claro; util en entornos con requisitos regulatorios de confidencialidad.
- Inferencia en el navegador para analisis de trafico en cliente: al distribuirse en ONNX y ejecutarse con onnxruntime-web, permite clasificar flujos capturados en el propio navegador sin enviar los datos a un servidor.
- Demostracion de orquestacion quantum-safe: forma parte del proyecto QSMPC-QKD-QHE-AI-Hybrid, que combina MPC, QKD y cifrado homomorfico; sirve como pieza de referencia en pruebas de concepto de seguridad post-cuantica.
- Filtrado previo en pipelines de seguridad: por su bajo coste, puede actuar como primera capa de cribado que descarta trafico benigno antes de pasar los flujos sospechosos a modelos mas costosos.
- Analisis de conjuntos de datos 5G-NIDD: permite reproducir la comparativa pre-registrada entre federacion, entrenamiento por estacion y agregacion centralizada sobre el mismo conjunto de filas y la misma metrica.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| union_accuracy | 0,986078 |
| union_macro_f1 | 0,971630 |
| flamby_macro_f1 | 0,970821 |
| pooled_flamby_macro_f1 | 0,973941 |
| station_1_alone_flamby_macro_f1 | 0,984722 |
| station_2_alone_flamby_macro_f1 | 0,958705 |
| station_1_macro_f1 | 0,959339 |
| station_2_macro_f1 | 0,982303 |
| ece_station_1 | 0,004095 |
| ece_station_2 | 0,004994 |
| n_eval | 233.591 |
| rounds | 40 |
| local_iterations | 20 |
| masked_messages | 270 |
| l2 | 1e-06 |
| temperature | 0,931252 |
| student_params | 333 |

La metrica objetivo es el macro F1 medio de las dos estaciones base sobre 9 clases de ataque (metrica de FLamby). Segun la model card, no existe una cifra publicada en la literatura para esta particion: no se encontro ninguna federacion revisada por pares de 5G-NIDD por estacion base a fecha de 2026-11-26. La comparativa es la pre-registrada por el autor sobre las mismas filas y con la misma metrica: el modelo propio de la estacion 1 obtiene 0,985, la agregacion de todos los flujos en un solo sitio obtiene 0,974 y el modelo propio de la estacion 2 obtiene 0,959. El modelo federado (0,971) queda por debajo de la estacion 1 y del entrenamiento agregado, y por encima de la estacion 2.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; con 333 parametros el modelo ocupa unos pocos kilobytes.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU, en un navegador con onnxruntime-web o en un entorno con CKKS.
- Cabe en cualquier GPU de consumo, y tambien en microcontroladores o dispositivos de borde.
- Opciones de despliegue: ONNX Runtime, onnxruntime-web, y evaluacion bajo CKKS en el marco del proyecto QSMPC-QKD-QHE-AI-Hybrid.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 (FLamby) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qsh-telecom-5g-nidd-federated-ckks | 333 | No aplica (36 caracteristicas) | 0,9708 | CC-BY-4.0 | ONNX, Hugging Face |
| Modelo de la estacion 1 (referencia del autor) | No disponible | No aplica | 0,9847 | No disponible | No disponible |
| Modelo de la estacion 2 (referencia del autor) | No disponible | No aplica | 0,9587 | No disponible | No disponible |
| Estudiante lineal con agregacion centralizada | No disponible | No aplica | 0,9739 | No disponible | No disponible |

No se han encontrado en la informacion proporcionada otros modelos federados de deteccion de intrusiones 5G-NIDD comparables.

## Limitaciones y advertencias

- El modelo federado no supera al modelo entrenado solo en la estacion 1 (0,9847) ni al entrenamiento con todos los flujos agregados (0,9739); su ventaja es de privacidad, no de rendimiento.
- Es un modelo lineal: no captura interacciones no lineales entre caracteristicas, lo que limita su techo de rendimiento frente a modelos mas complejos.
- Depende de un preprocesado especifico (36 caracteristicas estandarizadas y recortadas, con 67 columnas del dataset descartadas); usar el modelo con caracteristicas distintas invalida los resultados.
- El dataset original contiene 281.529 filas duplicadas con etiquetas contradictorias entre estaciones base; el modelo no las lee, pero cualquier reentrenamiento debe aplicar el mismo filtro.
- La columna `IdleTime` aporta 22 puntos de exactitud porque identifica la sesion de captura; se descarta deliberadamente para evitar fuga de informacion. Un uso que la incluya daria resultados no comparables.
- El modelo no procesa texto ni imagenes; no dispone de capacidades de razonamiento, generacion ni tool calling.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario citar el dataset 5G-NIDD (Siriwardhana et al., IEEE Data Descriptions, doi:10.1109/IEEEDATA.2025.3592888) y el repositorio del proyecto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el modelo no ha sido validado por terceros.
- La evaluacion bajo CKKS y la reproduccion de la suma enmascarada dependen de la copia de pesos del sitio del proyecto, no del repositorio de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/Daemons-Q/qsh-telecom-5g-nidd-federated-ckks
- Repositorio del proyecto: https://github.com/Quantum-Daemons/QSMPC-QKD-QHE-AI-Hybrid
- Dataset 5G-NIDD (Fairdata): https://doi.org/10.23729/e80ac9df-d9fb-47e7-8d0d-01384a415361
- Articulo del dataset: https://doi.org/10.1109/IEEEDATA.2025.3592888
- Referencia arXiv citada en las etiquetas: arxiv:2212.01298
