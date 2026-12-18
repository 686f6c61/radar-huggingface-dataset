# metafloor-ai/manifest-signals-2b-v0.7

## Resumen

manifest-signals-2b-v0.7 es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por metafloor-ai como parte de la familia Manifest v0.7. Su proposito es actuar como analista de senales externas para ejecutivos de cadena de suministro: responde preguntas sobre el impacto de senales externas (fletes, politica comercial, cuellos de botella, riesgos, materias primas, energia, divisas, tipos de interes, demanda) sobre una empresa concreta, derivando la exposicion, el momento temporal, el dinero en juego y una recomendacion de actuar, vigilar o ignorar.

El adaptador se entrena sobre Qwen3.5-2B (arquitectura transformer con atencion lineal, segun se desprende del entrenamiento sobre proyecciones in_proj_qkv, in_proj_z y out_proj). El repositorio ocupa 0,1 GB y el archivo del adaptador pesa 63 MB. La propuesta de valor es que un modelo de 2B parametros con este ajuste supera al modelo base y a Qwen3.5-4B en las tareas de evaluacion especificas del dominio.

Es relevante ahora porque demuestra que un ajuste LoRA de bajo coste (0,6 horas de GPU en total) puede transformar un modelo pequeno en un especialista de dominio con rendimiento superior a modelos del doble de tamano en tareas estructuradas de analisis financiero y de cadena de suministro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion lineal (adaptador LoRA sobre Qwen/Qwen3.5-2B) |
| Parametros totales | 2B (modelo base); adaptador LoRA de 63 MB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en safetensors, bf16) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16, alpha 16 y dropout 0,05 aplicado sobre las proyecciones q_proj, k_proj, v_proj y o_proj de la atencion, las proyecciones in_proj_qkv, in_proj_z y out_proj de la atencion lineal, y las proyecciones gate_proj, up_proj y down_proj del MLP de Qwen3.5-2B. El entrenamiento se realizo con transformers 5.5.0, peft 0.20.0, kernels de flash-linear-attention y precision bf16, con un coste total de 0,6 horas de GPU.

El proceso de entrenamiento tuvo dos etapas de SFT. La primera partio del modelo base con 1.784 registros de senales (preguntas ejecutivas sobre una senal externa con respuestas de razonamiento verificado, con thinking activado), 3 epocas, learning rate 2e-4, 168 pasos, 2,0M tokens por epoca y una perdida de entrenamiento media de 0,718 (dev final 0,600). La segunda etapa continuo con los mismos registros en el formato de prompt de la prueba, terminando con un bloque `name: value`, con perdida sobre toda la respuesta, 1 epoca, learning rate 1e-4, 64 pasos, 2,5M tokens por epoca y perdida de entrenamiento media de 0,519 (dev final 0,546). Ambas etapas se ejecutaron en una GPU alquilada de 16 GB o mas.

## Capacidades

- Generacion de texto y razonamiento estructurado con modo thinking activado (etiquetas think).
- Analisis de senales externas aplicadas a una empresa: exposicion, momento temporal, impacto monetario y recomendacion de actuar, vigilar o ignorar.
- Produccion de salidas maquina-legibles mediante lineas `name: value` al final de cada respuesta.
- Razonamiento multi-paso dentro del bloque de pensamiento antes de la respuesta final.
- Capacidad de seguir instrucciones de formato estrictas: el modelo cierra todas las respuestas con las lineas `name: value` solicitadas en el 100% de las tareas evaluadas.
- Soporte de tool calling / function calling: no disponible.
- Capacidad de agentes: no disponible.
- Capacidades multilingues: solo ingles (en).
- Capacidades especiales: modo thinking, salida estructurada `name: value`, analisis de riesgo financiero y de cadena de suministro.

## Casos de uso

- Analisis ejecutivo de exposicion a senales externas: el modelo recibe los datos de una empresa y una senal externa (por ejemplo, un cambio en tarifas de flete o una politica comercial) y devuelve la exposicion, el momento temporal, el dinero en juego y una recomendacion de actuar, vigilar o ignorar. Es adecuado porque fue entrenado especificamente para este flujo y produce salidas estructuradas verificables.
- Generacion de informes de riesgo de cadena de suministro: integrado en un pipeline que alimenta datos de la empresa y senales de mercado, el modelo produce un informe con cifras verificables en formato `name: value` que puede parsearse automaticamente para alimentar dashboards o sistemas de alerta.
- Evaluacion de impacto de politica comercial: dado un cambio regulatorio o arancelario y los datos de una empresa, el modelo estima la exposicion y el impacto monetario, permitiendo priorizar acciones antes de que el cambio entre en vigor.
- Analisis de riesgo de materias primas y energia: el modelo cuantifica la exposicion de una empresa a variaciones de precios de materias primas o energia y sugiere si la senal requiere accion inmediata o solo vigilancia.
- Soporte a la toma de decisiones en tesoreria: con senales de divisas y tipos de interes, el modelo evalua el impacto sobre la empresa y recomienda coberturas o acciones, con cifras estructuradas para su validacion por el equipo financiero.
- Clasificacion y priorizacion de senales en un flujo de trabajo: el modelo puede procesar multiples senales y emitir un veredicto (actuar, vigilar, ignorar) por cada una, lo que permite automatizar la triage de alertas en un equipo de riesgo.
- Generacion de respuestas ejecutivas en un asistente interno: el modelo puede integrarse en un chatbot interno que responde preguntas de ejecutivos sobre el impacto de senales externas en su empresa, con razonamiento visible en el bloque think y respuesta final estructurada.

