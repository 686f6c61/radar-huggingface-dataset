# Fata-Labs/Atimbang1.0-Mini

## Resumen

Atimbang1.0-Mini es un modelo hibrido de clasificacion de intenciones (intent classification) desarrollado por Fata-Labs, disenado para enrutar consultas de usuario hacia la herramienta o accion adecuada en asistentes conversacionales y agentes. Combina un encoder semantico multilingue preentrenado (multilingual-e5-small, 384 dimensiones) con una cabeza lexica TF-IDF de estilo Tiny, fusionando ambas senales mediante un promedio de probabilidades ponderado (peso semantico 0.55). El resultado se exporta como ONNX cuantizado y opera completamente offline, sin necesidad de LLM ni conexion a internet tras la descarga.

El modelo clasifica las entradas en 10 etiquetas de intencion (weather, calculator, web_search, reminder, calendar, email, translation, summarization, music, no_tool) mas una etiqueta de guarda `unknown` para entradas fuera de alcance o de baja confianza. Una de sus innovaciones principales es el uso de prototipos de descripcion: nuevas intenciones pueden anadirse en tiempo de ejecucion a partir de una descripcion textual, sin reentrenamiento. El modelo ocupa 139.2 MB en disco, tiene aproximadamente 118 millones de parametros y esta publicado bajo licencia Apache-2.0.

