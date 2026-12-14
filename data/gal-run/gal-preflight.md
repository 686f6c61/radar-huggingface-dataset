# gal-run/gal-preflight

## Resumen

gal-preflight es un componente determinista publicado por el autor gal-run bajo licencia Apache 2.0, orientado a sistemas de agentes de IA que necesitan decidir, antes de ejecutar un paso, si este requerirá intervención humana. No es un modelo de lenguaje ni una red neuronal entrenada: la model card lo describe explícitamente como un conjunto de reglas nombradas que evalúan el entorno (permisos, credenciales, sesión, rol de administrador) y registran cada evaluación. Su función es responder a la pregunta "dado este paso y esta instantánea de capacidades del entorno, ¿hará falta una persona?".

El interés del proyecto no reside en su capacidad predictiva, sino en su metodología de medición. El autor documenta 184 transcripciones de agentes en las que detectó 46 errores de llamada a herramientas con patrones de permiso o autenticación; tras descartar los rechazos producidos por sus propios hooks de política, quedaron 7 casos genuinos de intervención humana, repartidos en cuatro familias (control de acceso, interacción, sesión de autenticación y administración de organización). Con una tasa base de 7 entre 58.113 pasos (0,012%), cualquier clasificador constante acierta el 99,988%, de modo que el autor concluye que entrenar un modelo con esa señal mediría ruido.

Por tanto, gal-preflight es relevante como infraestructura de etiquetado y como ejemplo de diseño honesto: produce etiquetas deterministas y auditables para que, con el tiempo, el conjunto de casos positivos crezca hasta un volumen donde un clasificador aprendido tenga sentido. No hay arquitectura transformer, ni parámetros, ni ventana de contexto en el sentido habitual; los campos correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de reglas deterministas (predicados nombrados); sin componente aprendido |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no publica pesos) |

## Arquitectura y entrenamiento

La model card describe el sistema como una comprobación determinista previa a la ejecución de un paso del agente. Cada predicado es una regla con nombre que evalúa una condición concreta del entorno: token caducado, credencial ausente, ámbito de permisos no incluido en los concedidos, o rol distinto de administrador. No existe un componente aprendido ni un proceso de entrenamiento con descenso de gradiente; el "entrenamiento" consiste en acumular etiquetas a partir de las evaluaciones registradas.

El dato central es la tasa base: 7 casos positivos sobre 58.113 pasos (0,012%). Esos 7 casos se desglosan en tres de control de acceso (permiso denegado, no autorizado, 403), dos de interacción (captcha, MFA, prompt interactivo, contraseña de sudo), uno de sesión de autenticación (token caducado, sesión no iniciada, credenciales incorrectas) y uno de administración de organización (permiso granular o de administrador). El autor señala que los 46 errores inicialmente detectados incluían en su mayoría rechazos de sus propios hooks de política PreToolUse, que el agente resolvía reescribiendo y reintentando sin intervención humana. La innovación técnica, si puede llamarse así, es el registro sistemático de cada evaluación para poder medir la evolución de la clase positiva.

## Capacidades

- Detección de cuatro familias de bloqueo que requieren intervención humana: control de acceso, interacción (captcha, MFA, prompt interactivo, sudo), sesión de autenticación y administración de organización.
- Evaluación previa a la ejecución del paso dependiente, lo que permite abortar o pausar el flujo del agente antes de que falle.
- Registro de cada evaluación, lo que genera un histórico de etiquetas utilizable para medir la tasa de casos positivos.
- Integración con sistemas de hooks de política de agentes (el autor menciona PreToolUse), aunque el propio sistema no es un modelo generativo.
- No soporta tool calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: no es un modelo de lenguaje.
- Generalización nula fuera de las cuatro familias para las que fue escrito, según declara el propio autor.

## Casos de uso

