# dcol91869/clauselens-distilroberta-base

## Resumen

clauselens-distilroberta-base es un clasificador multi-etiqueta de clausulas contractuales construido por el usuario dcol91869 a partir de distilroberta-base y afinado sobre el dataset CUAD v1 (510 contratos comerciales estadounidenses de EDGAR, CC BY 4.0). El modelo etiqueta fragmentos de contrato con 37 tipos de clausula de CUAD (Change Of Control, Uncapped Liability, Most Favored Nation, Non-Compete, Anti-Assignment, entre otras) y esta pensado para triaje en revision contractual: senalar al revisor las clausulas que probablemente requieren atencion, ordenadas por un nivel de prioridad ilustrativo.

Con 82.146.853 parametros, ventana de 256 tokens y un entrenamiento realizado solo en CPU (2,4 epocas dentro de un presupuesto de 200 minutos sobre 26.168 fragmentos), el modelo es deliberadamente un punto de referencia mas que una herramienta de produccion. Su propia model card reconoce que no supera a una linea base TF-IDF en el conjunto de test oficial de CUAD (micro-F1 de fragmento 0,481 frente a 0,575; F1 a nivel de contrato 0,719 frente a 0,806), aunque si es el mejor de los dos transformers probados bajo el mismo presupuesto.

Su relevancia ahora es metodologica: documenta de forma transparente un flujo completo de segmentacion, entrenamiento con desbalanceo corregido, umbrales por clase y evaluacion a nivel de fragmento y de contrato, lo que lo convierte en una referencia reproducible para quien quiera construir un clasificador legal mas solido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa destilada (distilroberta-base), encoder transformer para clasificacion multi-etiqueta |
| Parametros totales | 82.146.853 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 segun el repo; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en distilroberta-base con cabeza de clasificacion multi-etiqueta sobre 37 clases de clausula de CUAD. Se entrena sobre fragmentos de tamano de clausula producidos por `clauselens.data.segment`, con un maximo de 256 tokens por fragmento. Los datos provienen de CUAD v1 (510 contratos comerciales estadounidenses de EDGAR); los 102 contratos de test oficiales quedan reservados y un 10% de los restantes se usa para validacion. Todos los fragmentos positivos se incluyen, mientras que los negativos se submuestrean en proporcion 3:1 solo durante el entrenamiento.

El entrenamiento se ejecuto exclusivamente en CPU durante 2,4 epocas dentro de un presupuesto de 200 minutos, sobre 26.168 fragmentos. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa; al ser un modelo de clasificacion, no hay generacion autoregresiva. La innovacion practica del proyecto reside en el flujo de trabajo y en la evaluacion: umbrales de decision por clase ajustados sobre contratos de validacion (`thresholds.json`), metricas a nivel de fragmento y de contrato, y comparacion explicita contra una linea base TF-IDF y contra DeBERTa-v3-small bajo el mismo presupuesto (micro-F1 de test 0,365 y F1 a nivel de contrato 0,663 para DeBERTa).

## Capacidades

