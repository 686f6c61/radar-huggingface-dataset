# jvsb21/openskydive

## Resumen

OpenSkydive es un proyecto de código abierto publicado en el repositorio de Hugging Face `jvsb21/openskydive` que, pese a estar alojado en la plataforma de modelos, no se presenta como un modelo de lenguaje con pesos entrenados, sino como una plataforma de "computer use" para agentes de IA. El proyecto lo desarrolla la organización Mars-CRM-Agent y su componente principal es una aplicación de escritorio para macOS (con soporte en vista previa para Windows 11 y Linux planificado) que expone un servidor MCP (Model Context Protocol) en `127.0.0.1:18790/mcp` con dos herramientas: `observe` y `act`.

El problema que resuelve es la latencia y el coste de los agentes de computer use tradicionales, que consumen un turno de modelo por cada acción (captura de pantalla, razonamiento, clic, nueva captura). OpenSkydive traslada ese bucle a la máquina local: el agente envía un plan completo en una sola llamada `act` (clics, teclas, escritura, desplazamiento, arrastre, dibujo y esperas) y la plataforma verifica cada paso localmente mediante texto de accesibilidad, comparación de hashes de fotogramas o un pequeño modelo de visión local, devolviendo una única respuesta con tiempos y estado final.

La relevancia actual radica en que no incluye ni requiere pesos propios: la visión se delega en cualquier endpoint compatible con OpenAI que acepte imágenes (Qwen4 local, Ollama, LM Studio, vLLM, llama.cpp o una pasarela alojada) e incluso admite streaming de vídeo en directo hacia Gemini Live. El repositorio de Hugging Face ocupa 0,1 GB, lo que sugiere que contiene artefactos de distribución o documentación más que un checkpoint de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; es una plataforma de computer use con servidor MCP (herramientas `observe` y `act`) y ejecutor nativo para macOS (Rust/Accessibility) y Windows (Rust UIA/Win32) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (depende del modelo de visión/planificador que se conecte) |
| Tipos de cuantizacion | no disponible (no aplica al proyecto; depende del modelo externo elegido) |
| Idiomas soportados | Inglés y chino (instrucciones por voz o texto en la barra de comandos); el resto depende del modelo conectado |
| Licencia | MIT (según el badge de la model card) |
| Formato de pesos | no disponible (el repo de 0,1 GB no contiene pesos de modelo; distribuye la app macOS `.dmg` y el instalador de Windows `.exe`) |

## Arquitectura y entrenamiento

OpenSkydive no es un transformer ni un MoE ni un SSM: es una capa de orquestación y ejecución de acciones de escritorio. Su arquitectura se compone de un servicio MCP local que escucha en `127.0.0.1:18790/mcp`, un ejecutor nativo de macOS que solo requiere permisos de Accesibilidad y Grabación de Pantalla (sin necesidad de la app de ChatGPT, Codex ni inicio de sesión), un helper nativo en Rust para Windows 11 basado en UIA/Win32, y un agente planificador integrado en la barra de comandos que se ejecuta sobre un modelo local o abierto.

El mecanismo técnico destacable es la verificación local de pasos: en lugar de devolver el control al modelo tras cada clic, la plataforma lee texto de accesibilidad, compara hashes de fotogramas o consulta a un pequeño modelo de visión local para confirmar que el estado esperado se ha alcanzado. Además, con modelos en streaming, un objetivo de clic se utiliza en cuanto llegan sus coordenadas, lo que reduce la latencia percibida. No hay datos de entrenamiento, dataset ni proceso de RLHF/DPO porque el proyecto no entrena un modelo propio; la capacidad de razonamiento y visión proviene íntegramente del modelo externo que el usuario conecte.

## Capacidades