## Benchmarks y rendimiento

| Test | Modelo base | Items | Base | Este modelo | Ganancia (IC 95%) | Relativo | Mejor / igual / peor que base |
|---|---|---|---|---|---|---|---|
| Signal tasks (SIG-200) | Qwen3.5-2B | 200 | 5,5 | 63,4 | +57,9 (+52,9 a +63,1) | - | 89% / 10% / 0% |
| Signal tasks (SIG-200), base con 2o turno para listar cifras | Qwen3.5-2B | 200 | 6,2 | 63,4 | +57,2 (+52,1 a +62,5) | - | 88% / 12% / 0% |
| Signal tasks (SIG-200) | Qwen3.5-4B | 200 | 18,6 | 63,4 | +44,9 (+39,7 a +50,1) | 3,4x | 82% / 16% / 2% |

| Test | Comparado con | Items | Su puntuacion | Este modelo | Diferencia (IC 95%) | Mejor / igual / peor |
|---|---|---|---|---|---|---|
| Signal tasks (SIG-200) | Manifest v0.6 2B (manifest-orchestrator-2b) | 200 | 5,4 | 63,4 | +58,1 (+53,2 a +63,3) | 90% / 8% / 1% |

Las puntuaciones son de 0 a 100. La ganancia es la diferencia media por item en los mismos items; el IC 95% proviene de 2.000 remuestreos bootstrap. La evaluacion se realizo con decodificacion greedy, thinking activado en este modelo y desactivado en el base (su mejor configuracion), con un presupuesto de 1.536 tokens para este modelo (extendido a 4.096 en 2 de 200 respuestas cortadas) y 2.048 para el base (14 de 200 respuestas del base alcanzaron el limite). La calificacion se realizo por codigo: cada numero requerido debe estar dentro de la tolerancia de un oraculo de codigo, mas la etiqueta de veredicto.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA pesa 63 MB y se aplica sobre Qwen3.5-2B en bf16; se estima un requisito de VRAM en torno a 4-6 GB para el modelo base en bf16 mas el adaptador, aunque no se proporciona una cifra oficial.
- GPU recomendadas: el entrenamiento se realizo en una GPU alquilada de 16 GB o mas. Para inferencia, cualquier GPU con al menos 6-8 GB de VRAM deberia ser suficiente para el modelo base en bf16.
- Cabe en GPU consumer: si, en GPUs consumer con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070) en bf16 o con cuantizacion.
- Opciones de despliegue: transformers con peft (requiere transformers 5.5.0 y peft 0.20.0), kernels de flash-linear-attention. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en SIG-200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| manifest-signals-2b-v0.7 | 2B (base) + LoRA 63 MB | no disponible | 63,4 | Apache 2.0 | Hugging Face (PEFT) |
| Qwen3.5-2B (base) | 2B | no disponible | 5,5 | no disponible | Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | 18,6 | no disponible | Hugging Face |
| Manifest v0.6 2B (manifest-orchestrator-2b) | 2B (base) + LoRA | no disponible | 5,4 | no disponible | Hugging Face |

La comparativa se limita a los modelos evaluados en la misma prueba SIG-200. No se dispone de datos de otros modelos de la misma categoria fuera de esta familia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: el modelo produce cifras y veredictos que se evaluan contra un oraculo de codigo, pero no se documenta el comportamiento fuera del dominio de entrenamiento; en produccion debe validarse la salida numerica.
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion. El modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse.
- Caveats para produccion: el modelo debe ejecutarse con thinking activado (fue entrenado y evaluado asi); el prompt debe colocar los datos de la empresa primero y la pregunta despues en un unico turno de usuario; para salidas maquina-legibles debe terminarse el turno de usuario con la lista de salidas deseadas (nombre, unidad, significado); el modelo requiere transformers 5.5.0 y peft 0.20.0; el rendimiento se ha medido solo en tareas sinteticas del mismo motor de escenarios que los datos de entrenamiento (aunque con flujo aleatorio separado), por lo que la generalizacion a datos reales no esta verificada; el adaptador no incluye los pesos del modelo base, que deben descargarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/metafloor-ai/manifest-signals-2b-v0.7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del modelo anterior: manifest-orchestrator-2b (referenciado en la model card, sin URL directa disponible)
