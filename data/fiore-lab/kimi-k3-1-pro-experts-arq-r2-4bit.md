# fiore-lab/Kimi-K3.1-Pro-experts-ARQ-R2-4bit

## Resumen

`fiore-lab/Kimi-K3.1-Pro-experts-ARQ-R2-4bit` no es un modelo completo, sino un conjunto de residuos cuantizados (ARQ, *adaptive residual quantization*) para los expertos enrutados de `moonshotai/Kimi-K3.1-Pro`, un modelo MoE de gran escala. El repositorio contiene únicamente los códigos residuales de 2 bits por peso que, sumados a los códigos de 2 bits del repositorio base `fiore-lab/Kimi-K3.1-Pro-experts-EXL3-2bit`, reconstruyen los expertos a 4 bits por peso.

El paquete cubre las 92 capas MoE (896 expertos por capa, 82.432 expertos en total) con las matrices `w1`, `w2` y `w3`, y se distribuye en 1.472 ficheros safetensors que suman 681,1 GB. No incluye `config.json` ni tokenizador, y ninguna herramienta estándar (exllamav3, transformers) puede leerlo: está diseñado específicamente para el motor K3.1 del paquete `fiore-labo/ExpertAtlas-Kimi-K3.1-Pro`, que mantiene los expertos de 2 bits en memoria y añade el residuo solo a los expertos activos en cada paso de decodificación.

