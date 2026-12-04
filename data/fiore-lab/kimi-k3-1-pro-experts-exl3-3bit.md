# fiore-lab/Kimi-K3.1-Pro-experts-EXL3-3bit

## Resumen

Kimi-K3.1-Pro-experts-EXL3-3bit es una cuantización parcial del modelo Kimi-K3.1-Pro de Moonshot AI, publicada por fiore-lab. No se trata de un modelo completo ni autónomo: contiene únicamente los expertos enrutados (routed experts) de las 92 capas MoE del modelo original, cuantizados a 3 bits con EXL3 (ExLlamaV3). Las matrices `w1`, `w2` y `w3` de los 82.432 expertos se almacenan en formato trellis con K=3, mientras que los componentes no expertos (embeddings, router, capas densas, normas y `lm_head`) deben tomarse del checkpoint original o de la cuantización complementaria de fiore-lab a 5 bits.

El propósito de este repositorio es reducir la huella de memoria del modelo base lo suficiente para ejecutarlo en un clúster de 12 nodos DGX Spark (8 nodos de tensor parallelism y 4 nodos Pendant), frente a los 16 nodos necesarios con los expertos MXFP4 originales. El repositorio ocupa 1.024,5 GB distribuidos en 1.472 ficheros safetensors y no incluye `config.json` ni tokenizer, por lo que no carga directamente en exllamav3 ni en transformers: requiere el motor K3.1 del paquete ExpertAtlas-Kimi-K3.1-Pro.

La relevancia de esta publicación es fundamentalmente práctica: demuestra una metodología de cuantización por experto con Hessian individual y ofrece métricas de fidelidad (KL y acuerdo top-1) frente a los pesos originales, lo que permite evaluar el coste real de comprimir un MoE de gran escala a 3 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con 92 capas de expertos enrutados; capa 0 densa) |
| Parametros totales | no disponible (solo se cuantizan los expertos enrutados: 92 capas x 896 expertos) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (segun el setup del paquete K3.1; no es un dato del repo de pesos) |
| Tipos de cuantizacion | EXL3 trellis, K=3 (3 bits) para expertos; los no expertos pueden venir en EXL3 5-bit o BF16 |
| Idiomas soportados | no disponible |
| Licencia | Kimi K3.1-Pro License (Moonshot AI) |
| Formato de pesos | safetensors con claves EXL3 (`trellis`, `suh`, `svh`, `mcg`); metadatos `quant`, `layer`, `rank`, `world`, `exllamav3` |

## Arquitectura y entrenamiento

El modelo base Kimi-K3.1-Pro es un transformer con mezcla de expertos (MoE) de 92 capas, cada una con 896 expertos enrutados y matrices `w1` (gate), `w3` (up) y `w2` (down). La capa 0 es un MLP denso sin expertos. Esta publicación no entrena nada: cuantiza los pesos del checkpoint `d9e99b0792a5e93b78ea9bea62a68167e36ddd9e` de Moonshot AI mediante ExLlamaV3 1.6.6 con el método trellis `mcg` y K=3.

El proceso de cuantización usó 1.024 secuencias de 2.048 tokens (aproximadamente 2,0 M tokens) de texto y chat. Para cada experto se calculó su propio Hessian a partir de una pasada forward de referencia del modelo original sobre el conjunto de calibración, y cada matriz se cuantizó contra ese Hessian individual. Se calibraron los 82.432 expertos; la mediana de filas de calibración por experto fue de 28.429, con 390 expertos por debajo de 3.584 filas (el mínimo, 23). Ninguna matriz recurrió a precisión inferior (`fallback: false` en todos los registros). El error proxy (`proxy_err`) mediano y máximo fue: `w1` 0,0047 / 0,0115; `w3` 0,0051 / 0,0118; `w2` 0,0064 / 0,0142.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Kimi-K3.1-Pro (no verificables de forma independiente a partir de este repositorio, que solo contiene expertos).
- Modo de pensamiento (thinking) del modelo original; la model card señala que en chat las diferencias frente al suelo aparecen sobre todo en las posiciones de pensamiento.
- Soporte de contexto largo: el setup del paquete K3.1 declara 1M de contexto.
- Capacidades multilingües, tool calling y uso como agente: no disponibles en la información de este repositorio; dependen del modelo base y de sus componentes no expertos.
- No es un modelo autónomo: no incluye tokenizer, configuración, embeddings, router ni `lm_head`, por lo que no puede ejecutarse por sí solo.

## Casos de uso

