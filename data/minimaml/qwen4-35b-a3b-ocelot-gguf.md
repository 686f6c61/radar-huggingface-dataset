# MinimaML/Qwen4-35B-A3B-OCELOT-GGUF

## Resumen

Qwen4-35B-A3B-OCELOT-GGUF es una cuantización de 4 bits del modelo Qwen4-35B-A3B de Qwen, desarrollada por Minima Machine Learning (MinimaML) para ejecutarse en llama.cpp. Emplea una metodología propia ("OCELOT") que redondea los expertos MoE del modelo y después entrena las partes pequeñas para replicar las probabilidades de salida del modelo original de 16 bits. El resultado es un GGUF estándar que funciona sin parches en llama.cpp, con una divergencia respecto al original medida mediante KL inferior a la de cuantizaciones comparables de Unsloth.

El modelo base es un MoE de tipo Qwen4 con 35B de parámetros totales y 3B activos, lo que permite tasas de generación de entre 93 y 152 tokens por segundo en una RTX 5080. El repo incluye variantes Q4_K_M, IQ4_XS e IQ2_S; la versión Q4_K_M ocupa 23,59 GB en su primera parte y la tabla de n-gramas del MTP (segunda parte) ocupa otros 21,76 GB. Es relevante ahora porque demuestra que una cuantización entrenada puede acercarse al modelo de referencias sin sacrificar velocidad de inferencia, aunque estos ficheros concretos aún no han sido evaluados en los benchmarks de razonamiento principales.

