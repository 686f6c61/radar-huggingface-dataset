# gal-run/gal-preflight

## Resumen

`gal-run/gal-preflight` es un repositorio de Hugging Face publicado por el usuario `gal-run` el 14 de diciembre de 2026 que, pese a su nombre y a estar alojado en la plataforma, no contiene un modelo entrenado. Se trata de un artefacto de investigación sobre agentes de código que plantea una pregunta operativa concreta: dado un paso de agente y una instantánea de las capacidades del entorno, ¿será necesaria la intervención de una persona antes de ejecutar el paso dependiente?

El repositorio documenta una medición sobre 184 transcripciones de agentes. De 46 errores de llamada a herramientas que coincidían con patrones de permisos o autenticación, la mayoría eran rechazos de hooks de política propios (`PreToolUse`), y solo 7 correspondían a casos genuinos en los que el entorno exigía intervención humana. Esos 7 casos, agrupados en cuatro familias (`access_control`, `interactive`, `auth_session`, `org_admin`), constituyen la señal de entrenamiento.

La relevancia del artefacto es metodológica más que de rendimiento: con una tasa base de 7 entre 58.113 (0,012%), un clasificador constante que responda siempre "no requiere humano" alcanza un 99,988% de exactitud, de modo que cualquier modelo entrenado sobre esa etiqueta mediría ruido. El autor propone una comprobación determinista que registre cada evaluación para hacer crecer la clase positiva hasta un volumen aprendible. No se publican pesos, arquitectura ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el autor indica que no hay componente aprendido; las comprobaciones son reglas deterministas con nombre) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no se publican pesos) |

## Arquitectura y entrenamiento

No existe una arquitectura de red neuronal descrita en la informacion disponible. La model card explica de forma explicita que el artefacto "no es un modelo todavia": los 7 casos positivos son decidibles con una linea de codigo (`token expired`, `credential absent`, `scope ⊄ granted`, `role != admin`), por lo que la propuesta es una comprobacion determinista previa al paso ("preflight") que registra cada evaluacion.

El material de entrenamiento descrito son 184 transcripciones de agentes de las que se extrajeron 46 errores de llamada a herramientas que coincidian con patrones de permisos o autenticacion. Tras descartar los rechazos producidos por hooks de politica `PreToolUse` propios, quedaron 7 llamadas genuinas que requerian intervencion humana. El desglose publicado es: `access_control` con 3 casos (permiso denegado, no autorizado, 403), `interactive` con 2 (captcha, MFA, prompt interactivo, contrasena de sudo), `auth_session` con 1 (token caducado, sesion no iniciada, credenciales invalidas) y `org_admin` con 1 (requiere administrador de organizacion o permiso granular). No se menciona RLHF, DPO ni ningun otro procedimiento de ajuste.

## Capacidades

- Deteccion determinista de dependencias humanas en cuatro familias: control de acceso, interacciones tipo captcha o MFA, sesiones de autenticacion caducadas y permisos de administrador de organizacion.
- Registro de cada evaluacion, con el objetivo declarado de acumular etiquetas positivas para un futuro clasificador.
- Analisis de trayectorias de agente: el segundo documento del repositorio aborda si es posible prever una dependencia humana desde el primer prompt.
- No dispone de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling, soporte de agentes ni capacidades multilingues: no hay pesos ni inferencia asociada.
- No hay modo de pensamiento ni etiquetas think.

## Casos de uso

- Orquestacion de agentes de codigo en CI/CD: insertar la comprobacion previa al paso para abortar o escalar a una persona cuando el entorno devuelva 403, credenciales ausentes o un ambito no concedido, evitando reintentos ciegos del agente.
- Auditoria de transcripciones: clasificar errores de llamada a herramientas en las cuatro familias documentadas para separar fallos de politica propios de bloqueos reales del entorno.
- Generacion de conjuntos de datos etiquetados: usar el registro de evaluaciones para acumular ejemplos positivos y superar la tasa base del 0,012% antes de plantear un clasificador aprendido.
- Escalado human-in-the-loop en flujos con MFA o captcha: detectar el paso interactivo y transferir el control a un operador en lugar de dejar que el agente reintente.
- Gestion de sesiones de agentes de larga duracion: comprobar la vigencia del token y el estado de la sesion antes de ejecutar pasos dependientes.
- Control de acciones administrativas: bloquear pasos que exijan rol de administrador de organizacion o permisos granulares cuando el agente opera con credenciales de menor privilegio.
- Investigacion sobre prediccion de dependencias humanas: base para estudiar si la necesidad de intervencion humana es predecible desde el primer prompt de una trayectoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la tasa base del problema: 7 casos positivos sobre 58.113, es decir, un 0,012%, frente a la cual un clasificador constante "nunca requiere humano" obtiene un 99,988% de exactitud.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no se publican pesos ni grafo de inferencia.
- GPU recomendadas: no aplica.
- Ejecucion en GPU de consumo: no aplica.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; el artefacto se describe como una comprobacion determinista, no como un modelo servible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se identifican en la informacion proporcionada modelos comparables, ya que el repositorio no contiene un modelo entrenado sino un conjunto de reglas deterministas y dos documentos de investigacion.

## Limitaciones y advertencias

- Generalizacion nula segun el propio autor: solo cubre las cuatro familias para las que fue escrito.
- Todos los predicados son reglas con nombre; no existe componente aprendido.
- La clase positiva esta practicamente vacia (7 casos), por lo que el artefacto sirve para producir etiquetas, no para inferencia en produccion.
- Riesgo de confusion entre los 46 errores detectados por patron y los 7 casos reales de dependencia humana; la model card advierte explicitamente de esta confusion.
- No hay informacion sobre sesgos, alucinacion, cobertura linguistica ni rendimiento en entornos distintos de los 184 transcripts analizados.
- La licencia Apache 2.0 permite uso comercial del contenido publicado, pero al no haber pesos ni modelo, no hay restricciones practicas de despliegue que evaluar.
- Cualquier uso como clasificador en produccion requeriria primero resolver el desequilibrio extremo de clases documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gal-run/gal-preflight
- Whitepaper 01, "When can a coding agent tell that a person will be needed?": https://huggingface.co/gal-run/gal-preflight/resolve/main/whitepapers/01-preflight.pdf
- Whitepaper 07, "Can we foresee a human dependency from the first prompt?": https://huggingface.co/gal-run/gal-preflight/resolve/main/whitepapers/07-trajectory.pdf
