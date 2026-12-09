# AmanoShizukikun/NSLM-2-90M-1206-GGUF

## Resumen

NSLM-2-90M-1206-GGUF es la distribucion en formato GGUF del modelo NSLM-2-90M-1206, un modelo de lenguaje conversacional de muy pequeno tamano (89.255.447 parametros) desarrollado por el usuario independiente AmanoShizukikun. El modelo esta orientado a generacion de texto y conversacion en chino tradicional, ingles y japones, y esta disenado para ejecutarse en hardware modesto, incluyendo CPU, GPU integradas y GPUs discretas de gama baja.

La relevancia de esta ficha radica en su arquitectura custom, denominada `nslm`, que incorpora mecanismos poco habituales en modelos de este tamano: atencion local/global combinada, value residual y compuertas de salida por cabeza de atencion. Esta arquitectura no es compatible con llama.cpp estandar, lo que obliga a aplicar un parche especifico mantenido en el repositorio GitHub del autor. El modelo incluye soporte de tool calling mediante un fichero `capabilities.json` que describe las herramientas aprendidas durante el entrenamiento.

El repositorio GGUF ofrece dos cuantizaciones (Q8_0 con embeddings en F16, 112 MB, y F16, 180 MB) y esta acompanado de una demo web que ejecuta una version ONNX fp16 en el navegador. La licencia Apache-2.0 permite uso comercial, aunque la etiqueta `not-for-all-audiences` sugiere contenido potencialmente sensible en el corpus de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer custom `nslm` (atencion local/global, value residual, compuertas de salida por cabeza) |
| Parametros totales | 89.255.447 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (definida en `config.json` incluido en el repo) |
| Tipos de cuantizacion | Q8_0 (embeddings F16), F16 |
| Idiomas soportados | chino tradicional (zh), ingles (en), japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, safetensors (modelo base), ONNX fp16 (demo web) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 90M parametros con variantes tecnicas respecto al transformer estandar: atencion con mezcla de capas locales y globales, mecanismo de value residual (que suma la representacion de valores de capas anteriores a la actual, similar a lo propuesto en arquitecturas recientes para mejorar el flujo de gradiente) y compuertas de salida por cabeza de atencion que modulan la contribucion de cada cabeza antes de la proyeccion de salida. El identificador de arquitectura en GGUF es `nslm`, distinto de `llama`, lo que impide su carga en llama.cpp sin parche.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La model card del modelo base (referenciada pero no incluida en la informacion proporcionada) es la fuente indicada para esos datos. El modelo soporta una plantilla de chat propia (`chat_template.jinja`, version `nslm-chat/1.1`) y un fichero `capabilities.json` que enumera las herramientas que el modelo ha aprendido a invocar, lo que sugiere un entrenamiento orientado a function calling supervisado.

## Capacidades

