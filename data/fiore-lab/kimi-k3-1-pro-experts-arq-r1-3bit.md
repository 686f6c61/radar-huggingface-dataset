# fiore-lab/Kimi-K3.1-Pro-experts-ARQ-R1-3bit

## Resumen

`fiore-lab/Kimi-K3.1-Pro-experts-ARQ-R1-3bit` es un repositorio de residuos de cuantizacion, no un modelo utilizable por si mismo. Contiene los codigos residuales de 1 bit por peso (formato ARQ R1) que, sumados a los expertos enrutados cuantizados a 2 bits del repositorio `fiore-lab/Kimi-K3.1-Pro-experts-EXL3-2bit`, reconstruyen los expertos del modelo base `moonshotai/Kimi-K3.1-Pro` a 3 bits por peso. Lo publica el usuario fiore-lab como parte de una cadena de artefactos de cuantizacion extrema pensada para el motor propietario ExpertAtlas-Kimi-K3.1-Pro.

El modelo base es un transformer MoE de Moonshot AI con 92 capas MoE (la capa 0 es un MLP denso) y 896 expertos por capa, lo que da 82.432 expertos enrutados con matrices `w1`, `w2` y `w3`. Este repositorio cubre la totalidad de esos expertos: 92 capas x 8 ficheros de rango (agrupados por `E % 8`), 1.472 ficheros safetensors con un total de 340,8 GB.

