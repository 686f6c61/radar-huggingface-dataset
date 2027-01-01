# Chulinz/Qwen4-35B-A3B-DFlash2-Thai

## Resumen

Qwen4-35B-A3B-DFlash2-Thai es un modelo *drafter* de decodificación especulativa para el modelo objetivo Qwen4-35B-A3B, desarrollado por el usuario Chulinz a partir del drafter original de RadixArk y ajustado específicamente sobre conversaciones en tailandés. No es un modelo de generación autónomo: propone tokens candidatos que el modelo Qwen4-35B-A3B verifica, de modo que su utilidad es puramente acelerar la inferencia del modelo objetivo.

El ajuste se realizó sobre 15.292 conversaciones sintéticas (aproximadamente 95 % en tailandés y 5 % en inglés) y mantiene la arquitectura original del drafter: 5 capas, 395 millones de parámetros y tamaño de bloque 8 en BF16. El resultado declarado es una mejora de velocidad del 10-13 % en HyperFlare y SGLang y del 13-20 % en vLLM frente al drafter original de RadixArk para generación en tailandés, con el rendimiento en inglés sin cambios.

Su relevancia radica en que la decodificación especulativa es una de las pocas técnicas que reduce la latencia sin degradar la calidad (el modelo objetivo verifica cada token), y este drafter especializado en tailandés permite aplicar esa técnica con ganancias medibles en un idioma con menos recursos que el inglés. Se distribuye con licencia Apache 2.0 y está pensado para su uso con los motores HyperFlare, vLLM y SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa basado en transformer, 5 capas, tamaño de bloque 8 (arquitectura del drafter RadixArk sin cambios) |
| Parametros totales | 395.158.784 (395 M) |
| Parametros activos | no disponible (el drafter no es MoE; el modelo objetivo Qwen4-35B-A3B sí lo es, con 3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en los pesos del drafter; el modelo objetivo asociado se distribuye en NVFP4 |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un *drafter* de decodificación especulativa de 395 millones de parámetros y 5 capas, heredado sin cambios estructurales del drafter original `RadixArk/Qwen4-35B-A3B-Dflash2`. Opera con un tamaño de bloque de 8: en cada ronda propone hasta 8 tokens candidatos que el modelo objetivo Qwen4-35B-A3B verifica en paralelo, aceptando los que coinciden con su distribución. El campo `aux_hidden_state` con valor `hc_mix` en `config.json` indica que el drafter consume estados ocultos intermedios del modelo objetivo, una técnica habitual en drafters acoplados al modelo verificado.

El entrenamiento se realizó con SpecForge durante 1 época (3.823 pasos) y una tasa de aprendizaje de `2e-4`. Los datos consisten en 15.292 conversaciones sintéticas generadas con Qwen4-35B-A3B, sin datasets de terceros, con una composición aproximada del 95 % en tailandés (chat, estudio, redacción, trabajo de oficina, código, traducción y preguntas de atención al cliente) y un 5 % en inglés. El modelo objetivo empleado durante la generación de datos fue una versión NVFP4 de Qwen4-35B-A3B con una edición previa de la cabeza de salida (`unmixed`).

## Capacidades

- Propuesta de tokens candidatos para decodificación especulativa: hasta 8 tokens por bloque (block size 8), verificados por Qwen4-35B-A3B.
- Optimizado para conversaciones multirronda en tailandés; el ajuste cubre chat, redacción, estudio, oficina, código, traducción y preguntas de cliente.
- Mantiene el comportamiento del drafter original en inglés (sin mejora ni regresión significativa declarada).
- No genera respuestas de forma autónoma: requiere siempre un modelo objetivo Qwen4-35B-A3B.
- Integración declarada con tres motores: HyperFlare, vLLM y SGLang.
- Capacidades de visión, audio, tool calling, agentes y modo de razonamiento (thinking): no verificadas con este drafter según el propio autor.
- Soporte multilingüe: limitado a tailandés e inglés según los metadatos del repositorio.

## Casos de uso

- Atención al cliente en tailandés de baja latencia: desplegando Qwen4-35B-A3B con este drafter en vLLM o SGLang, el modelo responde en tailandés con un 10-13 % más de tokens por segundo que con el drafter original, lo que reduce el tiempo de primera respuesta percibido en chats concurrentes.
- Chatbots de soporte con múltiples usuarios simultáneos: las pruebas con 4 peticiones concurrentes en tailandés muestran 185,2 tok/s en HyperFlare frente a 164,9/168,5 del drafter original, adecuado para servicios con carga moderada por GPU.
- Aplicaciones de estudio y redacción en tailandés: el drafter se entrenó específicamente con conversaciones de estudio y redacción, por lo que la tasa de aceptación de tokens (2,379 tokens aceptados por ronda frente a 2,008 del original en 199 preguntas tailandesas) mejora en esos dominios.
- Traducción inglés-tailandés en producción: un asistente bilingüe que sirva tanto consultas en inglés como en tailandés mantiene el rendimiento en inglés (sin regresión en las pruebas) y acelera las respuestas en tailandés, sin necesidad de manteners dos despliegues distintos.
- Generación de código con comentarios o documentación en tailandés: los datos de entrenamiento incluyen código, y el modelo objetivo Qwen4-35B-A3B aporta la capacidad de razonamiento y programación; el drafter acelera la generación sin alterar la calidad (todos los tokens se verifican).
- Despliegue en hardware de gama de estación de trabajo (DGX Spark / GB10): con un modelo objetivo en NVFP4 y este drafter en BF16, se alcanzan cifras de 75-76 tok/s en tailandés con una sola petición en HyperFlare, viable para prototipos y entornos de desarrollo.
- Evaluación de pipelines de decodificación especulativa: útil como caso de referencia para comparar motores (HyperFlare, vLLM, SGLang) en una tarea real de idioma no inglés, con datos publicados de tokens por ronda y throughput.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad de servicio y de tokens aceptados por ronda en una DGX Spark (GB10) con el modelo objetivo Qwen4-35B-A3B-NVFP4-unmixed, 32 peticiones en tailandés y 20 en inglés, hasta 300 tokens por respuesta, temperatura 0,7, top_p 0,8, top_k 20 y modo think desactivado.

Velocidad de servicio (tokens por segundo):

| Motor y prueba | Sin drafter | Drafter original RadixArk | Este drafter |
|---|---:|---:|---:|
| HyperFlare, tailandés 1 petición | — | 68,6 / 69,4 | 75,3 / 76,1 |
| HyperFlare, tailandés 4 peticiones | — | 164,9 / 168,5 | 185,2 / 185,1 |
| HyperFlare, inglés 1 petición | — | 129,2 / 126,7 | 120,4 / 124,8 |
| HyperFlare, inglés 4 peticiones | — | 243,1 / 252,1 | 244,3 / 248,4 |
| vLLM, tailandés 1 petición | 58,0 | 55,5 | 66,8 |
| vLLM, tailandés 4 peticiones | 145,4 | 128,0 | 145,2 |
| vLLM, inglés 1 petición | 58,0 | 106,3 | 106,0 |
| vLLM, inglés 4 peticiones | 137,7 | 208,9 | 219,0 |
| SGLang, tailandés 1 petición | 28,8 | 46,4 | 51,7 |
| SGLang, tailandés 4 peticiones | 93,3 | 109,0 | 123,6 |
| SGLang, inglés 1 petición | 28,7 | 81,6 | 81,9 |
| SGLang, inglés 4 peticiones | 93,2 | 167,2 | 168,3 |

Tokens aceptados por ronda en 199 preguntas tailandesas escritas por personas y no usadas en entrenamiento (70.928 tokens de respuesta, objetivo: la versión editada de Qwen4 que generó los datos):

| Conjunto | Drafter original | Este drafter |
|---|---:|---:|
| Todas (199) | 2,008 | 2,379 |
| Aya (99) | 1,971 | 2,271 |
| OASST2 (100) | 2,033 | 2,452 |

Tokens por ronda en ejecución completa: 2,28 (original) frente a 2,57 (este drafter) en vLLM; 2,31 frente a 2,49 en SGLang. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) porque el drafter no genera respuestas finales: la calidad la determina el modelo objetivo verificado.

