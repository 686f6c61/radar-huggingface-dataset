# jonpark0/Qwen3-0.6B-isa-lm

## Resumen

Qwen3-0.6B-isa-lm es una conversión cuantizada del modelo Qwen3-0.6B de Alibaba Qwen, publicada por el desarrollador jonpark0 para el runtime Krafla, un motor de inferencia en C11 sin dependencias externas orientado exclusivamente a CPU. El modelo no introduce pesos nuevos ni reentrenamiento: se trata de los mismos parámetros del Qwen3-0.6B original convertidos a formatos INT4 e INT8 (Q4_0, Q8_0 y una variante mixta) empaquetados en archivos con extensión `.mlb`, legibles únicamente por el runtime Krafla.

La relevancia de esta ficha es acotada pero específica: permite ejecutar un modelo de la familia Qwen3 en hardware sin GPU, desde servidores x86-64 con SSE2 hasta ARMv7 con NEON, pasando por AVX-512 VNNI, i8mm y SVE. El repositorio ocupa 2,9 GB e incluye tres variantes de pesos más el tokenizador convertido, con métricas de perplejidad y velocidad medidas por el autor sobre un runner de GitHub con CPU Intel Xeon Platinum 8370C a 2,80 GHz y 4 hilos.

El Qwen3-0.6B subyacente es un transformer denso de 0,6 mil millones de parámetros con 40.960 posiciones de contexto registradas en los archivos, licencia Apache 2.0 y soporte de modo thinking mediante etiquetas think. Esta conversión hereda esas capacidades, aunque la model card no documenta idiomas soportados ni evaluación de calidad más allá de la perplejidad en wikitext-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-0.6B); runtime de inferencia Krafla en C11 |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 posiciones registradas en los archivos; por defecto 4.096 en `ml_run` y `ml_server`, ampliable con `--ctx N` |
| Tipos de cuantizacion | Q4_0 (4 bits por matriz), Q4_0 mixta (Q4_0 con `emb`, `v`, `o`, `down` en Q8_0), Q8_0 (8 bits por matriz); escalas f16 por bloque de 32 pesos (4,5 y 8,5 bits por peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (la del modelo original) |
| Formato de pesos | `.mlb` (formato propietario de Krafla) más `tokenizer.mlt`; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-0.6B original, un transformer denso decoder-only de 0,6 mil millones de parámetros. Esta publicación no entrena ni ajusta el modelo: el proceso documentado consiste en ejecutar `tools/convert.py` sobre los safetensors de Qwen/Qwen3-0.6B con Krafla 0.8.0 (commit `0b527a0`, 3 de noviembre de 2026) para producir los archivos cuantizados, y `tools/convert_tokenizer.py` para convertir el `tokenizer.json` a formato `.mlt`. No hay información sobre datos de entrenamiento, número de tokens, composición del corpus ni etapas de RLHF o DPO en la información proporcionada.

La innovación técnica está en el runtime, no en los pesos. Krafla es un motor de inferencia en C11 sin dependencias que compila rutas SIMD específicas según la ISA detectada: SSE2 hasta AVX-512 VNNI en x86-64, y ARMv7 NEON hasta i8mm y SVE en ARM. La cuantización Q4_0 y Q8_0 usa una escala f16 por cada bloque de 32 pesos, lo que equivale a 4,5 y 8,5 bits efectivos por peso respectivamente. La variante mixta mantiene en Q8_0 las matrices de embedding, proyección de valor, proyección de salida y proyección down, lo que reduce la perplejidad de 31,70 a 28,81 a costa de aumentar el tamaño de 320 MiB a 478 MiB.

## Capacidades

- Generación de texto autoregresiva en modo chat, con plantilla ChatML (`--chat chatml`).
- Modo thinking heredado de Qwen3: el ejemplo de la model card muestra la generación de etiquetas think vacías cuando se solicita `/no_think`.
- Razonamiento básico y respuesta a preguntas factuales simples, como el ejemplo del capital de Francia.
- Servicio compatible con la API de OpenAI mediante `ml_server`, expuesto en `http://127.0.0.1:8080/v1`.
- Inferencia exclusiva en CPU, sin requisito de GPU ni de bibliotecas de aceleración propietarias.
- Ejecución multiplataforma: Linux x86-64, AArch64, ARMv7 y Windows x86-64.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Despliegue en entornos sin GPU: el modelo corre en servidores x86-64 con SSE2 o en dispositivos ARMv7 con NEON, lo que permite integrar generación de texto en infraestructura de bajo coste o en hardware embebido donde no hay acelerador disponible.
- Prototipado local en estaciones de trabajo: con 320 MiB para la variante Q4_0, el modelo cabe holgadamente en RAM y permite iterar sobre prompts y plantillas sin aprovisionar instancias con GPU.
- Servicio de chat interno con API compatible con OpenAI: `ml_server` expone un endpoint `/v1` que permite apuntar clientes existentes al runtime local sin cambiar el código de integración.
- Pruebas de regresión de pipelines de inferencia: las tres variantes con perplejidad medida y hashes SHA-256 publicados sirven como referencia reproducible para validar conversiones y comparar precisiones.
- Evaluación de runtimes alternativos: útil para comparar el rendimiento de Krafla frente a llama.cpp en el mismo modelo y hardware, según la documentación de benchmarks del propio proyecto.
- Generación de texto de baja latencia en CPU para tareas acotadas: con 65,6 tok/s de decodificación en la variante Q4_0 sobre 4 hilos, es viable para respuestas cortas en asistentes de documentación o resúmenes breves.
- Educación y experimentación con cuantización: el repositorio documenta los comandos exactos de conversión, lo que facilita reproducir el proceso y estudiar el impacto de Q4_0 frente a Q8_0 en perplejidad.

## Benchmarks y rendimiento

El autor publica perplejidad en wikitext-2 (4 fragmentos de 512 tokens) y velocidad con `ml_bench -n 128` (128 tokens de prompt y 128 decodificados) sobre un Intel Xeon Platinum 8370C a 2,80 GHz con 4 hilos y build `avx2`.

| Archivo | Pesos | Tamano | Perplejidad | Prefill (tok/s) | Decode (tok/s) |
|---|---|---:|---:|---:|---:|
| `Qwen3-0.6B-Q4_0.mlb` | Q4_0 en todas las matrices | 320 MiB | 31,70 | 273 | 65,6 |
| `Qwen3-0.6B-Q4_0-mixed.mlb` | Q4_0 con `emb,v,o,down` en Q8_0 | 478 MiB | 28,81 | 228 | 49,2 |
| `Qwen3-0.6B-Q8_0.mlb` | Q8_0 en todas las matrices | 604 MiB | 27,89 | 185 | 40,4 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La perplejidad solo es comparable entre archivos del mismo modelo, según advierte el autor.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es exclusivamente en CPU. El requisito es RAM: aproximadamente 320 MiB (Q4_0), 478 MiB (Q4_0 mixta) o 604 MiB (Q8_0) para los pesos, más la caché KV cuyo tamaño depende de `--ctx N`.
- GPU recomendadas: ninguna; el runtime no usa GPU.
- CPU compatibles: x86-64 desde SSE2 hasta AVX-512 VNNI; ARMv7 con NEON hasta i8mm y SVE; también Windows x86-64.
- Cabe en cualquier equipo de consumo: un Raspberry Pi de clase ARMv7 o superior, mini-PC x86-64 o portátil convencional son suficientes en términos de memoria.
- Opciones de despliegue: binarios `ml_run` (CLI) y `ml_server` (API compatible con OpenAI) de las releases de Krafla, versión 0.8.0 o posterior. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con estos archivos `.mlb`.
- Latencia y throughput: 273 tok/s de prefill y 65,6 tok/s de decode en Q4_0 con 4 hilos sobre Xeon Platinum 8370C; 185 y 40,4 tok/s respectivamente en Q8_0. Son cifras de referencia del autor y variarán según CPU e ISA disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-isa-lm (esta ficha) | 0,6 B | 40.960 (4.096 por defecto en el runtime) | `.mlb` para Krafla | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-0.6B (original) | 0,6 B | 40.960 | safetensors | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Conversiones GGUF de Qwen3-0.6B para llama.cpp | 0,6 B | 40.960 | GGUF (Q4_0, Q8_0, etc.) | Apache 2.0 | Hugging Face, ecosistema amplio |

La diferencia frente al original y frente a las conversiones GGUF no está en el modelo sino en el runtime: Krafla es un motor propio sin dependencias, mientras que GGUF se ejecuta en llama.cpp y derivados. No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento de esta conversión con las alternativas; la única métrica publicada es la perplejidad en wikitext-2, no comparable entre modelos distintos según el propio autor.

## Limitaciones y advertencias

- El formato `.mlb` es propietario de Krafla: los archivos no se pueden cargar en llama.cpp, vLLM, Ollama, TGI ni transformers sin reconvertir desde el modelo base.
- La model card no documenta sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas; al heredar el comportamiento de Qwen3-0.6B, cabe esperar las limitaciones típicas de un modelo de 0,6 B, pero no hay evaluación publicada que lo respalde.
- La perplejidad en wikitext-2 aumenta de 27,89 (Q8_0) a 31,70 (Q4_0), una degradación medible que conviene tener en cuenta si la tarea es sensible a la precisión.
- El contexto por defecto es de 4.096 posiciones; usar las 40.960 completas requiere pasar `--ctx N` y aumenta proporcionalmente el tamaño de la caché KV y el consumo de RAM.
- El repositorio registra 0 descargas y 0 likes, y fue creado en noviembre de 2026; no hay evidencia de uso en producción ni de validación independiente.
- La licencia Apache 2.0 permite uso comercial, pero se aplica al modelo original; conviene verificar la licencia de los binarios de Krafla por separado, ya que la model card no la detalla.
- Las cifras de velocidad proceden de un único hardware (Xeon Platinum 8370C, 4 hilos, build `avx2`) y no se extrapolan a otras CPU o configuraciones de hilos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonpark0/Qwen3-0.6B-isa-lm
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de Krafla: https://github.com/JonPark0/krafla
- Releases de Krafla: https://github.com/JonPark0/krafla/releases
- Guía de usuario de Krafla: https://github.com/JonPark0/krafla/blob/main/docs/user-guide.md
- Benchmarks y comparación con llama.cpp: https://github.com/JonPark0/krafla/blob/main/docs/benchmarks.md
- Commit de conversión: https://github.com/JonPark0/krafla/commit/0b527a04aebd4234ed3c2197bfbb0248a1628ac7
