# aquaduck/Qwen3.6-35B-A3B-GGUF

## Resumen

`aquaduck/Qwen3.6-35B-A3B-GGUF` es un repositorio de cuantizaciones GGUF en formato Q4_K_M del modelo `qwen/qwen3.6-35b-a3b`, publicado por Aquaduck. No se trata de un modelo nuevo ni de un fine-tune: es un empaquetado reproducible del GGUF generado por Unsloth a partir de los pesos originales de Qwen Team / Alibaba Cloud, acompañado de shards intermedios por capas pensados para carga por etapas o en varios nodos.

El modelo base pertenece a la familia Qwen3.6 y es un modelo de lenguaje causal de aproximadamente 36B de parámetros con 40 capas, GQA con 16 cabezas de query y 2 de key/value, y dimensión oculta de 2048. Su ventana de contexto nativa es de 262.144 tokens, lo que lo sitúa en la categoría de contexto largo para despliegues locales.

Su relevancia práctica reside en que facilita la ejecución local o distribuida del modelo base en entornos con memoria limitada: ofrece un único archivo GGUF de unos 22,66 GB apto para llama.cpp y, de forma opcional, dos shards de aproximadamente 11,08 GB y 11,60 GB que permiten carga escalonada mediante el formato `aqd layer-package-v1`. Los pesos están redistribuidos bajo la licencia del modelo base (`other`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.6-35B-A3B-UD, transformer causal con GQA (16 cabezas Q / 2 KV), 40 capas, dimension oculta 2048 |
| Parametros totales | ~36B segun model card; 17.330.304.320 parametros de pesos completos en metadatos del Hub |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, pero la model card no lo confirma) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en este repo) |
| Idiomas soportados | multilingue, mismos que el modelo base (lista concreta no disponible) |
| Licencia | other (hereda de `qwen/qwen3.6-35b-a3b`) |
| Formato de pesos | GGUF; archivo completo y shards por capas (`*-layers-{start}-{endExclusive}.gguf`) |

## Arquitectura y entrenamiento

El repositorio no entrena ni re-cuantiza nada: los pesos provienen de `qwen/qwen3.6-35b-a3b`, y el GGUF Q4_K_M fue producido por Unsloth en `unsloth/Qwen3.6-35B-A3B-MTP-GGUF` (etiqueta Q4_K_M). Aquaduck se limita a alojar ese archivo y a empaquetarlo en shards de punto medio por capas, sin alterar los pesos más allá del empaquetado.

La arquitectura declarada en la model card del repo es Qwen3.6-35B-A3B-UD: aproximadamente 36B de parámetros, 40 capas, GQA con 16 cabezas de query y 2 de key/value, y dimensión oculta de 2048. El sufijo "UD" remite a la convención de Unsloth, y "A3B" a la nomenclatura de modelos de Qwen con expertos; la model card no detalla la configuración MoE ni confirma número de expertos ni parámetros activos.

No hay datos de entrenamiento disponibles en este repositorio: número de tokens, composición del dataset y métodos de alineación (RLHF, DPO u otros) no se documentan. Tampoco se describe ninguna innovación técnica adicional más allá de la decodificación que el modelo base incorpore por su cuenta (el nombre del GGUF de origen incluye "MTP", pero la model card no explica su significado).

## Capacidades

- Generación de texto y conversación multi-turno, con plantilla de chat del modelo base.
- Dos modos de operación documentados por el modelo base: modo instruct y modo con etiquetas think, según indica la model card.
- Contexto largo de hasta 262.144 tokens nativos, adecuado para documentos extensos y conversaciones prolongadas.
- Capacidad multilingüe heredada del modelo base (idiomas concretos no especificados en este repo).
- Carga por etapas o distribuida en varios nodos mediante los shards por capas (`layers-0-20` y `layers-20-40`), con `maxStages: 2` y frontera de corte en la capa 20.
- Compatibilidad con clientes que soporten GGUF de llama.cpp para el archivo completo; los shards requieren el cliente Aquaduck CLI o Aquaduck Desktop App.
- Tool calling, function calling, razonamiento agéntico y capacidades específicas adicionales (visión, audio) no se mencionan en la model card: no disponible.

## Casos de uso

