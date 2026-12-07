# eduardoworrel/S5-nano-LGPD-LoRA

## Resumen

S5-nano-LGPD-LoRA es un adaptador LoRA con cabecera de tipo pointer entrenado sobre el modelo base maritaca-ai/S5-nano, desarrollado por el usuario eduardoworrel. Resuelve una tarea muy concreta: dado un fragmento de texto en portugues y un requisito de transparencia, determina si el pasaje aborda o no dicho requisito, respondiendo "Sim" o "Nao" en un unico forward pass, acompanado de una probabilidad y un margen de decision. El modelo esta especializado en la Ley General de Proteccion de Datos brasilena (LGPD).

La relevancia del modelo reside en su enfoque de "System 1": en lugar de generar texto autoregresivamente, utiliza una cabecera pointer que calcula la probabilidad de cada opcion mediante un producto escalar entre el estado oculto en el token de decision y el estado oculto al final de cada opcion. Esto permite decisiones tipadas, rapidas y con un margen cuantificable, adecuadas para clasificacion de politicas de privacidad y despliegue en navegador mediante la libreria s1s2 con pesos ONNX int4.

El adaptador es ligero (repo de 0,1 GB), se distribuye bajo licencia CC BY 4.0 y esta pensado como complemento del modelo base Apache-2.0 de Maritaca AI. Su evaluacion se limita a un conjunto de test retenido de politicas brasilenas, con transferencia zero-shot a GDPR y CCPA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (base S5-nano) + cabecera pointer (q/k, dim 256) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, fp32 (merge); ONNX int4 disponible en el repo hermano |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (adaptador LoRA + head.safetensors); ONNX int4 en repo separado |

## Arquitectura y entrenamiento

El modelo parte de maritaca-ai/S5-nano, un transformer decoder de Maritaca AI, sobre el que se aplica un adaptador LoRA y una cabecera pointer independiente. La cabecera calcula P(opcion) = softmax_k(q(h_decide) · k(h_option_end) / 16), es decir, un producto escalar entre el estado oculto en el token de decision y el estado oculto al final de cada opcion candidata ("Sim" y "Nao"), normalizado por temperatura. Este diseno evita la generacion autoregresiva y produce una decision tipada con probabilidad y margen en un solo forward pass.

El entrenamiento se realizo exclusivamente sobre politicas de privacidad brasilenas del corpus Claudinha (Tocchini et al., Zenodo 13371639), con un anotador por clausula. Se complemento con datos sinteticos Kev (legacy_policy, composicional) generados por codigo Kev. La variante evaluada en la model card es `lgpd_only` (1 epoca, merge en bf16); existe otra variante `lgpd_only_k` (2 epocas, merge en fp32) que no fue evaluada en el test retenido. No se aplico RLHF ni DPO; el ajuste es supervisado sobre la tarea de clasificacion binaria.

## Capacidades

- Clasificacion binaria de cumplimiento de requisitos de transparencia en politicas de privacidad (Sim/Nao).
- Salida tipada con probabilidad y margen de decision por forward pass.
- Decision en un unico paso (System 1), sin generacion autoregresiva.
- Transferencia zero-shot a marcos normativos en ingles (GDPR, CCPA).
- Soporte de inferencia en navegador mediante ONNX int4 y WebGPU a traves de la libreria s1s2.
- Capacidad de "System 2 on demand" y politica de margen segun el patron S1S2.
- No soporta tool calling, function calling ni razonamiento multi-paso general.
- No dispone de capacidades de vision ni audio.

## Casos de uso

