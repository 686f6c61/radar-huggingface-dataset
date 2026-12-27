# cipherxsnier/ocean-code

## Resumen

Ocean Code es un agente de programacion de linea de comandos ("CLI super-agent") publicado por el usuario de Hugging Face `cipherxsnier` bajo la licencia propietaria `ocean-code-eula`. No es un modelo de pesos abiertos en el sentido habitual: el repositorio distribuye codigo Python (3.9 o superior, sin dependencias externas) que implementa un bucle de agente con planificacion, edicion de ficheros, ejecucion de comandos, autocritica, correccion automatica y registro firmado de cada paso mediante el sistema AgentProof.

El README indica que el agente esta "powered by Ocean Blue", una familia de modelos de Thomas Lee Harvey, y que el cerebro activo en el momento de publicar es `nvidia-550b`; menciona ademas un modelo posterior, `Blue-20`, sin endpoint de servicio activo. No se publican en el repositorio parametros, arquitectura, longitud de contexto, datos de entrenamiento ni cuantizaciones del modelo subyacente: la ficha de Hugging Face esta etiquetada como `text-generation` y con los tags `coding-agent`, `cli`, `super-agent`, `terminal` y `agents`.

Su relevancia practica reside en el diseno del agente, no en unos pesos verificables: consta de bucle planificar-actuar-probar-autocomprobar-corregir, guarda anti-repeticion para evitar bucles, validacion de llamadas a herramientas en servidor, soporte MCP, checkpoints con `/undo` y `/rewind`, y un sistema de diagnostico (`--probe`) con siete misiones de especificacion. El modelo se puede usar con routers externos (Groq, Cerebras, Gemini, OpenRouter) o con un Blue-5 en GPU gratuita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio distribuye el agente CLI, no los pesos del modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `ocean-code-eula` (licencia personalizada, etiquetada como `other` en Hugging Face) |
| Formato de pesos | No disponible (el repositorio contiene codigo Python, ficheros de instalacion y artefactos de LFS; no se declara formato de pesos del modelo) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo subyacente. La informacion disponible describe el componente de agente: un programa en Python puro que orquesta un bucle de razonamiento con herramientas. Sus piezas declaradas son un planificador que descompone la tarea, ejecucion real de herramientas (lectura y escritura de ficheros, ejecucion de comandos), una fase de prueba que exige evidencia del resultado, un revisor independiente que rechaza afirmaciones sin respaldo y una ronda automatica de correccion cuando falla la comprobacion. Las llamadas a herramientas estan restringidas en servidor, de modo que el agente no puede emitir una llamada mal formada, y un guardia detecta pasos repetidos para redirigir la accion.

Como modelos citados aparecen `nvidia-550b` como cerebro activo y `Blue-20` como campeon ganador de una "benchmark gate" el 28 de noviembre de 2026, sin endpoint disponible. Se menciona tambien `Blue-5` para ejecucion en GPU gratuita (Tesla T4 en Colab o Kaggle). No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones de atencion o decodificacion especulativa. Tampoco se describen mecanismos de entrenamiento del componente de autocritica mas alla del texto de la model card.

## Capacidades

- Generacion de texto y razonamiento aplicado a tareas de programacion dentro de un bucle de agente.
- Edicion de codigo sobre ficheros reales mediante herramientas (`Read`, `Update`, `Run` en el ejemplo de la model card).
- Ejecucion de comandos y verificacion del resultado (por ejemplo, ejecutar `python stats.py` y comprobar una salida concreta).
- Autocomprobacion independiente y correccion automatica cuando la comprobacion falla.
- Guardia anti-bucles: deteccion de pasos repetidos con redireccion a una accion distinta.
- Llamadas a herramientas validadas en servidor para evitar llamadas mal formadas.
- Soporte de servidores MCP, busqueda web y edicion en multiples ubicaciones simultaneas.
- Registro firmado de cada paso con AgentProof (firmas Ed25519 con encadenado sha256).
- Control de versiones por fichero: `/undo`, `/undo N`, `/undo list` y `/rewind N` restauran ficheros byte a byte.
- Diagnostico integrado con siete misiones de especificacion (bucle de agente, guardia anti-repeticion, puerta de prueba, parser de llamadas, puerta de peligro, viaje en el tiempo y ajuste de contexto) y un modo `--probe live` que mide latencia, tokens por segundo y tasa de aprobacion.
- Integracion con routers externos (Groq, Cerebras, Gemini, OpenRouter) y con un endpoint propio en GPU mediante `/gpu`.
- Capacidades de interfaz: panel lateral en vivo con el codigo en escritura, temas (`code`, `ocean`, `military`), comandos `/music` y `/tv`.

## Casos de uso

- Correccion de bugs con verificacion: el agente planifica, lee el fichero, aplica el parche, ejecuta el script y solo da la tarea por terminada si la salida coincide con la esperada, lo que reduce parches no comprobados.
- Refactorizacion con historial reversible: la edicion en multiples ubicaciones se combina con checkpoints por fichero y `/undo` o `/rewind`, de modo que cualquier cambio se puede revertir byte a byte.
- Automatizacion de tareas de terminal: el agente ejecuta comandos reales y registra el codigo de salida, lo que encaja en scripts de mantenimiento de repositorios.
- Integracion con herramientas internas mediante MCP: los servidores MCP del entorno del usuario se exponen al agente como herramientas adicionales, lo que permite conectar APIs o bases de datos propias.
- Auditoria de cambios: cada paso queda firmado en una cadena AgentProof append-only, util para trazabilidad interna de que ficheros se publicaron y quien los firmo.
- Diagnostico previo a produccion: `python ocean_code.py --probe --open` ejecuta las siete misiones de especificacion sin modelo y con coste cero, y `--probe live` mide latencia, tokens por segundo y tasa de aprobacion del endpoint real.
- Uso con presupuesto de GPU cero: mediante `/router` con una clave gratuita de Groq, Cerebras, Gemini u OpenRouter, o ejecutando Blue-5 en una Tesla T4 gratuita de Colab o Kaggle y conectandolo con `/gpu`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que `Blue-20` "gano su benchmark gate" el 28 de noviembre de 2026 y que el modo `--probe live` informa de latencia, tokens por segundo y tasa de aprobacion, sin cifras publicadas. El sello AgentProof se limita a certificar que ficheros se publicaron y quien los firmo, y el propio autor aclara que no prueba calidad, seguridad ni puntuaciones de benchmark.

