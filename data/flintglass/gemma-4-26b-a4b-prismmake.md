# flintglass/Gemma-4-26B-A4B-PrismMake

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismMake` es un adaptador LoRA (PEFT) publicado por flintglass que especializa el modelo base `google/gemma-4-26b-a4b-it` en la generación y depuración de ficheros GNU Make 4.3. El modelo base es un Mixture-of-Experts (MoE) de 26.000 millones de parámetros totales con 4.000 millones activos por token, según se desprende de la nomenclatura del repositorio. El adaptador se entrena exclusivamente sobre el corpus sintético `flintglass/PrismMake-Hard-Corpus`, verificado ejecutando cada Makefile generado con GNU Make 4.3 real en espacios de trabajo aislados.

La relevancia de esta ficha radica en su enfoque de evaluación *execution-verified*: no se mide la similitud textual con una referencia, sino el resultado de ejecutar el Makefile producido contra fixtures visibles y ocultos adversariales (reglas de patrón, variables automáticas `$@`/`$<`/`$^`, prerequisitos order-only `|`, objetivos `.PHONY`, `.ONESHELL`, VPATH, variables específicas de objetivo y limpieza con `clean`). Según la model card, el adaptador mejora el Pass@1 global del 79,00 % al 87,00 % manteniendo una reducción del 66,4 % en tokens de salida medio (de 983,1 a 330,0).

Todo el artefacto se distribuye bajo licencia Apache-2.0 y con formato PEFT/safetensors; existe además una conversión cuantizada Q4_K_M en GGUF (15,64 GB) para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (hereda la del base `google/gemma-4-26b-a4b-it`); adaptador LoRA PEFT sobre capas del modelo base |
| Parametros totales | 26B en el modelo base; el adaptador LoRA no declara su número de parámetros en la información disponible |
| Parametros activos | 4B (según la nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Se ofrece una conversión Q4_K_M en GGUF (15,64 GB); el propio adaptador PEFT se distribuye en safetensors sin cuantizar |
| Idiomas soportados | no disponible (etiqueta de idiomas vacía en el repositorio) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); GGUF Q4_K_M en el repositorio `flintglass/Gemma-4-26B-A4B-PrismMake-GGUF` |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-4-26b-a4b-it`, un modelo MoE con 26.000 millones de parámetros totales y 4.000 millones activos por token. La especialización se realiza mediante PEFT/LoRA, es decir, aprendizaje de baja dimensión sobre los pesos congelados del base. No se especifican en la información disponible el rango del LoRA, los módulos objetivo (atención, MLP, instrucción) ni el número de pasos o épocas completos más allá del dato de selección de checkpoint (`best_epoch=2`, selección estricta sobre `validation`).

