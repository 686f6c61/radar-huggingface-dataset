# MubitLabs/Mubit-Browser-Qwen3.5-0.8B-MiniOrchestrator

## Resumen

Mubit-Browser-Qwen3.5-0.8B-MiniOrchestrator es un modelo multimodal de pesos abiertos, ultracompacto (852.985.920 parámetros, es decir, unos 0,85B), desarrollado por MubitLabs a partir de Qwen/Qwen3.5-0.8B. Su propósito no es la generación de texto generalista, sino actuar como mini-orquestador especializado que opera en el borde del navegador: recibe capturas de pantalla de interfaces (UI, DevTools, gráficos, ServiceNow) junto con texto y decide a qué especialista derivar la tarea, emitiendo llamadas a herramientas en JSON válido.

El modelo se ha obtenido mediante una técnica propietaria que el autor denomina "weight-space programming" (programación en el espacio de pesos), implementada en la plataforma Mubit. Según la model card, este proceso compila políticas, habilidades de dominio y barreras de seguridad directamente en los pesos, con una supuesta cota matemática de olvido cero, y produce un checkpoint BF16 estándar sin hooks ni código remoto (`trust_remote_code=False`, `hooks_required=0`).

Su relevancia actual reside en el despliegue en el navegador: el autor declara una huella de aproximadamente 560 MB en cuantización Q4 para WebGPU, lo que permite ejecutar el orquestador en el cliente sin depender de servidores. La mejora declarada frente al modelo base es notable en las métricas de enrutamiento: del 25,5 % al 93,6 % de precisión global de derivación a especialistas y del 41,7 % al 100,0 % en enrutamiento de capturas multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), clase `Qwen3_5ForConditionalGeneration`; detalles internos de capas y atención no disponibles |
| Parametros totales | 852.985.920 (~0,85B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); Q4 para exportación ONNX/WebGPU (huella ~560 MB); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; exportación a ONNX (multisubgrafo para WebGPU) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer multimodal de la familia Qwen3.5 que procesa entradas de imagen y texto y genera texto. La model card no detalla la arquitectura interna (número de capas, dimensionalidad, mecanismo de atención o codificador visual), por lo que esos datos deben consultarse en la ficha del modelo base. El checkpoint resultante se carga con la clase nativa `Qwen3_5ForConditionalGeneration` de transformers (requiere versión 5.0 o superior) y no necesita código remoto.

El entrenamiento no sigue un pipeline convencional de preentrenamiento más RLHF: se trata de una compilación de comportamiento sobre los pesos del modelo base mediante la técnica de Mubit. La model card no especifica el número de tokens de entrenamiento ni la composición exacta del dataset, pero sí declara que los datos de construcción y evaluación son exclusivamente de licencia permisiva: ServiceNow/ui-vision (MIT), Team-ACE/ToolACE (Apache-2.0) y benchmarks originales de delegación multimodal con licencia Apache-2.0. La evaluación se realizó sobre 47 tareas estrictamente reservadas: 23 de texto (incluidas trampas adversariales de código en línea y prompts de ToolACE) y 24 capturas multimodales de UI, DevTools, gráficos y ServiceNow.

La innovación técnica destacable es el propio método de "programación en el espacio de pesos", que según el autor permite incorporar políticas y habilidades sin degradar el conocimiento previo (olvido cero acotado matemáticamente) y sin artefactos de inferencia como hooks. El autor publica además un manifiesto de checksums SHA-256 de los pesos y un fichero de configuración de exportación WebGPU.

## Capacidades

- Enrutamiento a especialistas: clasifica la tarea entrante y decide qué especialista o herramienta debe resolverla, con una precisión declarada del 93,6 % en el conjunto de evaluación reservado.
- Enrutamiento multimodal: interpreta capturas de pantalla de interfaces, DevTools, gráficos y sistemas empresariales (ServiceNow) para decidir si la tarea requiere visión (`needs_vision`), con un 100,0 % de acierto declarado en las 24 tareas multimodales.
- Llamada a herramientas con salida JSON: genera llamadas a herramientas en JSON válido con una tasa declarada del 100,0 %.
- Razonamiento multi-paso orientado a agentes: está diseñado como orquestador dentro de un pipeline de agentes, no como ejecutor final.
- Procesamiento de imagen y texto: pipeline `image-text-to-text`, con soporte de entradas visuales junto a instrucciones textuales.
- Despliegue en navegador: exportable a ONNX/WebGPU mediante Transformers.js para inferencia local en el cliente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Orquestación de agentes en el navegador: el modelo recibe la intención del usuario y la captura de pantalla actual, y emite una llamada JSON al especialista adecuado; su huella Q4 de ~560 MB permite ejecutarlo en WebGPU sin backend.
- Enrutamiento de capturas de interfaz en asistentes de soporte: ante una imagen de una pantalla de ServiceNow o de DevTools, decide si la consulta requiere un modelo de visión o puede resolverse con un especialista textual, reduciendo llamadas innecesarias a modelos mayores.
- Automatización de flujos de trabajo web: integrado en una extensión de navegador, clasifica la tarea del usuario (rellenar formulario, extraer dato, diagnosticar error) y delega en la herramienta correspondiente con JSON estructurado.
- Pasarela de bajo coste en pipelines multi-modelo: actúa como primera etapa que filtra y deriva peticiones, evitando invocar modelos grandes para tareas que un especialista pequeño puede resolver.
- Diagnóstico asistido en DevTools: a partir de una captura de la consola o del panel de red, identifica el tipo de problema y enruta a un especialista de depuración o de documentación.
- Procesamiento en el borde con privacidad: al ejecutarse localmente en el navegador, las capturas de pantalla no abandonan el dispositivo antes de la decisión de enrutamiento, lo que encaja en entornos con requisitos de confidencialidad.
- Evaluación y prototipado de orquestadores: sirve como referencia ligera para comparar estrategias de delegación y de salida JSON estructurada en sistemas de agentes.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 47 tareas estrictamente reservadas (23 de texto y 24 multimodales), comparados con el modelo base Qwen/Qwen3.5-0.8B:

