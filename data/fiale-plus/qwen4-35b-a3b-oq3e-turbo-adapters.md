# fiale-plus/Qwen4-35B-A3B-oQ3e-turbo-adapters

## Resumen

Qwen4-35B-A3B-oQ3e-turbo-adapters es un repositorio de adaptadores opcionales de pesos (LoRA, cabezales de borrador especulativo y overlays de cuantizacion) publicado por el usuario fiale-plus para el modelo Qwen4-35B-A3B de Qwen, en su variante cuantizada oQ3e preparada para Apple Silicon. No es un modelo base independiente: es un conjunto de complementos que se aplican sobre los pesos ya cuantizados de `mlx-community/Qwen4-35B-A3B-oQ3e-mtp`, generados con la herramienta oMLX v0.8.5 a partir de `Qwen/Qwen4-35B-A3B`.

El repositorio agrupa cuatro componentes principales: un drafter especulativo DFlash2 de bloque 8 entrenado on-policy con QAT (790,33 MB), un cabezal MTP destilado de 31,54 MB, un overlay QAT de 5 bits para las puertas GDN (346,05 MB) y una LoRA de rango 16 para acortar las cadenas de razonamiento (22,64 MB). Todos ellos estan pensados para el runtime `qwen4-m3pro-turbo`, que ejecuta los pesos oQ3e originales por defecto y activa cada adaptador de forma opt-in mediante flags como `--dflash`, `--mtp-override`, `--attn-override` o `--lora`.

Su relevancia radica en que demuestra un flujo de ajuste y aceleracion de inferencia completamente local sobre Apple Silicon (M3 Pro de 36 GiB), sin coste de computo en la nube en varias de las fases, y con mejoras medibles de velocidad de decodificacion (hasta 134,1 tok/s de pico en HumanEval+) y de longitud de razonamiento (-28,7 % en `public180`). La licencia es Apache 2.0 y el formato de pesos es safetensors en MLX/PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4 MoE) con capas Gated DeltaNet (GDN) y atencion QSA; adaptadores LoRA y drafter DFlash2 sobre el modelo base |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); adaptadores: drafter 790,33 MB, overlay GDN 346,05 MB, cabezal MTP 31,54 MB, LoRA 22,64 MB |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible (el drafter usa ventana de 2048 y el head MTP una shortlist de 96K, pero no se especifica el contexto del modelo base) |
| Tipos de cuantizacion | oQ3e (base), Q4_g64 + Q8 (drafter en RAM), 5-bit group-64 (overlay GDN), 8-bit (proyecciones GDN originales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX nativo, oMLX/mlx y PEFT) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos, que combina capas de atencion QSA con capas Gated DeltaNet (GDN) en un tronco de 40 capas. Sobre esa base, este repositorio aporta adaptadores entrenados de forma independiente:

- El drafter DFlash2 v3 es una red de 5 capas con seleccion de candidatos bilineal (`selector_top_k=16`, `block_size=8`, `window=2048`) que predice bloques de 8 tokens para decodificacion especulativa. Se destilo on-policy en dos rondas (2,05 CU en Colab L4 y 0,00 CU en Apple M3 Pro MPS) sobre 650 secuencias disjuntas y 136.139 tokens generados, con QAT STE en Q4_g64 + Q8. Mejoro `R_sel` de 4,43 a 5,25 (+18,4 %) y la supervivencia a k=7 de 27,5 % a 41,5 % (+14,0 pp).
- El cabezal MTP v2 (R5) es un cabezal denso destilado con LSQ + KL sobre 62 tensores, manteniendo congelados expertos enrutados, embeddings y el `lm_head` de shortlist de 96K. Solo cambia el borrador, nunca la distribucion objetivo.
- El overlay GDN v2 aplica QAT de 5 bits con grupo 64 sobre 180 tensores (30 capas GDN x `in_proj_z` + `out_proj`), sustituyendo proyecciones de 8 bits y reduciendo unos 180 MiB de ancho de banda de pesos por paso.
- La LoRA de razonamiento corto (r=16, FP16 sin fusionar) cubre las 40 capas de atencion del tronco (100 proyecciones QSA/GDN) y se entreno en MLX sobre 149 trazas compactas autogeneradas por Qwen4, sin datos de terceros.

El runtime `qwen4-m3pro-turbo` v4.1.0 anade ademas `ThinkLoopGuard` con ventana y seguridad matematica, `Quorum` de pluralidad irreversible por lotes, estadisticas locales `DeepConf`, `RadixPrefixCache` en DAG con GDN en FP16 y decodificacion Metal 4 por lotes de B=1 a 8.

## Capacidades

