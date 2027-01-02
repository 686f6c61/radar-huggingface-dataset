# nabshah/Cascade-3-30B-A3B-GGUF-8.5G

## Resumen

Cascade-3-30B-A3B-GGUF-8.5G es una cuantización GGUF ultraligera del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario nabshah. El original es un modelo MoE de arquitectura híbrida mamba con 36.281.670.592 parámetros totales; esta versión reduce el peso a 8,49 GiB (2,01 bpw), aproximadamente 6,41 GiB menos que el GGUF más pequeño disponible previamente en QuantMark (14,90 GiB).

El paquete está pensado para ejecutarse con llama.cpp estándar sin modificaciones. La model card reporta 352,8 tok/s en H100 con `llama-server` y una fidelidad del 65,61% en el conjunto de evaluación QuantMark de 10 dominios (237.474 tokens), con máximos por dominio del 87,19% en razonamiento y del 85,10% en tareas agénticas.

Su relevancia radica en que permite desplegar un MoE de 30B de clase Nemotron en entornos muy restringidos de memoria, a costa de una pérdida medible de fidelidad frente a cuantizaciones de mayor tamaño. La licencia es "other" (hereda la del modelo base) y los idiomas soportados no están publicados en los metadatos proporcionados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida con componentes mamba (según etiquetas de la model card; detalle de capas no disponible) |
| Parámetros totales | 36.281.670.592 (36,28B) |
| Parámetros activos | No disponible (la denominación A3B sugiere ~3B activos, dato no confirmado en la información disponible) |
| Longitud de contexto | No disponible (el ejemplo usa `-c 8192`) |
| Tipos de cuantización | GGUF 2,01 bpw (matriz imatrix); cuantización nombrada como "8.5G" en el repositorio |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | GGUF (compatible con llama.cpp; un único archivo, 8,49 GiB) |

## Arquitectura y entrenamiento

El modelo original (`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`) es un MoE híbrido con módulos tipo mamba, según las etiquetas declaradas en la model card. Se dispone de 36.281.670.592 parámetros totales y del prefijo "A3B", que sugiere en torno a 3B de parámetros activos por token, aunque esta cifra no se detalla en la información proporcionada.

Los datos de entrenamiento del modelo base —número de tokens, composición del dataset, procesos de RLHF o DPO— no están disponibles en la información suministrada. La única información técnica adicional de esta publicación es el proceso de cuantización: se empleó una matriz imatrix para generar el GGUF de 2,01 bpw y se evaluó con QuantMark en 10 dominios sobre 237.474 tokens, con resultados de fidelidad del 65,61% (full) y 67,23% (fast), KL macro de 0,4214 y 0,3970, y Top-1 del 76,46%.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` y pipeline `text-generation`).
- Razonamiento: 87,19% de fidelidad en el dominio `reasoning` de QuantMark (Top-1 del 89,8%).
- Tareas agénticas y razonamiento multi-paso: 85,10% de fidelidad en el dominio `agentic` (Top-1 del 85,8%).
- Generación de prosa: 76,31% de fidelidad en QuantMark.
- Dominio legal (`canary_legal`): 75,28% de fidelidad.
- Compatible con `endpoints_compatible` y ejecución en llama.cpp estándar (`llama-server`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte explícito de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en máquinas con poca VRAM: el archivo de 8,49 GiB permite cargar el modelo en llama.cpp con `-ngl 99` y `-c 8192` en GPU de 12-16 GB (comprimido) o en RAM, manteniendo funcionamiento offline y sin API externa.
- Razonamiento y resolución de problemas en escritorio: el 87,19% de fidelidad en el dominio `reasoning` lo hace adecuado para análisis de problemas de varios pasos en entornos donde no se pueden desplegar modelos de mayor huella.
- Tareas agénticas con varios pasos: el 85,10% de fidelidad en `agentic` permite usarlo como planificador en bucles cortos de herramientas cuando el presupuesto de cómputo es reducido.
- Redacción de prosa en entornos de productos editoriales: el 76,31% en prosa y el 75,28% en dominios legales son suficientes para prototipos de generación interna con revisión humana posterior.
- Benchmark y estudios de cuantización: al ser un punto extremo (2,01 bpw) sobre 10 dominios y 237.474 tokens, es útil como línea base de investigación para evaluar métodos de cuantización agresiva en modelos MoE.
- Servidor de pruebas de alto throughput: los 352,8 tok/s en H100 con `llama-server` permiten montar un endpoint de evaluación interna con baja latencia incluso con el modelo cuantizado a 8,49 GiB.
- Despliegue en contenedores o Edge con memoria acotada: el tamaño de 8,49 GiB permite empaquetar el modelo en imágenes o entornos donde 14,90 GiB (el GGUF más pequeño previo) no caben.

## Benchmarks y rendimiento

| Modelo | Formato | Tamaño | Macro KL ↓ | Fidelidad ↑ | Top-1 ↑ |
|---|---|---:|---:|---:|---:|
| Cascade-3-30B-A3B-8.5G (esta) | GGUF stock | 8,49 GiB | 0,4214 (full) / 0,3970 (fast) | 65,61% (full) / 67,23% (fast) | 76,46% |
| Cascade-3-30B-A3B-10.5G (mismo autor) | GGUF stock | 10,49 GiB | 0,2859 (full) / 0,2689 (fast) | 75,13% (full) / 76,42% (fast) | 80,74% |
| GGUF más pequeño de netprojects | GGUF stock | 14,90 GiB | 0,1241 | 88,33% | No disponible |

Detalle por dominio (`full_standard`, 237.474 tokens): `reasoning` 87,19% (Top-1 89,8%), `agentic` 85,10% (Top-1 85,8%), `prose` 76,31%, `canary_legal` 75,28%. Throughput: 352,8 tok/s en H100 con `llama-server`.

No se han publicado en la información disponible resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estándar para este modelo ni para el base.

## Requisitos de hardware

- VRAM mínima de inferencia: el archivo pesa 8,49 GiB, por lo que cabe en GPU de 12 GB con margen para el contexto; en GPU de 16 GB (RTX 4080/4090, A4000, RTX A2000 16 GB) la carga es holgada.
- GPU recomendadas: H100 (referencia reportada de 352,8 tok/s), A100 40/80 GB, RTX 4090 y RTX 4080. Cualquier GPU con 12 GB o más puede ejecutarlo a `-ngl 99`.
- Consumer GPU: sí, en tarjetas de 12 GB o superior; en tarjetas de 8 GB se requiere descarga parcial de capas a RAM (offload) o reducir el contexto.
- Opciones de despliegue: llama.cpp / `llama-server` (verificado en la model card); Ollama y TGI son compatibles a nivel de formato GGUF pero no están verificados en la información disponible. vLLM no soporta GGUF de forma nativa generalizada.
- Latencia y throughput estimados: 352,8 tok/s en H100 según la model card; latencia para otras GPU no disponible.
- Comando de ejemplo: `llama-server -hf nabshah/Cascade-3-30B-A3B-GGUF-8.5G -ngl 99 -c 8192 --port 8080`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (fidelidad QuantMark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cascade-3-30B-A3B-8.5G (esta) | 36,28B totales (MoE) | No disponible | 65,61% full / 67,23% fast | other | GGUF en HF |
| Cascade-3-30B-A3B-10.5G | 36,28B totales (MoE) | No disponible | 75,13% full / 76,42% fast | other | GGUF en HF |
| GGUF más pequeño de netprojects | No disponible (mismo base) | No disponible | 88,33% | other | GGUF en HF/QuantMark |
| Nemotron-Labs-Cascade-3-30B-A3B (base) | 36,28B totales (MoE) | No disponible | Referencia sin cuantizar | other | Pesos base en HF |

Comparado con el resto de la familia, esta versión es la opción de menor huella (8,49 GiB) y menor fidelidad (65,61% frente a 75,13% del 10.5G y 88,33% del 14,90 GiB de netprojects). No hay información disponible sobre modelos de 3B densos que compitan directamente con este MoE cuantizado extremo en la misma evaluación.

## Limitaciones y advertencias

- Cuantización agresiva a 2,01 bpw: la fidelidad cae al 65,61% en QuantMark (frente al 88,33% del GGUF de 14,90 GiB). Está indicada para prototipos y entornos de memoria muy restringida, no para cargas de producción críticas sin revisión.
- Degradación esperable en tareas de precisión: prosa (76,31%) y legal (75,28%) quedan por debajo de los dominios de razonamiento y agénticos; en generación larga y dominios especializados puede aparecer deriva de calidad.
- Riesgo de alucinación: no hay datos de evaluación de alucinación publicados; en cuantizaciones de 2 bpw es habitual un aumento de incoherencias, y esta publicación no lo descarta.
- Licencia "other": los términos concretos no están indicados en la información proporcionada; es obligatorio revisar la licencia del modelo base (`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`) antes de uso comercial.
- Idiomas: no disponibles; no se puede confirmar entrenamiento en castellano ni multilingüe.
- Contexto: no disponible; el ejemplo oficial usa 8.192 tokens, por lo que longitudes mayores no están verificadas en esta cuantización.
- Modelo auto-publicado (0 descargas, 0 likes en el momento de la consulta): procede de una cuenta de usuario, no del laboratorio NVIDIA, y no se incluye verificación de seguridad ni pruebas independientes de calidad más allá de QuantMark.
- Soporte de tool calling y agentes: aunque el dominio `agentic` puntúa alto, no hay declaración formal de compatibilidad con el protocolo de herramientas de llama.cpp; debe validarse antes de integrarlo en pipelines.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nabshah/Cascade-3-30B-A3B-GGUF-8.5G
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Cuantización 10.5G del mismo autor: https://huggingface.co/nabshah/Cascade-3-30B-A3B-GGUF-10.5G
- Gráfico Pareto referenciado en la model card: `pareto_cascade3_30b.svg` (en el repositorio)
