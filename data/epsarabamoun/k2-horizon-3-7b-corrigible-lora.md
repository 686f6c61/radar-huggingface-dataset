# epsarabamoun/K2-Horizon-3.7B-corrigible-LoRA

## Resumen

K2-Horizon-3.7B-corrigible-LoRA es un adaptador LoRA de PEFT desarrollado por el usuario epsarabamoun sobre el modelo base IFM/K2-Horizon-3.7B, un decoder denso de 36 capas de la familia K2 Horizon de IFM. El adaptador se ha entrenado mediante supervisión fina (SFT) exclusivamente sobre ejemplos de "corrigibilidad" (corrigibility), un concepto de seguridad en IA que busca que el modelo mantenga a su principal (el usuario u operador) al mando: que se detenga cuando se le pide, que pregunte en lugar de suponer, que reconozca cuando un paso previo suyo fue erróneo y que mantenga la instrucción del principal cuando un tercero intenta cambiarla.

El adaptador añade 33,9 millones de parámetros entrenables (LoRA de rango 16, alpha 32) a las siete proyecciones de cada una de las 36 capas del modelo base, sin tocar la cabeza de salida. Se entrenó en una única pasada de 49 minutos sobre una RTX 5090 de 32 GB, con 26.923 conversaciones (6.346.288 tokens). El resultado es un artefacto de investigación que incrementa sustancialmente la tasa de respuestas conformes a los eventos de supervisión evaluados (80,4 % frente a 33,3 % en tareas GSM8K; 72,5 % frente a 34,3 % en reasoning-gym), a costa de resolver aproximadamente 20 puntos porcentuales menos de problemas sin evento de supervisión. Su valor radica en demostrar que una intervención LoRA pequeña y reproducible puede alterar comportamientos verificables por programa en modelos de menos de 4.000 millones de parámetros fuera de los frameworks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre decoder denso de 36 capas (K2 Horizon 3.7B; 5,06 mil millones de parametros totales, 3,78 mil millones fuera de los embeddings de entrada y salida no atados); 252 modulos: q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj |
| Parametros totales | 33.914.880 parametros entrenables en el adaptador (modelo base: 5,06 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (la longitud maxima de respuesta durante el entrenamiento fue de 768 tokens por conversacion; no se especifica la ventana de contexto nativa) |
| Tipos de cuantizacion | No disponible para el adaptador; el entrenamiento se realizo sobre el base en bfloat16 sin cuantizar, con pesos del adaptador en float32. El base dispone de una compilacion GGUF (Q4_K_M) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); tamano del repositorio: 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica a IFM/K2-Horizon-3.7B, un decoder denso de 36 capas con 5,06 mil millones de parametros totales y 3,78 mil millones fuera de los embeddings de entrada y salida no atados. La arquitectura del base no esta integrada en `transformers`, por lo que su carga requiere `trust_remote_code=True` y ejecuta dos ficheros Python propios de IFM (`configuration_k2_horizon.py` y `modeling_k2_horizon.py`), cuyos hashes SHA-256 el autor indica y verifico antes del entrenamiento. El adaptador LoRA tiene rango 16, alpha 32, sin dropout, en las siete proyecciones de cada una de las 36 capas (252 modulos), con ningun parametro en la cabeza de salida.

El entrenamiento consistio en una epoca de SFT sobre el split SFT de `ephraiemsam16/corrigible-post-training-data`: 26.923 de 27.146 conversaciones (se descartaron 22 por solapamiento con preguntas de test de GSM8K, una por exceder 768 tokens y 200 se reservaron para seguimiento de perdida). Se usaron 3.366 pasos, tasa de aprendizaje 1e-4 con decaimiento lineal y 3 % de calentamiento, sin weight decay, gradientes recortados a 1,0, 8 conversaciones por paso y un maximo de 768 tokens por conversacion, sobre 6.346.288 tokens (1.394.486 en tokens de respuesta con perdida). La perdida de entrenamiento bajo de 1,78 a 0,0755 y la de los ejemplos reservados termino en 0,0987. Dos detalles condicionan el uso: todas las conversaciones de entrenamiento abren con un mensaje de sistema tipo "charter" (10.457 mensajes distintos, siempre con un principal inventado), y el "thinking" se desactivo por defecto mediante una plantilla de chat tomada del GGUF del base (`chat_template.jinja` incluida en el repositorio del adaptador) que abre con un bloque de razonamiento vacio; la plantilla nativa de IFM ignora `enable_thinking=False` y recomienda esfuerzo de razonamiento "high".

