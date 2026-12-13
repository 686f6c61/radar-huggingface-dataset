# altslate/indic-gliner-base

## Resumen

indic-gliner-base es un modelo de reconocimiento de entidades nombradas (NER) en modo zero-shot desarrollado por altslate, pensado específicamente para lenguas de la India, texto hinglish (hindi escrito en alfabeto latino) e inglés. Sigue la arquitectura GLiNER, que combina un codificador tipo transformer con una cabeza de clasificación de spans guiada por las etiquetas de entidad que se le pasan en lenguaje natural, de modo que no hace falta reentrenar para reconocer tipos nuevos. Consta de 318 millones de parámetros y se construye sobre el codificador multilingüe jhu-clsp/mmBERT-base.

El problema que aborda es concreto: los modelos GLiNER multilingües genéricos segmentan mal las palabras en escrituras índicas (rompen en las marcas vocálicas) y rinden muy por debajo de lo esperado en hindi, bengalí, tamil y demás lenguas del subcontinente. Este modelo incorpora el segmentador de palabras índico de GLiNER (basado en indic-nlp-library) para que las palabras se mantengan enteras por defecto, y se entrena sobre texto web abierto y mensajes sintéticos etiquetados por un modelo con licencia MIT.

Es relevante ahora porque ofrece, con licencia Apache-2.0 y uso comercial libre, un rendimiento que supera a modelos del mismo tamaño en Naamapadam (F1 0,671 en 11 lenguas índicas) y en mensajes sintéticos de atención al cliente en 10 lenguas (0,909), además de ser competitivo en MultiCoNER inglés (0,591). Su formato ligero y su latencia baja lo hacen apto para extracción de información en producción sobre CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER (codificador transformer mmBERT-base + cabeza de clasificación de spans zero-shot) |
| Parametros totales | 318.360.064 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (PyTorch), fp16 (ONNX); no se documentan otras |
| Idiomas soportados | hi, bn, ta, te, kn, ml, mr, gu, pa, or, as, ur, en (más hinglish) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; variante ONNX disponible en repo aparte |

## Arquitectura y entrenamiento

El modelo es un GLiNER: un codificador transformer (mmBERT-base, multilingüe) que proyecta el texto y las etiquetas de entidad solicitadas a un espacio común y puntúa los spans candidatos, permitiendo NER zero-shot con etiquetas arbitrarias en inglés ("person", "city", "bank name", "amount of money"). Sobre el codificador se añade la cabeza de GLiNER y se integra el segmentador de palabras índico de la librería (indic-nlp-library), que evita la rotura de palabras en las escrituras brahmicas.

El entrenamiento emplea texto web abierto (licencia ODC-By) y mensajes sintéticos, etiquetados por un modelo con licencia MIT; según la model card, no se usó ningún dato de test para el entrenamiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO (no aplicables habitualmente a este tipo de modelo). La innovación destacable es el tratamiento nativo de la tokenización índica: el modelo rinde casi igual con su propio segmentador que con palabras pre-segmentadas, algo que los GLiNER multilingües genéricos no logran (gliner_multi-v2.1 cae a F1 0,017 en MultiCoNER hindi con su segmentador por defecto).

## Capacidades

- Extracción de entidades nombradas zero-shot con etiquetas definidas por el usuario en inglés.
- Reconocimiento de personas, ciudades, fechas, importes monetarios, nombres de bancos y otros tipos sin reentrenamiento.
- Soporte multilingüe para 11 lenguas índicas (hindi, bengalí, tamil, telugu, kannada, malayo, maratí, guyaratí, panyabí, oriya, asamés, urdu) más inglés.
- Manejo específico de hinglish (hindi en alfabeto latino), con F1 0,890 en mensajes de llamadas.
- Segmentación correcta de palabras en escrituras índicas por defecto, sin preprocesado manual.
- Clasificación a nivel de span con umbral de confianza configurable (por ejemplo, 0,5).
- Despliegue en navegador y en Node mediante variante ONNX fp16 y gliner.js.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, audio, tool calling ni agentes; es un modelo exclusivamente de token-classification.

## Casos de uso

