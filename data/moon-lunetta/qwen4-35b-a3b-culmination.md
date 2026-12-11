# moon-lunetta/Qwen4-35B-A3B-Culmination

## Resumen

Qwen4-35B-A3B-Culmination v4 es una versión comprimida y destilada del modelo Qwen4-35B-A3B-FP8 del equipo Qwen, publicada por el usuario moon-lunetta. El objetivo declarado es ejecutar un modelo de arquitectura MoE de gran tamaño en máquinas con 16 GB de VRAM y 32 GB de RAM (perfil P1) o con 8 GB de VRAM y 16 GB de RAM (perfil P2), mediante cuantización mixta de expertos y destilación KL contra el modelo FP8 editado.

El repositorio incluye, además de los pesos, el motor de inferencia propio (`qwen4_culmination_vllm/`) y un sidecar opcional de razonamiento en bucle (`looped/`). Incorpora un adaptador LoRA multilingüe fusionado y una edición de rango 2 procedente de una variante sin censura, ambos con licencia Apache-2.0. El pipeline declarado es image-text-to-text, por lo que el modelo mantiene capacidades de visión.

La relevancia actual reside en la combinación de tres técnicas en un mismo paquete: cuantización mixta por expertos, decodificación especulativa por n-gram con verificación en grafo CUDA y reutilización de prefijo sobre capas de atención lineal. Los datos de rendimiento publicados están medidos en una L40S con los límites de memoria aplicados, con velocidades de decodificación de 45 a 71 tok/s en contexto corto para P1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con capas de atención lineal (qwen4_moe) |
| Parametros totales | 17.649.375.607 (según safetensors); el nombre del modelo indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere A3B, 3B activos) |
| Longitud de contexto | 262.144 tokens verificados en P1; 131.072 en P2 |
| Tipos de cuantizacion | FP8 (base), cuantización mixta de expertos; caché KV en bf16, fp8_e4m3 y tq6 (6 bits) |
| Idiomas soportados | en, ja, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B-FP8, una arquitectura MoE con capas de atención lineal, y se construye mediante una edición de pesos de rango 2 procedente de OpenUncensored/Qwen4-35B-A3B-Uncensored (commit 0b86787a) y la fusión del adaptador LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA. Sobre ese modelo editado se aplica cuantización de precisión mixta por expertos y destilación KL, de modo que el resultado aproxima el comportamiento del FP8 original con una huella de memoria mucho menor.

El motor de inferencia incorpora varias innovaciones técnicas destacables. La caché KV admite tres formatos con costes medidos de 20.480 bytes por token en bf16, 10.240 en fp8_e4m3 y 7.760 en tq6 para las 10 capas de atención, más 640 bytes por token de claves de índice. La decodificación especulativa genera hasta 7 tokens por ronda mediante coincidencia de sufijo más larga (n-gram) sobre el prompt y el texto generado, verifica el borrador en una pasada forward de 8 filas capturada en grafo CUDA y conserva el prefijo correcto más largo, con un guardián que mide el tiempo real y pausa el borrador cuando no compensa. La reutilización de prefijo reanuda desde un estado guardado de las capas de atención lineal cuando la petición comparte tokens iniciales con la anterior.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento opcional mediante etiquetas think.
- Generación de código: la suite de calidad reporta un 76,5% en MBPP.
- Matemáticas: 76,5% en la suite de matemáticas de 200 ítems.
- Tool calling y function calling: 95,0% de éxito en llamadas a herramientas en la suite medida.
- Respuesta a imágenes (image QA): 94,3% en la suite de 200 ítems.
- Capacidades multilingües en inglés, japonés y chino, reforzadas por el adaptador multilingüe fusionado.
- Razonamiento en bucle opcional: las capas 12 a 27 se ejecutan dos o tres veces por token dentro de las etiquetas think y una vez tras cerrarlas.
- Decodificación especulativa y reutilización de prefijo integradas en el motor propio.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: el perfil P2 permite ejecutar el modelo con 8 GB de VRAM y 16 GB de RAM, lo que habilita prototipado local de asistentes multimodales sin infraestructura de centro de datos.
- Procesamiento de documentos largos: con 262.144 tokens de contexto verificados en P1, el modelo puede resumir o extraer información de contratos, informes o bases de código completas en una sola petición.
- Agentes con llamadas a herramientas: el 95,0% de éxito en tool-call success lo hace adecuado para orquestar APIs y flujos multi-paso donde la fiabilidad de la llamada es crítica.
- Asistencia a la programación: con soporte de tool calling y buen rendimiento en MBPP, puede integrarse en pipelines de revisión de código o generación de parches con contexto de repositorio largo.
- Razonamiento matemático con modo de pensamiento: el bucle opcional de capas 12 a 27 permite activar cómputo adicional por token en problemas de matemáticas, a costa de bajar de 47 a 36 tok/s.
- Atención al cliente multilingüe: los idiomas en, ja y zh cubren mercados asiáticos y anglófonos, con conversaciones multi-turno beneficiadas por la reutilización de prefijo, que acelera el prefill entre 5,1 y 5,6 veces cuando las peticiones comparten los primeros 4.096 tokens.
- Transcripción y copia de contexto: la decodificación especulativa acelera entre 1,24 y 1,41 veces las tareas de copia de texto desde el contexto, útil en extracción estructurada y reformateo de documentos.

## Benchmarks y rendimiento

Calidad frente al FP8 oficial, suites de 200 ítems cada una:

| Suite | FP8 oficial | Este modelo |
|---|---|---|
| Matemáticas | 76,5% | 76,5% |
| Código (MBPP) | 79,0% | 76,5% |
| Éxito en tool-call | 91,5% | 95,0% |
| Image QA | 97,7% | 94,3% |

Rendimiento del motor medido en L40S con los límites de memoria aplicados:

| Métrica | P1 | P2 |
|---|---|---|
| Memoria | 16 GB VRAM / 32 GB RAM | 8 GB VRAM / 16 GB RAM |
| Contexto verificado (needle in a haystack) | 262.144 tokens | 131.072 tokens |
| Prefill a esa longitud | 551 tok/s | 139 tok/s |
| Decodificación en contexto corto | 45–71 tok/s | 11 tok/s (contexto 4k) |
| Decodificación a esa longitud | 26 tok/s | 13 tok/s |
| VRAM pico a esa longitud | 14,8 GB | 7,27 GB (de 8,3 GB asumidos) |

Decodificación especulativa en P1 con max_context_tokens=16384:

| Prompt | Velocidad frente a decodificación plana | Tokens por ronda |
|---|---|---|
| Copia de texto del contexto (código) | 1,24–1,41× | 7,7 |
| Texto libre, 160 tokens | 0,90–0,97× | 2,8–5,5 |
| Texto libre, 800 tokens | 0,93–0,97× | 4,0–4,2 |
| Prompt de código largo (6.800 tokens) | 0,94–0,97× | 5,0 |

Razonamiento en bucle sobre 10 prompts (8 de matemáticas, 2 de código, hasta 1.024 tokens nuevos):

| Métrica | T = 1 | T = 2 | T = 3 |
|---|---|---|---|
| Terminados con token de fin | 10/10 | 10/10 | 10/10 |
| Respuestas correctas (matemáticas / código) | 8/8, 2/2 | 8/8, 2/2 | 8/8, 2/2 |
| Mismos tokens que T = 1 | — | 4/10 | 3/10 |
| Velocidad de decodificación | 47 tok/s | 39 tok/s | 36 tok/s |

## Requisitos de hardware

- VRAM estimada: 14,8 GB pico en P1 con contexto de 262.144 tokens; 7,27 GB pico en P2 con 131.072 tokens.
- RAM: 32 GB en P1 y 16 GB en P2. En P1, el 15% de las filas de caché KV (unas 222.880 filas en VRAM) reside en memoria de host a contexto máximo.
- GPU recomendadas: L40S para las mediciones publicadas; por huella de memoria, caben en GPU de consumo de 16 GB (P1) y de 8 GB (P2).
- Cabe en GPU de consumo: sí, en los perfiles P1 y P2 definidos por el autor.
- Despliegue: motor propio `qwen4_culmination_vllm` incluido en el repositorio; los pesos son compatibles con transformers. No se documenta soporte de vLLM estándar, llama.cpp, Ollama ni TGI.
- Latencia: un prefill de 256k tarda unos 8 minutos en P1. Un paso plano de decodificación cuesta 14–18,5 ms y una ronda especulativa 75–111 ms.
- La decodificación especulativa requiere unos 1,8 GB de VRAM adicionales sobre la caché KV; si no hay espacio, el motor decodifica sin ella. P2 no se probó con especulación.
- La primera decodificación tras la carga compila kernels y tardó 14 s en P1 y 25 s en P2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Culmination (este) | 17,65B en safetensors (nombre 35B-A3B) | 262.144 (P1) | Apache-2.0 | Hugging Face, 150 descargas |
| Qwen/Qwen4-35B-A3B-FP8 (base) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (fuente de la edición) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA (adaptador) | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo la columna de FP8 oficial de la tabla de calidad.

## Limitaciones y advertencias

- El modelo incorpora una edición de pesos procedente de una variante sin censura, lo que puede reducir los filtros de seguridad del modelo base; conviene evaluar el comportamiento antes de exponerlo a usuarios finales.
- La cuantización mixta y la destilación KL degradan algunas métricas: código baja de 79,0% a 76,5% e image QA de 97,7% a 94,3% frente al FP8 oficial.
- La decodificación especulativa puede producir tokens distintos a la decodificación plana: en 4 de 5 prompts de prueba la primera diferencia apareció entre los tokens 14 y 93, por redondeos en bf16 entre la pasada de 8 filas y el paso de una fila.
- La especulación solo compensa cuando la salida repite el contexto; en texto libre cuesta entre un 3% y un 10% de velocidad.
- El razonamiento en bucle no mostró diferencias de precisión en los 10 prompts de prueba (problemas fáciles) y reduce la velocidad de 47 a 36 tok/s con T = 3; las ganancias reportadas para el sidecar original no se volvieron a medir.
- El perfil P2 asume 8,3 GB de VRAM y 16 GB de RAM sin nada más ejecutándose, y no se probó con decodificación especulativa.
- Idiomas soportados limitados a inglés, japonés y chino; no se declara castellano.
- La licencia Apache-2.0 permite uso comercial, pero el sidecar en bucle procede de un modelo con licencia MIT y tiene su propio NOTICE.md que debe respetarse.
- El autor advierte que la velocidad de decodificación varía según la máquina: de 45 a 71 tok/s en contexto corto en tres equipos distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moon-lunetta/Qwen4-35B-A3B-Culmination
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Fuente de la edición de pesos: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Adaptador multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Sidecar de razonamiento en bucle: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