- Auditoria automatizada de politicas de privacidad: dado un documento LGPD y una lista de requisitos de transparencia, el modelo clasifica cada clausula como cubierta o no cubierta, generando un informe de cobertura con probabilidades y margenes para revision humana.
- Triaje en bufetes y departamentos de compliance: filtrado rapido de politicas de privacidad para identificar que requisitos requieren atencion legal, reduciendo el volumen de revision manual.
- Extension a marcos europeos y estadounidenses: gracias a la transferencia zero-shot a GDPR y CCPA, puede usarse como primer filtro en ingles sin reentrenamiento, con validacion posterior.
- Despliegue en navegador para herramientas de autoevaluacion: mediante el repo ONNX int4 y la libreria s1s2, permite que un usuario pegue su politica y obtenga una evaluacion de cobertura sin enviar datos a un servidor.
- Monitorizacion continua de cambios normativos: integrado en pipelines que detectan actualizaciones en politicas publicadas y reevaluan la cobertura de requisitos automaticamente.
- Investigacion en clasificacion de texto juridico: sirve como baseline reproducible para experimentos de cabeceras pointer y decisiones tipadas frente a generacion autoregresiva.
- Generacion de datasets etiquetados: las salidas con margen permiten seleccionar casos de alta confianza para anotacion automatica y de baja confianza para revision humana.

## Benchmarks y rendimiento

Resultados en conjunto de test retenido, balanced accuracy de la cabecera pointer, bf16, variante `lgpd_only` (1 epoca, merge en bf16):

| Conjunto de test | Balanced accuracy (%) |
|---|---|
| LGPD (portugues), n = 802 | 81,2 |
| GDPR (ingles, transferencia zero-shot), n = 558 | 83,3 |
| CCPA (ingles, transferencia zero-shot), n = 420 | 81,0 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el adaptador ocupa 0,1 GB y el modelo base S5-nano determina el consumo principal.
- GPU recomendadas: no disponibles en la informacion proporcionada; cualquier GPU capaz de ejecutar el modelo base en bf16 o el ONNX int4 en WebGPU.
- Cabe en GPU de consumo: si, mediante la variante ONNX int4 para navegador; el requisito concreto depende del modelo base.
- Opciones de despliegue: transformers + peft (bf16/fp32), ONNX Runtime WebGPU via libreria s1s2; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el diseno de un solo forward pass sugiere baja latencia frente a generacion autoregresiva, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| S5-nano-LGPD-LoRA | no disponible (adaptador) | no disponible | LoRA + pointer head, clasificacion binaria | CC BY 4.0 | Hugging Face |
| alias3-web (Alias Robotics) | no disponible | no disponible | Precursor, System 1/System 2 en navegador | no disponible | Hugging Face |
| Modelo base maritaca-ai/S5-nano | no disponible | no disponible | Transformer decoder generativo | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente con politicas de privacidad brasilenas (Claudinha, un anotador por clausula); GDPR y CCPA nunca se usaron en entrenamiento, solo en evaluacion zero-shot.
- La cabecera fue entrenada exactamente con las palabras "Sim" y "Nao"; traducciones u otras variantes cambian el prompt y no funcionan.
- Indica si un pasaje aborda un requisito de transparencia, no si la politica cumple la ley; no constituye asesoramiento legal.
- Riesgo de alucinacion no evaluado de forma especifica; al ser clasificacion binaria con margen, el riesgo se manifiesta como falsos positivos o negativos.
- Sesgos conocidos: no documentados en la informacion disponible; el corpus de origen y el anotador unico pueden introducir sesgo de anotacion.
- Limitaciones de idioma: solo portugues e ingles; el rendimiento en otros idiomas no esta caracterizado.
- Licencia CC BY 4.0 permite uso comercial con atribucion; deben mantenerse las atribuciones del corpus Claudinha, los datos Kev y el modelo base Apache-2.0.
- La variante `lgpd_only_k` no fue evaluada en el test retenido; su uso en produccion carece de validacion publicada.
- Para produccion se recomienda calibrar la politica de margen y validar con datos propios antes de automatizar decisiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eduardoworrel/S5-nano-LGPD-LoRA
- Repo ONNX int4 para navegador: https://huggingface.co/eduardoworrel/S5-nano-LGPD-ONNX-genai-int4-S1S2
- Modelo base: https://huggingface.co/maritaca-ai/S5-nano
- Libreria s1s2: https://github.com/eduardoworrel/s1s2
- Corpus Claudinha: https://zenodo.org/records/13371639
- Codigo Kev (pointer head y receta): https://github.com/jaredpalmer/kev
- Precursor alias3-web: https://huggingface.co/aliasrobotics/alias3-web
- Paper Browser Immune System: https://arxiv.org/abs/2611.15302