El corpus de entrenamiento, `flintglass/PrismMake-Hard-Corpus`, es enteramente sintético y generado con profesores Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`). Cada ejemplo se verifica ejecutando el Makefile propuesto con GNU Make 4.3 en un espacio de trabajo aislado, contra fixtures visibles y ocultos, lo que introduce una señal de recompensa binaria ligada a la ejecución real (no a coincidencia de texto). La cobertura de los fixtures abarca reglas de patrón, variables automáticas, prerequisitos order-only, objetivos `.PHONY`, reconstrucciones incrementales, `.ONESHELL`, VPATH con ficheros stamp, sobrescritura de variables con `?=`, variables específicas de objetivo y limpieza con `clean`. No se reporta el número de tokens de entrenamiento ni si se aplicó RLHF o DPO en esta fase.

## Capacidades

- Generación y reparación de ficheros GNU Make (versión 4.3) válidos y ejecutables.
- Manejo de construcciones avanzadas: reglas de patrón, variables automáticas `$@`, `$<`, `$^`, prerequisitos order-only `|`, objetivos `.PHONY`, `.ONESHELL`.
- Construcciones incrementales y comprobación de frescura (*up-to-date*) mediante timestamps y ficheros stamp.
- Construcciones multi-directorio con VPATH y sobrescritura de variables (`?=`), incluidas variables específicas de objetivo.
- Verificación de higiene de `clean` y de reglas de construcción reproducibles.
- Integración con pipelines de CI/CD y tareas de DevOps (etiquetas del repositorio: `ci-cd`, `linux`, `build-systems`).
- Hereda las capacidades generales del base (razonamiento, código, tool calling), aunque no se documentan explícitamente en la información disponible.
- No se documenta soporte multimodal, audio, ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- **Mantenimiento de Makefiles heredados**: dado un Makefile existente con errores de sintaxis o de dependencias, el adaptador puede proponer una versión corregida y ejecutable, y el propio flujo de trabajo puede validarla con GNU Make 4.3 antes de fusionarla en el repositorio.
- **Migración de scripts de build a GNU Make**: en proyectos con scripts ad-hoc (Bash, Nix, Make de BSD), el modelo puede generar un Makefile equivalente con reglas de patrón y VPATH adecuadas, apoyándose en la verificación ejecutada de la que procede el entrenamiento.
- **Integración en CI/CD**: como etapa generadora, el modelo puede producir o actualizar Makefiles en un pipeline (por ejemplo, al añadir un nuevo subdirectorio o target) manteniendo `clean` y comprobaciones de frescura correctas, que el propio CI valida con `make -n`/`make` en un entorno limpio.
- **Generación de reglas de construcción a partir de una descripción**: para librerías C/C++ con varios subdirectorios, el modelo produce Makefiles con soberescritura de variables (`?=`) y variables específicas de objetivo para compilar con distintos flags por target.
- **Auditoría de higiene de builds**: dado un Makefile, el modelo genera una lista de problemas (targets que no se marcan `.PHONY`, prerequisitos faltantes, `clean` incompleto), gracias a la verificación visible/hidden sobre la que se entrenó.
- **Asistente en IDE para desarrolladores de sistemas**: autocompletar o revisar fragmentos de Makefile con feedback rápido, aprovechando que el modelo base está especializado en un dominio muy acotado y emite salidas cortas (media de 330 tokens) después del ajuste.
- **Evaluación comparativa interna**: como referencia ejecutable en bancos de pruebas propios de GNUMake, el modelo es una línea base útil dado que su métrica de Pass@1 se define sobre entornos ejecutables y no sobre solapamiento de texto.

## Benchmarks y rendimiento

Los datos provienen de la model card y corresponden a una evaluación `hard_test` de 500 casos ejecutados con GNU Make 4.3 sobre espacios de trabajo visibles y ocultos.

| Modelo | All-Make Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| **flintglass/Gemma-4-26B-A4B-PrismMake** | **87,00 %** | 99,4 % | 89,0 % | 87,0 % | 330,0 |
| DeepSeek-V3.2 | 86,00 % | 99,2 % | 90,0 % | 86,0 % | 397,0 |
| Qwen3.8-27B | 81,40 % | 98,8 % | 84,6 % | 81,4 % | 367,6 |
| Gemma-4-31B-IT | 81,00 % | 100,0 % | 84,4 % | 81,0 % | 386,1 |
| GPT-OSS-120B | 81,00 % | 99,2 % | 84,8 % | 81,0 % | 673,0 |
| Qwen3.6-35B-A3B | 79,40 % | 98,8 % | 83,2 % | 79,4 % | 485,1 |
| Identical Base (google/gemma-4-26b-a4b-it) | 79,00 % | 99,8 % | 82,8 % | 79,0 % | 983,1 |

Notas interpretativas de la tabla: la mejora del adaptador respecto del base idéntico es de +8,00 puntos porcentuales en All-Make Pass@1 y una reducción del 66,4 % en tokens medios de salida. El modelo adopta un perfil de salida más corto que todos los comparativos salvo Qwen3.8-27B en términos absolutos, pero queda por encima en Pass@1. La métrica *Hygiene* corresponde a la proporción de Makefiles que superan las comprobaciones de higiene documentadas (objetivos `.PHONY` y reglas de `clean`, entre otras).

## Requisitos de hardware

- **Adaptador PEFT**: unos 0,2 GB en disco según el tamaño del repositorio; al cargarse requiere el modelo base `google/gemma-4-26b-a4b-it` completo (pesos originales del base no incluidos en el repositorio del adaptador, salvo la conversión GGUF Q4_K_M publicada aparte).
- **Modelo base cuantizado en Q4_K_M (15,64 GB)**: aproximadamente 15,64 GB de VRAM para pesos, más overhead de contexto KV; compatible con GPUs de 24 GB (RTX 3090, RTX 4090) con margen reducido para contexto largo.
- **Modelo base en BF16**: entorno de 52 GB de VRAM adicionales para pesos, lo que exige A100 80 GB, H100 80 GB o configuraciones multi-GPU. No hay datos oficiales de VRAM recomendada en la información disponible.
- **Modelo base MoE con 4B activos**: el coste de cómputo por token es comparable al de un modelo denso de ~4B, lo que permite throughput alto en GPUs pequeñas una vez cargados los pesos.
- **Opciones de despliegue**: llama.cpp y Ollama (vía GGUF Q4_K_M) y servidores PEFT/Transformers con carga de LoRA (vLLM o TGI con soporte de adaptadores PEFT); no se указан en la ficha qué servidor aplica). No se documenta latencia ni throughput medidos.
- **Capacidad en consumer GPU**: sí es viable en GPUs de 24 GB con Q4_K_M; en 16 GB (RTX 4080, RTX 4060 Ti 16 GB) queda muy justo y requeriría cuantización adicional o descarga parcial a memoria de sistema. No hay datos oficiales para confirmar.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Pass@1 (All-Make) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Gemma-4-26B-A4B-PrismMake** (este) | 26B totales / 4B activos (base MoE) | no disponible | 87,00 % | Apache-2.0 | HF + GGUF Q4_K_M |
| Gemma-4-31B-IT | 31B (base) | no disponible | 81,00 % | Apache-2.0 (según base) | HF |
| Qwen3.8-27B | 27B (base) | no disponible | 81,40 % | no disponible | HF |
| Qwen3.6-35B-A3B | 35B totales / 3B activos (MoE) | no disponible | 79,40 % | no disponible | HF |
| GPT-OSS-120B | 120B | no disponible | 81,00 % | no disponible | HF |
| DeepSeek-V3.2 | no disponible (modelo de gran tamaño) | no disponible | 86,00 % | no disponible | HF |

La comparativa es estrictamente de rendimiento en el banco de Make: el adaptador PrismMake supera a sus modelos comparables en Pass@1 y reduce tokens de salida, aunque queda por detrás de DeepSeek-V3.2 en que este último emite menos tokens (397 frente a 330), es decir, PrismMake sigue siendo el más breve de la tabla. Las columnas de contexto y licencia de los comparativos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- **Dominio muy restringido**: el adaptador solo está ajustado para GNU Make 4.3 en entornos Linux; su comportamiento fuera de ese dominio (otros sistemas de construcción, otras versiones de Make o BSD Make) no está evaluado.
- **Corpus sintético**: los datos de entrenamiento son generados automáticamente con profesores LLM y verificados con GNU Make 4.3; los benchmarks se calculan sobre entornos locales con fixtures sintéticos, sin descargas de red ni registros remotos, por lo que la transferencia a proyectos reales con Makefiles muy específicos no está demostrada.
- **Pass@1 no perfecto**: el 87,00 % indica que un 13 % de casos falla en el test duro; en producción debe combinarse con ejecución en CI (por ejemplo, un pipeline que valide el Makefile generado antes de fusionarlo).
- **Higiene del 99,4 %**: aún queda un 0,6 % de salidas que no superan las comprobaciones de higiene documentadas; conviene revisar manualmente `.PHONY` y `clean` en casos críticos.
- **Sesgos heredados del base**: al ser un adaptador sobre `google/gemma-4-26b-a4b-it`, cualquier sesgo lingüístico o cultural del modelo base persiste en los prompts fuera del dominio Make.
- **Riesgo de alucinación**: igual que cualquier LLM, puede inventar targets, dependencias o variables inexistentes; la naturaleza ejecutable del Makefile permite detectar la mayoría, pero un Makefile ejecutable puede ser semánticamente incorrecto (por ejemplo, obviar una dependencia real).
- **Idiomas**: no se declara ningún idioma soportado; aunque el base es multilingüe, la especialización se documenta en inglés y en el contexto de GNU Make.
- **Licencia**: Apache-2.0 tanto del adaptador como del base; aun así, es recomendable verificar la licencia efectiva de los profesores usados para generar el corpus (`openai/gpt-oss-120b` y `google/gemma-4-26b-a4b-it`) si el uso es sensible.
- **Repositorio con 0 descargas y 0 likes**: la publicación es reciente (creada el 2027-01-01) y no hay validación comunitaria; los resultados proceden de la model card del propio autor.
- **No disponible**: número de parámetros del adaptador, rango del LoRA, módulos objetivo, longitud de contexto, requisitos de hardware oficiales y métricas de latencia/throughput.

## Enlaces

- Repositorio principal del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismMake
- Conversión GGUF Q4_K_M: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismMake-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismMake-Hard-Corpus
