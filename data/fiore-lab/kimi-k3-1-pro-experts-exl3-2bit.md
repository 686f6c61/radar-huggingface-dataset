# fiore-lab/Kimi-K3.1-Pro-experts-EXL3-2bit

## Resumen

Repositorio de cuantización parcial publicado por fiore-lab que contiene únicamente los expertos enrutados (routed experts) del modelo MoE `moonshotai/Kimi-K3.1-Pro`, cuantizados con EXL3 a 2 bits (esquema trellis, K=2, motor exllamav3 1.6.6). No es un modelo completo: incluye solo las matrices `w1`, `w2` y `w3` de los 82.432 expertos distribuidos en 92 capas MoE (896 expertos por capa), y carece de `config.json`, tokenizador, embeddings, router, capas densas y cabeza de salida, que deben tomarse del checkpoint original o del repositorio complementario de no-expertos en EXL3 5 bits.

Su relevancia es de infraestructura más que de modelado: permite ejecutar el modelo base en clústeres de 8 nodos DGX Spark manteniendo todos los expertos en memoria a 2 bits, y elevar los expertos activos a 3 o 4 bits mediante conjuntos residuales (ARQ R1 a 3 bits y R2 a 4 bits). Está diseñado exclusivamente para el paquete de motor ExpertAtlas-Kimi-K3.1-Pro; no carga tal cual en exllamav3 ni en transformers. El repositorio ocupa 230,5 GB en Hugging Face, mientras que el contenido descrito en la model card suma 1.472 ficheros y 684,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (block-sparse MoE) sobre transformer; este repo contiene solo los expertos enrutados |
| Parametros totales | No disponible (solo expertos enrutados: 92 capas x 896 expertos = 82.432 expertos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en este repo (el setup de 8 nodos del paquete usa 128K) |
| Tipos de cuantizacion | EXL3 2 bits (trellis, K=2, `mcg`); cuantizacion de expertos con Hessian por experto |
| Idiomas soportados | No disponible |
| Licencia | kimi-k3.1-pro-license (`other`) |
| Formato de pesos | safetensors (EXL3 v3, 1.472 ficheros, 684,1 GB; repo HF 230,5 GB) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de Kimi con 92 capas que contienen expertos enrutados (896 expertos por capa, matrices `w1`, `w2` y `w3`) y una capa 0 que es un MLP denso sin expertos. Este repositorio no entrena nada: cuantiza los expertos del checkpoint `moonshotai/Kimi-K3.1-Pro` (revisión `d9e99b0792a5e93b78ea9bea62a68167e36ddd9e`) con EXL3 a 2 bits.

El proceso de cuantización usó 1.024 secuencias de 2.048 tokens (aproximadamente 2,0 M tokens) de texto y chat como conjunto de calibración. Para cada experto se calculó la Hessiana de sus matrices mediante una pasada de referencia del modelo original sobre ese conjunto, y cada experto se cuantizó contra su propia Hessiana. Se calibraron los 82.432 expertos (mediana de 28.429 filas de calibración por experto; 390 expertos con menos de 3.584 filas, mínimo de 23). Ninguna matriz cayó a una precisión inferior (`fallback: false` en todos los registros). El error proxy (`proxy_err`) mediano / percentil 95 / máximo fue: `w1` 0,0195 / 0,0368 / 0,0460; `w3` 0,0209 / 0,0378 / 0,0470; `w2` 0,0257 / 0,0396 / 0,0562, aproximadamente 4,1 veces el de los expertos EXL3 de 3 bits (mediana de `w1` 0,0047), coherente con perder un bit de precisión. Las Hessianas son las mismas que las del conjunto de 3 bits, lo que permite comparar `proxy_err` entre ambos.

## Capacidades

Este repositorio no implementa capacidades por sí mismo: solo aporta pesos de expertos. Las capacidades descritas corresponden al modelo base Kimi-K3.1-Pro cuando se ejecuta con el paquete ExpertAtlas y los componentes no-expertos:

- Generación de texto y razonamiento del modelo base (no verificable con este repo aislado).
- Ejecución MoE con expertos enrutados cuantizados a 2 bits en memoria y promoción a 3 o 4 bits mediante conjuntos residuales ARQ.
- Decodificación en dos pasadas cuando se combinan expertos de 1 bit, 2 bits y residuales en el setup de 4 nodos.
- Soporte de contexto de 128K en el setup de 8 nodos del paquete.
- Tool calling, agentes, visión o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de Kimi-K3.1-Pro en clústeres de 8 DGX Spark: el repositorio permite mantener los 82.432 expertos en memoria a 2 bits y usar los residuales ARQ R1 y R2 para los expertos activos, con 128K de contexto y unos 5 GB libres por nodo tras el arranque.
- Despliegue reducido en 4 nodos: combinando los expertos de 1 bit, este repositorio y los residuales R1 y R2, con parte de los expertos leídos desde NVMe y decodificación en dos pasadas.
- Evaluación comparativa de cuantización: los `proxy_err` por experto y matriz permiten comparar directamente la pérdida de 2 bits frente a 3 bits sobre las mismas Hessianas, útil para estudiar el impacto de la precisión en MoE de gran escala.
- Investigación sobre enrutamiento de expertos: al conservar los expertos completos por capa y rango (`E % 8 == R`), facilita análisis por experto (calibración, error, frecuencia de activación) sin cargar el modelo completo.
- Integración en pipelines de motor de inferencia propios: los safetensors con metadatos (`quant`, `layer`, `rank`, `world`, `share`, `format`, `exllamav3`) permiten construir cargadores personalizados sobre exllamav3 o el paquete ExpertAtlas.
- Reproducción de resultados de calidad: el repositorio enlaza el conjunto de logits de profesor `brandonmusic/Kimi-K3.1-Pro-Teacher-Logits` y los benchmarks del paquete, lo que permite replicar las métricas KL y de acuerdo top-1 por dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este repositorio de forma aislada. La model card incluye métricas de calidad de setups completos del paquete (KL en nat por token y acuerdo top-1 frente a los logits del modelo sin modificar, en posiciones del asistente):

| Setup | Cortes (posiciones del asistente) | KL | Acuerdo top-1 |
|---|---:|---:|---:|
| 8 nodos: estos expertos + residuales R1 / R2 | 33 (27.270) | 0,0185 | 94,74 % |
| 8 nodos: el mismo | 11 (9.121) | 0,0150 | 95,77 % |
| 4 nodos: estos expertos + R1 / R2, parte de los expertos desde NVMe | 11 (9.121) | 0,0167 | 95,23 % |
| 4 nodos: expertos de 1 bit + estos + R1 / R2, todo en memoria, decodificación en 2 pasadas | 11 (9.121) | 0,0261 | 94,83 % |
| Comparación, 12 nodos: expertos EXL3 de 3 bits, 21 % en MXFP4 | 11 (9.121) | 0,0071 | 97,54 % |

Rendimiento en 8 DGX Spark (setup de 8 nodos del paquete, 128K de contexto): lectura de un prompt de 8K tokens a unos 925 tok/s y decodificación greedy a unos 32 tok/s.

## Requisitos de hardware

- VRAM estimada: no disponible de forma aislada; el repositorio completo ocupa 230,5 GB en Hugging Face y su contenido suma 684,1 GB (1.472 ficheros). El setup de 8 nodos del paquete deja unos 5 GB libres por nodo tras el arranque.
- GPU recomendadas: el diseño apunta a 8 nodos DGX Spark (o 4 nodos en el setup reducido con lectura parcial desde NVMe); no se documentan otras GPU.
- GPU de consumo: no disponible; el tamaño de los expertos y la dependencia del paquete ExpertAtlas no permiten inferir que quepa en una GPU consumer.
- Opciones de despliegue: exclusivamente el paquete ExpertAtlas-Kimi-K3.1-Pro (R4 o posterior), que localiza las carpetas por nombre y las particiona entre nodos en el primer arranque. No carga tal cual en exllamav3 ni en transformers.
- Latencia y throughput: 8K tokens de prompt a unos 925 tok/s y decodificación greedy a unos 32 tok/s en 8 DGX Spark.
- Almacenamiento: requiere descargar el repositorio, verificar `SHA256SUMS` (1.472 ficheros bajo `exl3-2-v3/`) y colocar la carpeta `exl3-2-v3` en `<root>/source/` del nodo cabeza.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fiore-lab/Kimi-K3.1-Pro-experts-EXL3-2bit (este) | 82.432 expertos (92 capas x 896) | No disponible (128K en setup de 8 nodos) | EXL3 2 bits | kimi-k3.1-pro-license | Hugging Face, requiere paquete ExpertAtlas |
| fiore-lab/Kimi-K3.1-Pro-experts-EXL3-3bit | 82.432 expertos | No disponible | EXL3 3 bits | kimi-k3.1-pro-license | Hugging Face; KL 0,0071 y 97,54 % top-1 en setup de 12 nodos |
| fiore-lab/Kimi-K3.1-Pro-experts-EXL3-1bit | 82.432 expertos | No disponible | EXL3 1 bit | kimi-k3.1-pro-license | Hugging Face; usado en el setup de 4 nodos |
| fiore-lab/Kimi-K3.1-Pro-experts-ARQ-R1-3bit / R2-4bit | Residuales de expertos | No disponible | ARQ 3 y 4 bits | kimi-k3.1-pro-license | Hugging Face; complementan a este repo |
| fiore-lab/Kimi-K3.1-Pro-non-expert-EXL3-5bit | No expertos | No disponible | EXL3 5 bits | kimi-k3.1-pro-license | Hugging Face; alternativa a los no-expertos originales |

## Limitaciones y advertencias

- No es un modelo completo: faltan no-expertos, capa de salida, embeddings, normas y router; sin el checkpoint original o el repo de no-expertos no es funcional.
- No incluye `config.json` ni tokenizador, y no carga tal cual en exllamav3 ni en transformers; depende del paquete ExpertAtlas-Kimi-K3.1-Pro.
- La licencia `kimi-k3.1-pro-license` es de tipo `other`: deben revisarse sus términos antes de cualquier uso comercial o redistribución.
- La cuantización a 2 bits degrada la calidad respecto a 3 bits: el `proxy_err` mediano de `w1` es aproximadamente 4,1 veces mayor, y el KL del setup de 8 nodos (0,0150 a 0,0185) es entre 2 y 2,6 veces el del setup de 12 nodos con 3 bits (0,0071).
- Las métricas de calidad publicadas corresponden a setups completos del paquete, no a este repositorio aislado; el paquete no ejecuta los expertos de 2 bits solos.
- El campo "rank" solo divide los expertos de cada capa en 8 ficheros por `E % 8`; las matrices están completas y no divididas para paralelismo tensorial.
- La capa 0 es un MLP denso y no tiene expertos en este repositorio.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni restricciones adicionales de producción más allá de la licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-EXL3-2bit
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- No-expertos EXL3 5 bits: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-non-expert-EXL3-5bit
- Expertos EXL3 3 bits: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-EXL3-3bit
- Expertos EXL3 1 bit: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-EXL3-1bit
- Residuales ARQ R1 3 bits: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-ARQ-R1-3bit
- Residuales ARQ R2 4 bits: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-ARQ-R2-4bit
- Paquete de motor ExpertAtlas: https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro
- Benchmarks del paquete: https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro/blob/main/benchmarks/BENCHMARKS_en.md
- Conjunto de logits de profesor: https://huggingface.co/datasets/brandonmusic/Kimi-K3.1-Pro-Teacher-Logits
