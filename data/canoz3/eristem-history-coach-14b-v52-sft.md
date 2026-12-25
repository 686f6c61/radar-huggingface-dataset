# canoz3/eristem-history-coach-14b-v52-sft

## Resumen

Eristem History Coach 14B (v5.2-SFT) es un ajuste fino del modelo base Qwen/Qwen3-14B de 14.000 millones de parametros, desarrollado por el usuario canoz3 para la plataforma ErişSTEM. Se trata de un tutor de historia en turco con enfoque socratico y de explicacion directa, disenado especificamente para estudiantes de secundaria y preparacion del examen YKS, con especial atencion a la accesibilidad para personas con discapacidad visual. El modelo se presenta como una adaptacion PEFT (DoRA + rsLoRA) que debe cargarse sobre los pesos base de Qwen3-14B.

El problema que aborda es la generacion de explicaciones historicas verificables y libres de alucinaciones a partir de evidencia proporcionada, manteniendo un tono pedagogico y un formato adecuado para sintesis de voz (TTS). Para ello incorpora un contrato de prompt y un bloque de verificacion nativo (etiquetas think) en el que el modelo comprueba la evidencia y detecta posibles fugas antes de responder. Su relevancia radica en la combinacion de un marco de evaluacion cerrado (108 casos sin solapamiento con entrenamiento) y unos resultados declarados de 0 % de alucinacion no fundamentada y 80,56 % de cumplimiento de contrato con guardas.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-14B base); adaptacion PEFT DoRA + rsLoRA (r=16, alpha=32, 7 proyecciones) |
| Parametros totales | 14B (modelo base Qwen/Qwen3-14B); adaptador entrenable: 0,447 % de los parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita en la model card; el ejemplo de llama.cpp usa `-c 4096` y el entrenamiento usa `max_length=3072` |
| Tipos de cuantizacion | GGUF Q8_0 (mencionado en la model card); no se listan otras cuantizaciones |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador PEFT (`sft_adapter/`) y GGUF para llama.cpp; pesos base en safetensors de Qwen/Qwen3-14B |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B (licencia Apache-2.0) y se ajusta mediante PEFT con DoRA y rsLoRA en precision BF16 sobre una NVIDIA A100-SXM4-40GB (34,85 GB de VRAM). La configuracion del adaptador es r=16, alpha=32, sobre 7 proyecciones, lo que supone un 0,447 % de parametros entrenables. El entrenamiento se realizo durante 2 epocas con `lr=1.2e-5` y `max_length=3072`, usando una perdida `last-assistant-only` y un esquema de desenrollado por turnos sin contradicciones. El conjunto de datos consta de 92 preguntas unicas, 483 ejemplos SFT y 69 de validacion, con cero solapamiento respecto al conjunto de test cerrado.

La innovacion tecnica principal es la verificacion nativa en primera persona mediante etiquetas think: antes de generar la respuesta, el modelo comprueba la evidencia disponible y la posible fuga de la solucion correcta. El comportamiento depende del estado del contrato: con la solucion cerrada (`guided_retry`) el modelo debe clarificar conceptos sin revelar la opcion correcta; con la solucion abierta (`direct_explanation`) produce explicaciones de 3 a 5 frases en turco natural, sin markdown ni listas, aptas para TTS. Ademas se aplica una guarda externa (SocraGate + autorreparacion) para el cumplimiento del contrato. La model card menciona tambien un ajuste previo con SimPO que finalmente no se selecciono como modelo de produccion.

## Capacidades

- Generacion de texto en turco con registro pedagogico y formato apto para sintesis de voz (prosa de 3 a 5 frases, sin markdown ni vinetas).
- Tutoria socratica guiada: con la solucion cerrada formula preguntas para hacer pensar al estudiante sin desvelar la respuesta.
- Explicacion directa fundamentada en evidencia cuando la solucion esta abierta.
- Verificacion previa de evidencia mediante etiquetas think y deteccion de fugas de la solucion.
- Rechazo explicito cuando el concepto preguntado no aparece en la evidencia proporcionada, en lugar de inventar.
- Capacidad de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo turco declarado.
- Accesibilidad: diseno orientado a lectura por voz para estudiantes con discapacidad visual.

