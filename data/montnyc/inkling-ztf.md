# montnyc/inkling-ztf

## Resumen

Inkling-ZTF es un conjunto de adaptadores LoRA publicados por el usuario montnyc sobre el modelo base multimodal `thinkingmachines/Inkling-2-Mini`. Su proposito concreto es el triaje de alertas de supernova del Zwicky Transient Facility (ZTF) del observatorio Palomar y la priorizacion de seguimiento telescopico. El repositorio contiene tres adaptadores diferenciados: un clasificador de triaje de dia 1 (flagship), un ranker de planificacion nocturna entrenado con GRPO offline y un detector de galaxias anfitrionas de tipo superluminoso (SLSN). El modelo se presento en el marco de la competicion "White Circle Halo" (categoria `ft-inkling`).

El adaptador principal opera sobre recortes de imagen de tres paneles y 19 campos de metadatos para producir una clasificacion en cinco clases. Segun la model card, mejora la exactitud del 17,0 % al 71,0 % en un subconjunto de 100 alertas de AstroAlertBench y alcanza un 72,47 % sobre las 1.500 alertas oficiales, con una reduccion de latencia de 2,8 veces al eliminar los tokens de razonamiento. El repositorio ocupa 0,2 GB y la licencia declarada es Apache 2.0.

La relevancia de esta ficha es doble: por un lado documenta un caso de uso muy especializado de IA multimodal en astronomia de alerta temprana; por otro, sirve como ejemplo de publicacion de adaptadores PEFT sobre un VLM base, con artefactos pequenos (42-57 MB) que pueden combinarse secuencialmente (el adaptador `rarehost` se inicializa sobre el triaje ya fusionado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre VLM base `thinkingmachines/Inkling-2-Mini`; no se especifica la arquitectura interna del base |
| Parametros totales | no disponible (adaptadores de 42-57 MB; el modelo base no se detalla) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo no es un transformer entrenado desde cero, sino una familia de adaptadores LoRA de bajo rango sobre el VLM `thinkingmachines/Inkling-2-Mini`. El adaptador de triaje usa SFT multimodal con rango 16 y 42 MB; el ranker usa GRPO offline con rango 32 y 57 MB, apoyandose en la API en vivo de White Circle; el adaptador `rarehost` tambien es SFT con rango 16 y se inicializa sobre el triaje ya fusionado en el modelo base. El entrenamiento se realizo con la herramienta White Circle Halo (version 1.3.0 segun el comando de evaluacion) y con infraestructura Modal.

El dataset de entrenamiento (`montnyc/inkling-ztf-dataset`) esta estrictamente restringido a datos anteriores a 2025, con cero solapamiento de OID sobre 250.966 identificadores de test, cero solapamiento SHA-256 de PNG y una separacion minima en el cielo de 6,97 segundos de arco. Se combinaron datos publicos de ZTF, ALeRCE, Fink, Caltech BTS, AstroAlertBench (CC-BY-4.0), DESI Legacy DR10, Pan-STARRS1 y el Open Supernova Catalog. La innovacion principal es el uso de un VLM con etiquetas think desactivadas en inferencia (`base-reasoning-effort low`) para reducir latencia, y el entrenamiento del ranker con recompensas derivadas de un scheduler real de telescopio.

## Capacidades

- Clasificacion multimodal de alertas astronomicas: ingesta recortes de tres paneles y 19 campos de metadatos para emitir una etiqueta entre cinco clases de triaje.
- Razonamiento visual sobre imagenes cientificas (recortes ZTF) combinado con metadatos estructurados.
- Planificacion y ranking: el adaptador `ranker` ordena 20 candidatos por noche para asignar tiempo de telescopio.
- Deteccion de galaxias anfitrionas: el adaptador `rarehost` estima probabilidad de SLSN a partir de color RGB pre-explosion.
- Soporte de tool calling y agentes: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas.
- Modo thinking: la model card menciona etiquetas think y un parametro de esfuerzo de razonamiento (`base-reasoning-effort`), con opcion de desactivarlas para ganar velocidad.
- Composicion de adaptadores: el `rarehost` se aplica sobre el triaje fusionado, lo que permite pipelines en cascada.

## Casos de uso

- Triaje automatizado de alertas ZTF en produccion: el adaptador principal clasifica alertas de dia 1 en cinco clases con un 72,47 % de exactitud sobre 1.500 alertas oficiales, lo que permite filtrar el flujo diario antes de la revision humana.
- Priorizacion de seguimiento telescopico: el `ranker` ordena 20 candidatos por noche con una mejora de 0,111 a 0,392 en noches de 2025, adecuado para asignar tiempo limitado de telescopio en programas competitivos.
- Recuperacion de falsos negativos: la model card cita el rescate de la supernova confirmada SN2026akql, que ALeRCE marcaba como 71,3 % bogus; el modelo sirve como segunda opinion ante clasificadores existentes.
- Busqueda de superluminosas (SLSN): el adaptador `rarehost` ofrece ROC-AUC de 0,786 sobre datos 2025-2026, util para campanas de deteccion de transitorios raros en galaxias anfitrionas.
- Investigacion reproducible en astroinformatica: el dataset con separacion temporal y espacial estricta y el codigo en GitHub permiten replicar experimentos y comparar con BTSbot.
- Integracion en pipelines de broker: al ser adaptadores PEFT de 42-57 MB sobre un VLM, se pueden cargar en un servicio que consuma alertas de ALeRCE o Fink y emitir puntuaciones en tiempo casi real.
- Evaluacion comparativa de VLMs en ciencia: sirve como referencia de cuanto puede aportar un VLM pequeno con LoRA frente a CNNs especializadas (BTSbot) en tareas de imagen astronomica.

## Benchmarks y rendimiento

| Tarea / benchmark | Resultado | Referencia / comparacion |
|---|---|---|
| AstroAlertBench, 100 alertas (flagship) | 17,0 % -> 71,0 % | Mejora respecto al base; 2,8x mas rapido sin tokens think |
| AstroAlertBench, 1.500 alertas oficiales | 72,47 % | Exactitud global |
| Recall AGN (flagship) | 95,3 % | Sobre el conjunto evaluado |
| Macro-F1 etapa 3 (flagship) | 0,849 | Sobre el conjunto evaluado |
| Ranker, 55 noches 2025 retenidas | 0,111 -> 0,392 | Metrica de ranking nocturno |
| Ranker, 39 noches 2026 no vistas (3 semillas) | 0,091 -> 0,327 | Metrica de ranking nocturno |
| BTSbot (CNN publica, imagen sola) | 0,269 / 0,249 | Baseline comparativo citado |
| RareHost, ROC-AUC 2025-2026 | 0,786 (0,810 combinado) | Random Forest estilo FLEET: 0,772 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del VLM base `Inkling-2-Mini`, cuyas dimensiones no se detallan. Los adaptadores suman solo 42-57 MB en disco.
- GPU recomendadas: no disponible. El entrenamiento se realizo en Modal, pero no se especifica el hardware.
- Compatibilidad con GPU de consumo: no confirmada; el modelo base es multimodal y probablemente requiera al menos una GPU con memoria suficiente para el VLM completo, pero no hay datos.
- Opciones de despliegue: PEFT sobre el VLM base; el comando de evaluacion usa `vlm_rl/reproduce_eval.py` dentro de la imagen oficial Halo 1.3.0. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card afirma 2,8x mas rapido con esfuerzo de razonamiento bajo y cero tokens think, pero no aporta valores absolutos de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Inkling-ZTF (flagship) | LoRA sobre VLM | 42 MB adaptador | no disponible | 72,47 % en 1.500 alertas | Apache 2.0 |
| BTSbot | CNN de imagen | no disponible | no aplica | 0,269 / 0,249 en ranking | no disponible |
| FLEET-style Random Forest | Clasificador tabular/color | no disponible | no aplica | 0,772 ROC-AUC en SLSN | no disponible |

No se dispone de comparaciones con otros VLMs adaptados a astronomia en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en alertas ZTF y supernovas; no es un modelo de proposito general y su uso fuera de ese dominio no esta validado.
- El rendimiento reportado procede de la propia model card y de la competicion; no hay evaluacion independiente publicada.
- El adaptador `rarehost` requiere fusionar previamente el triaje en el modelo base, lo que anade complejidad operativa y riesgo de error en el pipeline.
- No se documentan sesgos, idiomas ni comportamiento fuera de las cinco clases de triaje.
- Riesgo de alucinacion: no evaluado; al ser un VLM, podria generar justificaciones plausibles pero incorrectas si se le pide razonamiento abierto.
- La licencia Apache 2.0 cubre los adaptadores, pero el uso del modelo base `Inkling-2-Mini` puede estar sujeto a condiciones adicionales no detalladas aqui.
- El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026, por lo que la madurez y el soporte de la comunidad son minimos.
- No hay datos de cuantizacion, contexto maximo ni latencia absoluta, lo que dificulta el dimensionamiento en produccion.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/montnyc/inkling-ztf
- Dataset de entrenamiento: https://huggingface.co/datasets/montnyc/inkling-ztf-dataset
- Codigo y receta Halo SFT: https://github.com/montnyc/halo (rama `vlm-rl`)
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- AstroAlertBench: https://huggingface.co/AnonymousUser16384/AstroAlertBench
- ZTF: https://www.ztf.caltech.edu/
- ALeRCE: https://alerce.science/
- Fink: https://fink-broker.org/
- Open Supernova Catalog: https://sne.space/