- Generacion de texto y razonamiento de cadena larga sobre el modelo base Qwen4-35B-A3B.
- Decodificacion especulativa acelerada mediante el drafter DFlash2 (bloque 8) y el cabezal MTP destilado.
- Razonamiento compacto opcional con la LoRA r=16, que reduce la longitud de las cadenas think (etiquetas think) un 28,7 % en `public180` con `reasoning_effort="low"`.
- Cuantizacion QAT de proyecciones GDN a 5 bits para reducir ancho de banda de memoria en Apple Silicon.
- Ejecucion local en Metal/MLX con lotes B=1..8 y cache de prefijos en DAG.
- Exportacion de LoRA entre formatos nativo, oMLX/mlx y PEFT mediante `export_hf_lora.py`.
- Eliminacion de tensores de vision no usados (333 tensores `vision_tower.*`, -0,832 GiB) con `strip_vision_mlx.py`.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia local acelerada en Mac: usar el drafter DFlash2 con `--dflash` para elevar el throughput de decodificacion hasta 115,0 tok/s de mediana (134,1 de pico) en HumanEval+ y 104,4 tok/s en BFCL v3 sobre un M3 Pro de 36 GiB.
- Generacion de codigo asistida en el portatil: combinar el modelo base con el drafter especulativo para completar funciones y pruebas unitarias con baja latencia, aprovechando la ventana de 2048 del drafter y la cache de prefijos en DAG.
- Razonamiento con presupuesto de tokens ajustado: activar la LoRA r=16 con `reasoning_effort="low"` para acortar cadenas de pensamiento en tareas de clasificacion o respuestas factuales, con un 1,25x de velocidad de pared.
- Despliegue en memoria limitada: aplicar el overlay GDN de 5 bits (`--attn-override`) para recortar unos 180 MiB de ancho de banda por paso en Macs de 36 GiB con presion de memoria.
- Reduccion del peso en disco: ejecutar `strip_vision_mlx.py --dry-run` y luego sin `--dry-run` para eliminar 0,832 GiB de tensores de vision no usados del paquete oQ3e.
- Interoperabilidad con ecosistemas MLX y PEFT: convertir la LoRA entre formatos con `export_hf_lora.py` para cargarla en oMLX (`LoRALinear`) o en Hugging Face PEFT (`Qwen4ExpForConditionalGeneration`).
- Evaluacion de decodificacion especulativa: usar el cabezal MTP R5 (`--mtp-override`) para comparar tasas de aceptacion y supervivencia a k=7 frente al cabezal R3 original.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Throughput mediano en HumanEval+ | 115,0 tok/s | Con drafter DFlash2 v3 |
| Throughput pico en HumanEval+ | 134,1 tok/s | Con drafter DFlash2 v3 |
| Throughput mediano en BFCL v3 | 104,4 tok/s | Con drafter DFlash2 v3 |
| `R_sel` held-out | 4,43 -> 5,25 (+18,4 %) | Drafter DFlash2 v3 |
| Supervivencia k=7 | 27,5 % -> 41,5 % (+14,0 pp) | Drafter DFlash2 v3 |
| Reduccion de cadena think | -28,7 % en `public180` | LoRA r=16, `reasoning_effort="low"` |
| Reduccion de cadena think | -11,8 % en `blind_380` | LoRA r=16 |
| Delta direccional en 380 tareas ciegas | -1,84 pp (p=0,324, no concluyente) | LoRA r=16, guards desactivados |
| Coste por paso M=4 | +1,10 ms | LoRA r=16 |
| Paridad greedy historica | 169/256 coincidencias | Drafter DFlash2 v3 |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, etc.) del modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo base oQ3e mas los adaptadores requiere un Mac con al menos 36 GiB de memoria unificada; el entrenamiento de la LoRA alcanzo 21,7 GB de pico de RAM con 0 swap.
- GPU recomendadas: Apple Silicon (M3 Pro de 36 GiB validado); el drafter se destilo parcialmente en Colab L4 (NVIDIA) y el overlay GDN en Colab L4.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de 36 GiB o superiores; no se documenta soporte en RTX 4090 ni otras GPU consumer NVIDIA.
- Opciones de despliegue: runtime `qwen4-m3pro-turbo` v4.1.0 (MLX/Metal), oMLX v0.8.5 para carga de LoRA, y exportacion a PEFT para Hugging Face.
- Latencia y throughput: 115,0 tok/s mediano y 134,1 de pico en HumanEval+; 104,4 tok/s mediano en BFCL v3; +1,10 ms por paso M=4 al activar la LoRA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-turbo-adapters (este repo) | 35B totales / 3B activos (base) | no disponible | 115-134 tok/s en HumanEval+ con drafter | Apache 2.0 | Hugging Face, MLX/PEFT |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| mlx-community/Qwen4-35B-A3B-oQ3e-mtp | 35B / 3B activos (cuantizado oQ3e) | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos base para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al heredar el comportamiento del modelo base Qwen4-35B-A3B, puede presentar los sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la LoRA de razonamiento corto podria incrementar el riesgo al reducir la cadena de pensamiento.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto del modelo base ni los idiomas soportados; el drafter DFlash2 usa una ventana de 2048.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los adaptadores dependen del modelo base Qwen4-35B-A3B, cuya licencia debe verificarse por separado.
- El drafter DFlash2 es opt-in porque la paridad greedy historica fue de 169/256 coincidencias (posible deriva por orden de acumulacion en FP) y anade presion de memoria en Macs de 36 GiB.
- El delta de la LoRA en 380 tareas ciegas (-1,84 pp, p=0,324) no es estadisticamente concluyente.
- El overlay GDN de 5 bits es una modificacion con perdida de los pesos objetivo y debe activarse de forma consciente.
- El cabezal MTP solo cambia el borrador, no la distribucion objetivo, pero su eficacia depende del runtime compatible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un proyecto muy reciente y poco validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fiale-plus/Qwen4-35B-A3B-oQ3e-turbo-adapters
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante cuantizada oQ3e con MTP: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ3e-mtp
- Runtime qwen4-m3pro-turbo: https://github.com/fiale-plus/qwen4-m3pro-turbo
- Herramienta oMLX: https://github.com/jundot/omlx