- Generacion de texto conversacional multi-turno en chino tradicional, ingles y japones.
- Razonamiento basico y respuesta a instrucciones (modelo base de 90M, capacidad limitada por tamano).
- Tool calling / function calling: el fichero `capabilities.json` describe las herramientas aprendidas; el entorno de despliegue decide si habilitarlas.
- Soporte de agentes multi-paso: limitado por el tamano del modelo y la ventana de contexto no especificada.
- Capacidades multilingues restringidas a los tres idiomas declarados (zh, en, ja); no se declara soporte de otros idiomas.
- Ejecucion en navegador mediante build ONNX fp16 (demo oficial).
- No se declaran capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Chat conversacional ligero en navegador: la demo oficial ejecuta el modelo en ONNX fp16 dentro del navegador, adecuado para asistentes de personaje o demos interactivas sin backend.
- Asistente embebido en aplicaciones de escritorio Windows: la app NS-LM permite descargar el modelo y ejecutarlo en CPU, GPU discreta o GPU integrada via Vulkan, util para prototipos de asistente local sin conexion.
- Clasificacion y respuesta a intenciones en chino tradicional y japones: con 90M parametros, el modelo puede usarse para tareas de intencion acotada en pipelines de bajo coste.
- Generacion de respuestas en sistemas de personaje (role-play): el modelo esta orientado a conversacion y la etiqueta `not-for-all-audiences` sugiere un corpus con contenido adulto, adecuado para personajes sin filtros estrictos.
- Pruebas de tool calling en entornos de investigacion: el fichero `capabilities.json` permite experimentar con function calling en un modelo de bajo coste computacional.
- Educacion e investigacion sobre arquitecturas transformer alternativas: la combinacion de atencion local/global, value residual y compuertas por cabeza lo convierte en un banco de pruebas para estudiar estas variantes a escala reducida.
- Despliegue en dispositivos de borde (edge): con 112 MB en Q8_0, cabe en dispositivos con poca memoria y puede integrarse en aplicaciones moviles o IoT con requisitos minimos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica proporcionada es la tasa de coincidencia de siguiente token respecto a PyTorch: 98% para Q8_0 y 100% para F16, medida sobre 40 posiciones en textos en chino, ingles y japones.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para ambas cuantizaciones (112 MB Q8_0, 180 MB F16), mas overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con Vulkan o CUDA; el modelo esta pensado para GPUs integradas y discretas de gama baja.
- Cabe en cualquier GPU consumer (RTX 20xx en adelante, GTX 10xx, integradas Intel/AMD con Vulkan) y en CPU.
- Opciones de despliegue: app NS-LM (Windows), NSLM-2 WebUI, llama.cpp con parche `nslm.patch` (base b12986) compilado con `scripts/build-llama.ps1`, y ONNX Runtime para la demo web.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera inferencia en tiempo real en CPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| NSLM-2-90M-1206-GGUF | 89,3M | no disponible | zh, en, ja | Apache-2.0 | GGUF, safetensors, ONNX |
| Qwen2.5-0.5B | 494M | 32K | multilingue | Apache-2.0 | safetensors, GGUF |
| SmolLM2-135M | 135M | 8K | en (principalmente) | Apache-2.0 | safetensors, GGUF |
| TinyLlama-1.1B | 1,1B | 2K | en (principalmente) | Apache-2.0 | safetensors, GGUF |

La comparativa es orientativa: NSLM-2-90M es aproximadamente 1,5x menor que SmolLM2-135M y 5,5x menor que Qwen2.5-0.5B, pero ofrece soporte nativo de chino tradicional y japones, algo que SmolLM2 y TinyLlama no cubren. Su principal desventaja es la incompatibilidad con llama.cpp estandar, que exige mantener un parche propio.

## Limitaciones y advertencias

- Tamano muy reducido (90M): capacidad de razonamiento, conocimiento factual y coherencia en conversaciones largas claramente inferior a modelos de 0,5B o superiores; riesgo elevado de alucinacion.
- Etiqueta `not-for-all-audiences`: el corpus de entrenamiento puede contener contenido adulto o sensible; no apto para despliegues sin moderacion en entornos generalistas.
- Incompatibilidad con llama.cpp oficial: requiere aplicar el parche `nslm.patch` sobre la base b12986 y compilar; esto anade coste de mantenimiento y riesgo de rotura en actualizaciones.
- Cobertura idiomatica limitada a zh, en y ja; no se garantiza calidad en castellano ni en otros idiomas.
- Longitud de contexto no documentada en la informacion disponible; debe consultarse `config.json` antes de disenar flujos de contexto largo.
- Tool calling dependiente de `capabilities.json`: si el entorno de despliegue no lo interpreta, las herramientas no se activan.
- Aunque la licencia Apache-2.0 permite uso comercial, la ausencia de documentacion sobre el dataset de entrenamiento impide verificar la procedencia de los datos y posibles obligaciones adicionales.
- Modelo de autor individual sin evaluacion independiente publicada; no se recomienda para produccion critica sin validacion propia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AmanoShizukikun/NSLM-2-90M-1206-GGUF
- Modelo base: https://huggingface.co/AmanoShizukikun/NSLM-2-90M-1206
- Repositorio GitHub (parche llama.cpp y app): https://github.com/AmanoShizukikun/NSLM-2
- Demo web (ONNX fp16): https://amanoshizukikun.github.io/apps/sakura-chat/
