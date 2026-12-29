# 7m8ly/Nemotron-3-Nano-30B-A3B-256Aligned-16GB-GGUF

## Resumen

Nemotron-3-Nano-30B-A3B-256Aligned-16GB-GGUF es una cuantizacion GGUF del modelo NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 de NVIDIA, publicada por el usuario 7m8ly. Se trata de un modelo MoE hibrido Mamba-2 + atención con 128 expertos y aproximadamente 3,5 mil millones de parametros activos sobre un total de en torno a 30-36 mil millones, pensado para ejecutarse en portatiles de 16 GB de RAM con llama.cpp, LM Studio u Ollama. El problema que aborda esta version concreta es que las cuantizaciones 2-bit y 3-bit estandar de llama.cpp no podian reducir el modelo por debajo de unos 16,85 GiB porque las dimensiones internas (embedding 2688, expert FFN 1856, shared FFN 3712) no eran multiplos de 256, provocando que el 96 % de los parametros cayera en el fallback IQ4_NL de 4,5 bits.

La solucion del autor es un relleno de ceros (padding) matematicamente exacto sobre los bloques Q8_0 para alinear todas las dimensiones a multiplos de 256, junto con un reescalado exacto de RMSNorm (factor sqrt(2688/2816) ≈ 0,977) que preserva las activaciones antes de cuantizar. Con ello logra variantes entre 8,50 y 11,79 GiB con cero fallbacks a IQ4_NL, acompanadas de una importance matrix multilingue (arabe, ingles, codigo y matematicas) y un script abierto MIT para replicar el proceso.

La relevancia es practica: permite desplegar un modelo MoE de escala 30B con 128 expertos en hardware de consumo de 16 GB sin forkear llama.cpp, manteniendo compatibilidad con el ecosistema upstream. El repo fue creado el 26 de diciembre de 2026 y acumula cerca de 5000 descargas y 3 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + atencion, MoE con 128 expertos (transformer/MoE/SSM hibrido) |
| Parametros totales | 36.281.670.592 segun metadatos del Hub (modelo base etiquetado como 30B; metrica interna de ~30,3B de parametros de expertos) |
| Parametros activos | ~3,5B activos (indicado en la model card) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF: Dynamic-IQ1_M (avg 2,01 bpw), Dynamic-IQ2_XXS (2,31 bpw), IQ2_XS (2,53 bpw), Dynamic-IQ2_M (2,79 bpw); mezcla por tensor con Q2_K, IQ2_XXS/XS/S, IQ3_XXS, Q4_K, Q6_K; imatrix multilingue |
| Idiomas soportados | Ingles (en) y arabe (ar) |
| Licencia | No disponible (la model card del cuantizador no la especifica; el script `gguf_align256.py` se declara MIT, pero la licencia del modelo base NVIDIA no aparece en los datos) |
| Formato de pesos | GGUF (safetensors en el modelo base BF16) |
| Tamano de archivos | 8,50 GiB / 9,78 GiB / 10,68 GiB / 11,79 GiB segun variante |
| Libreria | gguf / llama.cpp |

## Arquitectura y entrenamiento

El modelo base NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 combina capas Mamba-2 con atencion y un bloque MoE de 128 expertos; segun los datos de la model card, las dimensiones clave son `embedding_length = 2688`, `expert_feed_forward_length = 1856` y `expert_shared_feed_forward_length = 3712`, y el modelo cuenta con 52 capas con `attn_norm`. Aproximadamente el 96 % de los parametros (unos 30,306B) corresponden a las matrices de los 128 expertos. No se proporcionan detalles sobre el corpus de entrenamiento del modelo base, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion suministrada.