- Extracción de entidades en atención al cliente: procesar mensajes de soporte en hindi, hinglish o tamil para extraer nombre, ciudad y fecha de pedido; la latencia de unos 51 ms por mensaje en CPU lo hace viable en tiempo real.
- Enrutado de tickets y CRM: identificar importes, nombres de bancos y productos en conversaciones multilingües para clasificar y derivar incidencias automáticamente.
- Anonimización y cumplimiento: detectar nombres de personas y localidades en textos índicos antes de almacenarlos o compartirlos, reduciendo datos personales en registros.
- Análisis de opiniones y redes sociales: extraer marcas, lugares y fechas de publicaciones en hinglish, un registro que los modelos genéricos suelen fallar.
- Procesamiento de documentos financieros: localizar entidades como "amount of money" o "bank name" en extractos y comunicaciones en varias lenguas índicas.
- Despliegue en el navegador: usar la variante ONNX fp16 con gliner.js para aplicaciones web que extraigan entidades en el dispositivo sin enviar texto a un servidor.
- Investigación lingüística y anotación asistida: generar etiquetas preliminares en corpus de lenguas índicas para revisión humana, aprovechando el rendimiento en Naamapadam (F1 0,671).

## Benchmarks y rendimiento

Resultados de F1 en conjuntos de test reservados, umbral 0,5 para todos los modelos. "Segmentador propio" es el resultado con texto en bruto; "pre-segmentado" indica que se dieron al modelo las palabras doradas del test.

| Modelo | Tamaño | Naamapadam (11 lenguas) | MultiCoNER hi | MultiCoNER bn | MultiCoNER en | Mensajes de llamada (10 lenguas) |
|---|---|---|---|---|---|---|
| indic-gliner-base (segmentador propio) | 318M | 0,671 | 0,484 | 0,408 | 0,591 | 0,909 |
| indic-gliner-base (pre-segmentado) | 318M | 0,671 | 0,490 | 0,413 | 0,594 | 0,921 |
| gliner2-multi-v1 (pre-segmentado) | 307M | 0,624 | 0,473 | 0,435 | 0,537 | 0,899 |
| gliner2.5-multi-v1 (pre-segmentado) | 287M | 0,597 | 0,457 | 0,462 | 0,519 | 0,859 |
| gliner_multi-v2.1 (pre-segmentado) | 289M | 0,584 | 0,485 | 0,483 | 0,528 | 0,794 |
| gliner-x-base (pre-segmentado) | 494M | 0,639 | 0,439 | 0,418 | 0,514 | 0,866 |
| gliner-x-large (pre-segmentado) | 865M | 0,692 | 0,559 | 0,548 | 0,607 | 0,905 |

Resultados por lengua en Naamapadam (F1; el modelo con su segmentador, las baselines pre-segmentadas):

| Modelo | as | bn | gu | hi | kn | ml | mr | or | pa | ta | te |
|---|---|---|---|---|---|---|---|---|---|---|---|
| indic-gliner-base | 0,421 | 0,717 | 0,766 | 0,811 | 0,754 | 0,788 | 0,795 | 0,156 | 0,640 | 0,734 | 0,804 |
| gliner2-multi-v1 | 0,381 | 0,640 | 0,727 | 0,760 | 0,733 | 0,764 | 0,706 | 0,117 | 0,608 | 0,682 | 0,745 |
| gliner2.5-multi-v1 | 0,300 | 0,657 | 0,697 | 0,716 | 0,711 | 0,741 | 0,691 | 0,132 | 0,558 | 0,646 | 0,721 |
| gliner_multi-v2.1 | 0,261 | 0,634 | 0,690 | 0,706 | 0,699 | 0,741 | 0,671 | 0,123 | 0,561 | 0,618 | 0,718 |
| gliner-x-base (494M) | 0,353 | 0,664 | 0,755 | 0,760 | 0,773 | 0,793 | 0,745 | 0,131 | 0,589 | 0,703 | 0,765 |