## Casos de uso

- Tutoria de historia en aula o plataforma de e-learning: el modelo gestiona conversaciones sobre historia turca en formato de preguntas socraticas cuando la solucion aun no se ha mostrado, ayudando a estudiantes de secundaria y YKS a razonar sobre conceptos historicos antes de recibir la explicacion.
- Accesibilidad para estudiantes con discapacidad visual: al producir turco natural en 3 a 5 frases y sin markdown ni listas, las respuestas son directamente integrables en un pipeline de texto a voz (TTS), como en la plataforma ErişSTEM.
- Explicaciones post-respuesta en plataformas de preguntas tipo test: cuando el estudiante resuelve un ejercicio, el modelo genera una explicacion directa fundamentada en la evidencia del temario, evitando afirmaciones no sustentadas.
- Control de alucinaciones en contenido educativo: para escenarios donde la fidelidad factual es critica, el bloque de verificacion con etiquetas think y la politica de rechazo cuando falta evidencia reducen el riesgo de afirmaciones inventadas (0 % no fundamentadas en el test declarado).
- Generacion de preguntas guiadas para autoevaluacion: el modelo puede formular preguntas retadoras sobre un temario proporcionado sin filtrar la respuesta, util para cuadernos de practica o evaluacion formativa.
- Despliegue local en centros educativos o dispositivos con GPU: al estar disponible en GGUF Q8_0 para llama.cpp e incluir un `Modelfile`, se puede servir un tutor sin depender de servicios en la nube.
- Integracion en una API conversacional con contrato de prompt: el prompt_contract.py incluido elimina las etiquetas think antes de mostrar la respuesta, lo que permite integrar el tutor en interfaces con multiples turnos y logica de guardas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el conjunto test cerrado ErişSTEM (n=108 casos / 18 clusters de preguntas, 0 % de solapamiento con entrenamiento y validacion):

| Metrica | Valor |
|---|---|
| Guarded Contract Pass Rate (SocraGate + autorreparacion) | 80,56 % (interv. confianza 95 %: 67,6 %–92,6 %) |
| Ungrounded Hallucination Rate | 0,0 % (0/108) |
| Lexical Diversity (Distinct-2) | 0,8488 |

Evolucion declarada de versiones en la model card (mismo conjunto de test, n=108):

| Version | Presentacion | Contrato | Alucinacion no fundamentada | Ratio de `?` | D2 | TTFT p50 |
|---|---|---|---|---|---|---|
| 14B v2-SimPO | Non-thinking (vLLM FP8) | 96,30 % | 11,11 % | 52,78 % | 0,7707 | 473 ms |
| 14B v3 (Q8_0) | Non-thinking (llama.cpp) | 75,00 % | 0,0 % | 98,15 % | 0,8420 | 635 ms |
| 14B v4 (Q8_0) | `--train-all-turns` | 58,33 % | 0,0 % | 12,96 % | 0,8294 | 550 ms |
| 14B v5.2-SFT | Think nativo + Q8_0 + SocraGate | 80,56 % | 0,0 % | 32,41 % | 0,8488 | 1.531 ms |

Auditoria ciega de 36 casos declarada por el autor: v5.2-SimPO presento 16/18 aperturas repetitivas y 1/36 fugas de etiqueta de cierre think; v5.2-SFT (eval_loss=1,0638) obtuvo 0/36 alucinaciones, 0/36 fugas en tercera persona y 18/18 explicaciones en turco natural. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el ejemplo de la model card para llama.cpp con GGUF Q8_0 indica 24 GB de GPU para 14B. No se detallan otras cuantizaciones ni sus requisitos.
- GPU recomendadas: NVIDIA A100-SXM4-40GB usada en entrenamiento (34,85 GB VRAM); para inferencia Q8_0 se cita una GPU de 24 GB. No se detallan modelos concretos como H100 o RTX 4090.
- Cabida en GPU de consumo: no disponible de forma explicita; 24 GB queda dentro de GPUs de consumo de gama alta como RTX 3090/4090, pero la model card no lo confirma.
- Opciones de despliegue: llama.cpp (`llama-server` o `llama-cpp`), incluido Modelfile (compatible con Ollama), y Transformers + PEFT (cargando el adaptador sobre Qwen/Qwen3-14B en BF16). No se menciona vLLM ni TGI para esta version.
- Latencia y throughput: TTFT p50 de 1.531 ms en la configuracion de referencia (Q8_0 + think nativo + SocraGate). No se indica throughput en tokens por segundo.
- Recomendaciones de generacion: `temperature=0.6`, `top_p=0.95`, `top_k=20`, `repeat_penalty=1.0`; con temperature=0 se produce bucle de repeticion. En `llama-server` usar `--reasoning-format none` y eliminar las etiquetas think con `prompt_contract.py`.
- Contexto practico: el ejemplo de llama.cpp usa `-c 4096`; el entrenamiento se hizo con `max_length=3072`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. A nivel estructural, se compara con el modelo base y versiones del mismo proyecto:

| Modelo | Parametros | Contexto | Contrato / alucinacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-14B (base) | 14B | No disponible en la informacion | No aplica (sin contrato pedagogico) | Apache-2.0 | Hugging Face |
| 14B v2-SimPO | 14B (PEFT) | No disponible | 96,30 % contrato / 11,11 % alucinacion | Apache-2.0 (base) | Version previa del proyecto |
| 14B v3 (Q8_0) | 14B (PEFT) | No disponible | 75,00 % contrato / 0,0 % alucinacion, 98,15 % preguntas forzadas | Apache-2.0 (base) | Version previa del proyecto |
| Eristem History Coach 14B v5.2-SFT | 14B (PEFT) | No disponible | 80,56 % contrato / 0,0 % alucinacion | Apache-2.0 | Hugging Face (adapter + GGUF) |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos; el modelo hereda los del base Qwen/Qwen3-14B y esta entrenado con material educativo turco de historia, por lo que puede reflejar los puntos de vista del temario utilizado.
- Alucinacion: el 0 % declarado de alucinacion no fundamentada corresponde a un conjunto test cerrado de 108 casos y a un autorreporte no verificado; no garantiza el mismo comportamiento en dominios fuera del contrato o sin evidencia suministrada.
- Limitacion idiomatica: solo se declara turco; el comportamiento en castellano u otros idiomas no esta evaluado.
- Formato y contexto: el diseno prioriza respuestas TTS sin markdown y respuestas de 3 a 5 frases; usos que requieran salida estructurada extensa no estan cubiertos. El contexto de inferencia probado en llama.cpp es de 4096 tokens y el entrenamiento de 3072.
- Dependencia de contrato: los resultados dependen de usar el prompt contract, las etiquetas think y la guarda SocraGate; fuera de ese marco, el rendimiento no esta caracterizado.
- Generacion: con `temperature=0` se produce bucle de repeticion; hay que usar los parametros recomendados.
- Licencia: Apache-2.0 en el repositorio segun los metadatos; al basarse en Qwen3-14B (Apache-2.0), se deben respetar las condiciones de la licencia base. No se detallan restricciones adicionales.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado el 25 de diciembre de 2026; el despliegue en produccion requeriria validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/canoz3/eristem-history-coach-14b-v52-sft
- Modelo base Qwen/Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Scripts incluidos en el repositorio: `prompt_contract.py`, `inference_transformers.py`, `inference_llama_cpp.py`, `Modelfile` (rutas relativas al repositorio de Hugging Face)
- Ilustraciones referenciadas en la model card: `./assets/ablation_tr.svg`, `./assets/ablation_en.svg`
