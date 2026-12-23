# HollowRose/Dory2.0-4B-GGUF

## Resumen

Dory2.0-4B-GGUF es un repositorio comunitario de cuantizaciones GGUF del modelo nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicado por el usuario HollowRose y orientado a su uso con llama.cpp y pickyour.ai. No es una release oficial de NVIDIA: agrupa en un único lugar todas las variantes de tamaño (desde BF16 de 8,2 GB hasta Q2_K de 1,7 GB) junto con dos archivos DMix procedentes de Me-Daniel, verificados y con crédito. El modelo base es un transformer de 4.116.202.816 parámetros etiquetado como "looped", una arquitectura en la que 24 de sus 52 capas se ejecutan hasta cuatro veces por token reutilizando los mismos pesos.

La relevancia de esta publicación es doble: por un lado, democratiza el acceso al modelo de NVIDIA en formatos ejecutables desde CPU o GPU de gama media; por otro, introduce un parámetro de inferencia (`dory2.num_loops`, entre 1 y 4) que permite ajustar el "esfuerzo de pensamiento" sin cambiar el archivo de pesos. El autor ha validado cada archivo en CPU (Intel Core i7-10700K, 8 hilos) y documenta throughput en una RTX 3080 de aproximadamente 85 tok/s con el archivo DMix de 2,7 GB.

Hay una advertencia operativa importante: llama.cpp, Ollama y LM Studio convencionales todavía no soportan la arquitectura looped; hace falta compilar una rama específica (shan18/llama.cpp, rama `nemotron-academia`) mientras el PR #32766 no se integre en el maestro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (24 de 52 capas iteradas hasta 4 veces por token) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No es MoE; el cómputo efectivo depende de `dory2.num_loops` (1 a 4) |
| Longitud de contexto | 32.768 tokens (según comando de ejemplo `-c 32768`) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K y DMix (Q5_K_M y Q4_K_M con bits mixtos) |
| Idiomas soportados | Inglés (en) |
| Licencia | openmdw-1.1 (OpenMDW 1.1) |
| Formato de pesos | GGUF (llama.cpp); base original en BF16 |

## Arquitectura y entrenamiento

El modelo base es NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, un transformer de 52 capas y aproximadamente 4,1 mil millones de parámetros, con una innovación llamada "looping": 24 de sus capas se aplican repetidamente sobre los mismos pesos, hasta cuatro pasadas por token, controladas por el parámetro `dory2.num_loops`. Este diseño incrementa el cómputo efectivo sin aumentar el número de parámetros, permitiendo un compromiso ajustable entre calidad y latencia en tiempo de inferencia. El autor recomienda empezar con 2 loops y usar 4 cuando la calidad importa más que la velocidad.

En cuanto a entrenamiento, la información disponible no detalla número de tokens, composición del dataset ni si hubo RLHF o DPO; esa información reside en la model card oficial de NVIDIA, no reproducida aquí. Los archivos `Dory2.0-4B-*` de este repositorio son cuantizaciones estándar producidas con `llama-quantize` sin imatrix, mientras que los `DMix` provienen de Me-Daniel, cuyo autor reporta que se acercan más al original que los Q4/Q5 estándar del mismo tamaño.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento ajustable mediante `dory2.num_loops` (1 a 4): a más loops, más "pensamiento" y más latencia.
- Contexto largo de hasta 32.768 tokens, adecuado para documentos extensos.
- Compatible con `--jinja` (templates de chat) y con el endpoint HTTP de `llama-server`.
- Modo de caché KV recurrente (`dory2.recurrent_kv_cache_mode=last_loop`) para reducir memoria a 4 loops, con una pérdida reportada de unos 6 puntos en tareas de documentos largos.
- No se documentan tool calling, capacidades de agentes, visión, audio ni multilingüismo; solo inglés.

## Casos de uso

- Asistente conversacional local en CPU: con el archivo DMix de 2,7 GB se obtiene un chatbot funcional en un portátil con 8 GB de RAM; el autor midió 4,5 tok/s en un i7-10700K, suficiente para uso interactivo puntual.
- Servidor self-hosted de bajo coste en GPU de gama media: el mismo archivo rinde unos 85 tok/s en una RTX 3080 a 2 loops, y unos 280 tok/s agregados con 8 usuarios concurrentes, viable para un pequeño equipo.
- Análisis de documentos largos: con `-c 32768` se pueden procesar artículos de investigación o informes completos; activar 4 loops mejora la calidad de razonamiento sobre textos extensos a costa de memoria.
- Evaluación de compromisos calidad/latencia en investigación: el parámetro `num_loops` permite comparar el mismo modelo con 1, 2, 3 y 4 pasadas para estudiar el efecto del cómputo iterativo.
- Prototipado en equipos con 4 GB de RAM: con Q3_K_M (2,1 GB) o Q2_K (1,7 GB) se puede probar el modelo en máquinas antiguas sabiendo que Q2_K pierde coherencia y deriva en preguntas inventadas.
- Integración en pipelines de IA generativa con llama-server: el endpoint HTTP local permite sustituir APIs comerciales en tareas de generación en inglés sin salida a internet.
- Benchmarking comunitario de cuantizaciones: el repositorio sirve como referencia para comparar DMix frente a Q4_K_M/Q5_K_M estándar en la misma máquina.

## Benchmarks y rendimiento

NVIDIA publica benchmarks para el modelo original, pero según el autor "nadie los ha ejecutado todavía en estos archivos más pequeños". Los únicos datos disponibles son mediciones de velocidad hechas por el uploader el 23 de diciembre de 2026 en CPU (i7-10700K, 8 hilos, 2 loops, greedy, con el escritorio ocupado):

