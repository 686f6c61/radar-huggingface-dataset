# bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt

## Resumen

Este repositorio no contiene un modelo nuevo entrenado desde cero, sino un paquete de conversión en formato `.basalt` del GGUF `bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF`, derivado a su vez de `Qwen/Qwen4-35B-A3B`. El autor, bleachht, empaqueta los pesos del modelo abliterado (con la dirección de rechazo proyectada fuera de 78 matrices de pesos), la cuantización GSQ-RCO de ISTA-DASLab y el programa de cabeza de salida en tailandés Wisp v3.3 de centillex-labs, todo en un único fichero de 28,56 GiB pensado para el fork Basalt-RTX40 (arquitectura Ada Lovelace, `sm_89`).

El modelo subyacente es un transformer MoE de Qwen con 35B parámetros totales y 3B activos, licencia Apache-2.0, orientado a inferencia local en GPUs de consumo. La relevancia de este paquete concreto está en la ingeniería de despliegue: consigue 131 tok/s de decodificación en una RTX 4070 Ti de 12 GB con una tasa de acierto de caché de expertos del 97–99,7%, y mantiene más de 105 tok/s con 233K tokens de contexto gracias a la opción `--kv-resident 20480`. Es, por tanto, una pieza de interés para quien quiera ejecutar un MoE de 35B en hardware de gama alta de consumo con contexto largo y capacidades de visión.

Conviene subrayar que el paquete no entrena, fusiona ni recuantiza nada, salvo 20 tensores pequeños `attn_k`/`attn_v` recompilados a Q8_0. El resto son los bytes del GGUF original, más las secciones de drafter DFlash 2 y torre de visión copiadas de `botnick/Srida-v2-Qwen4-35B-TH-Uncensored-NVFP4`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con drafter MTP y DFlash 2 y torre de visión |
| Parámetros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parámetros activos | 3B (MoE, según denominación A3B) |
| Longitud de contexto | Hasta 262.144 tokens configurados en el ejemplo de arranque (`--max-context 262144`); probado a ~233K tokens |
| Tipos de cuantización | GSQ-RCO mixta con i-quants; IQ3_XXS en el GGUF de origen; 20 tensores QSA recompilados a Q8_0; tabla n-gram IQ4_NL |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (Basalt model file v2); GGUF de origen disponible por separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos. Sobre esa base, la cadena de derivación aplica tres transformaciones sucesivas: la cuantización GSQ-RCO de ISTA-DASLab (mezcla de i-quants con tensores QSA en BF16 en el GGUF original), la abliteración de SC117 que proyecta fuera una dirección de rechazo en 78 matrices de pesos, y el programa de cabeza de salida en tailandés Wisp v3.3 (máscara `ede6a40`) de centillex-labs para reducir la contaminación de escritura china en respuestas en tailandés.

El paquete `.basalt` añade secciones que no estaban en el GGUF: el drafter DFlash 2 y la torre de visión se copian byte a byte de `botnick/Srida-v2-Qwen4-35B-TH-Uncensored-NVFP4`, y el drafter MTP procede del propio GGUF. La conversión requirió dos parches: permitir las claves de procedencia `wisp.*` en el conversor y recompilar a Q8_0 los 20 tensores `attn_k`/`attn_v` de forma `[2048, 512]` en las capas 3, 7, …, 39, que de otro modo provocaban el fallo `verify: blk.3.attn_k.weight is not served natively`. El fichero final tiene 19 secciones y 1.022 tensores verificados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en inglés y tailandés, con modo de pensamiento (thinking) activable y desactivable.
- Generación de código: en las pruebas del autor, 11/12 tareas de Python con thinking desactivado.
- Seguimiento de instrucciones en tailandés: 16 + 18 aciertos sobre 18 ítems × 2 en el paquete, frente a 18 + 17 del motor GGUF de referencia.
- Capacidades de visión: 33/34 tareas resueltas en 90 segundos, gracias a la torre de visión incluida.
- Control de escritura: 0 caracteres Han en respuestas en tailandés puro; 1 de 7 respuestas conservó un término en inglés.
- Modelo abliterado: responde a peticiones que el original rechaza (0/8 rechazos en el conjunto de prueba del autor).
- Decodificación especulativa mediante drafter MTP y DFlash 2.
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente en tailandés para atención al cliente: el programa Wisp v3.3 evita la fuga de escritura china en respuestas tailandesas, lo que lo hace adecuado para producción orientada a usuarios tailandeses donde la pureza del idioma es un requisito de calidad.
- Generación de código en local: con 11/12 en tareas de Python y un throughput de ~131 tok/s en una RTX 4070 Ti, sirve para asistentes de programación en estación de trabajo sin depender de la nube.
- Procesamiento de documentos largos: la ventana de 262.144 tokens configurada y el rendimiento sostenido de ~106 tok/s a 233K tokens permiten resumir o consultar contratos, expedientes o bases de código extensas en una sola pasada.
- Análisis de imágenes con descripción textual: la torre de visión incluida resuelve 33/34 tareas, útil para extracción de información de capturas, diagramas o documentación escaneada.
- Investigación sobre alineación y abliteración: al eliminar la dirección de rechazo, el paquete sirve para estudiar el comportamiento de modelos sin salvaguardas en entornos controlados y para calibrar clasificadores de seguridad.
- Despliegue de un MoE de 35B en hardware de consumo: con 12 GB de VRAM y ~25 GB de RAM del sistema, permite montar un servidor compatible con las APIs de OpenAI y Anthropic en una sola máquina de escritorio.
- Evaluación comparativa de motores de inferencia: el autor publica métricas frente a un motor MoE GGUF ajustado, lo que lo convierte en un banco de pruebas para medir caché de expertos y decodificación especulativa.

