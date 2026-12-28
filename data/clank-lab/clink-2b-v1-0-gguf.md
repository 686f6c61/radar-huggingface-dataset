# Clank-Lab/Clink-2B-v1.0-GGUF

## Resumen

Clink-2B v1.0 (GGUF) es un asistente multimodal compacto de aproximadamente 2 000 millones de parámetros, desarrollado por Clank-Lab como un fine-tune del modelo base Qwen/Qwen3.5-2B. Está diseñado para ejecutarse en portátiles antiguos, dispositivos con 4-8 GB de RAM y directamente en el navegador mediante WebGPU, lo que lo posiciona como una opción de IA local de bajo consumo con capacidades de visión y de invocación de herramientas.

El modelo se distribuye exclusivamente en formato GGUF con cuantizaciones generadas mediante `llama-imatrix`, e incluye un proyector visual independiente en F16 para el procesamiento de imágenes. Su pipeline declarado es `image-text-to-text`, y combina el ajuste fino con conjuntos de datos orientados a razonamiento matemático (OpenR1-Math-220k) y a llamadas a herramientas (ToolACE).

Es relevante porque ocupa un hueco específico: modelos multimodales de alrededor de 1-2 GB que caben en memoria unificada o en la VRAM de GPUs de gama básica y funcionan en entornos de navegador, con licencia Apache-2.0, lo que facilita su uso comercial y su integración en aplicaciones web ligeras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la arquitectura de Qwen/Qwen3.5-2B) con proyector visual separado |
| Parametros totales | 1.942.653.248 (aprox. 1,94 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF: Q4_K_M (imatrix) y IQ3_M (imatrix); proyector visual en F16 |
| Idiomas soportados | No disponible (la model card no los lista) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con archivo `mmproj` F16 para visión) y artefacto `q4f16_1` para WebGPU |

## Arquitectura y entrenamiento

Clink-2B v1.0 parte de Qwen/Qwen3.5-2B, un modelo multimodal de aproximadamente 1,94 B de parámetros. El autor lo describe como un fine-tune con ajuste de refuerzo on-policy mediante "ToolACE Dr.GRPO", entrenado sobre los conjuntos Team-ACE/ToolACE (orientado a llamadas a herramientas) y open-r1/OpenR1-Math-220k (orientado a razonamiento matemático). La model card menciona un modo de razonamiento ("Thinking Off" en las evaluaciones), lo que sugiere soporte de etiquetas think, aunque no se detalla su comportamiento.

El empaquetado incluye un proyector visual (`clink-2b-v1-mmproj-f16.gguf`, 0,67 GB) que se carga de forma opcional solo cuando se procesan imágenes; el modelo de lenguaje en sí pesa 1,32 GB en Q4_K_M y 1,10 GB en IQ3_M. La cuantización emplea `llama-imatrix`, que según el autor mejora la perplejidad de validación (`2,8205` frente a `2,8559` en Q4_K_M estándar). No se proporcionan datos sobre número total de tokens de entrenamiento, composición detallada del dataset ni metodología de alineación más allá de la mención a GRPO.

## Capacidades

- Generación de texto conversacional y razonamiento en un solo turno o multi-turno.
- Capacidad de visión: entrada de imagen y texto mediante el proyector `mmproj` (mmmu-100 evaluado).
- Llamada de funciones y herramientas (tool calling), con énfasis específico en el rechazo de herramientas irrelevantes (mejora reportada de 60% a 82%).
- Generación y comprensión de código, evaluada con HumanEval+.
- Razonamiento matemático reforzado por el ajuste sobre OpenR1-Math-220k.
- Ejecución local en dispositivos de bajo consumo (4-8 GB de RAM) y en WebGPU dentro del navegador.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con el ecosistema `llama.cpp` / Ollama.

## Casos de uso

- Chat con imágenes en el navegador: integración directa del artefacto `q4f16_1` con WebGPU en `clank.online/chat` para describir o analizar imágenes sin instalar software, con una huella de memoria de aproximadamente 1,3 GB.
- Asistentes de llamadas a herramientas en dispositivos antiguos: el modelo puede decidir cuándo invocar una herramienta y cuándo ignorar herramientas irrelevantes, útil para automatizar pequeños flujos de trabajo en portátiles con recursos limitados.
- Prototipado de agentes locales: por su tamaño reducido se puede ejecutar en múltiples instancias concurrentes o en entornos de desarrollo sin GPU dedicada, permitiendo pruebas de agentes multi-paso.
- Apoyo educativo en matemáticas: el ajuste sobre OpenR1-Math-220k permite asistir en problemas matemáticos sencillos, con la ventaja de funcionar sin conexión a internet.
- Transcripción de interfaces visuales en herramientas de automatización de escritorio: combinación de visión y tool calling para interpretar capturas de pantalla y generar acciones de clic o selección.
- Revisión de código y generación de fragmentos ligeros en entornos locales: HumanEval+ reporta 45,0% en BF16, adecuado para sugerencias de autocompletado o generación de funciones pequeñas sin enviar datos a la nube.
- Despliegue embebido en aplicaciones web: el modelo puede incorporarse en un servicio o página con Ollama o llama.cpp para tareas de asistencia básica, con un requisito de memoria inferior a 2 GB.

## Benchmarks y rendimiento

| Benchmark | Stock Qwen3.5-2B | Clink-2B v1.0 | p emparejado |
|---|---:|---:|---:|
| BFCL v4 subset (300 tareas) | 76,3% | 78,3% | 0,430 |
| HumanEval+ (80 tareas @ 4096) | 38,8% | 45,0% | 0,267 |
| MMMU visión (100 tareas @ 768) | 45,0% | 40,0% | 0,359 |
| Suite mixta interna (210 tareas) | 77,6% | 83,8% | 0,029 |

Las mediciones se realizaron en BF16 con el modo "Thinking Off". El autor señala que las ganancias de BFCL (+2,0 pp) y HumanEval+ (+6,25 pp) son direccionales dado el tamaño muestral (`p > 0,05`), y que la caída en MMMU-100 no es estadísticamente significativa. En velocidad, se reportan 52,2 tok/s en Apple M4 con Q4_K_M. La model card también indica que `openbmb/MiniCPM5-2B` puntúa más alto en BFCL (82,0%) y HumanEval+ (68,8%).

## Requisitos de hardware

- Memoria aproximada de inferencia: 1,10 GB (IQ3_M) y 1,32 GB (Q4_K_M) para el modelo de texto; sumar 0,67 GB si se usa el proyector visual F16.
- Diseñado para dispositivos con 4-8 GB de RAM total, incluyendo portátiles antiguos.
- Funciona en CPU y en GPUs de gama básica; cabe en GPUs de consumo con 4 GB o más de VRAM.
- Velocidad medida de 52,2 tok/s en Apple M4 con Q4_K_M (referencia del autor).
- Ejecución en navegador vía WebGPU (artefacto `q4f16_1`, texto y visión verificados).
- Opciones de despliegue: Ollama (`ollama run hf.co/Clank-Lab/Clink-2B-v1.0-GGUF:Q4_K_M`), `llama-mtmd-cli` de llama.cpp para visión, y WebGPU para entornos de navegador.
- No se proporcionan datos de throughput en GPUs NVIDIA ni de latencia mediana más allá de la cifra en M4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BFCL | HumanEval+ | Multimodal | Licencia | Tamaño empaquetado |
|---|---|---:|---:|---:|---|---|---|
| Clink-2B v1.0 | ~1,94 B | No disponible | 78,3% (BF16) | 45,0% (BF16) | Sí | Apache-2.0 | 1,32 GB Q4_K_M / 1,10 GB IQ3_M |
| Qwen/Qwen3.5-2B (stock) | ~1,94 B | No disponible | 76,3% | 38,8% | Sí | Apache-2.0 (según base) | Variable según cuantización |
| openbmb/MiniCPM5-2B | ~2 B | No disponible | 82,0% | 68,8% | No (texto) | No disponible en la info | ~1,56 GB |

## Limitaciones y advertencias

- Las dos mejoras principales (BFCL y HumanEval+) no son estadísticamente significativas con las muestras evaluadas (300 y 80 tareas, `p > 0,05`).
- El rendimiento en visión (MMMU-100) es inferior al modelo base en la muestra medida (40,0% frente a 45,0%), aunque la diferencia no sea significativa.
- El modelo alternativo MiniCPM5-2B, solo texto, obtiene mejores resultados en BFCL y HumanEval+; Clink-2B compensa con menor tamaño, soporte visual y ejecución WebGPU.
- No se especifican idiomas soportados ni longitud de contexto; no asumir cobertura multilingüe.
- Licencia Apache-2.0 con las atribuciones estándar: se debe conservar el aviso de licencia y el archivo `LICENSE` incluido.
- Existe un archivo `SHA256SUMS` para verificación de integridad; conviene comprobar los hashes antes de desplegar.
- La cuantización IQ3_M reduce la perplejidad de validación a costa de precisión (PPL 2,8982 frente a 2,8205 en Q4_K_M).
- Riesgo de alucinación no evaluado en la información disponible; el tamaño pequeño incrementa el riesgo en tareas abiertas o de contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Clank-Lab/Clink-2B-v1.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Chat WebGPU: https://clank.online/chat
- Benchmarks y metodología: https://clank.online/benchmarks
- Dataset matemático: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de tool calling: https://huggingface.co/datasets/Team-ACE/ToolACE
