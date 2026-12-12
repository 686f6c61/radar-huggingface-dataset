# dmytroyolkin/searchashouses-matcher

## Resumen

SearchAsHouses matcher es un codificador de frases multilingue (sentence encoder) desarrollado por dmytroyolkin como parte de SearchAsHouses, un proyecto estudiantil de MLOps del programa Howest MCT. Su funcion es acercar en el espacio de embeddings un anuncio de producto (en neerlandes, frances o ingles) y la alerta de Safety Gate de la Union Europea correspondiente al mismo producto, de modo que un oficial de cumplimiento humano pueda revisar los posibles emparejamientos.

El modelo parte de `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` y se ha afinado con unas 12.000 alertas de Safety Gate (diciembre de 2023 a noviembre de 2026) y con anuncios generados a partir de las mismas, usando negativos duros extraidos del dataset Amazon Berkeley Objects. Es un modelo BERT de tipo MiniLM con 117,6 millones de parametros y una ventana de 128 tokens, disenado especificamente para recuperacion semantica (retrieval) y no para generacion.

Su relevancia practica radica en que mejora de forma clara la recuperacion en neerlandes y frances frente a una linea base BM25 (87,7 % y 85,4 % de recall@10 frente a 70,8 % y 68,0 %), manteniendo un rendimiento competitivo en ingles. Es un componente de un pipeline de seguridad de producto, no un clasificador autonomo, y su uso previsto es exclusivamente la revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (MiniLM-L12), sentence encoder con mean pooling |
| Parametros totales | 117.653.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizacion estandar de sentence-transformers) |
| Idiomas soportados | en, nl, fr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de 12 capas basado en MiniLM (heredero de `paraphrase-multilingual-MiniLM-L12-v2`, revision `e8f8c21`). La salida se obtiene mediante mean pooling sobre los tokens y se normaliza para usar similitud coseno. Durante el afinado solo se entrenaron las 4 capas superiores de las 12 totales, con 1 epoch, batches de 32, secuencias de 128 tokens y la funcion de perdida `MultipleNegativesRankingLoss`.

Los datos de entrenamiento son aproximadamente 12.000 alertas de Safety Gate (de diciembre de 2023 a noviembre de 2026). Cada ejemplo se construye con un ancla consistente en una vista tipo anuncio de la alerta (titulo o descripcion de vendedor; las vistas en neerlandes y frances se generan con traduccion automatica mediante Helsinki-NLP opus-mt), un positivo que es el texto de la alerta y un negativo duro tomado de un anuncio de Amazon Berkeley Objects que comparte palabras raras pero no la marca. El bundle corresponde a la version 7, commit `1a28308`, con versiones de datos `safetygate_alerts 1` y `abo_listings 1`.

## Capacidades

- Generacion de embeddings de frases multilingues (en, nl, fr) para similitud semantica y recuperacion.
- Emparejamiento entre anuncios de producto y alertas de seguridad de producto de la UE.
- Recuperacion de vecinos mas cercanos en indices de producto interno (FAISS) con similitud coseno.
- Manejo de vocabulario propio de productos de consumo: marcas, modelos, materiales y descripciones de juguetes, articulos infantiles y similares.
- Capacidad de umbralizacion para generar senales de posible coincidencia (verdict threshold de 0,576).
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso; es exclusivamente un encoder.

## Casos de uso

- Revision de cumplimiento en marketplaces: el modelo indexa las alertas de Safety Gate en FAISS y compara cada anuncio nuevo; los que superan el umbral de 0,576 se envian a un oficial humano para verificacion.
- Moderacion asistida de listados en neerlandes y frances: al mejorar el recall@10 en estos idiomas (87,7 % y 85,4 %) frente a BM25, resulta adecuado para mercados belgas y de la UE con contenido no angloparlante.
- Deteccion de productos retirados o peligrosos: permite cruzar catalogos historicos con alertas recientes y priorizar la revision manual de los candidatos mas probables.
- Enriquecimiento de pipelines de catalogo: generar embeddings de anuncios para busquedas semanticas internas o para agrupar productos similares antes de aplicar reglas de negocio.
- Filtrado previo en sistemas de alerta temprana: con 1,0 falsos positivos por cada 1.000 anuncios normales, es viable como primera etapa de un embudo de revision sin saturar al equipo humano.
- Investigacion y docencia en MLOps: sirve como ejemplo reproducible de pipeline de retrieval con negativos duros, evaluacion por idioma y umbral de decision calibrado.

## Benchmarks y rendimiento

Los datos de evaluacion provienen de la model card. El conjunto de test son alertas de los ultimos 30 dias (no vistas en entrenamiento), presentadas como vistas de anuncio en ingles, neerlandes y frances, mas 2.000 anuncios normales. `recall@10` indica que la alerta correcta esta entre las 10 mas cercanas.

| Consultas de test | recall@10 matcher | recall@10 BM25 |
|---|---|---|
| Todas las vistas (EN/NL/FR) | 90,2 % | 84,6 % |
| Vistas en ingles | 92,5 % | 93,7 % |
| Vistas en neerlandes | 87,7 % | 70,8 % |
| Vistas en frances | 85,4 % | 68,0 % |

- Precision en el umbral de veredicto: 88,9 %.
- Falsos positivos por cada 1.000 anuncios normales: 1,0.
- Brecha entre idiomas (mejor menos peor recall@10): 5,1 puntos.
- Sobre 50 anuncios escritos a mano en neerlandes y frances, la alerta correcta aparecio en el top 10 en todos los casos, pero solo el 76 % alcanzo el umbral de veredicto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (117,6 M de parametros); menos de 0,3 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso CPU son viables para lotes pequenos.
- Cabe holgadamente en GPU consumer (GTX 1650, RTX 3050 en adelante) y en entornos sin GPU.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (el modelo incluye la etiqueta `text-embeddings-inference` y `endpoints_compatible`), integracion con FAISS para el indice de alertas, y servidores de embeddings compatibles con la API de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un MiniLM de 12 capas y 128 tokens, se espera un throughput alto en GPU y aceptable en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| dmytroyolkin/searchashouses-matcher | 117,6 M | 128 tokens | en, nl, fr | apache-2.0 | Afinado para emparejar anuncios con alertas de Safety Gate; recall@10 global 90,2 % |
| sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | ~118 M | 128 tokens | multilingue (50+) | apache-2.0 | Modelo base; recuperacion generica, sin ajuste a seguridad de producto |
| BM25 (linea base lexica) | no aplica | no aplica | depende del analizador | no aplica | recall@10 global 84,6 %; mucho peor en nl/fr (70,8 % / 68,0 %) |
| Otros sentence encoders multilingues (p. ej. familia LaBSE o E5) | no disponible | no disponible | multilingue | variable | No evaluados en la model card; comparacion no disponible |

## Limitaciones y advertencias

- Uso previsto exclusivamente para revision humana: una similitud alta significa "este anuncio se parece al producto de esa alerta", nunca "este producto es peligroso". No debe usarse para retirar anuncios de forma automatica.
- Entrenado sobre textos de alerta y vistas generadas; los textos reales de vendedores obtienen puntuaciones mas bajas (solo el 76 % de 50 anuncios manuales alcanzo el umbral de veredicto).
- Las vistas en neerlandes y frances son traducciones automaticas de las alertas en ingles, lo que puede introducir artefactos y sesgos de traduccion.
- Los productos sin marca, modelo o redaccion distintiva son dificiles de distinguir entre si.
- Ventana de contexto de solo 128 tokens: descripciones largas se truncan.
- Cobertura limitada a tres idiomas (en, nl, fr); no se evalua el rendimiento en otras lenguas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la recuperacion; la tasa reportada es de 1,0 falsos positivos por cada 1.000 anuncios normales.
- Licencia Apache 2.0 para el modelo, pero los datos subyacentes incluyen alertas de Safety Gate (© Union Europea, publicadas bajo CC0 1.0) y ABO (CC BY 4.0); las fotos y marcas pertenecen a sus titulares. SearchAsHouses no esta afiliado ni respaldado por la Comision Europea.
- Proyecto estudiantil: no hay garantias de mantenimiento ni de soporte en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dmytroyolkin/searchashouses-matcher
- Repositorio del proyecto: https://github.com/DmytroYolkin/SearchAsHouses
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Safety Gate (Comision Europea): https://ec.europa.eu/safety-gate-alerts/
- Dataset Safety Gate en data.europa.eu: https://data.europa.eu/data/datasets/rapex-rapid-alert-system-non-food
- Amazon Berkeley Objects: https://amazon-berkeley-objects.s3.amazonaws.com/index.html
- Paper ABO (Collins et al., CVPR 2022): https://arxiv.org/abs/2111.07423