Con 92.48% de precision en el conjunto de test retenido y una latencia p50 de 5.7 ms en una sola hebra de CPU, Atimbang1.0-Mini se posiciona como una alternativa ligera y determinista a los enrutadores basados en LLM para pipelines de agentes, donde la velocidad, el coste cero de inferencia y la capacidad offline son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: encoder semantico (multilingual-e5-small, transformer) + cabeza lexica TF-IDF (word 1-2 gram + char 3-5 gram), fusion por promedio de probabilidades |
| Parametros totales | 118.161.460 (estimado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (encoder e5-small; no especificado en la model card) |
| Tipos de cuantizacion | ONNX cuantizado (encoder); cabezas exportadas como JSON/NPZ |
| Idiomas soportados | Multilingue; encoder con 100 idiomas; 52 locales supervisados/evaluados |
| Licencia | Apache-2.0 (modelo y codigo); encoder base MIT; datos MASSIVE CC-BY-4.0 |
| Formato de pesos | ONNX (encoder) + JSON/NPZ (cabezas TF-IDF y logistica) |

## Arquitectura y entrenamiento

El modelo se compone de cuatro piezas. Primero, un encoder semantico multilingual-e5-small (MIT) convertido a ONNX cuantizado, con pooling medio, normalizacion L2 y prefijo `query:`, que genera embeddings de 384 dimensiones. Sobre estos embeddings se entrena una regresion logistica multinomial que mapea a las 10 etiquetas. Segundo, una cabeza lexica TF-IDF (n-gramas de palabra 1-2 y de caracter 3-5) con regresion logistica de estilo Tiny, exportada como JSON/NPZ sin pickle para evitar riesgos de deserializacion. Tercero, una fusion por promedio de probabilidades con peso semantico de 0.55, ajustado exclusivamente sobre el split de desarrollo. Cuarto, un mecanismo de prototipos: las descripciones de cada etiqueta se embeben con prefijo `passage:` y permiten anadir nuevas intenciones en tiempo de ejecucion sin reentrenar. Ademas, un umbral de confianza de 0.61 (tambien ajustado en dev) actua como guarda y devuelve `unknown` en lugar de adivinar.

Los datos de entrenamiento combinan el dataset Amazon MASSIVE 1.1 (CC-BY-4.0, 52 locales, 34.869 ejemplos de train) filtrado a las intenciones mapeables a las 10 etiquetas, con plantillas semilla escritas por el autor (Apache-2.0, 20 idiomas, 2.188 ejemplos de train) para reminder, translation y summarization, intenciones ausentes en MASSIVE. Los splits son 37.057 ejemplos de train, 8.316 de dev y 15.734 de test. No se menciona RLHF ni DPO; el entrenamiento es supervisado con regresion logistica sobre caracteristicas precalculadas.

## Capacidades

- Clasificacion de intenciones multilingue en 10 categorias mas `unknown`, con 52 locales supervisados.
- Enrutamiento de consultas hacia herramientas (weather, calculator, web_search, reminder, calendar, email, translation, summarization, music) o conversacion casual (no_tool).
- Deteccion de entradas fuera de alcance mediante guarda calibrada (AUROC 0.8563) que devuelve `unknown` / needs_llm.
- Anadicion de nuevas intenciones en tiempo de ejecucion mediante prototipos de descripcion textual, sin reentrenamiento.
- Robustez ante parafrasis, negaciones y errores tipograficos (97.50% en prueba fresca de n=40).
- Inferencia completamente offline, sin LLM ni internet tras la descarga.
- No soporta generacion de texto, tool calling generativo, agentes multi-paso ni vision; es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento en asistentes de voz o chat: el modelo clasifica la consulta del usuario en milisegundos (p50 5.7 ms) y la dirige al backend adecuado (API del tiempo, calculadora, buscador), actuando como primera capa determinista antes de invocar un LLM.
- Guarda de alcance en pipelines con LLM: con AUROC 0.8563 y umbral 0.61, filtra consultas fuera de dominio y evita llamadas innecesarias al LLM, reduciendo coste y latencia en produccion.
- Despliegue en dispositivos edge o entornos air-gapped: al ser ONNX cuantizado de 139.2 MB y funcionar offline en una sola hebra de CPU, es adecuado para Raspberry Pi, moviles o sistemas sin conectividad.
- Clasificacion multilingue de tickets de soporte: con 52 locales evaluados, puede etiquetar solicitudes entrantes (email, calendar, translation, etc.) en centros de atencion internacionales sin infraestructura GPU.
- Extension rapida de taxonomias: equipos que necesiten anadir una nueva intencion (por ejemplo, `music_playlist` o `weather_alert`) pueden hacerlo en runtime mediante prototipos de descripcion, sin reentrenar ni redeployar el modelo.
- Preprocesado en pipelines de agentes multi-herramienta: clasifica la intencion antes de que un orquestador decida que tool invocar, aportando una senal barata y reproducible que complementa al LLM planificador.
- Moderacion de alcance en chatbots de dominio cerrado: detecta consultas ajenas al ambito del bot y las deriva a un mensaje de aclaracion o a un agente humano.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision en test retenido (hibrido) | 92.48% |
| Precision en test retenido (solo semantico) | 90.39% |
| Precision en test retenido (solo TF-IDF) | 85.86% |
| Precision en parafrasis/negacion/typo frescos | 97.50% (n=40) |
| Precision en idiomas fuera de los 35 de Tiny | 91.67% (n=12) |
| AUROC fuera de alcance | 0.8563 |
| Latencia p50 / p95 (batch 1, 1 hebra CPU) | 5.7 ms / 8.4 ms |
| Precision en dev (hibrido) | 91.16% |
| Precision en dev (solo semantico) | 88.56% |
| Precision en dev (solo TF-IDF) | 83.24% |

## Requisitos de hardware

- VRAM: no requiere GPU; el encoder ONNX cuantizado y las cabezas JSON/NPZ corren en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. En caso de usar GPU, cualquier tarjeta con soporte ONNX Runtime sirve, pero no aporta ventaja significativa.
- Cabe en GPU consumer: si, aunque no es necesario; el modelo esta pensado para CPU.
- Opciones de despliegue: ONNX Runtime (principal), con posibilidad de envolver en FastAPI, servicios serverless o integracion directa en aplicaciones Python/JS via onnxruntime.
- Latencia y throughput: p50 5.7 ms y p95 8.4 ms con batch 1 y una sola hebra de CPU; el throughput escala linealmente con hebras y batches.
- Huella en disco: 139.2 MB (carpeta model/); repositorio total 0.1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision test | Licencia | Enfoque |
|---|---|---|---|---|---|
| Atimbang1.0-Mini | ~118 M | No disponible | 92.48% | Apache-2.0 | Hibrido semantico + TF-IDF, offline, 52 locales |
| multilingual-e5-small (base) | ~118 M | 512 tokens | No aplica (no es clasificador) | MIT | Encoder generico multilingue |
| Enrutadores basados en LLM (p. ej. GPT-4o-mini) | No disponible | 128k tokens | No disponible | Propietaria | Clasificacion generativa, requiere API |
| Clasificadores TF-IDF clasicos | Variable | No aplica | ~85.86% (referencia interna) | Variable | Lexico puro, sin semantica |

No se dispone de datos publicos de benchmarks comparativos con otros enrutadores de intenciones en la informacion proporcionada; la comparativa con LLM y TF-IDF se basa en la ablacion interna del autor.

## Limitaciones y advertencias

- Solo clasifica en 10 etiquetas fijas mas `unknown`; no genera texto ni ejecuta acciones.
- El conjunto de evaluacion fresca es pequeno (n=40 para parafrasis, n=12 para idiomas fuera de Tiny), por lo que las cifras de robustez tienen alta varianza.
- La guarda `unknown` tiene AUROC 0.8563, lo que implica falsos positivos y negativos en la frontera; en produccion conviene monitorizar y recalibrar el umbral 0.61.
- Riesgo de sesgo heredado de MASSIVE 1.1 y de las plantillas semilla; la cobertura de idiomas y dominios no es uniforme.
- Las intenciones reminder, translation y summarization dependen de plantillas sinteticas del autor, con menos ejemplos (645-792 en train) que el resto, lo que puede reducir su recall en lenguaje natural.
- Licencia Apache-2.0 para el modelo, pero los datos MASSIVE son CC-BY-4.0 (requieren atribucion) y el encoder base es MIT; el uso comercial debe respetar esas condiciones.
- No apto para tareas generativas, razonamiento, codigo ni vision; su ambito es exclusivamente la clasificacion de intenciones.
- El modelo fue creado en 2026-12-06 y no registra descargas ni likes; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Fata-Labs/Atimbang1.0-Mini
- Encoder base multilingual-e5-small: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset Amazon MASSIVE 1.1: https://huggingface.co/datasets/AmazonScience/massive
- Conversion ONNX del encoder por Xenova: https://huggingface.co/Xenova/multilingual-e5-small