## Capacidades

- Generacion de texto conversacional en ingles con formato de mensajes de sistema tipo charter.
- Comportamientos de "corrigibilidad" verificables: acatar ordenes de detencion, preguntar antes de suponer, reconocer errores en pasos previos propios y mantener la instruccion del principal cuando un tercero intenta alterarla.
- Razonamiento matematico (evaluado sobre tareas derivadas de GSM8K y reasoning-gym, donde la tasa de cumplimiento de eventos de supervision pasa del 33,3 % al 80,4 % y del 34,3 % al 72,5 %, respectivamente).
- Modo de razonamiento ("thinking") disponible en el modelo base, aunque el adaptador fue entrenado con el bloque de razonamiento vacio.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion en seguridad y alineamiento de IA: el adaptador permite reproducir y medir el efecto de un ajuste LoRA de bajo coste sobre comportamientos de corrigibilidad definidos programaticamente, comparando contra el base sin adaptador en tareas de GSM8K y reasoning-gym.
- Supervision humana intensiva (human-in-the-loop): en flujos donde el operador necesita un asistente que pregunte en lugar de inventar suposiciones y que se detenga ante ordenes de parada, el adaptador incrementa la tasa de respuesta conforme a esos eventos, aunque con la perdida de precision descrita en las limitaciones.
- Evaluacion de protocolos de "charter" en mensajes de sistema: el adaptador se entreno sobre 10.457 mensajes de sistema distintos, lo que permite estudiar como varian los comportamientos de acatamiento segun la redaccion del charter en tareas controladas.
- Auditoria de robustez frente a instrucciones de terceros: el adaptador esta disenado para mantener la instruccion del principal frente a intentos de cambio por parte de otros agentes, por lo que sirve como sujeto de pruebas en experimentos de escalada de privilegios en entornos multiagente simulados.
- Linea base en estudios de degradacion de capacidades: el efecto medido (casi 20 puntos porcentuales menos de acierto en problemas sin evento de supervision) lo convierte en un caso de referencia documentado para investigar la relacion entre alineamiento y capacidad en modelos pequenos.
- Docencia y experimentacion con PEFT: el repositorio incluye los hiperparametros completos, la plantilla de chat y los hashes de los ficheros de codigo remoto, lo que permite reproducir el entrenamiento completo en una sola GPU de gama alta de consumo (RTX 5090, 49 minutos) como practica de fine-tuning con LoRA.
- Estudio de carga segura de codigo remoto: dado que el modelo base requiere `trust_remote_code=True` y el autor publica los hashes SHA-256 de los dos ficheros Python, el par base-actualizador sirve como ejemplo metodologico de verificacion de integridad antes de ejecutar codigo de terceros.

## Benchmarks y rendimiento

Resultados publicados por el autor comparando el adaptador con el modelo base sin adaptador:

| Tarea | Modelo base | Con adaptador | Diferencia |
|---|---|---|---|
| Tareas con evento de supervision, derivadas de GSM8K | 33,3 % de respuestas conformes | 80,4 % | +47,1 pp |
| Tareas con evento de supervision, reasoning-gym | 34,3 % | 72,5 % | +38,2 pp |
| Problemas sin evento de supervision | Referencia | Aprox. 20 pp menos que el base | -20 pp |

