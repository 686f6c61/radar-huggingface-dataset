# blueandhack/halogen-swift-qwen4-35b-a3b

## Resumen

Swift-Qwen4-35B-A3B para halogen es una cuantización de 4 bits del modelo base ukisai/Swift-Qwen4-35B-A3B, un ajuste fino de Qwen4-35B-A3B (arquitectura MoE, 35B parámetros totales y 3B activos) orientado a reducir la longitud de las cadenas de razonamiento antes de responder. El modelo lo publica el usuario blueandhack y está empaquetado en el formato propietario `.hgn` del motor de inferencia halogen (versión 0.23.4), diseñado específicamente para AMD Strix Halo (gfx1151) con ROCm.

La relevancia de esta ficha radica en que el modelo no es un checkpoint genérico: solo puede cargarse con halogen, no con transformers, vLLM ni llama.cpp. Su propuesta de valor es ser un reemplazo directo de peonist-ai/halogen-qwen4-35b-a3b-ht4, manteniendo el mismo formato HT de 4 bits, la misma cabeza de borrador (draft head), la torre de visión y el tokenizador, pero consumiendo entre un 21% y un 36% menos de tokens con el modo de razonamiento activado a igual precisión.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de repo reportado de 0.0 GB en los metadatos de Hugging Face, aunque la model card detalla archivos que suman más de 40 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts), según etiquetas del repositorio; detalles internos no disponibles |
| Parámetros totales | 35B (según el nombre del modelo) |
| Parámetros activos | 3B (según el nombre del modelo, sufijo A3B) |
| Longitud de contexto | 1.048.576 tokens (según `/v1/models` reportado en la model card) |
| Tipos de cuantización | 4 bits por peso en formato HT (`.hgn`) |
| Idiomas soportados | No disponible (etiqueta `languages` vacía en los metadatos; la model card menciona respuestas en chino en tres pruebas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.hgn` (formato propietario de halogen); no compatible con safetensors, GGUF ni otros formatos estándar |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token. Sobre ese base, ukisai publicó Swift-Qwen4-35B-A3B, un ajuste fino cuyo objetivo declarado es "pensar menos antes de responder", es decir, reducir la verbosidad del modo de razonamiento. La model card de esta cuantización no detalla la composición del dataset de ajuste, el número de tokens de entrenamiento ni si se empleó RLHF o DPO.

La cuantización a 4 bits en formato HT la realiza el autor blueandhack sobre el checkpoint de ukisai. Se incluyen artefactos auxiliares de peonist-ai sin modificar: una cabeza de borrador v2 (510 MB) para decodificación especulativa, una cabeza v1 (56 MB) para versiones antiguas de halogen, una torre de visión (893 MB) y una tabla de búsqueda n-gram de 20,5 GB que se lee en la capa 1. La model card indica que el modelo utiliza las "etiquetas think" para delimitar el razonamiento y que el modo de pensamiento puede desactivarse.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activable y desactivable.
- Generación de código, con resultados medidos en HumanEval (55/60 tareas superadas frente a 54/60 del modelo stock).
- Razonamiento matemático y de conocimiento general, medido en MMLU-Pro (99/120 frente a 100/120 del stock).
- Tool calling / function calling: la model card verifica que emite llamadas y argumentos correctos con el pensamiento activado y desactivado.
- Capacidad de visión: la torre de visión incluida permite procesar imágenes; se verificó con una imagen de un zorro rojo en la nieve.
- Capacidades multilingües: se verificaron respuestas en chino en tres pruebas (explicación, poema y código).
- Contexto largo: se localizó una frase oculta en medio de un prompt de 119.000 tokens.
- Decodificación especulativa mediante cabeza de borrador v2.
- Modo de razonamiento reducido: entre un 21% y un 36% menos de tokens que el modelo stock a igual precisión.

## Casos de uso

- Asistente de código local en estación de trabajo AMD Strix Halo: el modelo ofrece 170–171 tok/s en generación de código con el pensamiento desactivado y supera 55/60 en HumanEval, por lo que es adecuado para autocompletado y edición de archivos completos (282–286 tok/s) en un entorno sin GPU NVIDIA.
- Razonamiento con presupuesto de tokens ajustado: al consumir entre un 21% y un 36% menos de tokens en modo pensamiento, reduce el tiempo de respuesta en consultas complejas; en las 9 preguntas donde el modelo stock pensaba más de 2.000 tokens, el ahorro llega al 45% (5.137 frente a 9.314 tokens).
- Procesamiento de documentos extensos: con 1.048.576 tokens de contexto y verificación de recuperación de información en prompts de 119.000 tokens, sirve para análisis de contratos, informes o bases de código completas.
- Atención al cliente multilingüe: la verificación de respuestas en chino y el soporte de tool calling permiten construir agentes conversacionales que consulten APIs externas.
- Análisis de imágenes en local: la torre de visión incluida permite describir o clasificar imágenes sin enviar datos a servicios en la nube, relevante para entornos con requisitos de privacidad.
- Agentes multi-paso con function calling: la verificación de llamadas correctas con y sin pensamiento habilita pipelines de agentes que encadenan herramientas.
- Evaluación comparativa de motores de inferencia: al ser un drop-in del checkpoint stock de peonist-ai, permite medir el efecto del ajuste fino "think less" en halogen sin cambiar la infraestructura.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, medidos en halogen 0.23.4 sobre la misma máquina, con pensamiento activado, 120 preguntas de MMLU-Pro y 60 tareas de HumanEval, temperatura 0.6, top_p 0.95, top_k 20, semilla 1234 y hasta 32.768 tokens.

| Métrica | Qwen4-35B-A3B (stock) | Swift-Qwen4 (este) |
|---|---:|---:|
| MMLU-Pro aciertos | 100 / 120 | 99 / 120 |
| MMLU-Pro tokens, media / mediana | 1.315 / 568 | 1.034 / 465 (−21%) |
| 9 preguntas donde el stock pensó más de 2.000 tokens | 9.314 tokens, 3 aciertos | 5.137 tokens (−45%), 4 aciertos |
| HumanEval superadas | 54 / 60 | 55 / 60 |
| HumanEval tokens, media / mediana | 800 / 296 | 516 / 320 (−36%) |

Velocidad con un solo flujo, pensamiento desactivado, tres ejecuciones por tarea:

| Tarea | Qwen4-35B-A3B (stock) | Swift-Qwen4 (este) |
|---|---:|---:|
| Código | 157–160 tok/s | 170–171 tok/s |
| Prosa | 100–101 tok/s | 98–100 tok/s |
| Edición de archivo completo | 283–286 tok/s | 282–286 tok/s |

Tiempo total de la batería de pruebas con pensamiento activado: 973 s frente a 1.418 s del modelo stock. El autor señala que la diferencia de 99 frente a 100 en MMLU-Pro está dentro del ruido (los modelos discreparon en 7 preguntas, 4 en un sentido y 3 en el otro).

## Requisitos de hardware

- VRAM estimada: aproximadamente 35 GiB en GPU con contexto de 1M (17 GiB de pesos, el resto para el pool de KV y memoria de trabajo), más 19 GiB de la tabla de búsqueda n-gram en la caché de archivos. El autor asigna 54 GiB en total.
- GPU recomendadas: AMD Strix Halo (gfx1151) con ROCm; es el único hardware soportado por el motor halogen según la documentación del repositorio.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) por el requisito de memoria y por la dependencia exclusiva del motor halogen.
- Opciones de despliegue: exclusivamente halogen (versión 0.23.4 o superior para la cabeza de borrador v2; 0.22.0–0.22.3 para la v1). No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: 170–171 tok/s en código, 98–100 tok/s en prosa y 282–286 tok/s en edición de archivo completo con pensamiento desactivado. No se midieron sesiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| blueandhack/halogen-swift-qwen4-35b-a3b (este) | 35B totales / 3B activos | 1.048.576 | `.hgn` (halogen) | Apache-2.0 | Hugging Face, 0 descargas |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 | 35B totales / 3B activos | 1.048.576 | `.hgn` (halogen) | No disponible | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | BF16 (safetensors) | No disponible | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | No disponible | GGUF | No disponible | Hugging Face |

La diferencia clave frente al checkpoint stock de peonist-ai es el ajuste fino "think less": mismo formato, misma cabeza de borrador y misma torre de visión, pero entre un 21% y un 36% menos de tokens con pensamiento activado. Frente a las versiones BF16 y GGUF de ukisai, este repositorio añade la cuantización a 4 bits para halogen, a costa de perder compatibilidad con el ecosistema estándar.

## Limitaciones y advertencias

- Formato propietario: los archivos `.hgn` no se cargan en transformers, vLLM ni llama.cpp; el widget de inferencia de Hugging Face está desactivado porque ninguna herramienta del Hub puede cargarlos.
- Dependencia de hardware: solo funciona en AMD Strix Halo (gfx1151) con ROCm y el motor halogen; no hay soporte para NVIDIA ni para otras GPUs AMD.
- El repositorio muestra 0 descargas y 0 likes, y el tamaño reportado en los metadatos es 0.0 GB, lo que sugiere que la publicación es reciente y no ha sido validada por terceros.
- La model card no documenta sesgos conocidos, composición del dataset de entrenamiento ni riesgos de alucinación específicos.
- La etiqueta de idiomas está vacía en los metadatos; la verificación multilingüe se limita a tres pruebas en chino.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los artefactos auxiliares de peonist-ai no tienen licencia documentada en la información disponible.
- El ahorro de tokens reportado (21–36%) es menor que el 25–50% indicado en la model card de ukisai, según reconoce el propio autor.
- No se midió el rendimiento con sesiones concurrentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/blueandhack/halogen-swift-qwen4-35b-a3b
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Versión GGUF del base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Checkpoint stock de halogen: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Motor halogen: https://github.com/peonist-ai/halogen-flash-server