| Archivo | Tamano | Tokens/s en CPU (i7-10700K) |
|---|---|---|
| BF16 | 8,2 GB | 2,0 |
| Q8_0 | 4,1 GB | 2,9 |
| Q6_K | 3,2 GB | 4,0 |
| Q5_K_M | 2,9 GB | 4,7 |
| Q4_K_M | 2,6 GB | 5,2 |
| Q3_K_M | 2,1 GB | 4,4 |
| Q2_K | 1,7 GB | 8,5 |
| DMix Q4_K_M | 2,7 GB | 4,5 |
| DMix Q5_K_M | 3,0 GB | 4,0 |

En una RTX 3080, con el DMix de 2,7 GB y 2 loops, se midieron aproximadamente 85 tok/s en un solo flujo y 280 tok/s agregados con 8 usuarios concurrentes. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) para estos archivos en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: desde 1,7 GB (Q2_K) hasta 8,2 GB (BF16); el archivo recomendado por defecto (DMix Q4_K_M, 2,7 GB) funciona en equipos con 6 GB o menos.
- GPU recomendadas: RTX 3080 validada en el repositorio; también cabe en RTX 3060/4060 y superiores con al menos 4-6 GB de VRAM según cuantización; sin datos de A100/H100 para estos archivos, aunque el modelo base cabría con holgura.
- CPU: funciona íntegramente en CPU (validado en Intel Core i7-10700K, 8 hilos), aunque a 2-8 tok/s.
- Opciones de despliegue: `llama-server` de la rama `nemotron-academia` de shan18/llama.cpp (commit c7a2009584dce855eb7dece379010e89f1ceb521); llama.cpp, Ollama y LM Studio oficiales todavía no pueden cargar la arquitectura looped (PR #32766 sin fusionar).
- Compilación: CMake con `-DGGML_CUDA=ON` para NVIDIA, `-DGGML_VULKAN=ON` para Arc/AMD (sin probar con Dory); usar `-ngl 999` en GPU porque cada loop cuenta como capas extra. En Windows no hay pasos oficiales; se sugiere WSL.
- Memoria a 4 loops: usar `dory2.recurrent_kv_cache_mode=last_loop`, a cambio de perder ~6 puntos en tareas de documentos largos.
- Latencia y throughput: ~85 tok/s en RTX 3080 a 2 loops (DMix 2,7 GB); ~280 tok/s con 8 usuarios concurrentes; 2,0 a 8,5 tok/s en CPU según archivo.

## Comparativa con modelos similares

No hay datos públicos de rendimiento comparativo para Dory2.0 en los archivos GGUF; la tabla siguiente compara lo que se conoce del stack.

| Modelo | Parametros | Contexto | Nodo diferencial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0-4B-GGUF (este) | 4,1B | 32.768 | Looped, 24 capas con 1-4 pasadas | openmdw-1.1 | HF, requiere llama.cpp `nemotron-academia` |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4,1B | 32.768 | Original BF16 | openmdw-1.1 | HF oficial de NVIDIA |
| DMix Q4/Q5 (Me-Daniel) | 4,1B | 32.768 | Cuantizaciones mixtas mejor valoradas | openmdw-1.1 | HF (Me-Daniel/Nemotron-Labs-Dory2.0-4B-2.7GB-GGUF) |

No se dispone de comparativas públicas frente a modelos de 4B de otras familias (Llama, Qwen, Gemma) en la información proporcionada, por lo que no se incluyen afirmaciones de rendimiento relativo.

## Limitaciones y advertencias

- Soporte incompleto: llama.cpp, Ollama y LM Studio oficiales no cargan el modelo todavía; solo funciona con la rama `nemotron-academia` de shan18/llama.cpp hasta que se fusione el PR #32766.
- Solo inglés: la model card declara únicamente `en`; no se garantizan respuestas correctas en castellano u otros idiomas.
- Q2_K "deriva": en la prueba del autor, tras responder correctamente a la pregunta de capital europea, continuó con una pregunta inventada; no usar para producción.
- Riesgo de alucinación no medido: no hay benchmarks de fidelidad para los GGUF; las cuantizaciones pequeñas degradan más la coherencia que los archivos de mayor bit.
- No es una release oficial de NVIDIA: es un upload comunitario; los archivos `Dory2.0-4B-*` usan cuantización estándar sin imatrix, lo que puede reducir ligeramente la calidad respecto a DMix.
- `recurrent_kv_cache_mode=last_loop` a 4 loops ahorra memoria pero cuesta aproximadamente 6 puntos en tareas de documentos largos.
- Licencia OpenMDW 1.1 (con texturas de uso y avisos de sesgo, explicabilidad, privacidad y seguridad de NVIDIA, incluidos sin cambios); revisar las restricciones antes de uso comercial.
- Windows sin soporte oficial documentado: usar WSL o compilar manualmente.
- Temperatura 1.0, top-p 0.95, top-k 0, min-p 0 son los ajustes sugeridos por el autor; no se han medido otras combinaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/HollowRose/Dory2.0-4B-GGUF
- Modelo base (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Cuantizaciones DMix (Me-Daniel): https://huggingface.co/Me-Daniel/Nemotron-Labs-Dory2.0-4B-2.7GB-GGUF
- Fork de llama.cpp con soporte de Dory: https://github.com/shan18/llama.cpp (rama `nemotron-academia`)
- PR upstream pendiente: https://github.com/ggml-org/llama.cpp/pull/32766
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Sitio del uploader: https://pickyour.ai/
