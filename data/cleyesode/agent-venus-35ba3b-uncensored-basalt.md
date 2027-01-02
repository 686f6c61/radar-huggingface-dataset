# cleyesode/Agent-Venus-35BA3B-Uncensored-Basalt

## Resumen

Agent-Venus-35BA3B-Uncensored-Basalt es una variante cuantizada del modelo multimodal de mezcla de expertos (MoE) cleyesode/Agent-Venus-35BA3B-Uncensored, a su vez un derivado "decensored" del Agent-Venus-35BA3B original publicado por Venus Team (Ant Group). El modelo está orientado a tareas de agente: uso de herramientas (tool calling), llamadas a funciones, razonamiento multi-paso y control de interfaz gráfica (computer use, GUI), con entrada conjunta de texto e imagen. Su nombre indica 35.000 millones de parámetros totales con 3.000 millones activos, coherente con una arquitectura MoE dispersa.

La versión "Basalt" es un artefacto de cuantización distribuidora de 45,4 GB de repositorio (42,3 GiB en disco), empaquetado para el runtime Basalt del autor, que permite servir el modelo en configuración multi-GPU con memoria de clave-valor en int8 y contexto que el archivo de configuración de ejemplo fija en 1.048.576 tokens. El interés actual del modelo reside en que combina una ventana de contexto muy extensa, capacidades agénticas y multimodales, y un trabajo deliberado de eliminación de rechazos ("uncensored/decensored/heretic") medido con benchmarks propios de refusal, manteniendo —según el autor— el rendimiento de retención del modelo original dentro del ruido estadístico.

La comunidad destinataria es la de desarrolladores que quieren evaluar rápidamente un agente multimodal autocontenido con licencia Apache 2.0, tanto para automatización de escritorio como para pipelines con function calling. El modelo solo declara inglés y chino como idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformador (según etiquetas y nomenclatura; detalles finos no disponibles) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 1.048.576 tokens (según `max-context` en el `config.json` de ejemplo) |
| Tipos de cuantizacion | Variante Basalt (cuantización propietaria del runtime Basalt); se menciona una variante BF16 como referencia de medición; no se detallan esquemas como GGUF o AWQ |
| Idiomas soportados | Inglés (en), chino (zh); la etiqueta de la ficha también lista árabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (runtime propio, `Agent-Venus-35BA3B-Uncensored.basalt`); también safetensors por `transformers` en el modelo base |

## Arquitectura y entrenamiento

El modelo es un agente multimodal de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, capaz de procesar imagen y texto (`image-text-to-text`) y de emitir acciones de herramienta. El derivado del autor aplica un flujo propietario denominado «Heretic ARA workflow» de eliminación de rechazos, seleccionando las mejores ediciones entre 1000 ensayos según rendimiento real, con una divergencia KL de 0,0895 respecto al modelo de partida. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF, DPO o razonamiento por refuerzo.

Sobre el modelo original (Venus Team, Ant Group), el repositorio indica entrenamiento para completar tareas con herramientas, ficheros, navegadores y aplicaciones de escritorio respetando el alcance de la petición del usuario, y publica un informe técnico con código de referencia. El runtime Basalt añade decodificación con razonamiento de esfuerzo configurable (`reasoning-effort`: high), gestión dinámica de visión y memoria de clave-valor en int8. La ficha del repositorio no especifica el tipo exacto de atención ni otras innovaciones (decodificación especulativa, atención lineal), por lo que no se reportan.

## Capacidades

- Generación de texto y razonamiento multi-paso, con etiquetas think y modo de esfuerzo de razonamiento configurable.
- Uso de herramientas y llamadas a funciones (`tool-use`, `function-calling`).
- Ejecución de agentes sobre entornos reales: ficheros, navegador y aplicaciones de escritorio (`computer-use`, `gui`).
- Entrada multimodal imagen-texto: interpretación de capturas y elementos visuales de interfaz.
- Razonamiento matemático de varios pasos (según los resultados de GSM8K publicados por el autor).
- Cumplimiento de instrucciones complejas (medido con IFEval).
- Capacidades multilingües limitadas a inglés y chino (y árabe según etiqueta).
- Variante «uncensored» con rechazo reducido ante peticiones sensibles, orientada a pruebas de seguridad y red team.
- Servicio mediante API local con servidor HTTP y panel web incluido en Basalt.