## Benchmarks y rendimiento

Resultados publicados por el autor en RTX 4070 Ti 12 GB, i9-13900K con HT desactivado, 128 GB DDR5, una sola máquina:

| Prueba | Este paquete (Basalt-RTX40) | Mismo GGUF en motor MoE GGUF ajustado |
|---|---|---|
| Decodificación, 8 prompts × thinking off/high, ≤1500 tok | 131,0 / 128,9 tok/s (dos sesiones) | 123,4 tok/s |
| Seguimiento de instrucciones en tailandés, 18 ítems × 2 | 16 + 18 | 18 + 17 |
| Visión, 34 tareas | 33/34 (90 s) | 34/34 (167 s) |
| Rechazos (conjunto de 8) | 0/8 | 0/8 |
| Escritura extranjera en respuestas en tailandés puro | 0 Han; 1 de 7 conservó término inglés | 0 / 7 |
| Código Python, 12 tareas, thinking off | 11/12 | 10/12 |

A ~233K tokens de contexto (3 turnos de seguimiento en caliente, 2 rondas intercaladas):

| Configuración | Decodificación de seguimiento | Acierto de expertos |
|---|---:|---:|
| `--kv-resident 0` (por defecto) | 73,5 / 75,2 tok/s | ~90% |
| `--kv-resident 20480` | 106,8 / 105,9 tok/s | ~97–98% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 12 GB probados con éxito en RTX 4070 Ti; el fichero ocupa 28,56 GiB y se apoya en caché de expertos en VRAM con acierto del 97–99,7%.
- RAM del sistema: unos 25 GB adicionales junto a la GPU de 12 GB (6,6 GiB de expertos más una tabla n-gram de 10,7 GiB con `--ple-io ram`).
- GPU recomendadas: RTX 4070 Ti (probada); cualquier Ada Lovelace `sm_89` del fork Basalt-RTX40. No probado en Basalt upstream ni en Blackwell.
- Cabe en GPU de consumo: sí, en RTX 40 de 12 GB o más, con el fork específico.
- Software: Basalt-RTX40 v0.3.6, CUDA Toolkit 13 (cuBLAS) y Python 3.12+ para el servidor.
- Despliegue: `bin/basalt serve` con APIs compatibles con OpenAI y Anthropic y página de estadísticas; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 131 tok/s de decodificación en el escenario de referencia; ~106 tok/s a 233K tokens con `--kv-resident 20480`. `--pool-workers` (4, solo núcleos P) y `--vram-reserve-mib 960` no aportaron mejora sobre los valores por defecto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B abliterated GSQ-RCO IQ3_XXS TH-Wisp, Basalt) | 35B totales / 3B activos | 262.144 configurados | Apache-2.0 | Fichero `.basalt` para Basalt-RTX40 | Abliterado, tailandés reforzado, visión y drafter incluidos |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | Apache-2.0 | Pesos originales en Hugging Face | Modelo base sin abliterar ni adaptación al tailandés |
| bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF | 35B totales / 3B activos | No disponible | Apache-2.0 | GGUF en dos shards | Mismo contenido en formato GGUF, sin secciones DFlash 2 ni visión empaquetadas |
| botnick/Srida-v2-Qwen4-35B-TH-Uncensored-NVFP4 | 35B totales / 3B activos | No disponible | No disponible | Pesos NVFP4 | Fuente de las secciones de drafter y visión copiadas |

## Limitaciones y advertencias

- El modelo está abliterado: responde a peticiones que el original rechaza. Es responsabilidad del desplegador añadir salvaguardas antes de exponerlo a terceros.
- Sesgos conocidos: no documentados en la información disponible; la adaptación al tailandés y la abliteración pueden alterar el comportamiento respecto al modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible; los resultados de código (11/12) y visión (33/34) son conjuntos pequeños y no permiten extrapolar tasas de error en producción.
- Limitaciones de idioma: solo se declaran tailandés e inglés; no hay datos sobre rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la cadena de derivaciones (GSQ-RCO, abliteración de SC117, Wisp v3.3, secciones de Srida-v2) conviene revisarla por si añade condiciones adicionales.
- Compatibilidad: probado únicamente en Basalt-RTX40 v0.3.6 sobre RTX 4070 Ti con Windows 11; no verificado en Basalt upstream ni en Blackwell.
- Requiere ~25 GB de RAM del sistema además de la GPU, lo que descarta equipos con menos memoria.
- El conjunto de pruebas de rechazos es de solo 8 ítems, insuficiente para caracterizar el comportamiento de seguridad.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.

## Enlaces

- Repositorio del paquete: https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-Basalt
- GGUF de origen: https://huggingface.co/bleachht/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-TH-Wisp-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Basalt-RTX40: https://github.com/FahadAlAlawi/basalt-RTX40
- Release v0.3.6: https://github.com/FahadAlAlawi/basalt-RTX40/releases
- Discusión con métricas: https://github.com/FahadAlAlawi/basalt-RTX40/discussions/8
- Issue del conversor: https://github.com/FahadAlAlawi/basalt-RTX40/issues/7
- Basalt upstream: https://github.com/jesdga95/basalt
- Cuantización GSQ-RCO: https://huggingface.co/ISTA-DASLab
- Abliteración: https://huggingface.co/SC117
- Programa Wisp: https://github.com/centillex-labs/wisp
- Fuente de drafter y visión: https://huggingface.co/botnick/Srida-v2-Qwen4-35B-TH-Uncensored-NVFP4
- Drafter DFlash 2: https://huggingface.co/RadixArk
- Shard n-gram IQ4_NL: https://huggingface.co/unsloth