| Metrica | Base (Qwen3.5-0.8B) | MiniOrchestrator | Delta |
|---|---|---|---|
| Precisión global de enrutamiento a especialistas | 25,5 % | 93,6 % | +68,1 pp |
| Precisión de enrutamiento multimodal (n=24) | 41,7 % | 100,0 % | +58,3 pp |
| Precisión de enrutamiento `needs_vision` | 61,7 % | 95,7 % | +34,0 pp |
| Tasa de llamada a herramienta con JSON válido | 87,2 % | 100,0 % | +12,8 pp |
| Tasa de violación de código en línea (menor es mejor) | 0,0 % | 4,3 % | +4,3 pp |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores son internas del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 2-3 GB.
- VRAM en Q4 (exportación ONNX/WebGPU): huella declarada de ~560 MB, apta para GPU integradas y navegadores.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16 (RTX 3050/4060, T4); para Q4 en WebGPU basta con hardware consumer modesto. A100/H100 no son necesarias y estarían sobredimensionadas para este tamaño.
- GPU consumer: sí cabe en prácticamente todas las GPU consumer modernas, incluidas las integradas con soporte WebGPU.
- Opciones de despliegue: vLLM (`vllm serve ... --dtype bfloat16`), Transformers con `AutoModelForImageTextToText` (transformers >= 5.0), y exportación ONNX/WebGPU mediante Transformers.js (`scripts/convert.py` y `scripts/quantize.py`). Soporte de llama.cpp, Ollama o TGI no confirmado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mubit-Browser-Qwen3.5-0.8B-MiniOrchestrator | ~0,85B | No disponible | Orquestador multimodal de borde | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,85B | No disponible | Modelo multimodal generalista | Apache-2.0 | Hugging Face |
| Orquestadores especializados de mayor tamaño (p. ej. variantes de 3-8B) | 3-8B | Variable | Enrutamiento y tool calling | Variable | Variable |

La información proporcionada no incluye resultados comparativos con alternativas de la misma categoría distintas del modelo base. La comparación directa con el base es la única documentada por el autor.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está compilado para enrutamiento y delegación; no debe esperarse calidad de generación generalista ni de razonamiento profundo.
- Métricas autodeclaradas: los resultados de la tabla proceden del propio autor, sobre un conjunto de 47 tareas, sin verificación independiente ni reproducibilidad publicada más allá del manifiesto de checksums.
- Regresión en código en línea: la tasa de violación de código en línea sube del 0,0 % al 4,3 %, es decir, en algunos casos el modelo inserta código donde no debería.
- Sesgos conocidos: no documentados en la información disponible; al heredar el modelo base, pueden persistir los sesgos de Qwen3.5-0.8B.
- Riesgo de alucinación: no cuantificado; en tareas de enrutamiento, una alucinación se traduce en derivación a un especialista incorrecto.
- Idiomas: no se especifican los idiomas soportados; conviene validar el comportamiento en castellano antes de producción.
- Contexto: la longitud de contexto no está publicada, lo que impide garantizar conversaciones multi-turno largas.
- Licencia: Apache-2.0 permite uso comercial, pero debe conservarse la atribución al modelo base de Qwen Team (Alibaba Cloud) y cumplirse los términos de los datasets citados.
- Dependencia de versión: requiere transformers >= 5.0 para la clase nativa; versiones anteriores no cargarán el modelo sin adaptaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Browser-Qwen3.5-0.8B-MiniOrchestrator
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Plataforma Mubit (beta): https://beta.mubit.ai
- Transformers.js: https://github.com/huggingface/transformers.js
- Dataset ServiceNow/ui-vision: https://huggingface.co/datasets/ServiceNow/ui-vision
- Dataset Team-ACE/ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Ficheros del repositorio citados en la model card: `benchmark_summary.json`, `onnx_webgpu_config.json`, `sha256_manifest.json`, `LICENSE`
