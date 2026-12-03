# MisakaMikotoGHR/ZhiDian-Qwen3.5-LoRA-GGUF

## Resumen

ZhiDian v1.2 es un conjunto de cuatro adaptadores LoRA en formato GGUF publicados por el desarrollador independiente MisakaMikotoGHR bajo el identificador `MisakaMikotoGHR/ZhiDian-Qwen3.5-LoRA-GGUF`. No se trata de un modelo completo, sino de adaptadores de bajo rango (entre 40,5 y 55,5 MiB cada uno) que se montan sobre los pesos públicos de Qwen3.5 en sus variantes de 4B y 9B (`unsloth/Qwen3.5-4B-GGUF` y `unsloth/Qwen3.5-9B-GGUF`) mediante `llama.cpp` a partir de la build `b12110`. Forman parte del proyecto ZhiDian, un entorno de trabajo de escritorio para Windows que funciona de forma local y sin conexión, orientado a la automatización de oficina y al control de acciones sobre el escritorio en lenguaje natural.

Cada tier (4B y 9B) incluye dos adaptadores especializados: uno de *computer-use*, que realiza grounding de capas de ventana y genera JSON de acciones sobre la interfaz, y otro de *file-ops*, centrado en clasificación de archivos, archivado y enrutado de habilidades ofimáticas. El modelo base Qwen3.5 aporta capacidades multimodales a través de un proyector de visión (`mmproj-F16.gguf`), de modo que el adaptador de computer-use puede operar con entrada de imagen además de texto.

La relevancia de esta publicación es acotada pero específica: demuestra un patrón de despliegue de adaptadores LoRA en GGUF que se montan en caliente sobre pesos upstream sin necesidad de runtime Python, con verificación criptográfica SHA-256 y compatibilidad con `llama-server`. El repo ocupa 0,2 GB y acumula 83 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer Qwen3.5; multimodal con proyector de visión |
| Parámetros totales | 29.097.984 (dato reportado en safetensors del repo); los adaptadores individuales pesan entre 40,5 y 55,5 MiB |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en los ejemplos de 4B y 8192 en los de 9B (configuración de `--ctx-size` en la model card) |
| Tipos de cuantización | Adaptadores en GGUF; pesos base en Q4_K_M; builds fusionadas propias en IQ3_XS con mmproj en Q8_0 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptadores LoRA); pesos base GGUF Q4_K_M; proyector de visión mmproj-F16 |

## Arquitectura y entrenamiento

Los cuatro adaptadores son LoRA de rango bajo entrenados sobre Qwen3.5-4B y Qwen3.5-9B. El modelo base es un transformer multimodal de la familia Qwen3.5, con un proyector de visión separado que se carga mediante `--mmproj` en `llama-server`. Los adaptadores se montan en tiempo de inferencia con el flag `--lora` de `llama.cpp`, sin necesidad de fusionar pesos ni de runtime Python; el repo incluye además builds fusionadas de un solo archivo en cuantización IQ3_XS (2,00 GB para 4B y 3,89 GB para 9B, con mmproj en Q8_0) que son compilaciones locales separadas y no forman parte de los ocho artefactos publicados.

El entrenamiento se realizó exclusivamente sobre datos sintéticos, según la model card. No se especifica el número de tokens ni la composición detallada del dataset más allá de la orientación a tareas de computer-use y file-ops. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación posteriores al ajuste supervisado. La evaluación reportada proviene de puertas de regresión internas de salida estructurada con N = 80 por LoRA, que miden adherencia a esquema JSON y precisión de enrutado sintético; el autor advierte explícitamente que no son OSWorld, ScreenSpot ni benchmarks de GUI del mundo real.

## Capacidades

- Generación de JSON estructurado para acciones de escritorio (computer-use action JSON) y grounding de capas de ventana superpuestas.
- Clasificación de archivos, archivado y enrutado de habilidades ofimáticas (file-ops).
- Entrada multimodal en el adaptador de computer-use, gracias al proyector de visión del modelo base.
- Control de acciones de escritorio en lenguaje natural mediante `parseDesktopActionIntent` y el componente AI Command Control del entorno ZhiDian.
- Soporte de tooling MCP sin interfaz gráfica y multiplataforma.
- Capacidades multilingües limitadas a inglés y chino.
- Integración con siete estudios interactivos con CSP estricta dentro de ZhiDian Desktop.
- No se documentan capacidades de tool calling genérico, agentes multi-paso fuera del ámbito ZhiDian ni modo de razonamiento extendido más allá de lo que aporte el modelo base.

## Casos de uso

- Automatización de acciones sobre el escritorio Windows: el adaptador de computer-use traduce intenciones en lenguaje natural a JSON de acciones ejecutables, lo que permite controlar ventanas y capas superpuestas sin scripts manuales.
- Organización y clasificación de archivos en un equipo local: el adaptador de file-ops categoriza documentos y decide rutas de archivado, adecuado para entornos donde los datos no pueden salir de la máquina.
- Enrutado de habilidades ofimáticas dentro de un asistente de escritorio: el modelo selecciona la habilidad adecuada (archivar, clasificar, mover) según el contexto, lo que simplifica la lógica de orquestación del cliente.
- Despliegue de asistentes de escritorio totalmente offline: al montarse sobre `llama-server` sin Python, encaja en equipos con requisitos de privacidad y sin conectividad.
- Grounding visual de ventanas en flujos de trabajo con múltiples capas: la entrada multimodal permite identificar la ventana objetivo antes de emitir la acción.
- Integración en pipelines MCP headless: el tooling MCP multiplataforma permite usar los adaptadores desde servicios sin interfaz gráfica para tareas de automatización por lotes.
- Prototipado de agentes de escritorio con verificación de integridad: el manifiesto SHA-256 y el registro `v06-adapters.json` facilitan la validación de artefactos en despliegues controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, OSWorld, ScreenSpot) en la información disponible. La model card solo reporta métricas de puertas de regresión sintéticas internas (N = 80 por LoRA) sobre adherencia a esquema JSON y precisión de enrutado sintético, sin cifras concretas en el extracto proporcionado.

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU | no disponible | No reportado |
| HumanEval | no disponible | No reportado |
| GSM8K | no disponible | No reportado |
| OSWorld | no disponible | El autor indica explícitamente que no se evaluó |
| ScreenSpot | no disponible | El autor indica explícitamente que no se evaluó |
| Puerta interna JSON (N=80) | reportada sin cifras en el extracto | Solo esquema y enrutado sintético |

## Requisitos de hardware

- VRAM estimada: los adaptadores añaden entre 40,5 y 55,5 MiB sobre los pesos base. Con Q4_K_M, el 4B requiere aproximadamente 2,74 GB de pesos más 672 MB de proyector de visión; el 9B, unos 5,68 GB más 918 MB de proyector.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el tier 4B y 8 GB para el 9B en Q4_K_M; A100 y H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 y superiores; el 4B cabe incluso en GPUs de 6-8 GB.
- Opciones de despliegue: `llama.cpp` build `b12110` o superior mediante `llama-server`; no se documenta soporte para vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ZhiDian v1.2 LoRA (este) | Adaptadores sobre 4B/9B | 4096 / 8192 | Apache 2.0 | Computer-use y file-ops sobre Qwen3.5 | GGUF en HF |
| Qwen3.5-4B (base) | 4B | no disponible en la información | Apache 2.0 (según upstream) | Modelo generalista multimodal | GGUF en unsloth |
| Qwen3.5-9B (base) | 9B | no disponible en la información | Apache 2.0 (según upstream) | Modelo generalista multimodal | GGUF en unsloth |
| Adaptadores LoRA de computer-use genéricos | Variable | Variable | Variable | Automatización de GUI | no disponible |

La comparativa con alternativas específicas de computer-use no está disponible en la información proporcionada; los únicos puntos de referencia son los modelos base sobre los que se montan los adaptadores.

## Limitaciones y advertencias

- Los adaptadores están entrenados exclusivamente con datos sintéticos; su generalización a entornos de escritorio reales no está validada por benchmarks públicos.
- Las métricas reportadas son puertas internas de salida estructurada (N = 80), no evaluaciones de GUI del mundo real; el autor lo advierte de forma explícita.
- Idiomas limitados a inglés y chino; no hay soporte documentado de castellano.
- El adaptador de file-ops no es multimodal; solo el de computer-use carga el proyector de visión.
- Riesgo de alucinación en la generación de JSON de acciones: una acción mal formada podría ejecutarse sobre el escritorio si el cliente no valida el esquema.
- Dependencia de una build concreta de `llama.cpp` (`b12110`) y de revisiones fijadas de los repos upstream; cambios en estos pueden romper la compatibilidad.
- Las builds fusionadas IQ3_XS son compilaciones locales separadas y no forman parte de los artefactos publicados con verificación SHA-256.
- Licencia Apache 2.0, que permite uso comercial, pero la atribución upstream de Qwen debe conservarse según `LICENSE-Qwen.txt`.
- El proyecto ZhiDian está orientado a Windows; el soporte en otros sistemas se limita al tooling MCP headless.

## Enlaces

- Hugging Face: https://huggingface.co/MisakaMikotoGHR/ZhiDian-Qwen3.5-LoRA-GGUF
- Modelo base 4B (upstream): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Modelo base 9B (upstream): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Licencia: https://huggingface.co/MisakaMikotoGHR/ZhiDian-Qwen3.5-LoRA-GGUF/blob/main/LICENSE-Qwen.txt
- Repositorio de `llama.cpp`: no disponible en la información proporcionada
- Paper, blog o demo del proyecto ZhiDian: no disponible en la información proporcionada