Su relevancia es de nicho: permite reducir el error de reconstruccion de los expertos de 2 a 3 bits sin necesidad de almacenar una cuantizacion de 3 bits completa, cargando el residuo solo para los expertos activos en cada paso de inferencia. No hay `config.json`, tokenizador ni soporte en exllamav3 o transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Residuos de cuantizacion (trellis, codebook `mcg`) sobre expertos MoE del modelo base `moonshotai/Kimi-K3.1-Pro` |
| Parametros totales | No disponible (el repositorio contiene codigos residuales, no pesos completos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Residual de 1 bit por peso sobre expertos EXL3 de 2 bits (3 bits totales); escalas fp16 por grupo de 128 x 128 |
| Idiomas soportados | No disponible |
| Licencia | `kimi-k3.1-pro-license` (etiqueta `other`) |
| Formato de pesos | safetensors (metadata `format: k31-arq-residual-whole`, `format_version: 2`, `codec: trellis`, `codebook: mcg`, `base_k: 2`, `res_k: 1`, `gk`/`gn: 128`, `alpha_opt: 1.40`) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo: cuantiza los pesos originales de Kimi-K3.1-Pro en las coordenadas del experto de 2 bits, resta los codigos decodificados de ese experto y cuantiza el resto con trellis a 1 bit por peso. El proceso recorre las filas por turnos con realimentacion del error a traves de la Hessiana del experto (LDLQ, igual que EXL3), con una escala fp16 por grupo de 128 x 128, inicializada en el RMS del grupo dividido por `alpha_opt = 1.40` y reajustada por minimos cuadrados sobre el error ponderado por la Hessiana.

Las Hessianas son las mismas contra las que se cuantizaron los expertos de 2 bits: calibracion de 1.024 secuencias x 2.048 tokens (aproximadamente 2,0 M de tokens, texto y chat), obtenidas de un forward de referencia del modelo original. El residuo R1 se genero para los 82.432 expertos. La clave de cada tensor es `language_model.model.layers.<L>.block_sparse_moe.experts.<E>.{w1,w2,w3}.{d1,d1s}`: `d1` son codigos trellis int16 con forma `[24, 224, 8, 16]` para `w1`/`w3` y `[28, 192, 8, 16]` para `w2` (tiles de 16 x 16 pesos, 16 int16 por tile a 1 bit por peso, en bloques de 8 tiles); `d1s` son escalas fp16 con forma `[24, 28, 1]` o `[28, 24, 1]`. La decodificacion suma los codigos del experto de 2 bits y las escalas por los codigos residuales decodificados, antes de la rotacion inversa y el escalado `suh`/`svh` de EXL3.

## Capacidades

- No es un modelo ejecutable: no genera texto, codigo ni razonamiento por si mismo.
- Proporciona el residuo de 1 bit que reconstruye los expertos enrutados a 3 bits por peso cuando se combina con `fiore-lab/Kimi-K3.1-Pro-experts-EXL3-2bit`.
- Solo lo lee el motor del paquete ExpertAtlas-Kimi-K3.1-Pro; exllamav3 y transformers no interpretan este layout.
- Incluye registros JSON por experto (`experts-arq234-L<LL>.rank<R>.json`) con filas de calibracion y errores `E2`, `E_r1` y `E_r2`, ademas de `deg_r1`/`deg_r2`.
- El minimo de bits dependera del modelo base: capacidades de lenguaje, codigo, tool calling o agentes no estan documentadas en este repositorio.
- No hay soporte multilingue ni multimodal documentado aqui.

## Casos de uso

- Inferencia de Kimi-K3.1-Pro en 8 nodos con formato de experto `exl3-2+arq`: el motor mantiene los expertos de 2 bits en memoria y anade este residuo R1 solo a los expertos en uso, logrando 3 bits efectivos con menor huella que una cuantizacion de 3 bits completa.
- Despliegue en 4 nodos con `exl3-1+2+arq`: este repositorio actua como capa intermedia entre los expertos de 1 y 2 bits y el residuo R2 de 4 bits, permitiendo escalar la precision segun la memoria disponible.
- Investigacion en cuantizacion extrema de MoE: los registros JSON permiten analizar el error ponderado por Hessiana por experto y por matriz (`w1`, `w2`, `w3`) y comparar R1 frente a R2.
- Evaluacion de codecs trellis: los metadatos (`codec: trellis`, `codebook: mcg`, `base_k`, `res_k`, `alpha_opt`) documentan los hiperparametros exactos para reproducir o auditar el esquema.
- Auditar integridad de artefactos: el fichero `SHA256SUMS` cubre los 1.472 ficheros de `arq-k2r1/` y permite verificar descargas en pipelines de datos.
- Servir como base para experimentos de residuos incrementales: el mismo pipeline (restar codigos decodificados, cuantizar el resto con LDLQ) se puede replicar sobre otros modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta error de reconstruccion ponderado por Hessiana, E = tr(ΔWᵀ H ΔW) / tr(Wᵀ H W), medido en fp64 contra la matriz original y agregado como mediana / percentil 95 / maximo sobre los 82.432 expertos:

| Matriz | Experto 2 bits (`E2`) | Con R1, 3 bits (`E_r1`) | Con R2, 4 bits (`E_r2`) |
|---|---:|---:|---:|
| `w1` | 0,0212 / 0,0381 / 0,0469 | 0,0080 / 0,0124 / 0,0146 | 0,0023 / 0,0034 / 0,0039 |
| `w3` | 0,0226 / 0,0390 / 0,0478 | 0,0085 / 0,0127 / 0,0149 | 0,0024 / 0,0034 / 0,0040 |
| `w2` | 0,0270 / 0,0406 / 0,0567 | 0,0091 / 0,0129 / 0,0318 | 0,0025 / 0,0036 / 0,0248 |

R1 reduce el error a aproximadamente 1/2,7 del experto de 2 bits (mediana). `deg_r1` cuenta 121 bloques de 128 columnas en 118 expertos (todos en `w2`) donde el residuo no bajo el error, de unos 6,26 millones de bloques. El numero `proxy_err` de los registros EXL3 no es comparable: los mismos expertos de 2 bits leen 0,0212 aqui y 0,0195 alli (mediana de `w1`); por `proxy_err`, los expertos EXL3 de 3 bits estan en 0,0047.

## Requisitos de hardware

- VRAM: no aplica directamente; el repositorio ocupa 340,8 GB en disco y se carga de forma selectiva por experto en el pool de residuos del motor ExpertAtlas.
- Configuraciones documentadas en la model card: 12 nodos con 8 TP + 4 Pendant (`exl3-3+mxfp4`, `exl3-3`, sin este repositorio), 8 nodos (`exl3-2+arq`, usa este repositorio) y 4 nodos (`exl3-1+2+arq`, usa este repositorio).
- GPU recomendadas: no disponible; el despliegue documentado es multi-nodo, no cabe en GPU de consumo.
- Cabe en consumer GPU: no.
- Opciones de despliegue: exclusivamente el paquete `fiore-labo/ExpertAtlas-Kimi-K3.1-Pro`; no soportado por vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Bits efectivos de expertos | Uso | Tamano |
|---|---|---|---|
| `fiore-lab/Kimi-K3.1-Pro-experts-EXL3-2bit` | 2 | Expertos base en memoria | No disponible en la informacion |
| **Este repositorio (ARQ-R1)** | 2 + 1 = 3 | Residuo para expertos activos | 340,8 GB (1.472 ficheros) |
| `fiore-lab/Kimi-K3.1-Pro-experts-ARQ-R2-4bit` | 2 + 2 = 4 | Residuo de dos slots | No disponible en la informacion |
| `fiore-lab/Kimi-K3.1-Pro-experts-EXL3-3bit` | 3 | Expertos completos de 3 bits (12 nodos) | No disponible en la informacion |
| `fiore-lab/Kimi-K3.1-Pro-experts-EXL3-1bit` | 1 | Expertos base para 4 nodos | No disponible en la informacion |

## Limitaciones y advertencias

- No es un modelo autonomo: no tiene `config.json` ni tokenizador y nada en exllamav3 o transformers lo lee.
- Depende de dos artefactos adicionales: el repositorio de expertos EXL3 de 2 bits y el motor ExpertAtlas-Kimi-K3.1-Pro.
- La licencia `kimi-k3.1-pro-license` (etiqueta `other`) impone restricciones que deben revisarse en el fichero `LICENSE` antes de cualquier uso comercial; no se detallan condiciones en la informacion disponible.
- El error de reconstruccion es una metrica ponderada por Hessiana, no una garantia de calidad de tarea; no hay benchmarks que la respalden.
- 121 bloques en 118 expertos de `w2` no mejoran con R1, lo que indica degradacion localizada.
- Los registros de 6.632 expertos (`reused_r2: true`) no contienen numeros R2 propios; estan en los registros del repositorio R2.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el ecosistema de herramientas que lo consume es minimo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-ARQ-R1-3bit
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Expertos EXL3 de 2 bits: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-EXL3-2bit
- Expertos EXL3 de 3 bits: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-EXL3-3bit
- Expertos EXL3 de 1 bit: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-EXL3-1bit
- Residuo ARQ R2 de 4 bits: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-ARQ-R2-4bit
- Motor ExpertAtlas: https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro
