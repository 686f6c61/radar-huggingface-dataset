# imprintlabs/Qwen4-35B-A3B-MLX-Imprint-4bit

## Resumen

Qwen4-35B-A3B-MLX-Imprint-4bit es una cuantización de precisión mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicada por imprintlabs el 25 de diciembre de 2026. Se trata de un checkpoint de 4 bits "puro" (sin tensores de 3 bits) calibrado con ponderación imatrix y orientado a Apple Silicon, con pipeline declarado de image-text-to-text y arquitectura MoE (`qwen4_moe`). El repositorio ocupa 29,7 GB y acumula 114 descargas y 0 likes en el momento de la consulta.

El problema que aborda el autor es una degradación observada en su build de 3 bits: aunque igualaba al cuantizado de referencia `UD-IQ4_XS` en perplejidad estática, en una suite ejecutable de 12 tareas de matemáticas y código con `effort=high` generaba trazas de autoverificación (etiquetas think) aproximadamente el doble de largas que la referencia en 12/12 tareas (sign-test p=0,00024; mediana 12,3K–15,0K frente a 6,8K caracteres), con más cortes por `max_tokens` y mayor tiempo de reloj.

Esta build mueve los 40 expertos enrutados por capas a 4 bits manteniendo la ponderación imatrix, logrando la menor perplejidad de la familia (PPL 1,533 frente a 1,551 del tier de 3 bits) y una reducción del -26,2% en tiempo de reloj agregado en tareas duras (571,8 s frente a 775,2 s, n=24). El autor recomienda este repositorio como planificador y asistente de investigación, y reserva el tier de 3 bits para contextos de 548K en RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (`qwen4_moe`); detalle de capas y mecanismo de atención no disponible |
| Parametros totales | 35B (según nombre del modelo; recuento de parámetros no verificado, no disponible) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado, no disponible) |
| Longitud de contexto | Hasta 512K configurados; 245K–278K residentes en RAM antes de derramar a SSD (configuración de 512K) |
| Tipos de cuantizacion | 4 bits (precisión mixta, sin tensores de 3 bits), calibración imatrix |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX); biblioteca `mlx` |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, del que no se dispone en la información proporcionada de detalles sobre composición del dataset, número de tokens de entrenamiento ni si hubo RLHF o DPO. Lo que sí se documenta es la arquitectura según la nomenclatura del repositorio: un transformer MoE con 40 expertos enrutados organizados por capas, de los cuales todos están cuantizados a 4 bits en esta build. El pipeline declarado es image-text-to-text, lo que indica soporte de entrada de imagen junto a texto.

La innovación técnica relevante es el esquema de cuantización mixta calibrado con matrices de importancia (imatrix): se conservan los pesos más sensibles en mayor precisión y se cuantizan a 4 bits los expertos enrutados, eliminando la capa de 3 bits que causaba la sobre-longitud de las trazas de razonamiento. Según las mediciones del autor, esta configuración obtiene la PPL más baja de su línea (1,533, frente a 1,551 del 3 bits) y una divergencia KL de 0,0210 frente a `UD-IQ4_XS`. El modelo también se probó con un modelo draft (`incoai/Qwen4-35B-A3B-DFlash2`) para decodificación especulativa con el motor Splash.

## Capacidades

- Generación de texto conversacional multi-turno, incluyendo JSON para tool calling (bucket explícito en la benchmark del autor).
- Razonamiento en modo thinking (`thinking=high` / `xhigh`), con convergencia documentada de 4/8 en 55K a `xhigh` y mediana de 14.078 caracteres de razonamiento.
- Resolución de problemas matemáticos y de programación de varios pasos, con autoverificación iterativa.
- Entrada de imagen junto con texto (pipeline `image-text-to-text`).
- Soporte de agentes y tareas delegadas con especificación: el autor lo describe como planificador y asistente de investigación frente al modelo Swift, orientado a subagentes.
- Capacidad de contexto muy largo: 245K–278K tokens residentes en RAM y hasta 512K configurados con derrame a SSD.
- Compatible con decodificación especulativa mediante modelo draft.
- Capacidades multilingües: no disponible.

## Casos de uso

