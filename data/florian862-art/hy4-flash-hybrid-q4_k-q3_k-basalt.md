# florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt

## Resumen

Hy4-flash Hybrid Q4_K/Q3_K es un empaquetado comunitario cuantizado del modelo multimodal tencent/Hy4-flash, un transformer de mezcla de expertos (MoE) de 220B parametros totales y 12B activos desarrollado por Tencent. Esta variante, publicada por el usuario florian862-art, aplica cuantizacion hibrida Q4_K en 25 capas y Q3_K en 16 capas para reducir el peso en disco a 139,70 GiB y la RAM cargada a unos 78,2 GiB, manteniendo compatibilidad total con el motor Basalt sin necesidad de parches.

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamano en hardware de consumo o estaciones de trabajo con 64-96 GiB de RAM, ofreciendo una alternativa mas ligera que el pack oficial NVFP4 (que requiere hardware Blackwell). La arquitectura subyacente combina atencion transformer con capas MoE, vision por SigLIP2 y un drafter DFly2 para decodificacion especulativa, con soporte de entrada imagen-texto.

Es relevante ahora porque permite ejecutar un modelo de 220B parametros con 12B activos en GPUs Ada/Ampere (RTX 3090, 4090) y en sistemas con RAM moderada, mediante volcado parcial de expertos a NVMe SSD. La cuantizacion es determinista y sin calibracion, construida directamente desde el checkpoint BF16 oficial de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (imagen-texto), con vision SigLIP2 y drafter DFly2 |
| Parametros totales | 220B |
| Parametros activos | 12B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (25 capas), Q3_K (16 capas), Q8_0 (densas), BF16 (head, vision, drafter), F8_E4M3_RAW (Engram) |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | .basalt v2 (archivo autocontenido) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4-flash es un transformer de mezcla de expertos con 220B parametros totales y 12B activos por token, disenado para tareas multimodales de imagen a texto. Incorpora un codificador visual SigLIP2 y un drafter DFly2 para decodificacion especulativa, ademas de una tabla Engram de 59,01 GiB que permanece mapeada en memoria (mmap) sobre SSD. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Esta variante concreta no reentrena el modelo: es una cuantizacion determinista y sin calibracion (sin datos `imatrix`) construida directamente desde los 148 shards del checkpoint BF16 oficial de Tencent. Se aplica Q4_K a 25 capas y Q3_K a las 16 capas menos sensibles (L09-16, L34-41), con Q8_0 en capas densas y BF16 en head, vision y drafter. El resultado pesa 139,70 GiB en disco y carga unos 78,2 GiB (71,0 GiB en RAM host + 7,2 GiB en GPU), con todos los digests SHA-256 de las 12 secciones verificados.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto, gracias al codificador SigLIP2.
- Razonamiento de multiples pasos y agentes, apoyado en el drafter DFly2 para decodificacion especulativa.
- Generacion de codigo y matematicas (capacidad heredada del modelo base; sin benchmarks especificos en la informacion disponible).
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con tool calling / function calling: no confirmada en la informacion disponible.
- Modo thinking: no confirmado en la informacion disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Despliegue local de un MoE multimodal de 220B en estaciones de trabajo con 96 GiB de RAM: el pack cabe 100% residente en RAM+VRAM sin lecturas de expertos desde SSD, lo que permite servir inferencia imagen-texto con latencia estable.
- Servicio de vision por computacion en produccion: al aceptar entrada imagen-texto, puede usarse para etiquetado, descripcion de imagenes o extraccion de informacion de documentos escaneados en pipelines internos.
- Atencion al cliente multimodal en ingles y chino: el modelo puede gestionar conversaciones con imagenes adjuntas (capturas, fotos de producto) en entornos con hardware de gama alta.
- Prototipado en GPUs de consumo: con 64 GiB de RAM y una GPU de 24-32 GB (RTX 3090/4090), Basalt fija los expertos mas calientes en RAM y VRAM y deja solo los mas frios en NVMe, permitiendo experimentar con un modelo de 220B sin infraestructura de centro de datos.
- Decodificacion de alto rendimiento en 2x16 GB: con `--gpu-mode peer --peer-exclusive` se alcanzan 305 slots de expertos en VRAM, util para servir cargas de trabajo con requisitos de throughput (hasta 123,9 t/s en modo estructurado).
- Investigacion sobre cuantizacion: sirve como referencia para estudiar el impacto de Q3_K sin calibracion en capas seleccionadas, con metricas KLD y Top-1 publicadas frente al pack oficial NVFP4.
- Entornos sin hardware Blackwell: al no depender de NVFP4, es adecuado para equipos con RTX 3090/4090 (Ada/Ampere) que necesitan ejecutar el modelo nativamente.

