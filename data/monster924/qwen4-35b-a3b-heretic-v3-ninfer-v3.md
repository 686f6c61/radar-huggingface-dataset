# monster924/Qwen4-35B-A3B-Heretic-v3-NInfer-v3

## Resumen

Qwen4-35B-A3B-Heretic-v3-NInfer-v3 es una conversión independiente y no oficial del modelo MoE Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos) realizada por el usuario monster924 sobre el finetune comunitario sin censura OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF. El artefacto empaqueta los pesos en el formato propietario `.ninfer` (versión 3) e incorpora una cabeza de borrador especulativo DFlash2 de RadixArk (Q8_0) y un proyector de visión BF16 embebido. Resuelve el problema de desplegar un MoE de 35.000 millones en GPUs de consumo (8 GiB de VRAM) mediante cuantización GSQ-RCO IQ3_S, decodificación especulativa y residencia de expertos en RAM del host.

La relevancia actual radica en que combina tres tendencias: modelos MoE con muy pocos parámetros activos (3.000 millones), decodificación especulativa integrada para acelerar la generación y despliegue agresivo en hardware modesta. No es un lanzamiento oficial de Qwen ni de OS-Software, y todas las cifras de rendimiento proceden de mediciones del propio autor en un único equipo (i7-13700HX, RTX 5060 Laptop de 8 GiB, 24 GiB de RAM), con ruido entre ejecuciones de ±8 %. El artefacto ocupa 29,0 GB en el repositorio y se distribuye bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4ExpForCausalLM, `qwen4_exp_text`), 40 capas, 256 expertos |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | 3.000 millones (3B) |
| Longitud de contexto | 1.048.576 tokens (`max_position`); perfiles de configuración de 32K, 64K y 128K |
| Tipos de cuantización | GSQ-RCO IQ3_S (texto), DFlash2 Q8_0 (borrador), ngram table IQ4_NL, proyector de visión BF16 |
| Idiomas soportados | no disponible (no declarados en la model card; hay pruebas de ppl con corpus zh+código) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` v3 (formato propietario de NInfer); fuentes en GGUF y safetensors |
| Vocabulario | 248.320 tokens |
| Tamaño de artefactos | 16,32 GiB (principal) + 10,73 GiB (tabla ngram); total ≈ 27,05 GiB |
| Versión mínima de runtime | NInfer-all ≥ 2026-12-28.13 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 40 capas, 256 expertos y un vocabulario de 248.320 tokens, con una ventana nominal de 1.048.576 posiciones. Sobre ese backbone se aplica el finetune comunitario "Heretic v3" sin censura de OS-Software, del que este repositorio toma el shard de texto cuantizado en GSQ-RCO IQ3_S. La conversión a `.ninfer` v3 se realizó en CPU (torch 2.16.0+cpu, ~110 s) con la receta `qwen3_8_flash_next_gguf`, y posteriormente se acopló la cabeza de borrador especulativo DFlash2 en formato Q8_0 mediante `attach_dflash2`, lo que da un artefacto con 1.160 objetos base, 81 objetos DFlash2 y 91 enlaces. El proyector de visión BF16 (`mmproj-Qwen4-35B-A3B-BF16.gguf`) queda embebido en el artefacto principal.

No se detallan datos de entrenamiento del backbone (número de tokens, composición del dataset ni si hubo RLHF/DPO) en la información disponible. Las innovaciones técnicas destacables del artefacto son la decodificación especulativa con DFlash2 (`dflash2 7@0.6`), la residencia de expertos y de la tabla de embeddings en RAM del host, KV en int8 y, en los perfiles largos, `prefill-chunk = 1024` y cuantización int8 del indexador QSA.

## Capacidades

- Generación de texto, razonamiento y código en español, inglés y otros idiomas (no se enumeran idiomas oficiales; las pruebas de perplejidad del autor cubren chino y código).
- Capacidades de visión mediante el proyector BF16 embebido.
- Decodificación especulativa integrada (DFlash2 Q8_0) para acelerar la generación token a token.
- Contexto largo efectivo hasta 128K con los perfiles proporcionados (32K, 64K y 128K).
- Modelo sin censura ("Heretic v3"): se eliminan filtros de rechazo del backbone original.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles explícitamente; el contexto largo y el MoE son compatibles, pero la model card no lo declara.

## Casos de uso

- Chat local de contexto largo en GPU de consumo: los perfiles de 64K y 128K permiten mantener conversaciones extensas en una RTX 5060 Laptop de 8 GiB con residencia de expertos en RAM, sin necesidad de GPUs de centro de datos.
- Generación de código con baja latencia en equipos potentes: el perfil de 32K alcanza 109,3 tok/s en código según las mediciones del autor, adecuado para autocompletado y asistencia interactiva en IDE.
- Procesamiento de documentos extensos: con 128K tokens de contexto y 85,4 tok/s de decodificación, permite resumir contratos, informes o libros de varias decenas de miles de palabras en un solo pase.
- Aplicaciones multilingües en chino y código: el autor ha validado la perplejidad (1,63645) sobre un corpus de 4K en chino y código, lo que lo hace apropiado para asistentes técnicos bilingües.
- Investigación y evaluación de técnicas de cuantización: el artefacto documenta exhaustive tuning, configuraciones rechazadas y metodología, útil para reproducir estudios de cuantización GSQ-RCO e IQ3_S.
- Despliegue especulativo comparativo: sirve para medir el impacto de la decodificación especulativa DFlash2 (mejora del 11,5 % frente al IQ3_S original en el A/B del autor) en entornos académicos o de ingeniería.
- Casos de uso sin restricciones de contenido: tareas de redacción creativa o análisis sensible donde el filtrado del backbone original limitaría respuestas; el usuario asume la responsabilidad legal y ética del uso.
- Prototipos multimodales: la inclusión del proyector de visión permite experimentar con consultas sobre imágenes en el mismo artefacto, aunque con requisitos de VRAM adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las mediciones del autor son de rendimiento de inferencia, no de calidad de tareas:

| Prueba (medición del autor, RTX 5060 Laptop 8 GiB) | Resultado |
|---|---|
| TTFT de prefill en frío a 128K | 44,3–44,6 s (118.864 tokens) |
| Decodificación a 128K (mediana, n=9) | 85,4 tok/s (rango 73,7–91,1) |
| Decodificación a 64K (mediana, n=3) | 70,7 tok/s (61,6 / 70,7 / 73,5) |
| Decodificación a 32K (pregunta corta) | 109,3 tok/s en código; 73,8 tok/s en chat zh |
| Mejora frente a Qwen4 IQ3_S original | +11,5 % en A/B (76,6 tok/s) |
| Perplejidad (corpus zh+code, 4K) | 1,63645 |

## Requisitos de hardware

- VRAM estimada: el artefacto principal necesita ~16,3 GiB en disco; con residencia de expertos en host y tabla de embeddings en RAM (~0,9 GiB), la caché de expertos ocupa 1.997–2.864 MiB, lo que permite ejecutarlo en una GPU de 8 GiB con RAM del host significativa.
- GPU recomendadas: RTX 5060 Laptop de 8 GiB (probado por el autor), RTX 4090, A100 de 40/80 GiB o H100 para mayor holgura y throughput.
- Cabe en GPU de consumo: sí, al menos en RTX 5060 Laptop 8 GiB (sm_120) con Windows 11, driver 621.47; el rendimiento depende fuertemente de la RAM del host (probado con 24 GiB).
- Opciones de despliegue: exclusivamente el runtime NInfer-all ≥ 2026-12-28.13 (`ninfer-serve.exe`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para el formato `.ninfer`. Las fuentes GGUF sí podrían desplegarse con esas herramientas, pero sin las optimizaciones de NInfer.
- Latencia y throughput estimados: los indicados en la tabla anterior, siempre en el equipo del autor, single stream y concurrencia 1; no son garantía en otros sistemas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Nota |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-v3-NInfer-v3 | 35B | 3B | 1.048.576 (perfiles 32K/64K/128K) | Apache-2.0 | `.ninfer` v3 | Independent, conversión personal |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF | 35B | 3B | no disponible | Apache-2.0 | GGUF | Base de la conversión; sin DFlash2 ni NInfer |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible (borrador) | no disponible | no disponible | Apache-2.0 | safetensors BF16 | Cabeza especulativa utilizada |
| Qwen/Qwen4-35B-A3B | 35B | 3B | 1.048.576 | Apache-2.0 | no disponible | Modelo oficial base |

## Limitaciones y advertencias

- Conversión independiente y no oficial: no está afiliada a Qwen, OS-Software, RadixArk ni NInfer-all; no hay soporte oficial ni garantías.
- Números de rendimiento no reproducibles fuera del equipo del autor: ~±8 % de ruido entre ejecuciones y dependientes de un único build de NInfer.
- Modelo sin censura ("uncensored"): puede generar contenido dañino, ilegal o sesgado; el usuario asume la responsabilidad del uso y de las salidas.
- Sesgos conocidos: no disponibles; hereda los del backbone Qwen4, pero la model card no los documenta.
- Riesgo de alucinación: no evaluado en la información disponible; al ser una cuantización agresiva IQ3_S, puede degradar la fidelidad frente al modelo en BF16.
- Idiomas oficiales no declarados; solo hay evidencia anecdótica de pruebas en chino e inglés.
- Licencia Apache-2.0 permite uso comercial, pero las obligaciones de atribución y las advertencias sobre contenido generado recaen en el usuario.
- Requiere NInfer-all ≥ 2026-12-28.13; builds anteriores cargan pero son un 13–15 % más lentos según el autor.
- No hay benchmarks estándar de calidad (MMLU, HumanEval, GSM8K) publicados en el repositorio.
- Las herramientas de despliegue estándar (vLLM, Ollama, TGI) no son compatibles con `.ninfer`.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/monster924/Qwen4-35B-A3B-Heretic-v3-NInfer-v3
- Repositorio de tuning y mediciones: https://github.com/tdsmonster/ninfer-qwen4-8gb-tuning
- Documentación de speedup: https://github.com/tdsmonster/ninfer-qwen4-8gb-tuning/blob/main/docs/heretic-v3-speedup.md
- Documentación de tuning: https://github.com/tdsmonster/ninfer-qwen4-8gb-tuning/blob/main/docs/tuning.md
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Finetune uncensored base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Cabeza DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