- Planificación de tareas abiertas: el autor lo recomienda explícitamente como planificador por conservar la profundidad de razonamiento del Qwen4 original (convergencia 4/8 a 55K en xhigh, 14.078 caracteres de thinking de mediana) y la menor perplejidad de la familia, lo que reduce cortes por `max_tokens` en planes largos.
- Asistente de investigación con documentos extensos: con 245K–278K tokens residentes en RAM y hasta 512K configurados, permite cargar varios documentos largos en una sola sesión en un portátil de 32 GB sin abandonar el modelo.
- Resolución de problemas matemáticos de varios pasos: en la suite ejecutable de 12 tareas el build reporta 17/24 evaluaciones estrictas y 18/24 semánticas, con 18/18 tareas completadas; adecuado para pipelines que requieren autoverificación antes de entregar la respuesta.
- Generación y revisión de código en local sobre Apple Silicon: con 79,6 tok/s en modo estándar y 78,6 tok/s en modo thinking (Splash 1.9.2, M4 de 32 GB), permite ciclos de edición-revisión interactiva en un portátil sin GPU dedicada.
- Validación y refactorización de scripts en entornos sin nube: al ser una cuantización de 4 bits de 29,7 GB en MLX, todo el flujo puede ejecutarse en local, lo que encaja con casos con requisitos de confidencialidad.
- Agente orquestador con tool calling en JSON: la benchmark incluye un bucket de llamadas a herramientas en JSON y el modelo puede emitir respuestas estructuradas, adecuado para delegar subtareas a modelos subagentes más rápidos (Swift-Imprint) manteniendo la planificación en este tier.
- Análisis de capturas o diagramas junto a texto: el pipeline declarado `image-text-to-text` permite describir imágenes y razonar sobre ellas dentro de una conversación.

## Benchmarks y rendimiento

| Setup | Velocidad estándar (N=5) | Velocidad thinking (N=5, high) | Contexto en RAM | Fidelidad (PPL) |
|---|---:|---:|---:|---:|
| llama.cpp + `unsloth/UD-IQ4_XS` | 21,4 tok/s (n=1) | no disponible | 16K | 1,553 |
| Splash + `unsloth/UD-IQ4_XS` | 73,5 tok/s | 66,6 tok/s | 295K | 1,553 |
| Splash + `Imprint-3bit` | 87,9 tok/s | 81,4 tok/s | 548K | 1,551 |
| **Splash + `Imprint-4bit` (este repo)** | **79,6 tok/s** | **78,6 tok/s** | **245K–278K** | **1,533** |
| Splash + `Swift-Imprint` | 86,7 tok/s | 78,5 tok/s | 548K | 1,541 |

Mediciones adicionales reportadas por el autor:

| Métrica | 3-bit Imprint | 4-bit Imprint |
|---|---:|---:|
| PPL (teacher-forced, fp64, 257 posiciones, ref. `UD-IQ4_XS`) | 1,551 | 1,533 |
| KL frente a `UD-IQ4_XS` | no disponible | 0,0210 |
| Tiempo de reloj agregado en tareas duras (n=24) | 775,2 s | 571,8 s (-26,2%) |
| Cortes por `max_tokens` en la suite dura | 12/24 | 6/24 |
| Tareas completadas | no disponible | 18/18 (100%) |
| Geomean thinking vs 3 bits (Splash 1.9.2) | 81,37 | 78,61 (-3,4%) |
| Geomean estándar vs 3 bits (Splash 1.9.2) | 87,85 | 79,55 (-9,4%) |