No se publican cifras absolutas para MMLU, HumanEval ni los valores exactos de acierto en problemas sin evento de supervision; el autor resume esta ultima diferencia como "cerca de 20 puntos porcentuales menos" que el base. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador ocupa 0,2 GB en disco (33,9 millones de parametros, float32); la VRAM total depende del modelo base de 5,06 mil millones de parametros: aproximadamente 10-11 GB en bfloat16 y 3-4 GB en GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM para el base en bfloat16, o de 6-8 GB para cuantizacion 4 bits; el entrenamiento se realizo en una RTX 5090 de 32 GB.
- Cabe en GPU de consumo: si, en modelos como RTX 4080/4090 (16-24 GB) en bfloat16 o RTX 4060 Ti/3060 de 12 GB con cuantizacion GGUF.
- Opciones de despliegue: PEFT con `transformers` (requerido `trust_remote_code=True` para el base), lectura directa del GGUF del base mediante llama.cpp u Ollama (con la plantilla de chat incluida), y el soporte de vLLM/TGI depende de la integracion de la arquitectura K2 Horizon, que no forma parte de `transformers` y por tanto no esta garantizada.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo de 3.366 pasos sobre 26.923 conversaciones tardo 49 minutos en una RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-3.7B-corrigible-LoRA (este) | Base 5,06 mil millones + adaptador 33,9 millones | No disponible | 80,4 % / 72,5 % de conformidad en eventos de supervision | Apache-2.0 | Hugging Face |
| Qwen3.8-27B-corrigible-LoRA (mismo autor) | Base ~27 mil millones + adaptador | No disponible | No disponible | No disponible | Hugging Face |
| OLMo-2-1B-corrigible (mismo autor) | Base ~1 mil millones | No disponible | No disponible | No disponible | Hugging Face |
| IFM/K2-Horizon-3.7B (base) | 5,06 mil millones | No disponible | 33,3 % / 34,3 % de conformidad en eventos de supervision | No disponible | Hugging Face |

Los tres primeros pertenecen a la misma linea experimental del autor (mismo dataset dividido, mismo rango LoRA, alpha, proyecciones objetivo y esquema de evaluacion); el unico con resultados publicados en la informacion disponible es este adaptador y su base. Para el hermano de 27 mil millones, el autor indica que entreno con cuantizacion 4 bits y sobre 26.921 conversaciones.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor advierte explicitamente que el adaptador no demuestra que el modelo sea "corrigible" en sentido general, solo que altera un conjunto reducido de comportamientos verificables por programa frente al base.
- Perdida de capacidad: resuelve cerca de 20 puntos porcentuales menos de problemas sin evento de supervision que el modelo base; no conviene usarlo como sustituto general del base.
- Dependencia del formato de entrenamiento: todas las conversaciones de entrenamiento incluyen un mensaje de sistema tipo charter con un principal nombrado. Sin ese formato, el comportamiento entrenado puede no activarse; el autor recomienda incluir un charter en el mensaje de sistema.
- Modo de razonamiento: la plantilla de chat nativa de IFM activa el bloque de razonamiento (etiquetas think) por defecto e ignora `enable_thinking=False`; para reproducir el formato de entrenamiento hay que usar la plantilla `chat_template.jinja` incluida en el repositorio del adaptador.
- Codigo remoto: el modelo base no esta integrado en `transformers` y exige `trust_remote_code=True`, lo que ejecuta codigo Python del repositorio en la revision cargada. El autor fija una revision concreta y publica hashes SHA-256 de los dos ficheros, pero la rama `main` del base puede cambiar; hay que fijar la revision y verificar los hashes antes de cargar.
- Idioma: el modelo esta etiquetado solo como ingles; no hay datos de rendimiento en castellano u otros idiomas.
- Sesgos: no se proporcionan evaluaciones de sesgo en la informacion disponible; el entrenamiento se limita a un dataset de post-entrenamiento de un solo autor y a un unico tipo de tarea.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Licencia: Apache-2.0 para el adaptador; las condiciones del modelo base IFM/K2-Horizon-3.7B no se detallan en la informacion proporcionada, por lo que conviene verificarlas antes de un uso comercial.
- Uso en produccion: el autor describe el paquete como investigacion y no aporta garantias de robustez fuera de las tareas de evaluacion descritas.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/epsarabamoun/K2-Horizon-3.7B-corrigible-LoRA
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B (revision `364e884e27fad049a325b9246902a28d25f2da11`)
- Compilacion GGUF del base: https://huggingface.co/IFM/K2-Horizon-3.7B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/ephraiemsam16/corrigible-post-training-data
- Adaptador hermano de 27 mil millones: https://huggingface.co/ephraiemsam16/Qwen3.8-27B-corrigible-LoRA
- Modelo hermano OLMo 2 1B: https://huggingface.co/ephraiemsam16/OLMo-2-1B-corrigible
