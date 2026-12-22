# cenkierpiotr/basal_PrzetargiPL_4.5B

## Resumen

`basal_PrzetargiPL_4.5B` es un adaptador LoRA sobre el modelo base `Remek/basal-1.5-4.5B`, desarrollado por el usuario `cenkierpiotr`, especializado en una única tarea: clasificar licitaciones públicas polacas (BZP/TED) en una de tres categorías de decisión —GO, NO-GO o MAYBE— a partir de los datos extraídos de la licitación y del perfil de cartera de la empresa. No genera texto libre ni resúmenes: devuelve una decisión en formato JSON.

El modelo forma parte de un ecosistema de herramientas para licitaciones públicas polacas junto con `cenkierpiotr/Przetargi-PL-4B`, un extractor que convierte el anuncio bruto en un objeto JSON de 13 claves que alimenta a este clasificador. El pipeline completo es: anuncio → extracción → decisión.

Su relevancia radica en que automatiza el cribado inicial de decenas de anuncios diarios que los equipos comerciales y bid-managers descartan manualmente tras leer los criterios de participación. Según el autor, el adaptador alcanza un 87,2 % de precisión (170 de 195 casos) frente al 41,0 % del modelo base sin entrenar y al 71,3 % de GLM-5.3 vía API sin ajuste para esta tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `Remek/basal-1.5-4.5B` |
| Parametros totales | 4,5B (modelo base); tamaño del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite cuantización, no especificada) |
| Idiomas soportados | Polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT); tamaño del repo 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA/QLoRA entrenado sobre `Remek/basal-1.5-4.5B`, un transformer de 4,5B parámetros de la familia Basal (derivada de Bielik, según las etiquetas de la model card). El adaptador se distribuye como pesos PEFT en safetensors, con un tamaño de repositorio de 0,2 GB, lo que indica que solo contiene los pesos de las matrices de bajo rango, no el modelo completo.

El entrenamiento duró 764 pasos (una época), con una caída de la pérdida de aproximadamente 1,06 a 0,20. El autor indica que el mejor punto de control (86,7 % de precisión) se alcanzó a los 250 pasos y que ese checkpoint se guardó como adaptador final, en lugar del último. La model card menciona además un experimento A/B sobre el uso de datos de entrenamiento generados por IA, pero el contenido detallado de ese experimento no está disponible en la información proporcionada. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación de decisión de licitación en tres clases: GO (encaja con el portfolio, 4-5 de 5 criterios, sin bloqueadores duros), NO-GO (0-2 de 5 criterios o bloqueador duro como una autorización de socio inexistente) y MAYBE (encaje parcial 3/5 o datos insuficientes que bloquean al menos dos criterios).
- Salida en formato JSON con una única letra de decisión; no genera texto explicativo ni resúmenes.
- Procesamiento de datos estructurados procedentes del extractor `Przetargi-PL-4B` (objeto JSON de 13 claves) combinados con el perfil de cartera de la empresa.
- Especialización en el dominio de contratación pública polaca (BZP/TED).
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al polaco.

## Casos de uso

- Cribado diario de anuncios BZP/TED: el clasificador recibe la extracción JSON de cada nuevo anuncio y devuelve GO/NO-GO/MAYBE, permitiendo descartar automáticamente las licitaciones fuera de perfil antes de que un bid-manager las lea.
- Priorización de la cola de licitaciones: ordenar los anuncios del día por decisión (GO primero, MAYBE después, NO-GO al final) para que el equipo comercial dedique el tiempo a los candidatos con mayor probabilidad de encaje.
- Integración en un pipeline de monitorización: encadenado tras el extractor `Przetargi-PL-4B`, el clasificador cierra el flujo anuncio → extracción → decisión y alimenta una lista filtrada para revisión humana.
- Filtrado previo a la elaboración de ofertas: detectar bloqueadores duros (por ejemplo, autorizaciones de socio requeridas no disponibles) antes de invertir horas en preparar documentación.
- Apoyo a la decisión en equipos de bid-management: usar la salida MAYBE como señal de revisión manual obligatoria, aprovechando que el autor reporta cero confusiones entre NO-GO y GO.
- Evaluación comparativa de carteras: ejecutar el clasificador sobre un histórico de licitaciones para analizar qué tipo de anuncios encajan con el perfil actual de la empresa y ajustar la estrategia comercial.
- Despliegue local en entornos con requisitos de confidencialidad: al ser un adaptador sobre un modelo de 4,5B, puede ejecutarse en infraestructura propia sin enviar datos de licitaciones a APIs externas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el conjunto de test de decisiones cualificadas Przetargi (N=195, etiquetas de experto):

