# aidevgen/Lime-Qwen4-35B-A3B-GGUF

## Resumen

Lime-Qwen4-35B-A3B-GGUF es una variante intermedia de investigación publicada por aidevgen sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parámetros totales con 3.000 millones activos. La variante cuantiza los tensores densos con la receta de Mango (413 tensores siempre leídos en Q4_K, con el grupo de hiperconexión en Q5_K) y baja además los expertos enrutados a Q3_K en todas las capas MoE, explorando hasta dónde se puede comprimir el modelo sin degradar la calidad.

El propio autor indica explícitamente que esta variante no superó su control de calidad interno y no está recomendada para producción. Los resultados de evaluación arrojan un KLD medio de 0,1516 ± 0,0064 frente al archivo original, un same-top-token del 84,98 % ± 0,71 % y un ratio de perplejidad de 1,0147 ± 0,0149, valores que incumplen tanto el umbral estricto (KL ≤ 0,024, same-top ≥ 93 %) como el presupuesto más laxo (~0,10) aprobado para variantes con pérdida. Se mantiene pública únicamente por transparencia investigadora, como evidencia de por qué las variantes publicadas del autor se detienen un nivel k-quant antes en los expertos (Cherry).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura GGUF `qwen4exp`) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | GGUF k-quant: tensores densos Q4_K, grupo de hiperconexion Q5_K, expertos enrutados Q3_K, tabla de embeddings n-grama IQ4_NL |
| Idiomas soportados | Ingles (segun metadatos del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en dos partes (`-00001-of-00002.gguf` y `-00002-of-00002.gguf`, esta ultima de 11,52 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token, con arquitectura identificada en GGUF como `qwen4exp`. Incluye grupos de tensores de hiperconexión, router de expertos y una cabeza MTP (multi-token prediction), además de una tabla de embeddings n-grama (`per_layer_token_embd.weight`) cuantizada en IQ4_NL que ocupa la segunda parte del archivo.

Esta variante concreta parte del GGUF `UD-Q4_K_M` de Unsloth (`unsloth/Qwen4-35B-A3B-GGUF`), que a su vez cuantiza Qwen/Qwen4-35B-A3B. aidevgen re-cuantiza únicamente los grupos de tensores descritos (densos en Q4_K, hiperconexión en Q5_K, expertos enrutados en Q3_K); el resto de tensores (embeddings, router, cabeza MTP) se copian sin cambios del archivo de Unsloth. La segunda parte del split es idéntica a la de Unsloth `UD-Q4_K_M`. No se proporcionan datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque degradadas por la cuantización agresiva de expertos (KLD 0,1516 frente al original).
- Generación de código: heredada del modelo base, no medida específicamente en esta variante.
- Soporte de tool calling / function calling: no confirmado en la información disponible; depende de la plantilla del modelo base y del servidor (`--jinja` en llama.cpp).
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos del repo.
- Cabeza MTP (multi-token prediction) presente en los tensores del modelo base.
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre cuantización de MoE: este archivo sirve como sonda controlada para medir el impacto de bajar los expertos enrutados a Q3_K frente a Q4_K, con métricas KL y same-top-token publicadas. Es su caso de uso principal y el único recomendado por el autor.
- Reproducción de resultados de calidad: el repositorio companion `aidevgen-findings` contiene los datos crudos; este GGUF permite reproducir el KLD de 0,1516 y el same-top del 84,98 % en un entorno local con llama.cpp b12969 o superior.
- Evaluación comparativa de recetas de cuantización: comparar frente a Mango (Q4_K en expertos), Cherry (un nivel k-quant por debajo) y Citron (sonda análoga de Pomelo) en el mismo hardware para validar la metodología del autor.
- Pruebas de carga y compatibilidad de llama.cpp: verificar que la arquitectura `qwen4exp` y el split en dos partes cargan correctamente en llama.cpp, ik_llama.cpp o el motor de aidevgen.
- Experimentos de decodificación especulativa o MTP: al conservar la cabeza MTP del archivo de Unsloth, puede usarse para probar pipelines de predicción multi-token, aunque sin garantías de calidad.
- Docencia y divulgación técnica: ilustrar en un artículo o taller cómo un umbral de KL detecta degradación que una métrica de precisión de 300 preguntas (96,33 % frente a 95,33 % de Mango, no significativa) no detecta.
- No se recomienda su uso en atención al cliente, generación de código en producción, agentes autónomos ni ningún despliegue con requisitos de calidad, según el propio aviso del autor.

## Benchmarks y rendimiento

| Metrica | Lime (esta variante) | Umbral estricto del autor | Presupuesto laxo (~0,10) |
|---|---|---|---|
| KLD medio vs. original | 0,1516 ± 0,0064 | ≤ 0,024 | ~0,10 |
| Same-top-token | 84,98 % ± 0,71 % | ≥ 93 % | no disponible |
| Ratio de perplejidad | 1,0147 ± 0,0149 | no disponible | no disponible |
| Precisión en 300 preguntas | 96,33 % (mitad Q3_K) | no aplica | no significativo frente a Mango (95,33 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Tampoco se realizó medición de velocidad para este archivo; se evaluó únicamente como sonda de control de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. La parte 2 del split ocupa 11,52 GB (tabla de embeddings n-grama en IQ4_NL); la parte 1 contiene el resto de pesos cuantizados (densos Q4_K, hiperconexión Q5_K, expertos Q3_K) y su tamaño no se indica en la información proporcionada.
- GPU recomendadas: no especificadas. El autor etiqueta este archivo como variante de investigación; para GPU recomienda Cherry y para CPU recomienda Mango.
- Cabe en GPU de consumo: no confirmado; el tamaño total del repo figura como 0,0 GB en los metadatos, lo que impide estimarlo con fiabilidad.
- Opciones de despliegue: llama.cpp b12969 o superior (`llama-server -hf aidevgen/Lime-Qwen4-35B-A3B-GGUF`), ik_llama.cpp y el motor de aidevgen (`aidevgen-engine`). El ejemplo del autor usa `-ngl 0 -ot per_layer_token_embd.weight=CPU -c 8192 --jinja`, lo que sugiere un despliegue con capas en CPU y la tabla de embeddings n-grama en CPU.
- Latencia y throughput: no disponibles; el autor no midió velocidad para este archivo.

## Comparativa con modelos similares

| Modelo | Parametros | Expertos | Contexto | Calidad (KLD) | Licencia | Uso recomendado |
|---|---|---|---|---|---|---|
| Lime (esta variante) | 35B / 3B activos | Q3_K | no disponible | 0,1516 (falla control) | Apache 2.0 | Solo investigación |
| Mango-Qwen4-35B-A3B-GGUF | 35B / 3B activos | Q4_K | no disponible | no disponible (receta base aceptada) | Apache 2.0 | CPU, finalista recomendado |
| Cherry-Qwen4-35B-A3B-GPU-GGUF | 35B / 3B activos | un nivel k-quant por debajo de Mango | no disponible | no disponible (aceptado por el autor) | Apache 2.0 | GPU, máxima velocidad |
| Durian-Qwen4-35B-A3B-Uncensored-GGUF | 35B / 3B activos | no disponible | no disponible | no disponible | Apache 2.0 | CPU, variante sin censura |
| Kiwi-Qwen4-35B-A3B-1bit-GGUF | 35B / 3B activos | UD-IQ1_S (1 bit, Unsloth) | no disponible | ~3x la pérdida de Mango | Apache 2.0 | Equipos con poca RAM (~21 GB) |
| Citron-Qwen4-35B-A3B-GGUF | 35B / 3B activos | Q3_K (sonda análoga de Pomelo) | no disponible | no disponible | Apache 2.0 | Solo investigación |

Todas las variantes derivan del mismo modelo base Qwen/Qwen4-35B-A3B y comparten arquitectura `qwen4exp` y licencia Apache 2.0. La diferencia clave de Lime frente a Cherry es que baja los expertos dos niveles k-quant por debajo de Mango en lugar de uno, lo que el autor documenta como fuera de presupuesto de calidad.

## Limitaciones y advertencias

- El autor declara explícitamente que esta variante falló su control de calidad y no está recomendada para producción; es un archivo de investigación mantenido por transparencia.
- La degradación de calidad es sustancial: KLD de 0,1516 frente a un umbral estricto de 0,024 (unas 6 veces por encima) y same-top-token del 84,98 % frente a un mínimo de 93 %. Incluso supera en un ~50 % el presupuesto laxo de ~0,10.
- La métrica de precisión en 300 preguntas (96,33 % frente a 95,33 % de Mango) no es estadísticamente significativa y el propio autor advierte de que no es lo bastante sensible para detectar el daño que sí captura el KLD; no debe usarse como autoridad cuando contradice al KLD.
- Riesgo de alucinación elevado por la cuantización agresiva de expertos; no se han medido tasas de alucinación específicas.
- Idiomas: solo inglés según los metadatos; no hay soporte multilingüe confirmado.
- Licencia Apache 2.0 heredada del modelo base y del GGUF de Unsloth; permite uso comercial en teoría, pero el autor desaconseja su uso en producción por calidad.
- Requiere llama.cpp b12969 o superior (o ik_llama.cpp / aidevgen-engine); versiones anteriores pueden no cargar la arquitectura `qwen4exp`.
- El archivo viene en dos partes que deben descargarse en la misma carpeta; la parte 2 es idéntica a la de Unsloth `UD-Q4_K_M` y puede reutilizarse.
- No hay mediciones de velocidad ni de latencia para este archivo.
- Los metadatos del repo muestran 0 descargas y 0 likes, y el tamaño del repo figura como 0,0 GB, lo que sugiere que los archivos pueden no estar subidos o que los metadatos están incompletos; conviene verificar antes de descargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aidevgen/Lime-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth sobre el que se construye: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante Mango (receta base, finalista CPU): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Variante Cherry (finalista GPU): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Variante Durian (sin censura): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Variante Kiwi (1 bit, ~21 GB): https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Variante Citron (sonda Q3_K análoga de Pomelo): https://huggingface.co/aidevgen/Citron-Qwen4-35B-A3B-GGUF
- Variantes Lemon, Yuzu y Pomelo: https://huggingface.co/aidevgen/Lemon-Qwen4-35B-A3B-GGUF , https://huggingface.co/aidevgen/Yuzu-Qwen4-35B-A3B-GGUF , https://huggingface.co/aidevgen/Pomelo-Qwen4-35B-A3B-GGUF
- Repositorio de resultados técnicos: https://github.com/aiddevgen-dev/aidevgen-findings
- Motor de aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine
- Sitio del autor: https://aidevgen.org