## Benchmarks y rendimiento

Mediciones con `basalt-bench --kld 100 --kld-t 1 --kld-base hy4flash-bf16-base.kld --kv fp8` (25.500 filas, PPL base 18,4162):

| Metrica | Este pack (Q4_K/Q3_K) | Stock NVFP4 | Q5_K/Q4_K | Q6_K/NVFP4 |
|---|---:|---:|---:|---:|
| KLD a 100 (media) | 0,23735 | 0,209 | 0,14435 | 0,13973 |
| p99 KLD | 3,7949 | ~3,21 | 2,4083 | 2,4752 |
| Top-1 | 85,08% | 86,14% | 88,86% | 89,29% |
| Tamano en disco | 139,70 GiB | 147,8 GiB | 159,7 GiB | 169,6 GiB |
| RAM+VRAM cargada | 78,2 GiB | 85,4 GiB | 98,2 GiB | 107,2 GiB |

Rendimiento de decodificacion publicado para este pack: 72,4 t/s en `conv`, 123,9 t/s en `struct`, 70,9 t/s en `prose` y 1.842 t/s en `pp16384`, con una tasa de acierto de cache de expertos en VRAM del 80,5%-85,3% usando 2x16 GB. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: ~7,2 GiB de componentes densos y drafter en GPU; los expertos enrutados (70,66 GiB) se reparten entre RAM y VRAM.
- RAM recomendada: 96 GiB para residencia total en RAM+VRAM (cero lecturas de SSD); 64 GiB con volcado parcial a NVMe (~16 GiB de expertos en SSD).
- GPUs recomendadas: RTX 3090 / 4090 (Ada/Ampere) y RTX 50-series (Blackwell); configuraciones de 1-2 GPUs de 16-32 GB.
- Cabe en GPU de consumo: si, con 2x16 GB se alcanzan 305 slots de expertos en VRAM y 80,5%-85,3% de acierto de cache.
- Opciones de despliegue: motor Basalt (stock, sin parches); PR #955 para aceleracion AVX2 en CPU y PR #1225 para el crash en modo split con 64 GB.
- Latencia y throughput: 72,4 t/s (conv), 123,9 t/s (struct), 70,9 t/s (prose), 1.842 t/s (pp16384).
- Almacenamiento: 139,70 GiB en disco; la tabla Engram de 59,01 GiB permanece en SSD via mmap.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD / Top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Q4_K/Q3_K) | 220B total / 12B activo | no disponible | 0,23735 / 85,08% | tencent-hy-license | Basalt stock |
| Hy4-flash NVFP4 oficial | 220B / 12B | no disponible | 0,209 / 86,14% | tencent-hy-license | Basalt stock (Blackwell) |
| Hy4-flash Q5_K/Q4_K | 220B / 12B | no disponible | 0,14435 / 88,86% | tencent-hy-license | Requiere PR #1239 |
| Hy4-flash Q6_K/NVFP4 | 220B / 12B | no disponible | 0,13973 / 89,29% | tencent-hy-license | Basalt stock |

No se dispone de comparacion con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible frente al pack oficial NVFP4: +0,028 de KLD medio y -1,06 pp de Top-1, atribuible al Q3_K sin calibracion en 16 capas.
- Solo soporta ingles y chino; no hay soporte documentado de castellano.
- La licencia tencent-hy-license debe revisarse antes de cualquier uso comercial; no es una licencia permisiva estandar.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en la model card.
- Longitud de contexto no especificada en la informacion disponible.
- En sistemas de 64 GiB de RAM, parte de los expertos reside en NVMe, lo que degrada la latencia frente a la residencia total.
- Requiere el motor Basalt; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Es un empaquetado no oficial de la comunidad; la integridad depende del SHA-256 publicado.
- En 64 GB con doble GPU en modo split es necesario aplicar el PR #1225 para evitar un fallo de copia de archivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Motor Basalt: https://github.com/jesdga95/basalt
- PR #955 (kernels AVX2 K-quant multi-token): https://github.com/jesdga95/basalt/pull/955
- PR #1225 (fix crash en split-mode): https://github.com/jesdga95/basalt/pull/1225
- PR #1239 (soporte Q5_K/Q4_K): https://github.com/jesdga95/basalt/pull/1239
- Pack oficial NVFP4: https://huggingface.co/jesdga/Hy4-flash-Basalt
- Pack Q5_K/Q4_K: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q5_K-Q4_K-Basalt
- Pack Q6_K/NVFP4: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt
