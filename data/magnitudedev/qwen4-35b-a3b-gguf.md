# magnitudedev/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es una distribución cuantizada del modelo Qwen4-35B-A3B de Qwen, empaquetada por magnitudedev para su uso dentro de la aplicación Magnitude. Se trata de un modelo de arquitectura MoE (mixture of experts) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, orientado a tareas multimodales de imagen-texto y conversación. El repositorio combina expertos enrutados en NVFP4 con un núcleo no-experto de ~2.250 millones de parámetros cuantizado a Q8_0, además del drafter especulativo DFlash2 y un proyector de visión en BF16.

La relevancia de esta ficha radica en que no es un GGUF estándar: incorpora tensores auxiliares por experto (`.scale` e `.input_scale`) y una tabla PLE de n-gramas de 160 millones de filas aislada para streaming desde SSD, lo que requiere el runtime propio de Magnitude. Según la model card, `llama.cpp` estándar no carga estos tensores por experto sobre pilas NVFP4, por lo que la portabilidad fuera del ecosistema Magnitude es limitada.

El modelo base es Qwen4-35B-A3B, del que no se ofrecen detalles de entrenamiento en la información disponible. La cuantización está pensada para decodificación local con batch=1, reduciendo el tráfico de decodificación por token de 5,08 GB/tok a 2,92 GB/tok según el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (con capas recurrentes GatedDeltaNet, hyper-connections y shared experts según la model card) |
| Parámetros totales | ~35B (repo de 45,6 GB; el dato de safetensors de 395.158.784 no es representativo del total) |
| Parámetros activos | ~3B (A3B en el nombre; núcleo no-experto de ~2,25B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Expertos enrutados NVFP4 (W4A4) + núcleo no-experto Q8_0 + proyector de visión BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tensores `.scale`/`.input_scale` por experto y tabla PLE en shard separado) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con expertos enrutados y un núcleo denso de ~2,25B parámetros. La model card menciona explícitamente capas recurrentes GatedDeltaNet, hyper-connections, shared experts y `lm_head` como componentes sensibles del núcleo no-experto, lo que sugiere un diseño híbrido con estado recurrente además de atención. Los expertos enrutados se repackean bit a bit desde el checkpoint W4A4 calibrado con NVIDIA ModelOpt de RadixArk, mientras que el núcleo se cuantiza a Q8_0 en lugar de BF16.

La innovación principal de este empaquetado es la combinación de expertos NVFP4 con núcleo Q8_0 para decodificación local a batch=1, junto con el drafter especulativo DFlash2 que Magnitude empareja automáticamente. También se aísla una tabla PLE de n-gramas de 160M filas en el shard 2 para streaming bajo demanda desde SSD. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con proyector de visión en BF16.
- Razonamiento con modo thinking por defecto, configurable mediante `reasoning_effort` (`xhigh`, `high`, `low`, `off`) y `preserve_thinking`.
- Decodificación especulativa mediante el drafter DFlash2, que acelera la generación.
- Integración con herramientas de agente: la app Magnitude ofrece conexiones de un clic con Pi, OpenCode, Hermes, OpenClaw, Codex, Claude Code, Oh My Pi y Cline.
- API compatible con OpenAI (`/inference/v1`) y con Anthropic (`/inference/anthropic`).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Asistencia conversacional local: el modelo puede mantener diálogos multi-turno con modo thinking activado por defecto, ajustando el esfuerzo de razonamiento según la tarea, lo que resulta adecuado para un asistente de escritorio con privacidad de datos.
- Automatización de agentes de código: mediante las conexiones de Magnitude con Codex, Claude Code o Cline, el modelo puede actuar como backend local para tareas de edición y revisión de código en el IDE.
- Análisis de imágenes y documentos: el pipeline image-text-to-text y el proyector de visión BF16 permiten describir, extraer o razonar sobre capturas, diagramas o documentos escaneados.
- Servidor de inferencia headless: `magnitude serve` expone endpoints compatibles con OpenAI y Anthropic en el puerto 10100, lo que facilita sustituir APIs en la nube por un backend local en máquinas SSH o contenedores Docker.
- Prototipado de pipelines de razonamiento multi-paso: el control de `reasoning_effort` permite comparar coste y calidad entre modos `low`, `high` y `xhigh` en una misma infraestructura.
- Despliegue en estaciones de trabajo con GPU consumer: la combinación NVFP4 + Q8_0 reduce el tráfico por token a 2,92 GB/tok, pensada para decodificación a batch=1 en hardware local.
- Evaluación de cuantizaciones híbridas: útil para investigadores que quieran medir la divergencia de calidad entre el checkpoint NVFP4 de datacenter y esta variante local con núcleo Q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 45,6 GB, por lo que la inferencia completa requiere al menos esa cifra más overhead, aunque el streaming de la tabla PLE desde SSD puede reducir la huella residente.
- GPU recomendadas: no disponibles en la información proporcionada; la model card menciona GB300 como referencia del checkpoint de datacenter, no de este empaquetado.
- GPU consumer: no confirmado; el diseño a batch=1 y el tráfico reducido de 2,92 GB/tok sugieren orientación a hardware local, pero no se especifican modelos concretos.
- Opciones de despliegue: Magnitude Desktop, CLI `magnitude` (`magnitude models pull`), `magnitude serve` con endpoints OpenAI y Anthropic, e instalación en Docker. `llama.cpp` estándar no carga los tensores por experto NVFP4 según la model card.
- Latencia y throughput: no disponibles; Magnitude muestra una estimación de tok/s antes de la descarga según el hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF (este) | ~35B totales / ~3B activos | no disponible | NVFP4 + Q8_0 | Apache 2.0 | HF, runtime Magnitude |
| RadixArk/Qwen4-35B-A3B-NVFP4 | ~35B totales / ~3B activos | no disponible | NVFP4 con núcleo BF16 | no disponible | HF, orientado a SGLang/ModelOpt |
| RadixArk/Qwen4-35B-A3B-Dflash2 | ~35B totales / ~3B activos | no disponible | no disponible | no disponible | HF, incluye drafter DFlash2 |
| Qwen/Qwen4-35B-A3B | ~35B totales / ~3B activos | no disponible | BF16 (presumiblemente) | no disponible | HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: la model card indica que `llama.cpp` estándar no carga los tensores `.scale`/`.input_scale` por experto sobre pilas NVFP4, por lo que el modelo depende del runtime de Magnitude.
- La tabla PLE de n-gramas de 160M filas se sirve por streaming desde SSD, lo que puede introducir latencia dependiente del almacenamiento.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Idiomas soportados: no disponible, lo que impide garantizar cobertura multilingüe.
- Longitud de contexto: no disponible.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los checkpoints de RadixArk.
- La cuantización NVFP4 de expertos y Q8_0 del núcleo puede introducir divergencia de calidad frente al modelo en BF16; el autor afirma que es "casi nula", pero no se aportan métricas.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica validación comunitaria mínima.

## Enlaces

- Hugging Face: https://huggingface.co/magnitudedev/Qwen4-35B-A3B-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Checkpoint DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Descarga de Magnitude: https://magnitude.dev/download
- Documentación: https://docs.magnitude.dev
- Instalación CLI only: https://docs.magnitude.dev/installation/cli-only
- Instalación Docker: https://docs.magnitude.dev/installation/docker
- Repositorio GitHub: https://github.com/magnitudedev/magnitude
- Discord: https://discord.gg/EHt48pPWdC
- Twitter/X: https://x.com/usemagnitude