Notas del autor sobre las mediciones: todas las filas de Splash usan la versión 1.9.2 sin modificar con una única receta de arranque (`--activations bf16 --cached-states exact --state-format bf16 --max-cache-disk 8G --persistent-cache --max-context 512K --max-concurrent-requests 4`) y el mismo draft (`incoai/Qwen4-35B-A3B-DFlash2`); las cifras no son comparables entre versiones del motor. La fila estándar de `Imprint-4bit` (EXP-047a) tuvo un 27,6% de sus prompts a `thermal=fair` en chasis sin ventilador, con `weighted_decode_tps` de 85,5 (mediana 100,75). El autor marca todas las filas como `claims_supported=False` porque el bucket agéntico representa solo el 1,7% de la masa de tokens. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Repositorio de 29,7 GB en precisión de almacenamiento; la RAM necesaria para cargar el modelo completo en MLX no está documentada de forma explícita, aunque las mediciones se hicieron en un MacBook Air M4 de 32 GB sin ventilador.
- GPU recomendadas: Apple Silicon (series M; el autor pide benchmarks a la comunidad en M3/M4 Pro/Max y M5/M6). No hay datos de ejecución en GPU NVIDIA, A100, H100 ni RTX 4090, porque el formato MLX está orientado a Apple.
- No cabe en GPU de consumo NVIDIA en formato MLX; la comparativa con llama.cpp se hizo con `UD-IQ4_XS` (21,4 tok/s en llama-server 1.1.1, n=1, ventana de 16K).
- Opciones de despliegue: motor Splash (versión 1.9.2, recombinado por el autor) y llama.cpp mediante la variante `unsloth/UD-IQ4_XS`; no se reporta compatibilidad con vLLM, TGI ni Ollama.
- Rendimiento estimado: 79,6 tok/s estándar y 78,6 tok/s en thinking `high` en M4 de 32 GB (Splash 1.9.2, N=5 enfriado, 30 prompts por categoría, geomean equiponderado); contexto residente en RAM de 245K–278K con `--language-only`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Velocidad estándar / thinking | PPL | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| `imprintlabs/Qwen4-35B-A3B-MLX-Imprint-4bit` (este) | 35B totales / 3B activos | 245K–278K en RAM; 512K configurado | 79,6 / 78,6 tok/s | 1,533 | Apache-2.0 | Hugging Face |
| `imprintlabs/Qwen4-35B-A3B-MLX-Imprint-3bit` | 35B / 3B | 548K en RAM | 87,9 / 81,4 tok/s | 1,551 | Apache-2.0 | Hugging Face |
| `imprintlabs/Swift-Qwen4-35B-A3B-MLX-Imprint` | 35B / 3B | 548K en RAM | 86,7 / 78,5 tok/s | 1,541 | no disponible | Hugging Face |
| `unsloth/UD-IQ4_XS` (Qwen4-35B-A3B) | 35B / 3B | 295K en RAM (Splash) | 73,5 / 66,6 tok/s | 1,553 | no disponible | Hugging Face (formato llama.cpp/GGUF) |

Las tres build de imprintlabs comparten modelo base, licencia y hardware objetivo; la diferenciación está en la relajación de la cuantización (3 vs 4 bits) y en la longitud de las trazas de razonamiento (Swift reduce la longitud de las etiquetas think un -68,5% según el autor, con 0/8 bucles a 55K y 11/12 en `high`, medido en Splash 1.8.2).

## Limitaciones y advertencias

- Formato exclusivo MLX pensado para Apple Silicon: no es directamente utilizable en GPU NVIDIA ni en stacks habituales de servidor (vLLM, TGI).
- Contexto en RAM menor que la build de 3 bits (245K–278K frente a 548K); el resto se derrama a SSD, con el impacto de latencia correspondiente.
- Las métricas de velocidad y calidad han sido producidas por el propio autor del repositorio y no están verificado de forma independiente; él mismo marca las afirmaciones como `claims_supported=False` y reconoce que el bucket agéntico es solo el 1,7% de la masa de tokens.
- El modelo no ha sido evaluado en profundidad sobre planificación abierta: el autor indica explícitamente que ninguna evaluación del repositorio mide profundidad de planificación libre.
- Riesgo de alucinación y sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles, por lo que no se puede garantizar el rendimiento en castellano.
- Recuento de parámetros del nombre (35B totales, 3B activos) sin verificar; el aviso de metadatos subraya que no se infiera tamaño de pesos ni VRAM a partir de él.
- Sin datos de uso en producción, adopción comunitaria ni mantenimiento continuado (0 likes, 114 descargas).

## Enlaces

- [Hugging Face: imprintlabs/Qwen4-35B-A3B-MLX-Imprint-4bit](https://huggingface.co/imprintlabs/Qwen4-35B-A3B-MLX-Imprint-4bit)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Imprint-3bit (tier de 3 bits)](https://huggingface.co/imprintlabs/Qwen4-35B-A3B-MLX-Imprint-3bit)
- [Swift-Qwen4-35B-A3B-MLX-Imprint (variante de razonamiento conciso)](https://huggingface.co/imprintlabs/Swift-Qwen4-35B-A3B-MLX-Imprint)
- [Splash (motor de inferencia)](https://github.com/incoai/splash)
- [Modelo draft: incoai/Qwen4-35B-A3B-DFlash2](https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2) (referenciado en la model card)
- Archivo `EXPERIMENTS.md` del repositorio del modelo (historial de mediciones; no se facilita URL directa)