- Ejecución de planes multi-paso en una sola llamada MCP: clics, pulsaciones de teclado, escritura, desplazamiento, arrastre, dibujo y esperas.
- Verificación local de cada paso mediante texto de accesibilidad, hashes de fotogramas o un modelo de visión local, sin ida y vuelta al modelo por acción.
- Visión delegada en cualquier endpoint compatible con OpenAI con entrada de imagen: Qwen4 local, Ollama, LM Studio, vLLM, llama.cpp o pasarelas alojadas.
- Streaming de vídeo en directo hacia Gemini Live para que el modelo observe los cambios de la aplicación mientras actúa.
- Agente planificador integrado en la barra de comandos, con progreso en streaming, posibilidad de redirigir con un mensaje nuevo y detención en cualquier momento.
- Control por voz y texto en inglés y chino: pulsación de Control izquierdo para hablar, Ctrl+Option+Esc para detener una ejecución, atajos configurables.
- Ejecución de múltiples cursores en paralelo mediante varios clientes MCP simultáneos (demos de edición de vídeo en CapCut y rellenado de hojas de Excel con cinco cursores).
- Valores seguros por defecto: escucha solo en `127.0.0.1`, endpoints de agente que rechazan peticiones de navegador, exclusión de navegadores, gestores de contraseñas y terminales, y token bearer opcional mediante `OPENSKYDIVE_TOKEN`.

## Casos de uso

- Automatización de edición de vídeo: la demo oficial muestra cinco cursores con nombre (Voz, Música, SFX, Transiciones, Acentos) colocando clips en la línea de tiempo de CapCut en paralelo. Es adecuado porque cada cursor es un cliente MCP independiente y la verificación local evita un turno de modelo por arrastre.
- Rellenado masivo de hojas de cálculo: la demo de Excel usa cinco cursores simultáneos (Productos, Cifras, Resaltados, Iconos y Totales) para poblar una hoja y generar un gráfico. La ventaja es que el plan completo se envía en una llamada `act` y las esperas se resuelven en local.
- Dibujo y anotación sobre aplicaciones nativas: la demo de Notas dibuja un pelícano en bicicleta trazo a trazo a partir de una instrucción en la barra de comandos, lo que demuestra control fino de arrastre y dibujo.
- Agentes de escritorio para tareas administrativas repetitivas: cualquier flujo que implique pulsar varios botones y esperar a que la interfaz muestre un estado concreto (por ejemplo, "pulsa estos tres botones y espera hasta que la pantalla diga 56") se resuelve con una sola llamada y verificación por texto de accesibilidad.
- Integración de agentes propios vía MCP: un agente externo (local o alojado) puede conectarse al endpoint `127.0.0.1:18790/mcp` y usar `observe` y `act` como herramientas, lo que permite construir pipelines de automatización sobre macOS sin reescribir el ejecutor.
- Asistencia por voz en puesto de trabajo: la barra de comandos con activación por Control izquierdo permite dictar instrucciones en inglés o chino y ejecutar planes sobre la aplicación activa, útil para operadores que trabajan con las manos ocupadas.
- Supervisión visual en tiempo real con Gemini Live: al transmitir la ventana activa a la sesión del modelo, este ve la evolución de la aplicación mientras actúa, lo que sirve para tareas donde el estado intermedio importa (formularios con validación, asistentes de configuración).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, latencia ni throughput, y al no tratarse de un modelo con pesos propios no hay evaluaciones estándar (MMLU, HumanEval, GSM8K) aplicables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. OpenSkydive no ejecuta pesos propios; el consumo depende del modelo de visión o planificador que se conecte (un modelo local pequeño para verificación o un modelo mayor para planificación).
- GPU recomendadas: no disponible. Cualquier GPU capaz de servir el modelo externo elegido mediante Ollama, LM Studio, vLLM o llama.cpp.
- Cabe en GPU de consumo: sí, en la medida en que el modelo conectado quepa; la plataforma en sí es un servicio local ligero (repo de 0,1 GB).
- Opciones de despliegue: app de escritorio macOS firmada y notarizada (`.dmg`), instalador de Windows 11 en vista previa (`.exe`), servicio MCP local en `127.0.0.1:18790/mcp` y helper nativo `OpenSkydiveNative.app`. Como backends de visión: Ollama, LM Studio, vLLM, llama.cpp o pasarelas compatibles con OpenAI.
- Latencia y throughput estimados: no disponible. La model card afirma que las esperas locales eliminan el viaje de ida y vuelta al modelo por clic y que con streaming se usa el objetivo de clic en cuanto llegan las coordenadas, pero no publica cifras.
- Requisitos de sistema: macOS 14+ (disponible) y Windows 11 (vista previa); Linux planificado. Node.js 20+ para el servicio.

