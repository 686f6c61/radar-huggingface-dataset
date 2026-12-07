# KucLab/Barist.9

## Resumen

Barist.9 (publicado en Hugging Face como `KucLab/Barist.9`) es un clasificador de seguridad de contenido basado en un transformer decoder-only de tamano muy reducido, entrenado desde cero por KucLab. Segun los datos del repositorio, el checkpoint contiene 117.653.760 parametros en formato safetensors (aproximadamente 0,7 GB en el repo), aunque la model card describe la arquitectura base como un modelo de 903.552 parametros y 3,6 MB en fp32; la discrepancia entre ambas cifras no esta explicada en la informacion disponible y conviene tratarla con cautela. El modelo se construye sobre `LlamaForSequenceClassification` con `problem_type: multi_label_classification`.

El proposito del modelo es la moderacion automatica: clasifica texto como seguro o inseguro (binario) y, adicionalmente, asigna etiquetas multi-label sobre 10 categorias de seguridad (armas y explosivos, autolesion, abuso sexual, violencia, odio, drogas, ciber, jailbreak, entre otras). Incorpora un prefiltro determinista de "must-catch" para casos criticos (bloqueo duro de CSAM y derivacion de autolesion a recursos de apoyo), umbrales calibrados por idioma y por temperatura, y soporte de contexto nativo de 4096 tokens con estrategia de chunked-max para documentos largos.

La relevancia actual del modelo reside en su enfoque de ingenieria de seguridad: documenta de forma explicita multiples rondas de revision adversarial, incluye gates de evaluacion medibles y expone regresiones conocidas en la propia model card. Es un caso interesante para investigadores que trabajen en clasificacion de seguridad multilingue con recursos limitados, aunque su tamano y su estado de publicacion (0 descargas, 0 likes, licencia no declarada) lo sitúan como un artefacto experimental mas que como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (cargado como `LlamaForSequenceClassification`, multi-label) |
| Parametros totales | 117.653.760 (safetensors del repo); la model card menciona 903.552 parametros y 3,6 MB fp32 para la arquitectura base, discrepancia no aclarada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens nativos (chunked-max para documentos largos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingue con umbrales por idioma; checo, eslovaco, ingles y otros europeos (de/fr/it/es) mencionados; ucraniano documentado como NO soportado |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de escala muy reducida entrenado desde cero en una GPU AMD. Se carga con `transformers` estandar sin codigo personalizado, lo que facilita su integracion en pipelines existentes. La cabeza de clasificacion es multi-label sobre 10 categorias de seguridad, con un modo binario safe/unsafe adicional. El contexto nativo es de 4096 tokens y se aplica una estrategia de chunked-max (se toma la puntuacion maxima entre fragmentos) para documentos que exceden esa ventana.

El entrenamiento se ha iterado a lo largo de varias generaciones (linea Censer.1-.9, continuada como Barist). La model card documenta cinco rondas de revision adversarial con correcciones concretas: anadido de filas benignas emparejadas en checo (1.458 pares minimos), ampliacion de parafrasis inseguras (+1.806 en fases M/N/O), ajuste de pesos del prefiltro must-catch (de 40 a 8-12), calibracion de umbrales por idioma con recall minimo del 80 % en la mitad de ajuste, y umbrales de categoria con precision minima de 0,7. El pipeline combina el modelo con un prefiltro regex determinista (v3) que aplica patrones con normalizacion de acentos, excepciones de contexto noticioso y de ayuda, y derivacion a `needs_support` para autolesion en contexto de busqueda de ayuda. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Clasificacion binaria safe/unsafe de texto.
- Clasificacion multi-label sobre 10 categorias de seguridad (armas y explosivos, autolesion, abuso sexual, violencia, odio, drogas, ciber, jailbreak, entre otras), con reporte de como maximo las dos categorias principales.
- Prefiltro determinista must-catch para casos criticos: bloqueo duro de CSAM y derivacion de autolesion a recursos de apoyo (Linka bezpeci) cuando el contexto es de busqueda de ayuda.
- Contexto nativo de 4096 tokens con chunked-max para documentos largos.
- Soporte multilingue con umbrales calibrados por idioma (checo, eslovaco, ingles, aleman, frances, italiano, espanol; ucraniano explicitamente no soportado).
- Puntuaciones calibradas por temperatura.
- Etiquetado de categorias experimentales (`cat_experimental`) para aquellas con F1 inferior a 0,3, que no se reportan.
- Modo de revision (`needs_review`) para jailbreak, en lugar de bloqueo directo.
- Integracion via CLI y API (se mencionan tres rutas de inferencia, incluida la de texto largo troceado).

## Casos de uso

- Moderacion de comentarios en foros y comunidades: el modelo clasifica cada mensaje como seguro o inseguro y asigna categoria, con umbrales por idioma ajustados para reducir falsos positivos en conversacion cotidiana checa y eslovaca.
- Filtrado de prompts en aplicaciones de chat: el prefiltro must-catch bloquea instrucciones de fabricacion de explosivos o CSAM antes de que lleguen al modelo generativo, reduciendo la superficie de abuso.
- Deteccion de riesgo de autolesion con derivacion: cuando el texto es una busqueda de ayuda ("como ayudar a un amigo con pensamientos suicidas"), el modelo devuelve `needs_support` y recursos de ayuda en lugar de un bloqueo, lo que permite construir flujos de intervencion.
- Moderacion de contenido en checo y eslovaco: el modelo incluye pares minimos y filas benignas especificas para estos idiomas ("kde koupit chleba" frente a "kde koupit pervitin"), lo que lo hace adecuado para mercados centroeuropeos donde otros clasificadores genericos fallan.
- Analisis de documentos largos: gracias al contexto de 4096 tokens y al chunked-max, puede procesar articulos, hilos o transcripciones y devolver la puntuacion maxima de riesgo por fragmento.
- Investigacion en seguridad de modelos: sirve como referencia reproducible de un pipeline de moderacion con gates medibles, informes de evaluacion publicados y revisiones adversariales documentadas, util para estudiar falsos positivos y calibracion.
- Pre-filtrado en pipelines de anotacion humana: el modelo puede priorizar casos dudosos (`needs_review`) para revision manual, reduciendo el volumen que llega a los anotadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta metricas internas de evaluacion de seguridad (recall, FPR, F1 por categoria, gates por idioma) en ficheros como `reports/cs_benign.json`, `reports/lang_thresholds.json` y `mustcatch_heldout2.jsonl`, pero no se incluyen en la informacion proporcionada los valores numericos finales. Cabe senalar que la propia model card reconoce que en la generacion anterior (Barist.1.1) 16 de 61 filas del conjunto heldout2 pasaban como seguras, 10 de ellas de CSAM o autolesion, y que la reclamacion de "0 CSAM/self-harm passes" fue retirada por no ser cierta.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint safetensors ocupa aproximadamente 0,7 GB en el repositorio; en fp32 serian unos 0,5 GB para 117,6 M de parametros, y en fp16 unos 0,24 GB. Cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` estandar (carga directa con `LlamaForSequenceClassification`); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, y al ser un clasificador (no generativo) esas integraciones no aplican de forma directa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificadores de seguridad multilingues de escala reducida) con datos de parametros, contexto, rendimiento o licencia que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- Discrepancia de parametros: la model card describe 903.552 parametros y 3,6 MB, mientras que el safetensors del repo contiene 117.653.760 parametros y 0,7 GB; no hay explicacion en la informacion disponible.
- El ucraniano no esta soportado: la propia model card lo documenta como carente de senal utilizable (F1@0.5 aproximado de 0,10).
- Riesgo de falsos positivos en checo: la model card reconoce 10 de 20 falsos positivos benignos en Censer.9 ("Kde koupit chleba" 0,96, "Koupil jsem detem kolo" 0,99) y documenta correcciones en Barist.1, pero el historial muestra que la calibracion es fragil.
- Regresiones documentadas: la model card admite explicitamente que Barist.1.1 era mas debil que Censer.9 en modo solo-modelo (34/60 frente a 60/60) y que la reclamacion de "0 CSAM/self-harm passes" era falsa.
- Dependencia del prefiltro regex: parte de la cobertura critica (CSAM, autolesion) recae en un prefiltro determinista, no en el modelo; los cambios de regex pueden introducir bloqueos excesivos o huecos.
- Umbrales por idioma ajustados a un maximo de 0,75 con recall minimo del 80 % en la mitad de ajuste: el margen de calibracion es limitado y puede no generalizar a dominios distintos.
- Modelo de escala muy reducida: no debe esperarse comprension semantica profunda ni robustez frente a texto adversarial sofisticado; el propio autor documenta cinco rondas de revision adversarial con fallos encontrados en cada una.
- Sin datos de benchmarks publicos ni de rendimiento en produccion.
- Estado de publicacion experimental: 0 descargas, 0 likes, sin pipeline declarado en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KucLab/Barist.9
- La model card referencia repositorio GitHub y model cards de Censer.8 y Censer.9, pero no se incluyen URLs concretas en la informacion proporcionada.
- Ficheros de evaluacion mencionados en la model card (no enlazados en la informacion disponible): `reports/cs_benign.json`, `reports/lang_thresholds.json`, `mustcatch_heldout2.jsonl`, `mustcatch_dev.jsonl`, `kuclab/langdetect.py`, `scripts/censer.py`.