La innovacion tecnica de esta publicacion no esta en el entrenamiento, sino en el proceso de cuantizacion. El autor aplica un relleno de ceros directamente sobre los bytes de los bloques Q8_0 (sin descompresion), pasando `embedding_length` de 2688 a 2816, `expert_feed_forward_length` de 1856 a 2048 y `expert_shared_feed_forward_length` de 3712 a 3840, todas ellas multiplos exactos de 256. Como el relleno altera la dimension `d` de la formula de RMSNorm, se reescala cada `attn_norm.weight` y `output_norm.weight` por `sqrt(2688/2816) ≈ 0,9770084209`, de modo que las activaciones resultan matematicamente identicas antes de cuantizar. La cuantizacion final se calibra con una importance matrix propia (PPL de 6,5474 ± 0,2629 sobre el modelo Q8_0 alineado) construida con un conjunto balanceado de arabe, ingles, codigo Python/C++ y matematicas, y las variantes Dynamic se generan con el optimizador por tensor Pareto-Optimal de llama.cpp (`--target-size`) protegiendo con Q6_K las capas `attn_q`, `attn_k`, `attn_v`, `attn_output` y `output.weight`, con Q4_K `token_embd`, `ssm_in`, `ssm_out` y las capas compartidas del FFN, y con Q2_K el primer octavo de `ffn_down_exps`.

## Capacidades

- Generacion de texto conversacional en ingles y arabe.
- Razonamiento y matematicas: la imatrix se calibro con datos de matematicas, lo que sugiere soporte en esa area, aunque no se publican benchmarks especificos.
- Generacion y comprension de codigo, respaldada por la calibracion con codigo Python/C++.
- Soporte multilingue limitado a en y ar segun los metadatos.
- Ejecucion local mediante llama.cpp, LM Studio y Ollama, con compatibilidad con endpoints estandar.
- Capacidad de ejecucion en hardware de consumo con 16 GB de RAM o GPU unica de 16 GB gracias al diseno de pesos mixto.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistentes conversacionales locales en ingles o arabe: el modelo puede ejecutarse integramente en un portatil de 16 GB mediante llama.cpp o LM Studio, sin depender de la nube, adecuado para prototipos de atencion al cliente en entornos con requisitos de privacidad.
- Generacion de codigo asistida en el editor: con las variantes de 10,68 o 11,79 GiB es posible integrarlo en flujos de autocompletado o revision de codigo Python/C++ en maquinas de desarrollo con 16 GB de RAM.
- Investigacion sobre cuantizacion MoE: el repositorio incluye la imatrix multilingue y el script `gguf_align256.py` bajo licencia MIT, lo que permite reproducir el alineado 256 y generar nuevas cuantizaciones (IQ2_XXS, Q2_K_S, IQ3_XXS) para estudiar el efecto del padding en la perplejidad.
- Despliegue en portatiles Windows de 16 GB: la variante Dynamic-IQ2_XXS (9,78 GiB) deja en torno a 6,2 GB de margen para el sistema operativo y el resto de aplicaciones, util para demos en ferias o entornos de campo sin GPU dedicada.
- Servicio de traduccion o asistencia bilingue arabe-ingles: la calibracion con datos en ambos idiomas permite obtener calidad razonable en tareas de parafraseo o resumen en esas dos lenguas, aunque la evaluacion cuantitativa no esta documentada.
- Evaluacion comparativa de cuantizaciones en entornos academicos: las cuatro variantes con distintos BPW (de 2,01 a 2,79) permiten medir el compromiso entre tamano y calidad en un mismo modelo de referencia.
- Inferencia en GPU de 16 GB (por ejemplo, una T4 o una GPU consumer con 16 GB): las variantes caben en VRAM con cuantizaciones mixtas y permiten servir peticiones concurrentes con llama.cpp u Ollama en laboratorios con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una metrica interna de perplejidad del modelo Q8_0 alineado antes de cuantizar: PPL = 6,5474 ± 0,2629 con la imatrix multilingue. No se reportan cifras de MMLU, HumanEval, GSM8K ni comparaciones con modelos equivalentes.