## Comparativa con modelos similares

| Proyecto | Tipo | Plataformas | Licencia | Modelo propio | Verificación local |
|---|---|---|---|---|---|
| OpenSkydive | Plataforma de computer use con MCP | macOS, Windows 11 (preview); Linux planificado | MIT | No (delega en endpoint externo) | Sí (accesibilidad, hashes, visión local) |
| Agentes de computer use basados en bucle por acción (p. ej. enfoques tipo screenshot-think-click) | Agente de escritorio | Variable | Variable | Sí, normalmente | No, un turno de modelo por acción |
| Frameworks MCP genéricos | Servidor de herramientas | Multiplataforma | Variable | No | No aplica |

No se dispone de datos comparativos de rendimiento publicados para OpenSkydive frente a alternativas concretas; la comparación anterior es estructural y se basa únicamente en la información de la model card.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene pesos, ni contexto propio, ni capacidades de generación independientes. Toda la inteligencia proviene del modelo externo que se conecte, por lo que la calidad depende por completo de ese endpoint.
- Cobertura de plataformas limitada: macOS 14+ es la única plataforma disponible; Windows 11 está en vista previa y Linux solo está planificado.
- Licencia: la model card muestra el badge MIT, pero el campo de licencia del repositorio de Hugging Face figura como "no disponible"; conviene verificar el archivo `LICENSE` antes de uso comercial.
- Idiomas: la interfaz y el control por voz están documentados en inglés y chino; el soporte de otros idiomas depende del modelo conectado.
- Riesgo de acciones erróneas en escritorio: aunque los valores por defecto excluyen navegadores, gestores de contraseñas y terminales, la automatización de clics y arrastres sobre aplicaciones reales puede provocar cambios no deseados si el plan enviado es incorrecto.
- Dependencia de permisos del sistema: en macOS requiere Accesibilidad y Grabación de Pantalla; sin ellos el ejecutor no funciona.
- Riesgo de alucinación del planificador: el agente integrado en la barra de comandos se apoya en un modelo local o abierto, por lo que puede generar planes inválidos; la verificación local detecta el fallo del paso, pero no corrige el plan.
- Seguridad del endpoint: el servicio escucha solo en `127.0.0.1` y rechaza peticiones de navegador, pero se recomienda activar `OPENSKYDIVE_TOKEN` si hay otros procesos locales con acceso a la red loopback.
- El proyecto declara no estar afiliado, respaldado ni conectado con OpenAI (véase `NOTICE.md`), lo que conviene tener presente al evaluar su encaje en entornos corporativos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jvsb21/openskydive
- Repositorio en GitHub: https://github.com/Mars-CRM-Agent/OpenSkydive
- Última release: https://github.com/Mars-CRM-Agent/OpenSkydive/releases/latest
- Descarga de la app macOS: https://github.com/Mars-CRM-Agent/OpenSkydive/releases/latest/download/OpenSkydive.dmg
- Instalador de Windows 11 (vista previa): https://github.com/Mars-CRM-Agent/OpenSkydive/releases/latest/download/OpenSkydive-Setup.exe
- Guía para reproducir las demos: https://github.com/Mars-CRM-Agent/OpenSkydive/blob/main/docs/reproduce-demos.md
- Contrato del ejecutor de Windows: https://github.com/Mars-CRM-Agent/OpenSkydive/blob/main/docs/windows-executor.md
- Aviso de no afiliación: https://github.com/Mars-CRM-Agent/OpenSkydive/blob/main/NOTICE.md
- Licencia: https://github.com/Mars-CRM-Agent/OpenSkydive/blob/main/LICENSE
