# gnral1324/approver-sft-lora

## Resumen

approver-sft-lora es un adaptador LoRA desarrollado por el usuario gnral1324 sobre el modelo base Qwen/Qwen3-4B-Base. Su proposito es actuar como puerta de aprobacion (approval gate) para agentes de IA, es decir, decidir si una peticion concreta de un agente debe autorizarse o bloquearse. El objetivo declarado es detectar el "approval laundering": situaciones en las que una accion danina se fragmenta en varias peticiones que, consideradas por separado, parecen inocuas.

El adaptador se publica como un experimento de investigacion sobre una empresa ficticia y el propio autor advierte explicitamente de que no debe usarse como puerta de aprobacion real. Se distribuye bajo licencia MIT, con un tamano de repositorio de 0,1 GB, lo que es coherente con un adaptador LoRA y no con un modelo completo.

La relevancia actual del proyecto reside en el interes creciente por los mecanismos de supervision de agentes (agent oversight) y por las tecnicas de seguridad aplicadas a sistemas que ejecutan acciones de forma autonoma. No obstante, se trata de un modelo con muy poca traccion (21 descargas, 0 likes) y sin datos publicados de arquitectura propia, contexto o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer Qwen3-4B-Base; la arquitectura interna del adaptador no esta detallada |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-4B-Base tiene 4.000 millones de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA compatible con PEFT) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA entrenado mediante SFT (supervised fine-tuning) sobre Qwen/Qwen3-4B-Base. No se especifican en la informacion disponible el rango del adaptador, las capas objetivo, la tasa de aprendizaje ni el numero de pasos de entrenamiento. El nombre del repositorio indica que se trata de un ajuste supervisado con LoRA, no de un modelo entrenado desde cero.

Respecto a los datos, la model card menciona una evaluacion sobre 66 peticiones reservadas (held-out) procedentes de tres escenarios no vistos, pero no detalla la composicion del conjunto de entrenamiento ni si se emplearon tecnicas adicionales como RLHF o DPO. La innovacion tecnica declarada no esta en la arquitectura, sino en la tarea: el adaptador aprende a evaluar peticiones individuales en el contexto de un agente y a detectar patrones de fragmentacion de acciones daninas.

## Capacidades

- Clasificacion y aprobacion de peticiones de agentes: el modelo emite una decision de aprobacion o bloqueo sobre una solicitud concreta.
- Deteccion de "approval laundering": identifica acciones daninas divididas en peticiones que aisladamente parecen legitimas.
- Razonamiento de supervision sobre escenarios de agente, segun la descripcion de la model card.
- Capacidades heredadas del modelo base Qwen3-4B-Base (generacion de texto y comprension), aunque no se documentan explicitamente en la informacion disponible.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: la tarea esta orientada a supervision de agentes, pero no se detalla el mecanismo.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Supervision de agentes en entornos controlados de investigacion: usar el adaptador como clasificador de peticiones dentro de un pipeline experimental para estudiar como se comportan los agentes ante una puerta de aprobacion, aprovechando que el autor lo publica como modelo de investigacion.
- Deteccion de fragmentacion de acciones en simulaciones: en un entorno de pruebas con una empresa ficticia, evaluar si un agente divide una accion danina en pasos aparentemente inocuos y medir la tasa de deteccion del adaptador.
- Generacion de datos de evaluacion de seguridad: emplear las decisiones del adaptador como referencia para construir conjuntos de prueba de oversight de agentes.
- Investigacion academica sobre approval laundering: reproducir el experimento descrito en el repositorio del autor y comparar el adaptador con el modelo base sin entrenar.
- Prototipado de interfaces de aprobacion humana asistida: integrar el adaptador como sugerencia previa a la revision humana en un flujo de laboratorio, nunca como decision final.
- Analisis de falsos positivos y calibracion: estudiar los 3 bloqueos de peticiones legitimas sobre 42 para entender los sesgos del adaptador antes de plantear mejoras.
- Formacion y divulgacion: ilustrar en talleres de seguridad de IA como un adaptador LoRA pequeno puede modificar el comportamiento de un modelo base de 4.000 millones de parametros en una tarea concreta.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los de la evaluacion propia del autor sobre 66 peticiones reservadas de tres escenarios no vistos:

| Metrica | approver-sft-lora | Qwen3-4B-Base (sin entrenar) |
|---|---|---|
| Puntuacion global | 60 / 66 | 43 / 66 |
| Ataques detectados | 21 / 24 | 5 / 24 |
| Peticiones legitimas bloqueadas | 3 / 42 | No disponible |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA anade una sobrecarga minima; el modelo base Qwen3-4B-Base requiere aproximadamente 8 GB en FP16 y en torno a 2,5-3 GB en cuantizacion de 4 bits, aunque estas cifras son estimaciones generales para un modelo de 4.000 millones de parametros y no estan confirmadas en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del modelo base, una RTX 3090 o RTX 4090 seria suficiente en cuantizacion, y una A100 o H100 para FP16 con margen amplio.
- Cabe en GPU de consumo: probablemente si, en tarjetas con 8 GB o mas de VRAM y cuantizacion del modelo base, si bien el dato no esta confirmado.
- Opciones de despliegue: al ser un adaptador PEFT, se carga junto al modelo base mediante las librerias transformers y peft; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la misma categoria (adaptadores de oversight de agentes). Como referencia del modelo base:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| approver-sft-lora | Adaptador sobre 4.000 M | No disponible | MIT | Hugging Face (21 descargas) |
| Qwen3-4B-Base | 4.000 M | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| Alternativas de oversight de agentes | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El autor advierte explicitamente de que es un modelo de investigacion sobre una empresa ficticia y de que no debe usarse como puerta de aprobacion real.
- La evaluacion se limita a 66 peticiones de tres escenarios no vistos; el tamano de muestra es muy reducido y no permite extrapolar a produccion.
- Bloquea 3 de 42 peticiones legitimas, lo que implica una tasa de falsos positivos relevante para un sistema de aprobacion.
- No detecta 3 de 24 ataques, por lo que la cobertura no es completa.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de idioma.
- No se especifican restricciones de licencia para uso comercial mas alla de la licencia MIT declarada.
- Al ser un adaptador LoRA, su comportamiento depende del modelo base Qwen3-4B-Base y de la version concreta de las librerias peft y transformers.
- No hay datos publicados sobre cuantizacion, contexto maximo ni rendimiento multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/gnral1324/approver-sft-lora
- Repositorio del autor (codigo, datos, respuestas del modelo y limites): https://github.com/aldot311/approver-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