## Requisitos de hardware

- VRAM o RAM estimada para inferencia: 9,13 GB con Dynamic-IQ1_M, 10,50 GB con Dynamic-IQ2_XXS, 11,47 GB con IQ2_XS y 12,66 GB con Dynamic-IQ2_M; hay que anadir memoria para el contexto y el runtime.
- Objetivo principal: portatiles con 16 GB de RAM, con margen de unos 3,4 a 6,9 GB segun la variante.
- GPUs recomendadas: T4 de 16 GB (la variante IQ2_XS se describe como la mas rapida en T4), GPUs consumer de 16 GB, y en principio cualquier GPU con 16 GB o mas de VRAM; no se mencionan A100 ni H100 porque el objetivo es hardware de consumo.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB con las variantes compactas; en tarjetas de 12 GB solo con Dynamic-IQ1_M y presupuesto de contexto reducido.
- Opciones de despliegue: llama.cpp upstream, LM Studio y Ollama; el autor subraya que el alineado 256 es nativo y no requiere forks.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo / cuantizacion | Parametros | Contexto | Rendimiento | Licencia | Tamano en disco |
|---|---|---|---|---|---|
| 256Aligned-Dynamic-IQ1_M | 30B aprox. (3,5B activos) | No disponible | 2,01 bpw, sin fallback IQ4_NL | No disponible | 8,50 GiB |
| 256Aligned-Dynamic-IQ2_XXS | 30B aprox. (3,5B activos) | No disponible | 2,31 bpw, sin fallback IQ4_NL | No disponible | 9,78 GiB |
| 256Aligned-IQ2_XS | 30B aprox. (3,5B activos) | No disponible | 2,53 bpw, sin fallback IQ4_NL | No disponible | 10,68 GiB |
| 256Aligned-Dynamic-IQ2_M | 30B aprox. (3,5B activos) | No disponible | 2,79 bpw, 11,07B a 3 bits | No disponible | 11,79 GiB |
| Cuantizaciones IQ2_XXS / IQ2_XS / Q2_K sin alinear | 30B aprox. (3,5B activos) | No disponible | 30,3B parametros en fallback IQ4_NL | No disponible | 16,77–16,87 GiB |

La comparativa se limita a las variantes publicadas y a las cuantizaciones estandar de la misma familia, porque no hay datos de modelos externos equivalentes en la informacion suministrada.

## Limitaciones y advertencias

- Licencia no disponible: debe verificarse la licencia del modelo base NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 antes de cualquier uso comercial, ya que el cuantizador no la declara y el script auxiliar se libera bajo MIT por separado.
- La cuantizacion a 1 y 2 bits implica perdida sustancial de calidad; aunque el alineado evita el fallback IQ4_NL, las variantes de 2,01 bpw y 2,31 bpw degradaran tareas sensibles como razonamiento matematico o generacion de codigo complejo.
- El idioma soportado se limita a ingles y arabe segun los metadatos; el rendimiento en castellano no esta documentado y no deberia asumirse.
- No hay benchmarks publicados, por lo que no puede cuantificarse la perdida real de precision frente al modelo BF16 original.
- El relleno de dimensiones cambia la forma de los tensores respecto al modelo original, lo que puede afectar a herramientas que esperen las dimensiones canonicas (2688/1856/3712) o que reutilicen adaptadores entrenados para el BF16.
- Riesgo de alucinacion y sesgos no evaluados: no se aporta informacion sobre sesgos conocidos ni metricas de fidelidad.
- Uso en produccion: no se han publicado estimaciones de latencia ni throughput; conviene medir el rendimiento en el hardware objetivo antes de desplegar.
- El repositorio es de terceros (autor 7m8ly), no de NVIDIA; la trazabilidad respecto al modelo original depende de los metadatos `base_model` declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/7m8ly/Nemotron-3-Nano-30B-A3B-256Aligned-16GB-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