- Despliegue local en un único equipo: cargar `Qwen3.6-35B-A3B-UD-Q4_K_M.gguf` (~22,66 GB) en llama.cpp para un asistente conversacional con contexto de 262.144 tokens, sin necesidad de infraestructura de servidor.
- Carga escalonada en máquinas con VRAM o RAM limitadas: usar los dos shards (0-20 y 20-40) con el cliente de Aquaduck para cargar capas de forma progresiva y reducir el pico de memoria durante la inicialización.
- Procesamiento de documentos largos: informes, contratos o expedientes de cientos de miles de tokens caben en la ventana nativa, lo que permite resúmenes y extracción de información sin técnicas de chunking agresivas.
- Despliegue multi-nodo o en clúster: los shards de punto medio permiten repartir capas entre dos etapas (`maxStages: 2`), útil en entornos donde un solo nodo no puede sostener el archivo completo.
- Evaluación comparativa de cuantizaciones: el repo sirve como referencia reproducible de un Q4_K_M concreto (procedente de Unsloth) para medir la pérdida de calidad frente a versiones de mayor precisión del modelo base.
- Base para pipelines de generación de texto en producción con clientes compatibles con GGUF: integración relativamente sencilla en herramientas que ya consumen llama.cpp, con la advertencia de usar la plantilla de chat del modelo base para no degradar resultados.
- Prototipado de asistentes conversacionales en modo instruct o modo think: la model card indica que ambos modos están soportados por el modelo base, lo que permite alternar entre respuestas directas y razonamiento explícito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explícitamente que no se han realizado evaluaciones separadas para este GGUF ni para sus shards, y remite a la documentación de `qwen/qwen3.6-35b-a3b`. Tampoco se aportan mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM o RAM estimada para el archivo completo: unos 22,66 GB de pesos en Q4_K_M; en la práctica se necesita margen adicional para la caché KV, que con contexto de 262.144 tokens y GQA (2 cabezas KV por capa) puede crecer de forma significativa según la longitud efectiva de la secuencia.
- Shards: cada uno ocupa aproximadamente 11,08 GB y 11,60 GB, por lo que la carga por etapas reduce el pico de memoria respecto al archivo único.
- GPU profesionales: no hay recomendaciones específicas en la model card; por tamaño, el modelo completo encaja cómodamente en A100 40/80 GB, H100 o GPUs de 48 GB o más.
- GPU de consumo: no disponible como recomendación oficial; un archivo de 22,66 GB excede la VRAM de la mayoría de tarjetas de consumo individuales (incluidas RTX 4090 de 24 GB, donde el margen para caché KV sería mínimo). La carga mixta CPU/GPU mediante llama.cpp es la vía razonable en esos casos.
- Opciones de despliegue: llama.cpp para el archivo completo; Aquaduck CLI o Aquaduck Desktop App para los shards por capas. No se documentan vLLM, TGI, Ollama ni otros runtimes en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion en repo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `aquaduck/Qwen3.6-35B-A3B-GGUF` (este repo) | ~36B (17.330.304.320 en metadatos del Hub) | 262.144 tokens | Q4_K_M + shards por capas | other | Hugging Face, 1.269 descargas |
| `unsloth/Qwen3.6-35B-A3B-MTP-GGUF` | ~36B | 262.144 tokens (segun base) | Q4_K_M (origen del GGUF de este repo) | other | Hugging Face |
| `qwen/qwen3.6-35b-a3b` | ~36B | 262.144 tokens | pesos originales, no GGUF | other | Hugging Face |

Los tres comparten pesos y licencia; la diferencia es el formato (GGUF cuantizado frente a pesos originales) y el empaquetado (shards por capas en el caso de Aquaduck). No se dispone de benchmarks ni datos de payload de los modelos comparables en la información proporcionada, por lo que no es posible comparar rendimiento numéricamente.

## Limitaciones y advertencias

- Sesgos: la model card remite a los sesgos del modelo base (`qwen/qwen3.6-35b-a3b`) sin detallarlos; se heredan íntegramente.
- Alucinación: riesgo no caracterizado en este repositorio; no hay evaluaciones propias del GGUF ni de los shards.
- Cuantización: el Q4_K_M puede degradar la calidad respecto a las versiones de mayor precisión del modelo base, según advierte la propia model card.
- Plantilla de chat: es obligatorio usar la plantilla del modelo base, incluidos los modos thinking e instruct tal como los documenta el repo base; otros formatos "no funcionarán correctamente" según la model card.
- Shards: los archivos `*-layers-*.gguf` no son modelos completos y no funcionan en llama.cpp estándar; requieren el cliente de Aquaduck. Usarlos como modelo independiente está explícitamente fuera de alcance.
- Licencia: `other`, heredada de `qwen/qwen3.6-35b-a3b`. Las condiciones exactas de uso comercial no están detalladas en este repo y deben consultarse en el modelo base.
- Idioma: el carácter multilingüe se hereda del base, pero la lista concreta de idiomas no está publicada en este repositorio.
- Metadatos: existe una discrepancia entre los ~36B declarados en la model card y los 17.330.304.320 parámetros registrados en los metadatos del Hub; conviene verificarlo antes de dimensionar el despliegue.
- Contexto efectivo: aunque la ventana nativa es de 262.144 tokens, la memoria necesaria para la caché KV a esa longitud puede ser prohibitiva en configuraciones de consumo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aquaduck/Qwen3.6-35B-A3B-GGUF
- Modelo base: https://huggingface.co/qwen/qwen3.6-35b-a3b
- GGUF de origen: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-MTP-GGUF
- Autor/hosting: https://huggingface.co/aquaduck
- Cliente Aquaduck (descarga): https://aquaduck.ai/download
- llama.cpp: https://github.com/ggml-org/llama.cpp