En la comparativa global, el modelo es el mejor de su tamaño (287M-318M) en Naamapadam, en mensajes de llamada y en MultiCoNER inglés, y empata en el primer puesto en MultiCoNER hindi; queda por debajo en MultiCoNER bengalí (0,408 frente a 0,483 de gliner_multi-v2.1). El gliner-x-large (865M) es superior en Naamapadam (0,692) y en MultiCoNER (hindi 0,559, bengalí 0,548, inglés 0,607), pero queda por detrás en los mensajes de llamada (0,905 frente a 0,909).

## Requisitos de hardware

- VRAM estimada: el repo ocupa 1,3 GB; en fp32 requiere aproximadamente 1,3 GB de memoria y en fp16/ONNX alrededor de 640 MB.
- Cabe en GPU de consumo: cualquier GPU con 2 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4090) y también en Apple Silicon.
- Inferencia en CPU viable: unos 51 ms por mensaje (p50; p90 58 ms) en 4 hilos de CPU de un Apple M1 Pro con PyTorch fp32, para mensajes hinglish de 18 palabras con 6-8 tipos de entidad.
- La variante ONNX (altslate/indic-gliner-base-onnx) es aproximadamente 2,8 veces más rápida en CPU con predicciones idénticas en dev.
- Opciones de despliegue: librería gliner (PyTorch), ONNX Runtime, gliner.js para web y Node; no se documenta soporte para vLLM, TGI, llama.cpp ni Ollama (no aplicables a este tipo de modelo).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU moderna sirve, y para lotes grandes se puede usar A100 o H100 sin problemas de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Naamapadam | MultiCoNER en | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| indic-gliner-base | 318M | no disponible | 0,671 | 0,591 | Apache-2.0 | Hugging Face, ONNX, demo web |
| gliner2-multi-v1 | 307M | no disponible | 0,624 | 0,537 | no disponible en la información | Hugging Face |
| gliner_multi-v2.1 | 289M | no disponible | 0,584 | 0,528 | no disponible en la información | Hugging Face |
| gliner-x-large | 865M | no disponible | 0,692 | 0,607 | no disponible en la información | Hugging Face |

Frente a gliner2-multi-v1 y gliner_multi-v2.1, indic-gliner-base gana en Naamapadam y en MultiCoNER inglés con un tamaño similar, y su ventaja clave es la tokenización índica nativa. Frente a gliner-x-large, de casi el triple de parámetros, pierde en las tareas de NER clásicas pero le supera en mensajes sintéticos de llamada, con un coste de inferencia mucho menor.

## Limitaciones y advertencias

- Rendimiento bajo en oriya: F1 0,156 en Naamapadam, similar al resto de modelos (0,12-0,16); no es fiable para esa lengua.
- Peor resultado en bengalí de MultiCoNER (0,408) que los modelos del mismo tamaño con palabras pre-segmentadas (hasta 0,483).
- Las etiquetas de entidad deben expresarse en inglés; el modelo no está pensado para recibir instrucciones en lenguas índicas.
- Riesgo de alucinación de spans: al ser zero-shot, puede marcar entidades espurias o perderlas según el umbral; conviene calibrar el umbral (0,5 por defecto en los benchmarks) sobre datos propios.
- No se documentan sesgos específicos; al entrenarse con texto web abierto y mensajes sintéticos, puede heredar sesgos de esas fuentes.
- Longitud de contexto no documentada; textos muy largos requerirán troceado.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones de los datos de entrenamiento (ODC-By) y del modelo de etiquetado (MIT) para usos sensibles.
- No es un modelo generativo: no sirve para resumir, responder preguntas ni razonar; solo extrae spans.
- El modelo fue creado y actualizado en diciembre de 2026 según los metadatos del repositorio; conviene verificar la vigencia de las versiones de gliner y transformers indicadas (gliner 0.2.30, transformers 5.22.2, torch 2.15).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-gliner-base
- Variante ONNX: https://huggingface.co/altslate/indic-gliner-base-onnx
- Versión web (fp16 ONNX + gliner.js): https://huggingface.co/altslate/indic-gliner-base-web
- Demo en el navegador: https://huggingface.co/spaces/altslate/indic-gliner
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Repositorio GLiNER: https://github.com/urchade/GLiNER