## Requisitos de hardware

- El agente CLI es Python puro (3.9 o superior) y no requiere paquetes adicionales; el coste de ejecucion local del cliente es minimo.
- Inferencia en router externo: los modos con Groq, Cerebras, Gemini u OpenRouter no necesitan GPU local; el README afirma respuestas en menos de un segundo con dichos routers.
- Inferencia local con Blue-5: el autor indica que se ejecuta en una Tesla T4 gratuita (Colab o Kaggle) mediante `ocean_blue_free_gpu.py`, que expone un endpoint `trycloudflare.com` para conectar con `/gpu`.
- Blue-20: el README indica que necesita una GPU de pago; no se especifica modelo ni cantidad de VRAM.
- VRAM estimada para inferencia: no disponible (no se publican parametros ni cuantizaciones).
- GPUs recomendadas: Tesla T4 para Blue-5 segun el autor; A100, H100 o RTX 4090 no se mencionan.
- Opciones de despliegue: cliente `ocean` en Windows (PowerShell), macOS, Linux y WSL; servidor GPU propio para Blue-5; routers OpenAI-compatibles. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles cifras publicadas; el modo `--probe live` las mide en tiempo de ejecucion.

## Comparativa con modelos similares

| Aspecto | Ocean Code | Agentes CLI de codigo abierto tipo Aider o OpenHands | Routers LLM gestionados (Groq, Cerebras) |
|---|---|---|---|
| Naturaleza | Agente CLI con cerebro propietario Ocean Blue | Agente CLI con modelos abiertos externos | Infraestructura de inferencia |
| Parametros del modelo | No disponible | Depende del modelo conectado | Depende del modelo servido |
| Contexto | No disponible | Depende del modelo | Depende del modelo |
| Licencia | `ocean-code-eula` propietaria | MIT o Apache-2.0 en la mayoria de casos | Comercial |
| Verificacion de pasos | Autocomprobacion y firma AgentProof | Variable segun implementacion | No aplica |
| Precio | Gratis con router o GPU propia; planes de 15, 40 y 80 USD al mes | Gratis (coste del modelo) | Plan gratuito con limites |

No se dispone de datos de rendimiento comparativo porque el autor no publica puntuaciones de benchmark.

## Limitaciones y advertencias

- No hay informacion verificable sobre el modelo subyacente: arquitectura, parametros, contexto, idiomas y cuantizaciones figuran como no disponibles, lo que impide estimar calidad o coste de inferencia.
- La licencia `ocean-code-eula` es personalizada y el uso comercial, la redistribucion y los limites de uso deben consultarse en `LICENSE.txt`; no es una licencia open source reconocida.
- Los planes de pago (Pro 15 USD/mes con 100 pasos diarios, Max 40 USD/mes con 300, Premium 80 USD/mes con 1000) incluyen enlace de suscripcion y clave `ocx_...`; conviene revisar condiciones de facturacion y reembolso antes de contratar.
- El README incluye instrucciones de instalacion por canalizacion directa de scripts remotos (`irm ... | iex` en PowerShell y `curl ... | sh`), practica que conviene sustituir por descarga y revision manual en entornos corporativos.
- La verificacion AgentProof certifica procedencia e integridad de los ficheros publicados, no calidad, seguridad ni resultados; el propio autor lo advierte.
- El cerebro activo cambia de forma automatica cuando un nuevo campeon gana la "benchmark gate", de modo que el comportamiento del agente puede variar entre ejecuciones sin cambios locales.
- Las GPU gratuitas en Colab o Kaggle no tienen disponibilidad 24/7, segun el propio README, lo que impide usarlas como backends estables.
- El modelo tambien puede ejecutarse con routers y modelos externos, por lo que las politicas de datos y retencion dependen del proveedor elegido.
- Riesgo de alucinacion: no cuantificado por el autor; el diseno del agente exige evidencia antes de dar una tarea por terminada, pero no se publican tasas de fallo ni evaluaciones independientes.
- Dos avisos del autor: los planes gratuitos de router requieren clave sin tarjeta, y los comandos ocultos (`/rain`, `/coffee`) existen pero no se documentan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cipherxsnier/ocean-code
- Licencia: https://huggingface.co/cipherxsnier/ocean-code/blob/main/LICENSE.txt
- Verificacion AgentProof: https://agentproofchain.com/proof/ocean-code/
- Sitio AgentProof: https://agentproofchain.com
- Instalador Windows: https://huggingface.co/cipherxsnier/ocean-code/resolve/main/install.ps1
- Instalador macOS/Linux: https://huggingface.co/cipherxsnier/ocean-code/resolve/main/install.sh
- Repositorio clonable: https://huggingface.co/cipherxsnier/ocean-code
- Suscripcion plan Pro: https://buy.stripe.com/8x2cN48YLe3Hf7J4RWa7E3r
- Suscripcion plan Max: https://buy.stripe.com/bJe3cu2An0cR8Jl1FKa7E3s
- Suscripcion plan Premium: https://buy.stripe.com/14A14mcaX6Bf5x9gAEa7E3t