- Despliegue de Kimi-K3.1-Pro en clústeres pequeños: el caso principal es ejecutar el modelo completo en 12 nodos DGX Spark en lugar de 16, usando estos expertos junto con los no expertos EXL3 5-bit y el `lm_head` en BF16. Es adecuado porque el objetivo explícito del repositorio es esa reducción de nodos.
- Investigación en cuantización de MoE: sirve como referencia reproducible de cuantización por experto con Hessian individual y métricas de fidelidad (KL, acuerdo top-1), útil para comparar métodos de compresión.
- Evaluación de la degradación a 3 bits: permite medir cuánto se pierde frente a MXFP4/BF16 en tareas de texto natural y chat, con un suelo de referencia (mismo modelo en otro layout paralelo).
- Servicio de inferencia de contexto largo: con 1M de tokens y lectura de un prompt de 134K tokens a unos 936 tok/s en el setup de 12 nodos, encaja en análisis de documentos extensos y bases de código completas.
- Sustitución de expertos en un pipeline existente: si ya se dispone del checkpoint original para los no expertos, estos pesos permiten bajar la VRAM agregada del clúster sin tocar el resto del stack.
- Experimentación con decodificación especulativa: el paquete K3.1 integra el modelo draft DSpark, por lo que este repositorio sirve para probar configuraciones de decodificación especulativa a gran escala.
- Benchmarking de hardware distribuido: útil para medir throughput y memoria libre por nodo (unos 13 GB libres por nodo TP y 8 GB por nodo Pendant tras el arranque) en arquitecturas DGX Spark.

## Benchmarks y rendimiento

Calidad medida en el motor K3.1 frente a los pesos originales (expertos MXFP4, no expertos y `lm_head` en BF16), evaluando el estado oculto final de cada posición a través del `lm_head` BF16 original sobre todo el vocabulario. Texto natural: 32.511 posiciones. Chat: dos conversaciones generadas por el modelo original, puntuadas solo en las posiciones escritas por el modelo (7.664 posiciones).

| Configuracion | KL, texto natural (nat/token) | Acuerdo top-1, texto natural | Acuerdo top-1, chat |
|---|---:|---:|---:|
| Suelo: pesos originales en otro layout | 0,0011 | 99,07 % | 97,5 % |
| Estos expertos + no expertos BF16 | 0,0043 | 98,46 % | 96,1 % |
| Estos expertos + no expertos EXL3 5-bit (setup de 12 nodos) | 0,0046 | 98,29 % | 95,6 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Repositorio de pesos: 1.024,5 GB (1.024.474.049.790 bytes) en 1.472 ficheros; requiere almacenamiento equivalente más el checkpoint original para los no expertos, router y `lm_head`.
- VRAM agregada: el setup de referencia usa 12 DGX Spark (8 nodos TP y 4 nodos Pendant); tras el arranque quedan unos 13 GB libres por nodo TP y 8 GB por nodo Pendant.
- No cabe en GPU de consumo: el tamaño de los expertos (más de 1 TB) excede cualquier RTX 4090 o similar.
- GPU recomendadas: DGX Spark en clúster; no se documentan alternativas con A100, H100 u otras.
- Despliegue: exclusivamente mediante el paquete ExpertAtlas-Kimi-K3.1-Pro (motor K3.1). No carga en exllamav3 ni en transformers tal cual, y no incluye `config.json` ni tokenizer.
- Throughput medido: lectura de un prompt de 134K tokens a aproximadamente 936 tok/s en el setup de 12 nodos con contexto de 1M y el draft DSpark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fiore-lab/Kimi-K3.1-Pro-experts-EXL3-3bit | no disponible (expertos de 92 capas x 896) | 1M (setup K3.1) | EXL3 3-bit | Kimi K3.1-Pro License | Hugging Face, requiere motor K3.1 |
| moonshotai/Kimi-K3.1-Pro (original) | no disponible | no disponible | MXFP4 (expertos) + BF16 | Kimi K3.1-Pro License | Hugging Face |
| fiore-lab/Kimi-K3.1-Pro-non-expert-EXL3-5bit | no disponible (solo no expertos) | no disponible | EXL3 5-bit | Kimi K3.1-Pro License | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo completo: sin `config.json`, tokenizer, embeddings, router, normas ni `lm_head`; no se puede cargar ni ejecutar de forma aislada.
- Requiere el motor propietario del paquete ExpertAtlas-Kimi-K3.1-Pro; no es compatible con exllamav3 ni transformers estándar.
- La cuantización a 3 bits introduce degradación medible: KL de 0,0043-0,0046 nat/token frente al suelo de 0,0011, y acuerdo top-1 en chat del 95,6-96,1 % frente al 97,5 % del suelo.
- La mayor pérdida en chat se concentra en las posiciones de pensamiento, lo que puede afectar a tareas de razonamiento largo.
- 390 expertos se calibraron con menos de 3.584 filas (mínimo 23), lo que puede implicar mayor error en esos expertos concretos.
- Licencia Kimi K3.1-Pro License: es necesario revisar `LICENSE` para uso comercial; no es una licencia permisiva tipo MIT o Apache.
- Sesgos, alucinación y cobertura idiomática no están documentados en este repositorio y dependen del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.
- El despliegue exige un clúster de 12 nodos y más de 1 TB de almacenamiento, lo que limita su uso a entornos de investigación con hardware específico.

## Enlaces

- Hugging Face: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-EXL3-3bit
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- No expertos EXL3 5-bit: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-non-expert-EXL3-5bit
- Repositorio del motor K3.1: https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro
- Guía del paquete (inglés): https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro/blob/main/K31_GUIDE_en.md
- Guía del paquete (japonés): https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro/blob/main/K31_GUIDE_ja.md
- Guía del paquete (chino simplificado): https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro/blob/main/K31_GUIDE_zh-CN.md
