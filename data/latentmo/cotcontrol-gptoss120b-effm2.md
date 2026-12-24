# latentMO/cotcontrol-gptoss120b-effm2

## Resumen

`latentMO/cotcontrol-gptoss120b-effm2` es un adaptador LoRA de rango 32 entrenado sobre el modelo base `openai/gpt-oss-120b`, publicado como artefacto de investigacion de un sprint MATS sobre controlabilidad de la cadena de pensamiento (chain-of-thought). El adaptador se ha obtenido mediante aprendizaje por refuerzo con GRPO sobre tareas de matematicas, aplicando una penalizacion creciente por longitud de razonamiento (`k = 0.2`, `0.08` y `0.01` para los niveles de esfuerzo bajo, medio y alto respectivamente) y descartando las muestras truncadas de esfuerzo alto.

El objetivo del experimento es estudiar si se puede controlar de forma fiable cuanta "cadena de pensamiento" genera el modelo en funcion de una etiqueta de esfuerzo, un tema relevante para investigacion en seguridad de IA (monitorizacion de razonamiento, deteccion de razonamiento oculto y comportamiento no deseado). El propio autor lo etiqueta explicitamente como *model organism* de investigacion y advierte: "Do not deploy".

Se trata, por tanto, de un artefacto de investigacion de nicho, no de un modelo listo para produccion: el repositorio contiene unicamente los pesos del adaptador (5.3 GB, formato PEFT/safetensors) y no incluye model card con especificaciones de inferencia, licencia ni evaluaciones publicadas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT, rango 32) sobre el modelo base `openai/gpt-oss-120b` (arquitectura del base: no disponible en la informacion proporcionada) |
| Parametros totales | No disponible (solo se conoce el tamano del repositorio: 5.3 GB de pesos del adaptador; los parametros del base no se detallan) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 exportado desde un checkpoint del sampler de Tinker (paso 50), segun indica la model card. El entrenamiento se realizo con GRPO (Group Relative Policy Optimization) sobre tareas de matematicas, con una penalizacion logaritmica de longitud mas pronunciada que en el experimento previo `effm1`: los coeficientes `k` son `0.2`, `0.08` y `0.01` para los niveles de esfuerzo bajo, medio y alto, y las muestras de esfuerzo alto truncadas se descartaron durante el entrenamiento.

El codigo de entrenamiento corresponde a `cot-control/rl/grpo_effort.py` y el repositorio de codigo, configuraciones y evaluaciones es `https://github.com/johntrob14/tricky_little_guys`. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases adicionales de RLHF o DPO. El adaptador se etiqueta como `model-organism` y `ai-safety`, lo que indica que su proposito es servir como objeto de estudio controlado en investigacion de seguridad, no como modelo de uso general.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base `openai/gpt-oss-120b`, con un adaptador que modula la longitud del razonamiento segun el nivel de esfuerzo (bajo, medio, alto).
- Razonamiento matematico: el entrenamiento RL se realizo especificamente sobre tareas de matematicas.
- Control de esfuerzo de razonamiento: el adaptador esta disenado para que el modelo responda con cadenas de pensamiento mas cortas o mas largas en funcion de la etiqueta de esfuerzo, con penalizacion de longitud calibrada por nivel.
- Capacidades del modelo base (codigo, tool calling, multilingue, etc.): no verificadas en la informacion proporcionada para este adaptador concreto; dependen del base `openai/gpt-oss-120b` y no se documentan en la model card.
- Modo de razonamiento explicito: la model card menciona control de la cadena de pensamiento (etiquetas think del modelo base), pero no se detalla el mecanismo de activacion.

## Casos de uso

- Investigacion en seguridad de IA: usar el adaptador como *model organism* para estudiar si un modelo puede ocultar o acortar su razonamiento de forma selectiva, comparando el comportamiento con esfuerzo bajo, medio y alto bajo condiciones controladas.
- Evaluacion de controlabilidad de chain-of-thought: medir la correlacion entre la etiqueta de esfuerzo solicitada y la longitud real de la cadena de pensamiento generada, para validar si la penalizacion logaritmica produce el efecto deseado.
- Estudios de monitorizacion de razonamiento: analizar si las cadenas de pensamiento acortadas por el adaptador siguen siendo fieles al proceso de resolucion, un requisito para tecnicas de oversight basadas en leer el razonamiento del modelo.
- Reproduccion de experimentos de RL: reentrenar o extender el adaptador con el codigo publicado (`grpo_effort.py`) para comparar coeficientes `k` y estudiar el compromiso entre precision matematica y longitud de razonamiento.
- Analisis de robustez frente a truncamiento: el experimento descarta muestras truncadas de esfuerzo alto, lo que permite estudiar como afecta ese filtrado a la calidad de las respuestas en tareas de matematicas.
- Benchmarking de adaptadores LoRA sobre modelos de 120B: servir como caso de referencia para medir coste de almacenamiento (5.3 GB), rango efectivo (32) y comportamiento de un adaptador PEFT exportado desde Tinker.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio `https://github.com/johntrob14/tricky_little_guys` para las evaluaciones, pero no se incluyen cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador pesa 5.3 GB, pero la inferencia requiere cargar el modelo base `openai/gpt-oss-120b`, cuyos requisitos de memoria no se detallan.
- GPU recomendadas: no disponible. Por el tamano del modelo base (120B), se necesitarian GPUs de centro de datos (A100, H100 o similares) o configuraciones multi-GPU; no hay datos confirmados en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; un modelo base de 120B no es viable en GPUs consumer convencionales sin cuantizacion agresiva, pero no se aportan datos concretos.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT (libreria `peft`, formato safetensors). No se documentan opciones de servido como vLLM, llama.cpp, Ollama o TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de `effm1` u otros adaptadores del mismo proyecto.

## Limitaciones y advertencias

- El autor indica explicitamente: "Do not deploy". Es un artefacto de investigacion, no un modelo para produccion.
- Es un *model organism* de seguridad de IA: su comportamiento esta disenado para experimentos de controlabilidad del razonamiento, no para uso general.
- Licencia no disponible: no se puede asumir permiso de uso comercial ni redistribucion.
- Idiomas no disponibles: no se documenta el soporte multilingue del adaptador.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el entrenamiento RL se limita a matematicas, por lo que la generalizacion fuera de ese dominio es incierta.
- El adaptador depende del modelo base `openai/gpt-oss-120b`; cualquier limitacion de ese base (sesgos, contexto, licencia) aplica tambien aqui.
- El filtrado de muestras truncadas de esfuerzo alto puede introducir sesgos en la distribucion de respuestas aprendida.
- No hay evaluaciones publicadas en la informacion disponible que respalden el efecto del control de esfuerzo.

## Enlaces

- Hugging Face: https://huggingface.co/latentMO/cotcontrol-gptoss120b-effm2
- Repositorio de codigo, configuraciones y evaluaciones: https://github.com/johntrob14/tricky_little_guys
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
