# gomjota/faro-v6-minigolfo-s101

## Resumen

Faro v6 (variante Minigolfo, semilla 101) es un modelo de lenguaje causal de arquitectura propia presentado por gomjota a la competicion Parametro Golfo, en su categoria/track Minigolfo. El modelo se entrenó estrictamente sobre las primeras 500.000 filas del conjunto de datos `rubenfb23/parametro-golfo-train` en revision `afaac338583a34e7437504a26f2bfb12f7424285`, en orden secuencial fijo y con repeticiones declaradas, alcanzando 1.888 millones de tokens procesados.

Su relevancia reside en dos factores: por un lado, es un ejemplo extremo de eficiencia, ya que entrena un MoE fino de 331,3 millones de parametros totales con solo 26,25 millones de parametros activos por token en una unica GPU NVIDIA L40S durante unas 12,3 horas; por otro, logra un BPB ponderado de 0,9859 en el mejor checkpoint (`ck_075`) para el grupo linguistico es/ca/gl/eu, evaluado con el benchmark oficial `spanislm_bpb_heldout` (exam v1.2).

La arquitectura combina 14 capas, atencion desacoplada Q=256/KV=128 con GQA y RoPE, MoE de 48 expertos con top-3 en todas las capas, memoria lexica a nivel de byte con 8 tablas hash coprimas, lectores lexicos separados estilo OSR y ramas de salida ROSA con enrutado adaptativo. La longitud de contexto es de 1.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE fino en las 14 capas, atencion desacoplada Q=256/KV=128 (GQA 4/2), convoluciones causales Canon, Delta Block attention residuals, memoria lexica byte-level y ramas ROSA |
| Parametros totales | 331.297.916 |
| Parametros activos | 26.250.716 (por token) |
| Longitud de contexto | 1.000 tokens |
| Tipos de cuantizacion | no disponible (solo se documenta entrenamiento en BF16 y evaluacion en FP32) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con `model_faro.py` para `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Faro v6 es un MoE de 14 capas, ancho 320, con atencion desacoplada (Q=256, KV=128), GQA 4/2, head dimension 64, RoPE, normalizacion QK, XSA, gate por cabeza, residual de valor, GatedV con `SiLU(V)`, saltos de canal tipo U-Net y convoluciones causales Canon A/B/C/D. Incluye Delta Block attention residuals con fuente nula y claves de enrutado de 80 dimensiones. Cada una de las 14 capas incorpora un MoE fino con 48 expertos de ancho 256, enrutado top-3 con pesos normalizados por sigmoide, experto compartido con gate de ancho 448, activaciones Spline-KAN7 C1 y doble equilibrado (sesgo de router y perdida auxiliar).

Ademas, el modelo incorpora una memoria lexica ancha a nivel de byte compuesta por 8 tablas hash coprimas de 262.144 x 96 entradas con decodificacion UTF-8 ByteLevel estricta, mas una tabla unigram independiente de 16.384 x 32. Sobre esa memoria opera un lector lexico separado estilo OSR con filtro emparejado, gates de contexto, convolucion causal depthwise y PLE de bajo rango (rango 32 n-gram y rango 16 unigram) en las capas 1 a 13. Las ramas de salida ROSA se aplican a dos profundidades (hasta 6-gramas brutos en la capa 0, canonica/contextual en profundidad media) junto con punteros multicapa de 4 cabezas, ramas exactas de sufijo con descuento absoluto aprendido, ramas de 5-6 gramos con skip, rama canonica de sufijo y un enrutador adaptativo de 14 estadisticas, calibracion de logits y z-loss auxiliar.

El entrenamiento se realizo con el optimizador NorMuon V4 para matrices por bloques (NS-5 en tronco, NS-3 en expertos, Cautious WD 0.02) y AdamW para tablas dispersas, proyecciones y cabeza. El ajuste de tasa de aprendizaje es WSD con `1 - sqrt`, con un 40% de decaimiento y suelo de 0.005, EMA de 0.002, batch de 128 y Domain Annealing en dos fases con `global_rw_norm` y atenuacion de z-loss durante la cooldown. Se usaron 1.888.000 filas en orden secuencial fijo con 1.388.000 repeticiones declaradas (`row_index mod 500.000`), alcanzando 1.888.000.000 tokens. El computo declarado es de 2,97 x 10^17 FLOPs (limite 3 x 10^17). Se entreno en una NVIDIA L40S (g6e.xlarge, spot) con BF16 y evaluacion en FP32, ~22,9 GiB de VRAM pico, ~12,3 horas GPU y ~42.589 tokens/s.

## Capacidades

- Generacion de texto autorregresiva en es, ca, gl y eu con contexto de 1.000 tokens.
- Modelado de lenguaje a nivel de byte/subword con tokenizer oficial `spanislm-16k-baseline` (vocabulario 16.384).
- Modelado de secuencias con memoria lexica de n-gramas hasta 6 (ramas ROSA), util para completar sufijos y copiar entidades.
- Capacidad de adaptacion a dominios especificos mediante las ramas de salida y el enrutador adaptativo de 14 estadisticas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al grupo iberico (castellano, catalan, gallego y euskera).

## Casos de uso

- Evaluacion comparativa en el track Minigolfo: reproduccion de los resultados oficiales BPB con `lm-eval==0.4.13` y `spanislm_bpb_heldout`, usando los checkpoints `ck_010` a `ck_100`.
- Investigacion sobre arquitecturas MoE de grano fino en regimen de bajo computo: el modelo sirve como base reproducible (semilla, revision de dataset y orden fijo documentados) para estudiar top-3 routing, doble equilibrado y Spline-KAN en modelos de ~330 M de parametros.
- Estudio de eficiencia computacional: permite validar tecnicas como NorMuon V4, WSD y Domain Annealing con un presupuesto declarado de 2,97 x 10^17 FLOPs en una sola L40S.
- Modelado de lenguaje para lenguas ibericas de bajos recursos en investigacion academica: el peso de 0,20 por idioma en la metrica ponderada obliga a equilibrar es, ca, gl y eu, lo que lo hace util para experimentos de multilingual adaptation en estas lenguas.
- Estudio de mecanismos de memoria lexica byte-level: las 8 tablas hash y el lector OSR con PLE permiten investigar memorizacion de n-gramas y copia de entidades, frente a modelos que confian unicamente en embeddings aprendidos.
- Base para fine-tuning ligero en tareas de completado y generacion corta (hasta 1.000 tokens) en castellano, dado su tamano reducido activo (26,25 M) y licencia Apache 2.0.
- Evaluacion de tecnicas de calibracion de logits y z-loss en modelos generativos: el checkpoint incluye logit calibration y z-loss auxiliar documentados en la model card.

## Benchmarks y rendimiento

Resultados oficiales de `spanislm_bpb_heldout` (exam v1.2), evaluados con `lm-eval==0.4.13` en FP32, `prefix_token_id=1`, `max_length=1000`. BPB ponderado = 0,40 x ES + 0,20 x CA + 0,20 x GL + 0,20 x EU. Menor BPB es mejor.

| Checkpoint | Tokens | ES (0,40) | CA (0,20) | GL (0,20) | EU (0,20) | BPB ponderado |
|---|---:|---:|---:|---:|---:|---:|
| `ck_010` | 188.800.000 | 1,0160 | 1,1318 | 1,1852 | 1,2943 | 1,1287 |
| `ck_025` | 472.000.000 | 0,9261 | 1,0215 | 1,0774 | 1,1673 | 1,0237 |
| `ck_050` | 944.000.000 | 0,9021 | 0,9885 | 1,0474 | 1,1323 | 0,9945 |
| `ck_075` | 1.416.000.000 | 0,8939 | 0,9768 | 1,0390 | 1,1258 | **0,9859** |
| `ck_100` | 1.888.000.000 | 0,9001 | 0,9974 | 1,0634 | 1,1587 | 1,0040 |

`ck_075` es el punto de mejor rendimiento; `ck_100` muestra sobreajuste ligero (BPB ponderado empeora de 0,9859 a 1,0040). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

Metricas de entrenamiento: 42.589 tokens/s, 12,3 horas GPU, VRAM pico ~22,9 GiB, 2,97 x 10^17 FLOPs declarados (limite 3 x 10^17).

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,66 GB para pesos FP32 (331,3 M parametros x 4 bytes), ~0,33 GB en BF16, ~0,17 GB en INT8. El contexto de 1.000 tokens anade una carga despreciable frente a los pesos.
- El tamano del repositorio es de 6,6 GB (los 5 checkpoints mas codigo y tokenizers); cada checkpoint individual es sustancialmente menor.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3090, RTX 4090, RTX 4080) es sobrada. El propio autor entreno en una L40S con ~22,9 GiB pico, pero la inferencia del checkpoint serializado cabe en GPUs de 8 GB o menos.
- Tambien ejecutable en CPU con `transformers` y pesos en FP32, dado el tamano reducido.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (unico metodo documentado en la model card; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput en inferencia: no disponibles en la informacion proporcionada (solo se reporta 42.589 tokens/s durante entrenamiento en L40S).
- El codigo `model_faro.py` es autocontenido, lo que simplifica el despliegue pero exige `trust_remote_code=True`, con las precauciones de seguridad habituales.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Faro v6 Minigolfo s101 | 331,3 M | 26,25 M | 1.000 | es, ca, gl, eu | Apache 2.0 | HF `gomjota/faro-v6-minigolfo-s101` |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay modelos comparables identificables a partir de la informacion proporcionada (el track Parametro Golfo Minigolfo no lista otros modelos de referencia). Se recomienda comparar contra otros participantes del track una vez publicados.

## Limitaciones y advertencias

- Longitud de contexto muy corta (1.000 tokens): no apto para conversaciones multi-turno largas, documentos extensos ni tareas que requieran contexto amplio.
- El modelo entrenó solo sobre las primeras 500.000 filas (con repeticiones) de un unico dataset y en orden fijo, por lo que puede presentar sesgos de dominio y sobreajuste a la distribucion especifica de `rubenfb23/parametro-golfo-train`.
- `ck_100` sobreajusta respecto a `ck_075` (BPB ponderado sube de 0,9859 a 1,0040); para uso general se recomienda `ck_075`.
- El modelo esta disenado para minimizar BPB en es/ca/gl/eu; su comportamiento en otros idiomas o en tareas de instruccion no esta documentado.
- Riesgo de alucinacion: es un modelo de lenguaje pequeno y de contexto corto; no se documenta entrenamiento con RLHF, DPO ni filtros de seguridad, por lo que puede generar contenido inventado o inapropiado.
- No se documenta soporte de instrucciones, chat, tool calling ni agentes: es un modelo base, no un asistente.
- Requiere `trust_remote_code=True` para ejecutar `model_faro.py`; la revision del codigo es obligatoria antes de cargarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, siempre que se cumplan sus condiciones (atribucion y aviso de licencia).
- El tamano del repositorio (6,6 GB) incluye los cinco checkpoints; descargar solo una subcarpeta via `subfolder=ckpt` es la via recomendada para evitar descargas excesivas.
- El evaluador utiliza valores exactos de `prefix_token_id=1` y `max_length=1000`; desviarse de ellos invalida la comparabilidad con los resultados oficiales publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gomjota/faro-v6-minigolfo-s101
- Dataset de entrenamiento: `rubenfb23/parametro-golfo-train` (revision `afaac338583a34e7437504a26f2bfb12f7424285`)
- Archivos de configuracion y evaluacion en el repo: `results.json`, `summary.json`, `weighted_bpb.txt`, `config.json` y `model_faro.py` dentro de cada `ck_XXX`
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