| Modelo | Tarea | Precisión |
|---|---|---|
| basal_PrzetargiPL_4.5B (adaptador LoRA) | Decisión GO/NO-GO/MAYBE | 87,2 % (170/195) |
| Remek/basal-1.5-4.5B (base sin entrenar) | Decisión GO/NO-GO/MAYBE | 41,0 % |
| GLM-5.3 vía API (sin ajuste para la tarea) | Decisión GO/NO-GO/MAYBE | 71,3 % |
| Azar (una de tres clases) | Decisión GO/NO-GO/MAYBE | 33,3 % |

Observaciones del autor sobre errores: cero casos de NO-GO clasificados como GO; el error más frecuente es GO clasificado como MAYBE (10 casos), lo que el autor interpreta como una postura conservadora. El mejor checkpoint de validación (86,7 %) se alcanzó a los 250 pasos de los 764 totales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un modelo base de 4,5B en fp16 se requerirían aproximadamente 9-10 GB de VRAM, y en cuantización de 4 bits alrededor de 3-4 GB (estimación general, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamaño del modelo base, sería desplegable en GPUs consumer de gama alta (por ejemplo, RTX 4090) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en GPU consumer: previsiblemente sí, en función de la cuantización del modelo base; no confirmado.
- Opciones de despliegue: no especificadas. Al ser un adaptador PEFT sobre un modelo de 4,5B, sería compatible con frameworks de inferencia estándar (vLLM, TGI, llama.cpp/Ollama tras conversión a GGUF), aunque el autor no documenta ninguna.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basal_PrzetargiPL_4.5B | 4,5B (base) + adaptador LoRA | No disponible | 87,2 % (N=195) | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Remek/basal-1.5-4.5B | 4,5B | No disponible | 41,0 % (N=195) | No disponible | Hugging Face |
| GLM-5.3 (API) | No disponible | No disponible | 71,3 % (N=195) | No disponible | API comercial |
| cenkierpiotr/Przetargi-PL-4B | 4B (según nombre) | No disponible | No disponible | No disponible | Hugging Face (extractor, tarea distinta) |

La comparativa se limita a los puntos de referencia que el autor incluye en la model card; no se dispone de datos de otros clasificadores especializados en licitaciones públicas polacas.

## Limitaciones y advertencias

- El modelo no funciona de forma autónoma: depende de la extracción JSON previa de `Przetargi-PL-4B` y del perfil de cartera de la empresa como entradas.
- Solo soporta polaco; no se documenta capacidad multilingüe.
- La precisión del 87,2 % está declarada por el autor y marcada como no verificada (`verified: false`); el conjunto de evaluación es propio (N=195) y no un benchmark público estándar.
- El error más frecuente es clasificar como MAYBE licitaciones que son GO, lo que puede generar revisión manual adicional.
- No se documentan sesgos conocidos, riesgo de alucinación (la salida es una etiqueta restringida) ni longitud de contexto máxima.
- Licencia Apache 2.0 en el adaptador; no se especifica la licencia del modelo base `Remek/basal-1.5-4.5B`, que debe verificarse antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; es un modelo recién publicado sin validación externa.
- No se documentan requisitos de hardware ni opciones de despliegue probadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cenkierpiotr/basal_PrzetargiPL_4.5B
- Modelo base: https://huggingface.co/Remek/basal-1.5-4.5B
- Extractor del ecosistema: https://huggingface.co/cenkierpiotr/Przetargi-PL-4B
- Versión en inglés de la model card: README.en.md (referenciada en el repositorio del modelo)
