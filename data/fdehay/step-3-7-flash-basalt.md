# fdehay/Step-3.7-Flash-Basalt

## Resumen

Step-3.7-Flash-Basalt es un empaquetado en formato Basalt del modelo Step-3.7-Flash de StepFun, un transformer de tipo mixture-of-experts (MoE) orientado a razonamiento y tool calling. El pack lo publica el usuario fdehay a partir del GGUF oficial Q3_K_M de StepFun y conserva los blobs K-quant nativos: 42 capas MoE con expertos enrutados en Q3_K/Q4_K. El contenedor Basalt no ejecuta los sidecars MTP/NextN ni Step3VL, por lo que no hay decodificacion especulativa ni entrada de imagen en este empaquetado.

El modelo subyacente es un transformer de 45 capas con 12 capas de atencion completa y 33 de ventana deslizante, 288 expertos enrutados (8 activos por token) mas un experto compartido, y un contexto entrenado de 262.144 tokens. El pack esta pensado para servir el modelo con el motor Basalt en una sola GPU Blackwell (sm_120) o repartido en dos tarjetas, manteniendo la seccion de expertos enrutados (84 GiB) en RAM de host con una cache LRU en VRAM.

La relevancia de este pack es practica: permite ejecutar un MoE grande en cuantizacion Q3_K_M con una calidad medida frente a BF16 (PPL 2,0004 frente a 1,6432, ratio 1,2174; mismo top-1 en el 87,10% de los tokens). La licencia es Apache-2.0, heredada del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (12 capas full-attention, 33 sliding-window) |
| Parametros totales | no disponible |
| Parametros activos | 8 expertos enrutados de 288 mas 1 experto compartido por token (numero de parametros no disponible) |
| Longitud de contexto | 262.144 tokens entrenados; 8.192 configurados por defecto en `basalt serve` |
| Tipos de cuantizacion | Q3_K_M (expertos enrutados en Q3_K/Q4_K; K-quants no-expertos segun el GGUF original) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (contenedor propio); origen GGUF Q3_K_M de 3 shards |
| Tamano del repo | 108,3 GB |
| Tamano del pack | 101.713.548.783 bytes (sha256 `4108fd2f751f37c1d418001ea50925548b86ebc8568ae338d00ed65a8b5856e3`) |
| Capas | 45 |
| Expertos | 288 enrutados, 8 activos por token, 1 compartido |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 45 capas que combina 12 capas de atencion completa con 33 capas de atencion de ventana deslizante. El enrutamiento MoE selecciona 8 de 288 expertos por token, ademas de un experto compartido siempre activo. El contexto entrenado alcanza los 262.144 tokens. El pack incluye los sidecars MTP/NextN y Step3VL como secciones GGUF completas, pero Basalt no los ejecuta: no hay decodificacion especulativa ni procesamiento de vision en tiempo de inferencia.

El pack se genera con el conversor del fork `step35` del motor Basalt a partir del GGUF oficial Q3_K_M de StepFun y del `mmproj` de vision y el GGUF MTP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo original en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: el modelo base esta etiquetado como `reasoning`; el renderizador ChatML de Basalt incluye controles de razonamiento.
- Tool calling: soporte de streaming de llamadas a herramientas segun el renderizador ChatML de Basalt.
- Agentes y razonamiento multi-paso: no confirmado en la informacion disponible; el sidecar MTP/NextN existe en el pack pero no se ejecuta.
- Capacidades multilingues: no disponible.
- Vision: el sidecar Step3VL esta almacenado en el pack, pero no se ejecuta; no hay entrada de imagen.
- Decodificacion especulativa: no disponible en este empaquetado (MTP/NextN presente pero inactivo).

## Casos de uso

- Razonamiento y generacion de texto en local: el pack permite servir un MoE de 45 capas en cuantizacion Q3_K_M con Basalt, manteniendo los expertos enrutados en RAM de host y una cache LRU en VRAM, lo que hace viable ejecutarlo en una sola GPU Blackwell de 16 GB.
- Asistentes con tool calling: el renderizador ChatML de Basalt soporta streaming de llamadas a herramientas, adecuado para integrar el modelo en flujos de automatizacion que invocan APIs externas.
- Procesamiento de documentos largos: con 262.144 tokens de contexto entrenado (8.192 configurados por defecto en `basalt serve`), el modelo puede manejar conversaciones o documentos extensos si se eleva `--max-context` y se dispone de memoria suficiente.
- Despliegue en hardware de consumo: con una RTX 5070 Ti (16 GB) se han realizado las mediciones de calidad del pack, lo que indica que el modelo es ejecutable en GPUs consumer de gama alta con el reparto de expertos en RAM.
- Reparto en dos tarjetas: la opcion `--gpu-mode split` permite distribuir capas entre dos GPUs, util para entornos con dos tarjetas de VRAM moderada.
- Evaluacion de calidad de cuantizacion: el pack incluye el fichero de referencia KLD y la herramienta `ppl_gate.py` para reproducir la comparacion frente a BF16, util en pipelines de validacion de cuantizaciones.

## Benchmarks y rendimiento

Calidad medida en Wikitext-2 (100 chunks de 512 tokens, posiciones 256-510, ventanas teacher-forced de tres, 25.500 filas puntuadas, RTX 5070 Ti a 300 W) frente al GGUF BF16 oficial de nueve shards via el fork step3.7 de llama.cpp (`8f34864`):

| Metrica | Valor |
|---|---|
| PPL del pack | 2,0004 +/- 0,0184 |
| PPL base BF16 | 1,6432 +/- 0,0129 |
| Ratio PPL | 1,2174, IC 95% bootstrap [1,1974, 1,2387] |
| KLD media (base a pack) | 0,22872, IC 95% [0,21224, 0,24523] |
| KLD mediana / p99 / max | 0,02205 / 2,4961 / 10,4256 |
| Mismo top-1 | 87,10%, IC 95% [86,16%, 88,02%] |
| Cambio absoluto medio del log-prob del top-1 base | 0,28826 |

La diferencia incluye tanto la cuantizacion Q3_K_M como la ruta de matvec con cuantizacion de activaciones de Basalt; el autor no la presenta como equivalencia con BF16. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la seccion de expertos enrutados (84 GiB) reside en RAM de host con cache LRU en VRAM; los pesos densos y la KV cache ocupan VRAM. Las mediciones se realizaron con una tarjeta de 16 GB.
- GPU recomendadas: una GPU Blackwell (sm_120), o dos tarjetas con reparto de capas (`--gpu-mode split`). Se ha usado una RTX 5070 Ti a 300 W para las mediciones.
- GPU consumer: si, en tarjetas Blackwell de 16 GB como la RTX 5070 Ti, con los expertos en RAM de host.
- Opciones de despliegue: motor Basalt (`basalt serve`), con `--max-context` y `--gpu 0,1 --gpu-mode split` para dos tarjetas.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- RAM de host: debe alojar la seccion de expertos enrutados de 84 GiB, ademas de lo que no quepa en VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Step-3.7-Flash-Basalt | no disponible (MoE, 288 expertos, 8 activos) | 262.144 entrenados | Q3_K_M | Apache-2.0 | Basalt |
| Step-3.7-Flash (original) | no disponible | 262.144 | BF16 | Apache-2.0 | GGUF/safetensors |
| Step-3.7-Flash-GGUF (oficial) | no disponible | 262.144 | Q3_K_M entre otras | Apache-2.0 | GGUF |

No se dispone de datos de benchmarks estandar del modelo base ni de alternativas de la misma categoria en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- El pack no ejecuta los sidecars MTP/NextN ni Step3VL: no hay decodificacion especulativa ni entrada de imagen, aunque las secciones esten presentes.
- La calidad difiere de BF16: ratio de PPL 1,2174 y mismo top-1 en el 87,10% de los tokens; no debe asumirse equivalencia con el modelo en BF16.
- La seccion de expertos enrutados (84 GiB) requiere RAM de host suficiente; el rendimiento depende de la cache LRU en VRAM.
- El contexto por defecto en `basalt serve` es de 8.192 tokens; usar los 262.144 entrenados exige elevar `--max-context` y disponer de memoria para la KV cache.
- El motor Basalt y el conversor estan en una rama de fork (`step35`) descrita por el autor como trabajo en curso, no necesariamente destinada a un PR.
- Idiomas soportados no disponibles; sesgos conocidos y riesgo de alucinacion no documentados en la informacion proporcionada.
- Licencia Apache-2.0 heredada del modelo fuente; el pack deriva de los GGUF publicados por StepFun.

## Enlaces

- Hugging Face: https://huggingface.co/fdehay/Step-3.7-Flash-Basalt
- Modelo base: https://huggingface.co/stepfun-ai/Step-3.7-Flash
- GGUF oficial: https://huggingface.co/stepfun-ai/Step-3.7-Flash-GGUF
- Fork de Basalt (rama `step35`): https://github.com/fdehay/basalt/tree/step35