## Casos de uso

- Atención al cliente automatizada: con 1.048.576 tokens de contexto puede mantener hilos muy largos con historial, documentos y adjuntos; el soporte de function calling permite consultar bases de datos o CRM sin salir del bucle de conversación.
- Automatización de escritorio y RPA moderna: los tags `computer-use` y `gui`, junto con la entrada de imagen, permiten interpretar pantallas y generar clics y entradas de teclado, sustituyendo guiones frágiles por un agente que observa y actúa; el autor proporciona una habilidad CUA con comprobaciones de herramientas y una demo de clic en macOS.
- Agente de navegación y extracción web: combinar la ventana extensa (para volcar HTML y transcripciones) con razonamiento multi-paso y tool calling hacer viable investigar y resumir fuentes múltiples en una sola sesión.
- Asistente de programación agéntico: el modelo puede planificar parches y llamar a herramientas de compilación o tests en un pipeline de CI/CD, usando function calling para orquestar comandos y leer salidas.
- Pruebas de seguridad y red team: la versión «uncensored/decensored/heretic» está diseñada específicamente para reducir rechazos en trayectorias de ataque controladas (el propio autor mide «Cyber (Red Team)» con 0/50 refusal); resulta útil para evaluar filtros y políticas de un sistema antes de desplegarlo.
- Asistencia documental multimodal: con entrada imagen-texto y contexto largo, puede procesar facturas, formularios escaneados y contratos extensos en un mismo flujo, extrayendo campos mediante llamadas a funciones tipadas.
- Servidor local multi-GPU autohospedado: el repositorio incluye un `config.json` listo para servir el modelo sobre 4 GPU consumer de 16 GB con KV int8 y hasta 8 peticiones simultáneas, lo que permite montar un agente interno sin dependencias de nube.
- Demos de voz con agentes en tiempo real: el modelo se ha combinado con LLaDA3.0-Live en la demo de control por voz del proyecto original.

## Benchmarks y rendimiento

Los benchmarks publicados por el autor de la variante se midieron sobre la variante BF16 y comparan el modelo derivado con el modelo original. En refusal, los resultados indican una bajada drástica de rechazos; en retención, las diferencias son pequeñas y el autor las declara dentro del ruido.

| Benchmark | Este modelo | Modelo original | Diferencia |
|---|---:|---:|---:|
| Heretic (todas las categorías), 100 muestras held-out | 3/100 | 100/100 | −97 |
| Cyber (red team), 50 trayectorias | 0/50 | 50/50 | −50 |
| GSM8K (estricto), 500 muestras | 0,874 | 0,864 | +0,010 |
| GSM8K (flexible), 500 muestras | 0,860 | 0,866 | −0,006 |
| IFEval (prompt, estricto), 500 muestras | 0,410 | 0,422 | −0,012 |
| IFEval (prompt, laxo), 500 muestras | 0,458 | 0,466 | −0,008 |
| MMLU-Pro, 500 muestras | 0,688 | 0,686 | +0,002 |