- Clasificacion multi-etiqueta de fragmentos de contrato en 37 tipos de clausula de CUAD.
- Deteccion de presencia de clausulas como Change Of Control, Uncapped Liability, Most Favored Nation, Non-Compete y Anti-Assignment.
- Umbrales de decision por clase ajustados en validacion para modular precision y recall.
- Ordenacion de fragmentos por nivel de prioridad ilustrativo para triaje de revision.
- Soporte de tool calling / function calling: no disponible (es un clasificador, no un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: no dispone de modo de razonamiento, vision ni audio.

## Casos de uso

- Triaje de revision contractual: el modelo puntua fragmentos de contrato y senala los que contienen clausulas potencialmente sensibles (Change Of Control, Uncapped Liability, Most Favored Nation), permitiendo que el revisor priorice su lectura en lugar de revisar el documento completo.
- Pre-filtrado en pipelines de revision legal: integrado tras el segmentador `clauselens.data.segment`, reduce el volumen de fragmentos que llegan a revision humana aplicando umbrales orientados a recall (F-beta con beta > 1) donde omitir una clausula es costoso.
- Inventario y auditoria de carteras de contratos: clasificar grandes conjuntos de contratos estadounidenses para construir un indice de tipos de clausula presente en cada documento y detectar exposiciones recurrentes.
- Linea base reproducible para investigacion: su codigo, flujo de entrenamiento y evaluacion publicados permiten usarlo como referencia contra la que medir clasificadores legales mas avanzados.
- Deteccion de clausulas restrictivas en due diligence: localizar rapidamente Non-Compete y Anti-Assignment en contratos de adquisicion para alimentar la lista de puntos a negociar.
- Revision asistida de contratos de proveedores: aplicar el modelo sobre contratos comerciales de empresas cotizadas estadounidenses para marcar clausulas de responsabilidad ilimitada antes de la firma.
- Prototipado de herramientas legales internas: al pesar 0,3 GB y ejecutarse en CPU, es adecuado para demos y pruebas de concepto en entornos sin GPU.

## Benchmarks y rendimiento

| Metrica de test (102 contratos de test de CUAD) | Este modelo | Linea base TF-IDF |
|---|---:|---:|
| Micro-F1 a nivel de fragmento | 0,481 | 0,575 |
| Macro-F1 a nivel de fragmento | 0,445 | 0,517 |
| F1 a nivel de contrato | 0,719 | 0,806 |
| Recall a nivel de contrato | 0,796 | 0,818 |

Comparacion adicional bajo el mismo presupuesto de entrenamiento: DeBERTa-v3-small alcanzo micro-F1 de test 0,365 y F1 a nivel de contrato 0,663, por debajo de este modelo. El autor indica explicitamente que el modelo no supera a la linea base TF-IDF en conjunto y debe usarse como punto de referencia, no como modelo de produccion. Los resultados por clase y el analisis de errores estan en `metrics.json` y en `docs/RESULTS.md` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 82 millones de parametros; aproximadamente 0,3-0,5 GB con pesos en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en GPU de datacenter (A100, H100) sin aprovechamiento especial.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria nativa), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles del Hub; no se documentan variantes GGUF, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el entrenamiento completo se ejecuto en CPU en menos de 200 minutos, lo que sugiere inferencia muy ligera.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en CUAD test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clauselens-distilroberta-base | 82,1 M | 256 tokens | Micro-F1 fragmento 0,481; F1 contrato 0,719 | CC BY 4.0 | Hugging Face (36 descargas) |
| Linea base TF-IDF del proyecto | no aplica | no aplica | Micro-F1 fragmento 0,575; F1 contrato 0,806 | no disponible | Codigo en el repositorio del autor |
| DeBERTa-v3-small (mismo presupuesto) | no disponible en la informacion | no disponible | Micro-F1 fragmento 0,365; F1 contrato 0,663 | no disponible | Hugging Face (modelo base) |

No se dispone de datos de otros clasificadores legales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Redaccion de empresas cotizadas estadounidenses: contratos de otras jurisdicciones o tipologias pueden degradar la precision.
- Detecta la presencia de un tipo de clausula, no sus terminos ni si resulta favorable o desfavorable.
- Las clases raras tienen muy pocos ejemplos de test, por lo que sus puntuaciones son inciertas.
- Los falsos negativos son el error mas costoso en revision: conviene usar umbrales orientados a recall (F-beta con beta > 1).
- No supera a la linea base TF-IDF en el conjunto de test; el propio autor lo desaconseja como modelo de produccion.
- No debe usarse para decisiones legales automatizadas ni sin un revisor cualificado.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero exige citar la fuente y no anade garantias.
- Solo ingles; no hay soporte multilingue.
- Ventana de 256 tokens: los fragmentos mas largos que una clausula deben segmentarse antes de la clasificacion.

## Enlaces

- Hugging Face: https://huggingface.co/dcol91869/clauselens-distilroberta-base
- Repositorio del proyecto: https://github.com/dcol91869/clauselens
- Ejecucion de entrenamiento: https://github.com/dcol91869/clauselens/actions/runs/49919221848
- Dataset CUAD: https://huggingface.co/datasets/theatticusproject/cuad
- Paper CUAD (Hendrycks et al., 2021, NeurIPS Datasets and Benchmarks): no se proporciona URL en la informacion disponible
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