Los metadatos del Hub reportan 56,38B de parámetros en los pesos del repo (frente a los 35B nominales de la denominación del modelo), un tamaño total de 80,3 GB y licencia Apache-2.0. El modelo está orientado a generación de texto conversacional con soporte de razonamiento (modo thinking) y function calling, y su fecha de creación corresponde al 21 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); transformer, datos concretos no disponibles |
| Parámetros totales | 35B (nominales del nombre del modelo); el Hub reporta 56.376.690.560 parámetros en los pesos del repo |
| Parámetros activos | 3B |
| Longitud de contexto | Hasta 16K en las pruebas del autor (configuración de llama-server con `-c 16384`); máximo nativo no disponible |
| Tipos de cuantización | Q4_K_M, IQ4_XS, IQ2_S (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (incluye capa MTP y tabla de n-gramas en 8 bits en la parte 2) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 35B de parámetros totales y 3B activos. La cuantización OCELOT parte de los pesos de 16 bits de Qwen4-35B-A3B y reduce la precisión de los expertos a 4 bits (o 2 bits en la variante IQ2_S), con un proceso posterior de ajuste de las partes pequeñas del modelo (parámetros no expertos) para minimizar la divergencia KL respecto al original. En la variante IQ2_S, MinimaML parte de la cuantización UD-IQ2_S de Unsloth, vuelve a redondear los expertos y reentrena esos componentes. La capa MTP (multi-token prediction) se toma sin cambios del GGUF de Unsloth.

Los datos usados para el redondeo y el ajuste son muestras de github-code-clean, OpenCodeInstruct, OpenCodeReasoning, OpenMathReasoning (NVIDIA, CC BY 4.0), Magicoder-OSS-Instruct, trazas de SWE-smith y SWE-Gym, UltraChat 200k (MIT), Glaive function calling v2, NuminaMath-CoT (Apache-2.0) y respuestas generadas por el propio Qwen4-35B-A3B a prompts de estos conjuntos. Se eliminaron las muestras solapadas con benchmarks habituales. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en modo thinking, con límite de 60.000 tokens en las evaluaciones del autor.
- Razonamiento matemático y científico evaluado en AIME y GPQA.
- Generación y resolución de código, evaluada en LiveCodeBench, con soporte de function calling confirmado por el uso de Glaive function calling v2 en el entrenamiento.
- Ejecución de agentes de código y resolución de issues de repositorio gracias a su entrenamiento/trazas de SWE-Gym y SWE-smith.
- Decodificación especulativa mediante capa MTP (multi-token prediction) y tabla de n-gramas en 8 bits.
- Compatibilidad con endpoints (`endpoints_compatible`) y con llama.cpp estándar.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente de código en local: despliegue en una RTX 5080 16 GB con `-ncmoe 24` para mantener parte de los expertos en RAM; útil para autocompletado y generación de código sin enviar prompts a la nube.
- Resolución de bugs en repositorios: el entrenamiento con trazas de SWE-Gym y SWE-smith y el modo thinking lo hacen adecuado para tareas multi-paso de edición de código.
- Atención al cliente multilingüe en el borde: inferencia en 4 bits con velocidad de escritura de ~93 tok/s en GPU de consumo permite servir chat multi-turno con 16K de contexto.
- Copiloto de razonamiento matemático: los resultados en AIME (91,1 en la versión Q4_K_M) lo sitúan como candidato para tutoría técnica o verificación de problemas.
- Integración en pipelines de CI/CD como generador de revisiones de código: es compatible con llama-server y con endpoints, y su formato GGUF estándar evita dependencias propietarias.
- Entornos con VRAM limitada: la variante IQ2_S (14,02 GB) permite ejecutar el modelo en GPUs de 16 GB o incluso 12 GB con expertos en RAM, a costa de una mayor divergencia KL (0,0617).
- Procesado por lotes de código y texto con decodificación especulativa MTP: la velocidad de lectura de hasta 696 tok/s en Q4_K_M lo hace viable para resúmenes y clasificaciones de documentos largos.

## Benchmarks y rendimiento

| Modelo | AIME | GPQA | LiveCodeBench | Media |
|---|---|---|---|---|
| Original, 16 bits | 93,1 | 83,8 | 64,1 | 80,3 |
| MinimaML Q4_K_M | 91,1 | 85,2 | 62,3 | 79,5 |
| Unsloth UD-Q4_K_M | 90,8 | 86,5 | 64,1 | 80,5 |

| Fichero | Tamaño (parte 1) | KL | Velocidad escritura | Velocidad lectura |
|---|---|---|---|---|
| MinimaML Q4_K_M | 23,59 GB | 0,0367 | 93,1 tok/s [91,9–93,6] | 696 tok/s [656–701] |
| Unsloth UD-Q4_K_M | 23,66 GB | 0,0403 | 94,5 tok/s [93,3–95,3] | 671 tok/s [631–680] |
| MinimaML IQ4_XS | 20,98 GB | 0,0184 | 100,8 tok/s [100,6–101,4] | No disponible |
| Unsloth UD-IQ4_XS | 20,52 GB | 0,0236 | 103,0 tok/s [101,5–104,6] | No disponible |
| MinimaML IQ2_S | 14,02 GB | 0,0617 | 152,0 tok/s [149,7–152,3] | No disponible |
| Unsloth UD-IQ2_S | 14,02 GB | 0,0673 | 149,0 tok/s [146,8–150,9] | No disponible |

Notas del autor:

- KL en la primera tabla: 45 ventanas de 8.192 tokens de respuestas generadas por el modelo de 16 bits con thinking activado (código, matemáticas y texto general por igual), texto no usado en entrenamiento.
- KL en la tabla de versiones pequeñas: otras 24 ventanas de 4.000 a 16.000 tokens, por lo que no es comparable con la primera tabla.
- Q4_K_M es un 8,8% más cercano al 16-bit que UD-Q4_K_M (intervalo del 95%: 5,2% a 12,7%); IQ4_XS es un 22% más cercano que UD-IQ4_XS; IQ2_S, un 8% más cercano que UD-IQ2_S.
- Las versiones IQ4_XS e IQ2_S no se han pasado por los benchmarks de AIME/GPQA/LiveCodeBench.
- Velocidades medidas en RTX 5080 16 GB, llama.cpp b13171, MTP activado, 24 capas de expertos en RAM y 16K de contexto, mediana de 4 ejecuciones intercaladas. Para IQ4_XS se usó `-ncmoe 20` y para IQ2_S `-ncmoe 10`.

## Requisitos de hardware

- VRAM estimada: la variante Q4_K_M ocupa 23,59 GB solo en la parte 1, pero con `-ncmoe 24` parte de los expertos residen en RAM y es ejecutable en una GPU de 16 GB (RTX 5080). IQ4_XS (20,98 GB) y IQ2_S (14,02 GB) son progresivamente más ligeros; IQ2_S cabe íntegro en GPUs de 16 GB.
- GPU recomendadas: RTX 5080 16 GB (configuración medida por el autor); para Q4_K_M sin offload de expertos se requiere una GPU de 24 GB o más (RTX 4090/5090). En servidores, A100/H100 de 40–80 GB permiten ejecutar el modelo completo en VRAM con mayor throughput. La información no ofrece datos específicos para A100/H100.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de `--jinja` y de la decodificación especulativa MTP (`--spec-type draft-mtp --spec-draft-n-max 2`). También compatible con endpoints (`endpoints_compatible`). vLLM, Ollama y TGI no aparecen mencionados en la información disponible.
- Latencia y throughput: en Q4_K_M, 93,1 tok/s de escritura y 696 tok/s de lectura en RTX 5080 con 16K de contexto; IQ4_XS, 100,8 tok/s de escritura; IQ2_S, 152,0 tok/s de escritura.
- Tamaño del repo: 80,3 GB totales (incluye todas las variantes y ambas partes de cada una).

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | KL vs 16-bit | Benchmark (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MinimaML Qwen4-35B-A3B-OCELOT Q4_K_M | 35B totales / 3B activos | Q4_K_M | 0,0367 | 79,5 | Apache-2.0 | Hugging Face (repo MinimaML) |
| Unsloth UD-Q4_K_M | 35B totales / 3B activos | Q4_K_M | 0,0403 | 80,5 | Apache-2.0 | Hugging Face (unsloth/Qwen4-35B-A3B-GGUF) |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | 16 bits (BF16) | Referencia | 80,3 | Apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| MinimaML Qwen4-35B-A3B-OCELOT IQ4_XS | 35B totales / 3B activos | IQ4_XS | 0,0184 | No disponible | Apache-2.0 | Hugging Face (repo MinimaML) |
| MinimaML Qwen4-35B-A3B-OCELOT IQ2_S | 35B totales / 3B activos | IQ2_S | 0,0617 | No disponible | Apache-2.0 | Hugging Face (repo MinimaML) |

Todos los modelos comparados tienen el mismo tamaño nominal (35B/3B activos) y la misma licencia Apache-2.0. La ventaja de MinimaML es una menor divergencia KL respecto al original; la de Unsloth, la disponibilidad de las cuantizaciones dinámicas UD y de la capa MTP reutilizada aquí.

## Limitaciones y advertencias

- Las variantes IQ4_XS e IQ2_S no han pasado los benchmarks AIME, GPQA y LiveCodeBench, así que una menor KL no garantiza todavía respuestas más correctas.
- Las dos tablas de KL usan textos distintos y no son comparables entre sí.
- Las velocidades publicadas corresponden a una única GPU (RTX 5080) y a una configuración concreta de llama.cpp; variarán con otras GPUs y versión de llama.cpp.
- El repositorio ocupa 80,3 GB e incluye múltiples variantes y una segunda parte de 21,76 GB (tabla de n-gramas del MTP) que debe descargarse con el nombre correspondiente a la parte 1; la descarga parcial deja el modelo inservible.
- Los metadatos del Hub reportan 56,4B de parámetros en los pesos, en discrepancia con los 35B nominales; conviene verificar la arquitectura y la memoria necesaria antes de desplegar.
- El límite de contexto probado es de 16K tokens; se desconoce el máximo nativo y el comportamiento más allá de ese límite.
- Los idiomas soportados no están documentados, por lo que no se puede garantizar el rendimiento multilingüe.
- No hay información sobre sesgos, tasas de alucinación ni evaluaciones de seguridad; el modelo base es de 16 bits y no se ha auditado en la cuantización.
- Licencia Apache-2.0 permite uso comercial, pero la cuantización modifica el modelo base y el autor no ofrece garantías; se recomienda redactar la atribución correspondiente a Qwen y MinimaML.
- La capa MTP procede de la cuantización de Unsloth y su funcionamiento está sujeto a la implementación de llama.cpp (versión b13171 en las pruebas).

## Enlaces

- Repo principal (GGUF MinimaML): https://huggingface.co/MinimaML/Qwen4-35B-A3B-OCELOT-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Cuantizaciones de Unsloth usadas como referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Sitio de Minima Machine Learning: https://minimaml.com
- Contacto: contact@minimaml.com