- Pausa previa a pasos privilegiados en agentes: antes de ejecutar una llamada que toca credenciales o permisos, el sistema evalúa la instantánea del entorno y decide si conviene solicitar intervención humana, evitando fallos en cascada.
- Puerta de control en pipelines de automatización con sudo o MFA: cuando un paso requiere contraseña de sudo o un prompt interactivo, el sistema lo marca y deriva a un operador en lugar de dejar que el agente reintente a ciegas.
- Detección de sesiones caducadas: si el token ha expirado o la sesión no está iniciada, el sistema lo identifica antes de que el agente consuma reintentos y genere errores de autenticación encadenados.
- Verificación de ámbitos de permisos: comparar el ámbito solicitado con el concedido permite rechazar de forma determinista llamadas fuera de alcance sin depender de la interpretación del modelo.
- Comprobación de rol administrativo: en flujos que requieren permisos granulares o de administrador de organización, el sistema bloquea el paso y lo escala al rol adecuado.
- Generación de datos de etiquetado para un futuro clasificador: al registrar cada evaluación con su resultado, el sistema acumula la señal positiva necesaria para entrenar más adelante un modelo aprendido con una tasa base viable.
- Auditoría de flujos agénticos: el registro de evaluaciones permite reconstruir por qué se detuvo un paso y qué condición del entorno lo motivó.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta la tasa base de 7 casos positivos sobre 58.113 pasos (0,012%) y el desglose por familia descrito en la sección de arquitectura.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el sistema es un conjunto de reglas deterministas sin pesos neuronales.
- GPU recomendadas: no aplica; no requiere aceleración por hardware.
- Cabe en cualquier GPU de consumo: sí, al no necesitar GPU; el coste es el de ejecutar las comprobaciones de reglas en CPU.
- Opciones de despliegue: no disponibles en la información proporcionada; el autor no documenta un runtime concreto, solo la lógica de evaluación previa y su integración con hooks de política.
- Latencia y throughput estimados: no disponibles; al ser comprobaciones deterministas, la latencia vendría dominada por el acceso al estado del entorno (permisos, sesión, credenciales), no por cómputo.

## Comparativa con modelos similares

| Sistema | Naturaleza | Parametros | Contexto | Componente aprendido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gal-run/gal-preflight | Reglas deterministas de preflight | no aplica | no aplica | No | Apache 2.0 | Hugging Face |
| Clasificadores de intención basados en LLM | Modelo generativo con prompting | Depende del modelo base | Depende del modelo base | Sí | Depende del modelo base | Amplia |
| Guardrails deterministas de frameworks de agentes | Reglas y validadores de política | no aplica | no aplica | No | Varía por framework | Amplia |

La comparación con clasificadores basados en LLM no es directa: gal-preflight no predice a partir de texto libre, sino que evalúa condiciones estructuradas del entorno. Frente a los guardrails deterministas de frameworks de agentes, la diferencia es de enfoque: gal-preflight se limita a la pregunta de si hace falta un humano y registra cada evaluación para construir un futuro conjunto de etiquetas.

## Limitaciones y advertencias

- Generalización nula: solo cubre las cuatro familias para las que fue escrito (control de acceso, interacción, sesión de autenticación y administración de organización).
- Sin componente aprendido: todos los predicados son reglas con nombre, por lo que no mejora con la experiencia salvo por la acumulación de etiquetas.
- Clase positiva casi vacía: con una tasa base del 0,012%, cualquier métrica de precisión sobre este conjunto es engañosa y el autor lo advierte explícitamente.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni capacidades multilingües; no debe presentarse como tal en documentación de producto.
- Dependencia del estado del entorno: la calidad de la decisión depende de que la instantánea de capacidades (permisos, sesión, rol) sea correcta y esté actualizada.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías sobre el comportamiento en entornos distintos de los 184 transcripciones analizadas.
- Riesgo de falsos negativos en familias no contempladas: cualquier condición de bloqueo fuera de las cuatro reglas pasará desapercibida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gal-run/gal-preflight