Su relevancia es práctica: permite pasar de 2 a 4 bits por peso en los expertos enrutados con un residuo de solo 2 bits adicionales, reduciendo el error de cuantización medido en la métrica de Hessian a aproximadamente 1/9 del error del experto de 2 bits (mediana), lo que hace viable servir un MoE de este tamaño en configuraciones de 4 u 8 nodos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) residual sobre EXL3; 92 capas MoE x 896 expertos, matrices w1/w2/w3 |
| Parametros totales | no disponible (el repositorio solo contiene residuos; el modelo base no detalla cifras en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Residuo ARQ de 2 bits/peso sobre expertos EXL3 de 2 bits/peso (total 4 bits/peso en expertos); trellis con codebook `mcg`, K=2; escalas fp16 por grupo de 128 x 128; `alpha_opt` = 1.24 |
| Idiomas soportados | no disponibles |
| Licencia | kimi-k3.1-pro-license (`license: other`) |
| Formato de pesos | safetensors (metadatos `format: k31-arq-residual-whole`, `format_version: 2`, `codec: trellis`, `codebook: mcg`, `base_k: 2`, `res_k: 2`, `gk`/`gn: 128`) |

## Arquitectura y entrenamiento

El repositorio almacena residuos cuantizados para los expertos enrutados de un transformer MoE. Cada matriz de experto (`w1`, `w2`, `w3`) se representa como la suma de los códigos decodificados del experto de 2 bits (repositorio `experts-EXL3-2bit`) más las escalas multiplicadas por los códigos decodificados del residuo. Los códigos residuales usan el trellis de EXL3 con codebook `mcg` a K=2, con bloques de 16 x 16 pesos (32 int16 por tile a 2 bits/peso) agrupados en bloques de 8 tiles (128 columnas) y una escala fp16 por grupo de 128 x 128. Las claves siguen el patrón `language_model.model.layers.<L>.block_sparse_moe.experts.<E>.{w1,w2,w3}.{r2,r2s}`; la capa 0 es un MLP denso sin expertos.

El proceso de construcción toma los pesos originales en las coordenadas del experto de 2 bits, resta los códigos decodificados y cuantiza el resto con trellis a 2 bits/peso mediante LDLQ (error realimentado a través del Hessian del experto, como hace EXL3), con escalas inicializadas en el RMS del grupo dividido por `alpha_opt` y reajustadas por mínimos cuadrados sobre el error ponderado por Hessian. Los Hessians provienen de la calibración de los expertos de 2 bits: 1.024 secuencias x 2.048 tokens (aproximadamente 2,0 M tokens, texto y chat) extraídas de una pasada forward de referencia del modelo original. El residuo R2 se generó en dos ejecuciones: 6.632 expertos en la primera y los 75.800 restantes junto con R1. La métrica de error E = tr(ΔWᵀ H ΔW) / tr(Wᵀ H W), en fp64 frente a la matriz original, baja de 0,0212 (mediana, `w1`) a 0,0023 con R2.

## Capacidades

- El repositorio no implementa capacidades por sí mismo: es un componente de cuantización, no un modelo ejecutable.
- Proporciona decodificación de expertos a 4 bits/peso cuando se combina con `experts-EXL3-2bit` y el motor K3.1 del paquete `ExpertAtlas-Kimi-K3.1-Pro`.
- Soporta tres niveles de precisión por experto según los slots del pool de residuos: 2 bits (sin residuo), 3 bits (con R1) y 4 bits (con R2).
- R2 se aplica directamente sobre los expertos de 2 bits, no sobre R1; un experto se usa a 2, 3 o 4 bits, no acumulando R1 y R2.
- Compatible con configuraciones de 8 nodos (`exl3-2+arq`) y 4 nodos (`exl3-1+2+arq`) del paquete; la configuración de 12 nodos usa `experts-EXL3-3bit` en su lugar.
- No incluye tokenizador, `config.json` ni pipeline; no es legible por exllamav3 ni por transformers.

## Casos de uso

- Despliegue de Kimi-K3.1-Pro en clústeres de 8 nodos: el motor carga los expertos de 2 bits en memoria y añade R2 solo a los expertos activos, logrando calidad equivalente a 4 bits/peso sin almacenar todos los expertos a 4 bits.
- Despliegue en 4 nodos con presupuesto de memoria reducido: combinando `experts-EXL3-1bit`, `experts-EXL3-2bit`, R1 y R2 se ajusta la precisión por experto al límite de VRAM disponible.
- Investigación en cuantización adaptativa: los registros JSON (`arq-k2r2/experts-arq-L<LL>.rank<R>.json`) incluyen filas de calibración, error del experto base (`E_base`), error con R2 (`E_r2`) y `deg_r2`, útiles para analizar qué expertos se benefician más del residuo.
- Evaluación de políticas de asignación de slots de residuo: con 82.432 expertos y errores por experto registrados, se pueden priorizar los expertos de mayor error para recibir R2 en lugar de R1.
- Reproducción de la metodología LDLQ/trellis de EXL3 sobre un MoE de gran escala: los metadatos (`parent_l0`, `hessian`, `alpha_opt`) documentan el conjunto de calibración y los parámetros usados.
- Integración en pipelines de servicio con carga dinámica de expertos: el formato de tiles de 16 x 16 y bloques de 128 columnas está pensado para decodificación incremental en el motor K3.1, no para carga completa en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento es el error de cuantización ponderado por Hessian, medido en fp64 frente a la matriz original sobre los 82.432 expertos (mediana / percentil 95 / máximo):

| Matriz | Experto 2 bits | Con R1 (3 bits) | Con R2 (4 bits) |
|---|---:|---:|---:|
| `w1` | 0,0212 / 0,0381 / 0,0469 | 0,0080 / 0,0124 / 0,0146 | 0,0023 / 0,0034 / 0,0039 |
| `w3` | 0,0226 / 0,0390 / 0,0478 | 0,0085 / 0,0127 / 0,0149 | 0,0024 / 0,0034 / 0,0040 |
| `w2` | 0,0270 / 0,0406 / 0,0567 | 0,0091 / 0,0129 / 0,0318 | 0,0025 / 0,0036 / 0,0248 |

R2 reduce el error a aproximadamente 1/9 del experto de 2 bits (mediana; cerca de 1/11 para `w2`). Esta métrica E no es equivalente a `proxy_err` de los registros EXL3.

## Requisitos de hardware

- Almacenamiento: 681,1 GB en 1.472 ficheros safetensors (681.088.290.751 bytes); requiere además los repositorios de expertos base (`experts-EXL3-2bit`, y opcionalmente `experts-EXL3-1bit` y `experts-ARQ-R1-3bit`).
- VRAM para inferencia: no disponible en la información proporcionada; el paquete está pensado para configuraciones de 4, 8 y 12 nodos con el motor `ExpertAtlas-Kimi-K3.1-Pro`.
- GPU recomendadas: no disponible; el despliegue documentado es multi-nodo (8 nodos con 8 TP + 4 Pendant en la configuración de 12 nodos), no en GPU consumer.
- Cabe en GPU consumer: no disponible; por el tamaño del repositorio y la naturaleza multi-nodo del motor, no se indica soporte en GPUs de consumo.
- Opciones de despliegue: únicamente el motor K3.1 del paquete `fiore-labo/ExpertAtlas-Kimi-K3.1-Pro`; no es compatible con vLLM, llama.cpp, Ollama ni TGI según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos ni con otros repositorios de cuantización de la misma categoría. Los únicos artefactos relacionados mencionados son los otros residuos y cuantizaciones del mismo autor: `fiore-lab/Kimi-K3.1-Pro-experts-EXL3-2bit`, `fiore-lab/Kimi-K3.1-Pro-experts-EXL3-3bit`, `fiore-lab/Kimi-K3.1-Pro-experts-EXL3-1bit` y `fiore-lab/Kimi-K3.1-Pro-experts-ARQ-R1-3bit`.

## Limitaciones y advertencias

- No es un modelo utilizable por sí solo: contiene solo códigos residuales de los expertos enrutados y carece de `config.json`, tokenizador y pesos del resto del modelo.
- Solo el motor K3.1 del paquete `ExpertAtlas-Kimi-K3.1-Pro` lee este formato; exllamav3 y transformers no lo soportan.
- R2 no se acumula sobre R1: un experto se usa a 2 bits, a 3 bits con R1 o a 4 bits con R2; no existe el modo 5 bits.
- Los registros JSON de este repositorio cubren solo 6.632 de los 82.432 expertos (primera ejecución); los datos de los 75.800 restantes están en el repositorio de R1 (`arq-k2r1/experts-arq234-*.json`, campos `E_r2` y `deg_r2`).
- La métrica de error E se calcula en fp64 frente a la matriz original y no es comparable con `proxy_err` de los registros EXL3.
- Licencia `kimi-k3.1-pro-license` con `license: other`: es necesario revisar el fichero LICENSE del repositorio antes de cualquier uso comercial; las condiciones concretas no se detallan en la información disponible.
- Los idiomas soportados no están documentados en la información proporcionada.
- La calibración se realizó con aproximadamente 2,0 M tokens de texto y chat; el comportamiento fuera de esa distribución no está documentado.
- El campo "rank" de los nombres de fichero solo divide los expertos de una capa en 8 ficheros por E % 8; las matrices no están divididas para tensor parallelism.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-ARQ-R2-4bit
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Expertos EXL3 de 2 bits (base del residuo): https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-EXL3-2bit
- Expertos EXL3 de 3 bits: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-EXL3-3bit
- Expertos EXL3 de 1 bit: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-EXL3-1bit
- Residuo R1 (3 bits): https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-ARQ-R1-3bit
- Motor K3.1 / paquete ExpertAtlas: https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro
