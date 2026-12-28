# gyubinh001/meddroid-v9-finetuned

## Resumen

MedDroid-v9 finetuned es un ajuste fino por continuacion de QLoRA sobre `google/medgemma-4b-it`, publicado por el usuario gyubinh001 como entrada del hackathon MedDroid-v9 (pista "Sharper Second Opinion"). El modelo parte del adaptador LoRA del organizador (`CryptoGod97/meddroid-v9-lora`) y se ha entrenado para responder al arnes de evaluacion `meddroid_eval.py` en su formato JSON exacto de dos partes, con senales de alarma estructuradas, una comprobacion explicita de anclaje y un diagnostico diferencial jerarquizado.

Se distribuye como un unico archivo GGUF cuantizado en Q4_K_M (2,49 GB) con la plantilla de chat de Gemma-3 embebida y `n_ctx_train = 131072`, ademas del delta LoRA en safetensors (59,7 MB). El entrenamiento se hizo sobre el split de entrenamiento de `zou-lab/MedCaseReasoning` (13.092 filas) con objetivos generados por un script determinista, sin datos generados por LLM ni APIs en la nube.

Es relevante porque demuestra un flujo completo de ajuste de un modelo medico de 4.000 millones de parametros en una unica Tesla T4 (3,70 h, 9,47 GB de pico) y su exportacion a GGUF para inferencia offline, algo alineado con el objetivo del hackathon de IA sin conexion para casos complejos. No obstante, la model card lo declara explicitamente como material de investigacion y educacion, no como dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma-3 (`general.architecture = gemma3`), base `google/medgemma-4b-it` con adaptador LoRA fusionado |
| Parametros totales | No disponible (el recuento del repo no esta verificado; el LoRA entrenable es de 14.901.248 parametros, 0,345 % del total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens de entrenamiento (`n_ctx_train = 131072`); la evaluacion se hizo con `n_ctx = 8192`; el entrenamiento uso 2.048 tokens (maximo medido 1.374, sin truncamiento) |
| Tipos de cuantizacion | GGUF Q4_K_M (stock, sin imatrix ni overrides por tensor); el LoRA se distribuye en safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `health-ai-developer-foundations` (terminos de Health AI Developer Foundations de Google) |
| Formato de pesos | GGUF (`meddroid-v9-finetuned-Q4_K_M.gguf`, 2.489.902.400 bytes) y safetensors (adaptador LoRA: `adapter/adapter_model.safetensors`, `adapter/adapter_config.json`) |

## Arquitectura y entrenamiento

La arquitectura es la de `google/medgemma-4b-it`, un transformer Gemma-3 de unos 4.000 millones de parametros, sobre el que se aplica un LoRA de rango 8, alpha 16 y dropout 0,05 que afecta solo a las capas de lenguaje (la torre de vision queda congelada). El ajuste se hizo con QLoRA en continuacion: base cuantizada en 4 bits NF4 con computo en fp16, perdida solo sobre la completacion, optimizador AdamW con lr 1e-4 coseno, 20 pasos de warmup hasta 1e-5, weight decay 0,01 y clipping de norma de gradiente a 1,0. Se ejecuto 1 epoca (736 pasos, ninguno omitido) con batch efectivo 8, en una Tesla T4 de 15,6 GB a 18,1 s/paso, 3,70 h en total y pico de memoria de 9,47 GB. La perdida paso de una media de 1.158 en los primeros 10 pasos a 0,342 en los ultimos 25.

Los datos de entrenamiento son exclusivamente publicos y declarados: el split de entrenamiento de `zou-lab/MedCaseReasoning` (13.092 filas, licencia MIT, informes de casos PMC de acceso abierto). Los objetivos se generaron con un constructor determinista (`build_sft.py`): 2.500 casos de entrenamiento produjeron 2.500 objetivos `p_dx` y 2.500 objetivos `p_qt` (salidas JSON de Second Opinion) mas 882 pares de preservacion de texto libre, para un total de 5.882 ejemplos. Los codigos ICD-10 se tomaron de tablas publicas de mapeo (CDC ICD-10-CM 2026 y WHO ICD-10 via `simple_icd_10`) con una expresion regular verificada automaticamente. Cada objetivo generado se valido con el arnes oficial `meddroid_eval.validate()`: 5.000 de 5.000 objetivos aceptados sin problemas de formato, y se descartaron 69 de 3.863 filas candidatas por falta de hechos extraibles o casos demasiado cortos. No se usaron datos externos, informes de casos de 2026, textos completos con copyright ni registros de pacientes.

La exportacion consistio en `merge_and_unload()` del LoRA sobre `unsloth/medgemma-4b-it` en bf16, conversion a GGUF f16 (7,77 GB) con `llama.cpp` tag `b13693` y cuantizacion posterior a Q4_K_M con `llama-quantize`. Carga verificada con `llama-cpp-python 0.3.37` (`Llama(model_path, n_ctx=8192, n_gpu_layers=-1)`).

## Capacidades

- Generacion de texto conversacional con la plantilla de chat de Gemma-3 embebida en el GGUF.
- Razonamiento clinico estructurado: devuelve un diagnostico diferencial jerarquizado con justificaciones, no un diagnostico unico.
- Salida en formato JSON de dos partes (`p_dx` y `p_qt`) compatible con el arnes `meddroid_eval.py`.
- Deteccion de senales de alarma (red flags) de forma estructurada.
- Comprobacion explicita de anclaje ("anchoring check") dentro del razonamiento.
- Uso de codigos ICD-10 en las respuestas, con respaldo a la categoria de 3 caracteres cuando el constructor no estaba seguro.
- Preservacion de conversacion en texto libre (882 pares de entrenamiento), no solo salida JSON.
- Capacidad multilingue: solo ingles.
- Capacidades de vision: la torre de vision del MedGemma base queda congelada en el LoRA y no se entrena; no disponible como capacidad verificada en esta variante.
- Compatible con endpoints (`endpoints_compatible` en los tags del repo).

## Casos de uso

- Segunda opinion clinica asistida en formato estructurado: el modelo emite un diferencial jerarquizado con justificaciones en el esquema de dos partes del arnes MedDroid-v9, lo que permite consumir la respuesta de forma programatica sin parseo heuristico.
- Evaluacion automatizada de razonamiento medico: dado el conjunto de utilidades `eval_val60_*.json` incluido en el repo, sirve como referencia reproducible para comparar ajustes sobre MedGemma en las mismas 60 cases retenidas.
- Despliegue offline en entornos sin conectividad: el GGUF Q4_K_M de 2,49 GB con `llama-cpp-python` ejecuta inferencia local en un portatil o en una sola GPU, alineado con el objetivo del hackathon "Offline AI for Complex Cases".
- Prototipado de asistentes medicos en investigacion: util como componente de generacion de hipotesis en estudios que necesitan salida con senales de alarma estructuradas y verificables por el arnes.
- Canalizacion con agentes: la salida JSON de dos partes y la comprobacion de anclaje permiten encadenar el modelo en un pipeline de varios pasos que agregue evidencia o filtre diferenciales e ICD-10.
- Generacion de datos sinteticos de evaluacion en investigacion: los pares de preservacion de texto libre (882) permiten usar el modelo tambien en modo conversacional, no solo en modo JSON estricto.
- Sistema de apoyo a la formacion medica: el modelo expone un diferencial razonado que puede usarse como material didactico en entornos controlados, siempre con supervision docente y sin valor clinico.

## Benchmarks y rendimiento

La model card incluye una seccion de evaluacion sobre el conjunto retenido `eval_val60` (n = 60, mismo arnes y mismos prompts, temperatura 0,2, top_k 40, top_p 0,95, `n_ctx = 8192`, formato de chat de Gemma, sin system prompt), con resultados por caso, problemas del validador, rango de coincidencia por palabras y tiempos, tanto para el modelo ajustado como para la linea base MedDroid-v9 en GGUF Q4_K_M. Sin embargo, los valores numericos concretos de esa evaluacion no aparecen en la informacion proporcionada.

| Metrica | Valor |
|---|---|
| Evaluacion retenida `eval_val60` (n = 60) | No disponible (archivos referenciados en el repo, cifras no incluidas en la informacion proporcionada) |
| MMLU, HumanEval, GSM8K | No disponibles |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El archivo GGUF Q4_K_M ocupa 2,49 GB, por lo que la VRAM necesaria para inferencia en 4 bits se situa en ese orden de magnitud mas el espacio de contexto.
- Entrenamiento: verificado en 1x Tesla T4 (15,6 GB) con pico de 9,47 GB y 18,1 s/paso durante 736 pasos (3,70 h).
- Inferencia: cualquier GPU consumidora con al menos 4 GB de VRAM libre deberia poder cargar el Q4_K_M; con `n_ctx = 8192` conviene margen adicional para la cache KV.
- GPUs recomendadas: no se indican especificaciones de produccion en la model card; el modelo cabe en consumer GPU (por ejemplo, RTX 3060/4060 con 8 GB o superiores) segun el tamano del archivo.
- Opciones de despliegue: `llama-cpp-python 0.3.37` (verificado), `llama.cpp` (tag `b13693` es el usado para la conversion), GGUF compatible con Ollama y otros runners de llama.cpp; el repo se marca como `endpoints_compatible`.
- Latencia y throughput: no disponibles; la evaluacion incluye tiempos por caso en `eval_val60_results.json`, pero las cifras no se han incluido en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MedDroid-v9 finetuned (este) | Base ~4B (LoRA 14,9 M entrenables) | 131.072 (entrenamiento); 8.192 en evaluacion | Health AI Developer Foundations | GGUF Q4_K_M + safetensors LoRA en Hugging Face (419 descargas) | Formato JSON de Second Opinion; solo ingles |
| `CryptoGod97/meddroid-v9-lora` (linea base) | Base ~4B, LoRA r=8/alpha=16 | No disponible | No disponible en la informacion | Hugging Face | Adaptador del organizador; punto de partida de este ajuste |
| `google/medgemma-4b-it` | ~4B | No disponible en la informacion | Health AI Developer Foundations | Hugging Face | Modelo base multimodal medico; torre de vision congelada en este ajuste |

No hay datos de rendimiento comparado (benchmarks) en la informacion disponible para establecer diferencias cuantitativas entre estas opciones.

## Limitaciones y advertencias

- La propia model card advierte: uso de investigacion y educacion exclusivamente, no es un dispositivo medico y no debe emplearse para decisiones clinicas.
- El modelo devuelve una lista jerarquizada de posibilidades con razones, nunca un diagnostico final; puede equivocarse y el clinico decide.
- Sesgos conocidos: no se documentan en la informacion proporcionada, pero al entrenar solo con informes de casos PMC en ingles los sesgos de seleccion de esas fuentes son esperables.
- Riesgo de alucinacion: inherente a modelos generativos de 4B cuantizados en 4 bits; aunque el entrenamiento fija el formato JSON y las reglas de ICD-10, el contenido clinico no esta verificado por un mecanismo externo.
- Limitaciones de idioma: solo ingles; no hay datos de rendimiento en castellano.
- Contexto: aunque el modelo declara 131.072 tokens de entrenamiento, el entrenamiento real uso 2.048 y la evaluacion 8.192, por lo que el rendimiento mas alla de ese rango no esta verificado.
- Restricciones de licencia: `health-ai-developer-foundations` impone condiciones de uso adicionales a las de una licencia permisiva; revisar los terminos antes de cualquier despliegue comercial.
- La torre de vision no se ha ajustado (congelada), por lo que el comportamiento multimodal de este GGUF no esta garantizado.
- Los pesos estan cuantizados a Q4_K_M sin imatrix ni ajustes por tensor; la perdida de calidad frente a f16 no se ha cuantificado en la informacion disponible.
- El repositorio tiene 0 likes y 419 descargas: adopcion baja y sin validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gyubinh001/meddroid-v9-finetuned
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Adaptador LoRA del organizador: https://huggingface.co/CryptoGod97/meddroid-v9-lora
- GGUF base MedDroid-v9: https://huggingface.co/CryptoGod97/meddroid-v9
- Conjunto de datos: https://huggingface.co/datasets/zou-lab/MedCaseReasoning
- Espejo no restringido usado como base de carga: https://huggingface.co/unsloth/medgemma-4b-it-unsloth-bnb-4bit
- Terminos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