## Requisitos de hardware

- VRAM del drafter: 395 M de parámetros en BF16 equivalen a aproximadamente 0,8 GB de pesos (el tamaño del repositorio es de 0,8 GB), más las estructuras del motor de decodificación especulativa.
- VRAM total: la del modelo objetivo Qwen4-35B-A3B en NVFP4 (el autor no publica el requisito exacto de VRAM del objetivo).
- GPU recomendadas: DGX Spark con GB10 es la plataforma validada por el autor. Otras GPU (A100, H100, RTX 4090, etc.) no han sido probadas según la model card.
- Cabe en GPU de consumo: no verificado; el autor indica explícitamente que otras GPU no se han probado.
- Opciones de despliegue: HyperFlare (re-exportar tras redirigir `draft_config.py` a este repositorio), vLLM (requiere PR 72364, de 2026-12-18, para leer `"aux_hidden_state": "hc_mix"` en `config.json`) y SGLang (requiere PR 55681, de 2026-12-09, y la rama `sglang` del modelo objetivo).
- Latencia y throughput: según las tablas anteriores, 75-76 tok/s en tailandés con una petición en HyperFlare, 185 tok/s con cuatro peticiones; 66,8 tok/s en vLLM con una petición y 145,2 tok/s con cuatro; 51,7 tok/s en SGLang con una petición y 123,6 tok/s con cuatro (todo sobre DGX Spark GB10 con objetivo NVFP4).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en tailandés | Licencia | Estado |
|---|---|---:|---|---|---|---|
| Chulinz/Qwen4-35B-A3B-DFlash2-Thai | Drafter especulativo (ajuste fino) | 395 M | no disponible | 2,379 tokens aceptados/ronda; +10-13 % HyperFlare/SGLang, +13-20 % vLLM frente al original | Apache 2.0 | Disponible en HF |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Drafter especulativo original | 395 M | no disponible | 2,008 tokens aceptados/ronda; referencia sin especialización en tailandés | Apache 2.0 (según la model card) | Disponible en HF |
| Qwen4-35B-A3B (modelo objetivo) | LLM MoE (3B activos) | 35 B totales | no disponible | No aplica como drafter; es el verificador | no disponible | Disponible en HF |

No se dispone de datos de otros drafters especializados en tailandés ni de comparaciones con alternativas de otros motores en la información proporcionada.

## Limitaciones y advertencias

- Uso solo en inglés: el autor recomienda el drafter original de RadixArk, ya que este no aporta mejora en inglés (incluso se observa una caída del 4 % en HyperFlare con una petición).
- Composición de la evaluación: la tasa de aprendizaje se eligió entre dos valores sobre el mismo conjunto de 199 preguntas tailandesas, por lo que las puntuaciones de aceptación pueden ser ligeramente optimistas; algunas de las peticiones de velocidad provienen de ese mismo conjunto.
- Número de ejecuciones: las velocidades de vLLM y SGLang son ejecuciones únicas por columna; solo HyperFlare reporta dos ejecuciones alternas.
- Áreas no probadas: modo de razonamiento (thinking), documentos largos, entrada de imágenes, tool calling, otros idiomas, otros ajustes de muestreo, respuestas de más de 300 tokens, más de 4 peticiones concurrentes, otras GPU, el modelo en BF16 y Qwen4 sin la edición `unmixed` de la cabeza de salida.
- Calidad de las respuestas: el modelo objetivo verifica cada token, por lo que los errores y sesgos de Qwen4 persisten; el autor no ha comparado salidas con y sin el drafter, de modo que no se garantiza que la calidad sea idéntica en la práctica.
- Dependencia de versiones de motor: requiere PR específicos de vLLM y SGLang, y en HyperFlare es necesario re-exportar el modelo redirigiendo `draft_config.py` a este repositorio; los motores con versiones anteriores no leerán correctamente la configuración.
- Restricciones de licencia: Apache 2.0, sin restricciones adicionales conocidas para uso comercial, pero las obligaciones de atribución del drafter original de RadixArk y del modelo base Qwen4 se aplican en cascada.
- El repositorio tiene 297 descargas y 0 *likes* en el momento de la consulta, por lo que la validación por parte de la comunidad es todavía muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chulinz/Qwen4-35B-A3B-DFlash2-Thai
- Drafter original (base): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo objetivo recomendado: https://huggingface.co/Chulinz/Qwen4-35B-A3B-NVFP4-unmixed
- Rama `sglang` del modelo objetivo: https://huggingface.co/Chulinz/Qwen4-35B-A3B-NVFP4-unmixed/tree/sglang
- Modelo base Qwen4-35B-A3B (Qwen Team): https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de vLLM 72364: https://github.com/vllm-project/vllm/pull/72364
- PR de SGLang 55681: https://github.com/sgl-project/sglang/pull/55681
- Artículo asociado (arXiv): arxiv:2603.18567 (referencia presente en las etiquetas del repositorio; detalles no disponibles)
- Créditos citados por el autor: RadixArk (https://huggingface.co/RadixArk), Qwen (https://huggingface.co/Qwen), local-inference-lab (https://huggingface.co/local-inference-lab), NVIDIA (https://huggingface.co/nvidia) y SpecForge