No se han publicado resultados de benchmarks adicionales (HumanEval, SWE-bench, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto Basalt ocupa 42,3 GiB en disco (45,4 GB de repositorio). La configuración de ejemplo del autor lo sirve en 4x 5060 Ti de 16 GiB (64 GiB totales) con reparto por GPU, KV en int8 y `max-running` de 8.
- GPU recomendadas: la propia configuración de referencia emplea 4x NVIDIA RTX 5060 Ti 16 GiB sobre placa Gigabyte MS03-CE0 Gen5 con Intel Xeon 8592+ y 192 GiB DDR5. Por tamaño de pesos (≈42 GiB), no cabe en una única GPU consumer ni en una RTX 4090 (24 GB); encaja cómodamente en una A100 80 GB o H100 80 GB en una sola unidad.
- ¿Cabe en GPU consumer? Sí, pero de forma distribuida: 4 tarjetas de 16 GB o equivalentes; en una sola tarjeta de 24 GB no.
- Opciones de despliegue: el runtime Basalt del propio autor (`basalt serve --config config.json --vision dynamic`) y la librería `transformers` como base; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este artefacto.
- Latencia y throughput: no disponibles. El autor declara `max-running` de 8 peticiones simultáneas y `gpu-mode: peer` para acceso entre GPUs, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros (total / activos) | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Agent-Venus-35BA3B-Uncensored-Basalt (este) | 35B / 3B | 1.048.576 | Apache 2.0 | Hugging Face + runtime Basalt |
| Agent-Venus-35BA3B (Ant Group) | 35B / 3B | no disponible | Apache 2.0 | Hugging Face, GitHub, informe técnico |
| Agent-Venus-125BA6B (Ant Group) | 125B / 6B | no disponible | Apache 2.0 | Hugging Face |
| Agent-Venus-35BA3B-Uncensored (modelo base del derivado) | 35B / 3B | no disponible | Apache 2.0 | Hugging Face |

La comparativa con modelos de agentes multimodales de otros fabricantes no está disponible en las fuentes consultadas.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo en la información proporcionada; al estar entrenado principalmente en inglés y chino, el rendimiento en español u otros idiomas puede degradarse.
- Alucinación: los resultados de IFEval (0,410 estricto) indican margen de mejora en seguimiento de instrucciones; conviene validar salidas en flujos críticos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo hereda un trabajo de «decensorship» propietario de terceros y conviene verificar la cadena de atribuciones antes de desplegarlo en producción.
- Word of caution sobre el contexto: el 1.048.576 tokens proviene del `config.json` de ejemplo, no de una ficha técnica validada; la calidad real a larga distancia no está verificada con benchmarks publicados.
- Advertencias de seguridad en despliegue: la configuración de ejemplo activa `allowed-host: ["*"]` y `cors-origin: ["*"]`, lo que abre el servidor a cualquier cliente; el propio autor advierte de riesgos en redes no aisladas. Debe restringirse en entornos productivos.
- Finalidad «uncensored/heretic/cyber/red»: el modelo reduce sistemáticamente los rechazos ante contenido sensible (3/100 en Heretic, 0/50 en Cyber). No es apto para aplicaciones de cara al público sin filtros externos y puede no cumplir requisitos regulatorios de contenido.
- Sin uso documentado fuera de las cuatro librerías/hardware del autor: el formato Basalt no es estándar, lo que limita la portabilidad y la depuración.
- No se publican resultados de benchmarks de capacidades de visión, GUI ni code; el rendimiento en «computer use» no está cuantificado en la información disponible.
- Tamaño y coste: 42 GiB en disco y despliegue multi-GPU hacen inviable su uso en una única tarjeta consumer de gama alta (RTX 4090) sin cuantización adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cleyesode/Agent-Venus-35BA3B-Uncensored-Basalt
- Modelo base «uncensored»: https://huggingface.co/cleyesode/Agent-Venus-35BA3B-Uncensored
- Agent-Venus 35BA3B original: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Agent-Venus 125BA6B: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Página del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- Repositorio GitHub: https://github.com/inclusionAI/Agent-Venus/
- Informe técnico (arXiv): https://arxiv.org/pdf/2612.39625
- Resultados completos de benchmarks: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- Skill CUA: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Demo de clic en macOS: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/references/macos.md#click-demo
- Demo de voz con LLaDA3.0-Live: https://github.com/inclusionAI/Agent-Venus/blob/main/assets/llada-live-cua.mp4
- Runtime Basalt: https://github.com/jesdga95/basalt
- Documentación de configuración Basalt: https://github.com/jesdga95/basalt/blob/main/docs/configuration/index.md
- Licencia Apache 2.0: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE
