# Maxkuo/Qwen3-ASR-1.7B-zh-TW-GGUF

## Resumen

Qwen3-ASR-1.7B-zh-TW-GGUF es la distribucion en formato GGUF de Maxkuo/Qwen3-ASR-1.7B-zh-TW, un modelo de reconocimiento automatico del habla basado en Qwen3-ASR-1.7B y ajustado especificamente para mandarin de Taiwan y para habla que alterna entre mandarin y terminos en ingles (code-switching). Lo publica en el Hub el usuario Maxkuo bajo licencia CC-BY-SA-4.0 y esta empaquetado para transcribe.cpp, un motor de transcripcion offline multiplataforma (Windows, Linux y macOS) que funciona con o sin GPU.

El empaquetado GGUF resuelve la distribucion del modelo en entornos locales: las variantes van de 1,52 GB (Q5_K_M) a 4,08 GB (BF16), lo que permite ejecutar la transcripcion en equipos sin aceleracion dedicada. El calibrado del propio repositorio indica mejoras frente al Qwen3-ASR-1.7B original en mandarin de Taiwan con terminos en ingles (tasa de error del 8,87 % al 5,46 % en grabaciones de clase de NTUML2021) y una tasa nula de alucinacion sobre grabaciones de silencio frente a un 30,7 % del modelo base.

Es relevante porque existe poca oferta abierta de ASR especificamente orientada al habla de Taiwan y al code-switching mandarin-ingles, y porque la variante GGUF se puede integrar en aplicaciones de dictado y transcripcion completamente offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento automatico del habla basado en Qwen3-ASR-1.7B (detalles finos no disponibles) |
| Parametros totales | 2.038.078.608 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (4,08 GB), Q8_0 (2,19 GB), Q6_K (1,69 GB), Q5_K_M (1,52 GB) |
| Idiomas soportados | zh (mandarin, con enfasis en mandarin de Taiwan), en |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (layout especifico para transcribe.cpp; no compatible con llama.cpp ni Ollama) |

## Arquitectura y entrenamiento

La ficha no documenta en detalle la arquitectura interna del modelo base; se sabe que deriva de Qwen3-ASR-1.7B, sobre el que se ha realizado un ajuste fino para mandarin de Taiwan con caracteres tradicionales y para conversacion con alternancia de idioma mandarin-ingles. El repositorio contiene unicamente los pesos cuantizados a GGUF, con variantes BF16, Q8_0, Q6_K y Q5_K_M obtenidas a partir del modelo base Maxkuo/Qwen3-ASR-1.7B-zh-TW.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. El autor si documenta una evaluacion comparativa de las cuantizaciones frente a la version MLX 8-bit, con intervalos de confianza al 95 % sobre un subconjunto de los conjuntos de prueba, lo que aporta trazabilidad del impacto de la cuantizacion (por ejemplo, Q6_K empeora 0,50 puntos en ingles y Q8_0 solo 0,14 puntos en la media de mandarin y code-switching).

## Capacidades

- Transcripcion de voz a texto (ASR) en mandarin de Taiwan y en ingles.
- Manejo de habla con alternancia de idiomas (mandarin-ingles) dentro de la misma frase.
- Reconocimiento de mandarin leido, conversacional y de dominios especializados (clases universitarias, discurso parlamentario, reuniones).
- Reduccion de alucinaciones en entradas sin voz: 0 % sobre 153 grabaciones de silencio frente al 30,7 % del modelo base.
- Ejecucion offline sin conexion y sin GPU en Windows, Linux y macOS mediante transcribe.cpp.
- Integracion en la aplicacion de dictado Handy (probado con Handy 0.10.3 en Windows 11 con GPU NVIDIA).
- Soporte de audio mono a 16 kHz (conversion via ffmpeg documentada).
- Capacidad de salida en caracteres simplificados en algunas entradas; se recomienda conversion con OpenCC (s2tw) para obtener tradicional.
- No se documentan capacidades de vision, audio bidireccional, tool calling ni agentes.

## Casos de uso

- Transcripcion de clases universitarias grabadas en Taiwan con terminologia tecnica en ingles: el ajuste especifico reduce la tasa de error al 5,46 % en NTUML2021 frente al 8,87 % del modelo base, por lo que es adecuado para generar apuntes automaticos.
- Subtitulado de sesiones parlamentarias (Legislative Yuan IVOD): la tasa de error con sustituciones y eliminaciones es del 5,43–5,58 % segun cuantizacion, suficiente para pipelines de transcripcion legislativa.
- Dictado offline en escritorio: cargando Q8_0 en Handy o transcribe.cpp, el usuario transcribe voz sin enviar audio a la nube, con proteccion de datos.
- Atender reuniones multilingues de empresas taiwanesas donde se mezcla mandarin e ingles: el modelo cubre code-switching con un 8,44 % de error en el conjunto ASCEND frente al 10,13 % del modelo base.
- Generacion de corpus de habla en mandarin de Taiwan desde grabaciones de Common Voice 19: la tasa de error leida es del 3,17 %, adecuada para entrenar o evaluar otros sistemas.
- Procesamiento por lotes en servidor sin GPU (por ejemplo, servidores Linux old): la variante Q5_K_M (1,52 GB) permite transcripcion offline en CPU con perdida minima en mandarin (0,06 puntos) y algo mayor en ingles.
- Integracion en aplicaciones de accesibilidad en tiempo real (dictado medico, herramientas para personas con movilidad reducida) mediante la API CLI de transcribe.cpp y el backend CUDA o Vulkan segun disponibilidad.

## Benchmarks y rendimiento

Resultados del modelo original (vLLM, fp8) frente a Qwen3-ASR-1.7B:

| Conjunto de prueba | Qwen3-ASR-1.7B (% error) | Este modelo (% error) |
|---|---|---|
| NTUML2021, mandarin de Taiwan con terminos en ingles | 8,87 | 5,46 |
| Common Voice 19, mandarin de Taiwan leido | 3,75 | 3,17 |
| ASCEND, code-switching mandarin-ingles | 10,13 | 8,44 |
| Ingles, media de 3 conjuntos | 16,16 | 14,48 |
| GigaSpeechBench, mandarin general (12 dominios) | 3,93 | 3,94 |

Resultados de las cuantizaciones GGUF frente a la version MLX 8-bit (transcribe.cpp commit fcdf11c, backend CUDA, RTX 3060 Ti, una emision cada vez):

| Conjunto de prueba | Emisiones | MLX 8-bit | BF16 | Q8_0 | Q6_K | Q5_K_M |
|---|---|---|---|---|---|---|
| Common Voice 19 zh-TW | 400 | 3,58 | 3,58 | 3,58 | 3,64 | 3,64 |
| Legislative Yuan IVOD | 288 | 5,43 | 5,46 | 5,44 | 5,47 | 5,58 |
| NTUML2021, mandarin | 209 | 4,60 | 4,70 | 4,65 | 4,70 | 4,50 |
| NTUML2021, code-switching | no disponibles en la ficha | – | – | – | – | – |

En grabaciones de silencio (153), el modelo base alucino una frase en el 30,7 % de los casos (17,6 % con el paquete oficial qwen-asr) y este modelo en el 0 %.

## Requisitos de hardware

- VRAM estimada: entre 1,5 GB (Q5_K_M) y 4,1 GB (BF16), mas el overhead de transcribe.cpp.
- GPU recomendadas: RTX 3060 Ti (medida en los benchmarks y suficiente para Q8_0); cualquier GPU NVIDIA con CUDA o GPU compatible con Vulkan.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB o mas de VRAM en Q5_K_M/Q6_K/Q8_0; BF16 requiere 6 GB o mas para operar con comodidad.
- Despliegue: transcribe.cpp (CLI), la aplicacion Handy; no es compatible con llama.cpp, Ollama ni TGI por el layout especifico del GGUF. Existe una version alternativa en Qwen3-ASR-1.7B-zh-TW-llama.cpp-GGUF para esos entornos.
- Latencia y throughput: los benchmarks se realizaron en RTX 3060 Ti una emision cada vez; el autor no publica cifras de velocidad (RTF) en la informacion disponible.
- CPU: el motor funciona sin GPU, aunque no se han publicado mediciones de rendimiento en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-zh-TW-GGUF (este) | 2.038.078.608 | no disponible | 5,46 % en NTUML2021; alucinacion 0 % en silencio | cc-by-sa-4.0 | GGUF, transcribe.cpp |
| Qwen3-ASR-1.7B (base oficial) | 1,7B (no se detalla en la ficha) | no disponible | 8,87 % en NTUML2021; 30,7 % de alucinacion en silencio | no disponible en la ficha | original + version qwen-asr |
| Qwen3-ASR-1.7B-zh-TW-mlx-q8 | 1,7B | no disponible | Ligeramente inferior al GGUF Q8_0 (3,58 vs 3,58, 4,60 vs 4,65) | no disponible en la ficha | MLX |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-llama.cpp-GGUF | 1,7B | no disponible | No publicado | no disponible en la ficha | GGUF para llama.cpp/Ollama |

## Limitaciones y advertencias

- Licencia CC-BY-SA-4.0: obliga a atribucion y a compartir bajo la misma licencia cualquier obra derivada; el uso comercial exige revisar la compatibilidad de las clausulas ShareAlike.
- Riesgo de alucinacion: aunque se reduce a 0 % en grabaciones de silencio segun los datos del autor, este dato corresponde al modelo base en vLLM fp8; no se ha verificado de forma independiente en todas las cuantizaciones y entornos.
- El modelo puede emitir caracteres simplificados en algunas entradas; sin conversion con OpenCC (s2tw) la salida no sera tradicional.
- Los idiomas soportados son exclusivamente zh y en; no hay soporte para otras lenguas aunque Qwen3-ASR-1.7B las cubra.
- Los resultados de benchmarks son subconjuntos de los conjuntos de prueba del modelo completo y no son directamente comparables con ellos, tal como advierte el autor.
- La compatibilidad es limitada al ecosistema transcribe.cpp: no funciona en llama.cpp ni Ollama, lo que reduce las opciones de despliegue.
- Solo se ha probado Q8_0 en Handy 0.10.3 con Windows 11 y GPU NVIDIA; no hay pruebas documentadas en macOS o Linux con Handy.
- No se han publicado detalles sobre sesgos, datos de entrenamiento ni contexto maximo del modelo base, lo que dificulta evaluar su comportamiento en produccion.
- El ajuste esta orientado a mandarin de Taiwan; puede comportarse peor en mandarin de otros paises o en ingles general (en el conjunto de ingles la tasa de error sigue siendo del 14,48 %).

## Enlaces

- Repositorio GGUF: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-GGUF
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Version llama.cpp/Ollama: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-llama.cpp-GGUF
- Version MLX 8-bit: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-mlx-q8
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Handy (app de dictado): https://github.com/cjpais/Handy
- Demo en navegador: https://huggingface.co/spaces/Maxkuo/taiwan-mandarin-asr-comparison
