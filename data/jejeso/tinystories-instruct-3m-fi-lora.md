# jejeso/TinyStories-Instruct-3M-FI-LoRA

## Resumen

TinyStories-Instruct-3M-FI-LoRA es un adaptador LoRA (PEFT) desarrollado por jejeso, publicado bajo la marca KrynexAI, que se aplica sobre el modelo base `roneneldan/TinyStories-Instruct-3M`, un transformer GPT-Neo de apenas 3 millones de parametros entrenado originalmente para generar historias infantiles en ingles. El adaptador ajusta ese modelo base para que siga instrucciones sencillas en finlandes, un experimento de bajo coste computacional.

La relevancia de esta ficha es acotada: se trata de una publicacion experimental pequena (0 descargas y 0 likes en el momento de la consulta, repositorio de 0,0 GB), entrenada con LoRA de rango 16 en NumPy puro sobre 6.000 ejemplos sinteticos de finlandes. Su interes tecnico radica en demostrar un flujo de entrenamiento LoRA sin PyTorch (tiempo de entrenamiento de unos 33 minutos en CPU de telefono) y en servir como caso de estudio de adaptacion linguistica de modelos ultrapequenos, no como una herramienta lista para produccion.

No resuelve problemas de calidad factual ni razonamiento: el modelo base de 3M de parametros y el dataset sintetico basado en plantillas condicionan fuertemente la salida. Cualquier uso debe considerarse demostrativo o de investigacion sobre eficiencia de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT-Neo (modelo base) con adaptador LoRA PEFT |
| Parametros totales | 3M (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |
| Libreria | PEFT |
| Rank / alpha de LoRA | r=16 / alpha=32 |
| Modulos objetivo | `q_proj`, `k_proj`, `v_proj`, `out_proj`, `c_fc`, `c_proj` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `roneneldan/TinyStories-Instruct-3M`, un transformer causal de arquitectura GPT-Neo de 3 millones de parametros. El adaptador LoRA tine rango 16 y alpha 32, e interviene los modulos de atencion y de la capa feed-forward (`q_proj`, `k_proj`, `v_proj`, `out_proj`, `c_fc`, `c_proj`), lo que permite ajustar el comportamiento del modelo base sin modificar sus pesos originales.

El entrenamiento se realizo en NumPy puro, sin bucle de entrenamiento de PyTorch, sobre un subconjunto de 6.000 ejemplos sinteticos del dataset `jejeso/suomi-synth-instruct-250k`, durante 1 epoca. La perdida de evaluacion paso de 10,9603 a 3,9463 y el tiempo total de entrenamiento fue de aproximadamente 33 minutos en la CPU de un telefono movil. No se ha documentado el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto en finlandes a partir de instrucciones sencillas.
- Seguimiento basico de instrucciones de formato pregunta-respuesta (por ejemplo, prefijos `Kysy:` / `Vastaa:`).
- Produccion de respuestas cortas de estilo narrativo o conversacional simple, heredado del modelo base TinyStories.
- Capacidades multilingues limitadas practicamente a finlandes por el adaptador; el base esta entrenado en ingles.
- No se ha documentado soporte de tool calling ni de function calling.
- No se ha documentado capacidad de razonamiento multi-paso ni comportamiento de agente.
- No se ha documentado soporte de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Experimentacion academica sobre entrenamiento LoRA en NumPy puro: el adaptador sirve para reproducir un flujo de ajuste sin PyTorch y medir tiempos y perdidas en un entorno de CPU limitado.
- Pruebas de concepto de adaptacion linguistica: permite evaluar cuanto puede un modelo de 3M de parametros absorber instrucciones basicas en finlandes con LoRA de rango 16 y 6.000 ejemplos.
- Generacion de texto para prompts muy cortos en entornos sin GPU: al ser un modelo de 3M de parametros, puede ejecutarse en cualquier CPU para tareas de prototipado.
- Educacion sobre ajuste fino de modelos: ilustra la estructura de un adaptador PEFT, los modulos objetivo y el efecto del rank en el rendimiento.
- Evaluacion de datasets sinteticos: permite comparar la calidad de respuestas antes y despues del ajuste usando el dataset `suomi-synth-instruct-250k`.
- Pipeline de pruebas automatizadas de modelos pequenos: puede integrarse como caso de referencia para detectar regresiones en herramientas de carga de adaptadores PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo reportado es la perdida de evaluacion durante el entrenamiento, que paso de 10,9603 a 3,9463.

| Metrica | Valor |
|---|---|
| Eval loss inicial | 10,9603 |
| Eval loss final | 3,9463 |
| Ejemplos de entrenamiento | 6.000 |
| Epocas | 1 |
| Tiempo de entrenamiento | ~33 min (CPU de telefono) |
| Benchmarks estandar (MMLU, HumanEval, GSM8K) | No disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 3 millones de parametros el modelo base y el adaptador caben holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: innecesarias; el modelo puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer, incluso en aceleradores integrados.
- Opciones de despliegue: carga mediante la libreria PEFT y transformers; no se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No hay datos publicados en la informacion proporcionada que permitan comparar resultados con otros modelos de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyStories-Instruct-3M-FI-LoRA | 3M base + LoRA | No disponible | Eval loss 3,9463 | Apache 2.0 | Hugging Face |
| Referencias comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo base muy pequeno (3M de parametros) sumado a un adaptador LoRA pequeno: las respuestas pueden ser incorrectas, repetitivas o fuera de tema.
- Los datos de entrenamiento son sinteticos y basados en plantillas, lo que limite la diversidad linguistica y factual.
- Riesgo alto de alucinacion y de incoherencia en respuestas factuales.
- No debe utilizarse en casos medicos, legales, de seguridad critica ni como fuente de hechos.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el estado experimental del model card desaconseja su uso en produccion.
- Cobertura practicamente reducida al finlandes; capacidad en otros idiomas no documentada.
- El model card no reporta datos de sesgos ni evaluaciones eticas.
- El numero de descargas y likes es 0 en la fecha de consulta, lo que indica que es una publicacion reciente y sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jejeso/TinyStories-Instruct-3M-FI-LoRA
- Modelo base: https://huggingface.co/roneneldan/TinyStories-Instruct-3M
- Dataset de entrenamiento: https://huggingface.co/datasets/jejeso/suomi-synth-instruct-250k
- Organizacion KrynexAI: https://huggingface.co/KrynexAI
- Indice de publicaciones: https://huggingface.co/spaces/KrynexAI/public-release-index
- Adaptador relacionado (1M): https://huggingface.co/KrynexAI/TinyStories-Instruct-1M-FI-LoRA
