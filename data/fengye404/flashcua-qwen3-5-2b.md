# fengye404/FlashCUA-Qwen3.5-2B

## Resumen

FlashCUA-Qwen3.5-2B es un modelo de vision-lenguaje compacto de 2.274.069.824 parámetros (aproximadamente 2,27 mil millones), afinado por el autor fengye404 a partir de Qwen/Qwen3.5-2B, especializado en operar interfaces gráficas mediante visión pura (computer use / GUI agent). Resuelve el problema de controlar escritorios y páginas web locales sin depender de APIs de cloud, emitiendo comandos de su propio lenguaje reducido denominado FlashCUA RIL en coordenadas normalizadas 0..999.

El modelo se ha post-entrenado sobre FlashCUA-GUI-RIL-Dataset, compuesto por 16.879 transiciones SFT auditadas visualmente a 1280x736 procedentes de macOS, Windows, Linux y UI web, más 8.706 prompts verificables de RL online, cubriendo 29.417 capturas de pantalla y acciones RIL cruzando sistemas operativos. Su relevancia ahora reside en su equilibrio tamaño/rendimiento: con 2,27B de parámetros y 2,45 GB de memoria activa en cuantización 4-bit, consigue 24/24 de grounding de botones (error mediano de 1,7 px) y 20/24 en tareas completas de escritorio en un entorno Apple M5 Max, a 218 ms por paso.

El repositorio ocupa 9,1 GB en safetensors BF16 universal, con licencia Apache 2.0, soporte zh/en y compatibilidad con el pipeline image-text-to-text de transformers.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language model de tipo transformer multimodal (familia Qwen3.5, clase Qwen3_5ForConditionalGeneration), con pesos mtp.* nativos preservados |
| Parámetros totales | 2.274.069.824 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (safetensors universal); MLX 4-bit (variante FlashCUA-0.8B/2B/4B-MLX-4bit); GGUF Q4_K_M / Q5_K_M / Q8_0 / F16 + mmproj (repositorio FlashCUA-Qwen3.5-2B-GGUF) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), más variantes MLX y GGUF |

Datos adicionales: tamaño del repositorio 9,1 GB; librería transformers; pipeline image-text-to-text; modelo base Qwen/Qwen3.5-2B; dataset fengye404/FlashCUA-GUI-RIL-Dataset; etiquetas computer-use, gui-agent, flashcua, vision-language-model, qwen3_5, endpoints_compatible.

## Arquitectura y entrenamiento

El modelo parte del backbone vision-langauge Qwen3.5 en su variante de 2.274.069.824 parámetros, adaptado para el pipeline image-text-to-text. Es un modelo multimodal de tipo transformer que acepta una imagen de pantalla (1280x736 como resolución de referencia) junto a una instrucción textual y emite una acción en coordenadas normalizadas 0..999. En el proceso de generación se prefija la salida del asistente con etiquetas think vacías y un delimitador de apertura «, deteniéndose inmediatamente al emitir »; el modelo opera en modo zero-CoT, es decir, responde directamente con un único comando RIL sin razonamiento intermedio.

El entrenamiento consta de dos etapas: un SFT de 16.879 transiciones auditadas visualmente a 1280x736, y un posterior online RL (DR-GRPO) con 8.706 prompts verificables. El conjunto de datos total abarca 29.417 capturas procedentes de macOS, Windows, Linux y UI web, con las coordenadas unificadas al rango 0..999 y sin solapamiento con el conjunto de evaluación (holdout). El vocabulario de salida RIL incluye click!, double!, right!, move!, drag!, scroll!, type!, key!, composiciones como type!"...">key!return, noop!, done! y fail!.

## Capacidades

- Grounding visual de controles de interfaz: identificación y localización de botones, campos y elementos con coordenadas normalizadas 0..999 (24/24 objetivos en el benchmark de grounding, con error mediano de 1,7 px).
- Generación de acciones GUI en un lenguaje reducido propio (FlashCUA RIL) con semántica de click simple, doble clic, clic derecho, movimiento, arrastre, desplazamiento (scroll), escritura de texto, atajos de teclado, compuestos y estados noop/done/fail.
- Operación multi-paso de flujos de interface, incluyendo formularios y tareas de varios pasos (2/8 episodios completados en el benchmark de form workflows).
- Capacidad multimodal: procesa una imagen de pantalla y un prompt de texto (pipeline image-text-to-text).
- Modo zero-CoT: responde sin razonamiento explícito, con la salida forzada mediante prefijo de etiquetas think vacías y cierre en ».
- Soporte multilingüe en zh y en.
- Compatibilidad con cuantizaciones GGUF y MLX 4-bit para despliegue local fuera del formato BF16.

## Casos de uso

- Automatización de escritorio local: el modelo ejecuta comandos RIL en una pantalla 1280x736 con latencia de 218 ms por paso en un Apple M5 Max con cuantización 4-bit, lo que permite bucles de control en tiempo real sin salir a cloud.
- Agente de escritorio cerrado sobre formularios: gestiona interacciones con seguimiento del estado visual del form (benchmark de form workflows) mediante acciones click!, type! y compuestos type!...>key!return.
- Automatización de tareas en interfaz web: 20/24 tareas completadas en el benchmark de desktop y web sobre tareas no vistas, apropiado para flujos de navegación con acciones RIL directas.
- Investigación en agentes de computer use: sirve como modelo de referencia pequeño y open source (Apache 2.0) para evaluar estrategias de grounding y RL en entornos locales.
- Clics de precisión en modo continuo (Aim): 10/10 en el benchmark con 2,34 s totales, útil para tareas de puntería o interacción repetitiva controlada por software.
- Despliegue en portátiles Apple Silicon: las variantes MLX 4-bit reducen la memoria activa a 2,45 GB, permitiendo alojar el modelo junto con el sistema en equipos M-series.
- Entornos con requisitos de permanencia local y privacidad: al no requerir conexión a un servicio externo, encaja en estaciones con datos sensibles donde el control visual del escritorio debe permanecer en el equipo.
- Integración en pipelines de CI/QA visual: el modelo puede ser usado en pruebas de interfaces gráficas sobre entornos macOS, Windows y Linux.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card, medidos en vision pura 1280x736, cuantización 4-bit sobre Apple M5 Max. Los valores "—" indican que no se reportaron resultados para esa tarea y modelo en la información disponible.

| Modelo | Memoria activa | Paso mediano | UI grounding (24) | Form workflows (8) | Full-action desktop (24) | Aim 10 objetivos | Live 12306.cn (zero-shot) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (no post-entrenado) | 34,71 GB | 690 ms | — | — | — | 5,43 s (10/10) | 7/7 (13,0 s) |
| Qwen3.5-4B (no post-entrenado) | 3,03 GB | 388 ms | 14/24 (58,3%) | 6/8 | 9/24 (37,5%) | 4,17 s (10/10) | 0/7 |
| FlashCUA-0.8B (post-entrenado) | 0,99 GB | 111 ms | 24/24 (100,0%) | 2/8 | 14/24 (58,3%) | 1,78 s (10/10) | 0/7 |
| FlashCUA-2B (post-entrenado) | 2,45 GB | 218 ms | 24/24 (100,0%) | 2/8 | 20/24 (83,3%) | 2,34 s (10/10) | 2/7 |
| FlashCUA-4B (post-entrenado) | 3,03 GB | 322 ms | 24/24 (100,0%) | 8/8 (100,0%) | 21/24 (87,5%) | 3,49 s (10/10) | 5/7 (autocorrección visual) |

Resultados específicos del modelo 2B citados en la cabecera de la model card: grounding de botón de un paso 24/24 (100%, 1,7 px de error mediano), form workflows 2/8 (50% de progreso de hitos), benchmark amplio de 24 tareas retenidas 20/24 (83,3%), Aim con 10 objetivos 2,34 s (10/10) y 12306.cn zero-shot 12 pasos 2/7 hitos.

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/memoria activa de inferencia: 2,45 GB con cuantización 4-bit (dato reportado para la variante MLX 4-bit); el formato universal BF16 requiere el repositorio de 9,1 GB y más memoria de la reportada en la card.
- El modelo cabe en GPU de consumo y en portátiles: la model card lo evalúa sobre Apple M5 Max (plataforma Apple Silicon con cuantización 4-bit).
- Variantes de cuantización para otros entornos: GGUF Q4_K_M, Q5_K_M, Q8_0 y F16 con mmproj, en el repositorio FlashCUA-Qwen3.5-2B-GGUF.
- Opciones de despliegue: transformers (clase Qwen3_5ForConditionalGeneration), MLX 4-bit en Apple Silicon, y GGUF para runtimes compatibles con llama.cpp; el tag endpoints_compatible indica compatibilidad con endpoints tipo Hugging Face. No se detalla soporte específico de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput medidos: 218 ms por paso mediano en cuantización 4-bit sobre Apple M5 Max. Comparativa del entorno: 111 ms en 0.8B y 322 ms en 4B. No se ha publicado throughput agregado (tokens/s) en la información disponible.
- GPU recomendadas (A100, H100, RTX 4090, etc.): no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Memoria (4-bit) | Paso mediano | UI grounding (24) | Full-action (24) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| FlashCUA-Qwen3.5-2B | 2,27B | 2,45 GB | 218 ms | 24/24 | 20/24 | Apache 2.0 | HF (safetensors, MLX, GGUF) |
| FlashCUA-Qwen3.5-0.8B | no disponible | 0,99 GB | 111 ms | 24/24 | 14/24 | no disponible | HF (safetensors, MLX, GGUF) |
| FlashCUA-Qwen3.5-4B | no disponible | 3,03 GB | 322 ms | 24/24 | 21/24 | no disponible | HF (safetensors, MLX, GGUF) |
| Qwen3.5-4B (sin post-entrenar) | no disponible | 3,03 GB | 388 ms | 14/24 (58,3%) | 9/24 (37,5%) | no disponible | HF (modelo base) |
| Qwen4-35B-A3B (sin post-entrenar) | no disponible | 34,71 GB | 690 ms | no disponible | no disponible | no disponible | HF (modelo base) |

Contexto adicional: según la matriz de la release, la familia FlashCUA-Qwen3.5 cubre 0.8B (~1,0 GB 4-bit, ~112 ms/paso), 2B (~2,4 GB, ~219 ms/paso) y 4B (~3,0 GB, ~319 ms/paso). Frente a Qwen3.5-4B sin post-entrenar, FlashCUA-2B reduce ligeramente el paso mediano (218 vs 388 ms), duplica o triplica grounding (24/24 vs 14/24) y mejora de forma clara la tasa en tareas completas (20/24 vs 9/24).

## Limitaciones y advertencias

- Datos de conocimiento general y tareas estándar de texto (MMLU, código, matemáticas) no están evaluados ni reportados; el modelo es específico para computer use con visión pura y no debe asumirse como modelo generalista.
- En el benchmark de form workflows, FlashCUA-2B solo alcanza 2/8 episodios completados (50% de progreso), muy por debajo de FlashCUA-4B (8/8); para flujos multi-paso complejos se documenta que el 2B queda corto.
- En la prueba zero-shot sobre live 12306.cn el 2B obtiene 2/7 hitos (frente a 5/7 del 4B con autocorrección visual), lo que indica menor capacidad de recuperación ante errores en entornos reales.
- El modo de respuesta es zero-CoT con salida forzada a un único comando RIL; el modelo no produce explicaciones ni múltiples opciones y falla si el entorno no respeta el contrato de coordenadas 0..999 y el delimitador ».
- La resolución de referencia es 1280x736; no hay información disponible sobre tolerancia a otras resoluciones o aspect ratios.
- Idiomas soportados limitados a zh y en; no hay información sobre multilingüismo adicional.
- Sesgos conocidos, riesgos de alucinación en texto general y restricciones comerciales específicas: no disponible en la información proporcionada. La licencia declarada es Apache 2.0, que permite uso comercial, pero la model card no aporta advertencias adicionales sobre datos de entrenamiento ni derechos de terceros.
- El entrenamiento procede de datos propios del autor (FlashCUA-GUI-RIL-Dataset) con capturas de múltiples sistemas operativos; no se detallan riesgos de sobreajuste a los entornos del dataset aparte de la métrica en tareas retenidas (20/24).
- Repositorio pequeño y con escasa adopción (68 descargas, 0 likes en el momento de la consulta), lo que implica soporte limitado y comunidad reducida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/fengye404/FlashCUA-GUI-RIL-Dataset
- Variante 0.8B: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B
- Variante 0.8B MLX 4-bit: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-MLX-4bit
- Variante 0.8B GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B-GGUF
- Variante 2B MLX 4-bit: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-MLX-4bit
- Variante 2B GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-GGUF
- Variante 4B: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B
- Variante 4B MLX 4-bit: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-MLX-4bit
- Variante 4B GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B-GGUF
- Paper, blog, repositorio de código y demos adicionales: no disponibles en la información proporcionada.
