# LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-Pruned-14336-Neutrino

## Resumen

Temple-Medium-Muse-Glimmer-1.5-Pruned-14336-Neutrino es una variante afinada (fine-tune) del modelo podado `mkurman/muse-glimmer-1.5-pruned-14336`, publicada por el usuario LeonidasTGBU dentro de la familia "Temple Models". El modelo tiene 12.880.823.296 parametros segun los metadatos del Hub y un repositorio de 66,0 GB, e incluye artefactos de cuantizacion propietarios (NVFP4, SuperTern-v3.5) ademas de los pesos en BF16.

La ficha publicada describe una "soup" de pesos con coeficiente alpha=0,70 verificada contra la base, junto con varios componentes tecnicos adicionales: "engram-v2", "ws-loop", un borrador de decodificacion especulativa (`dflash_drafter.pt`) y un formato de cuantizacion llamado SuperTern-v3.5. Se declara licencia Apache 2.0 y soporte solo en formato safetensors.

Su relevancia es limitada y experimental: se trata de un modelo de investigacion con muy poca traccion (48 descargas, 1 like en el momento de la consulta), sin pipeline declarado, sin idiomas especificados y con resultados de benchmark muy por debajo de los modelos frontera actuales (entorno al 49,6 % de media macro en tres pruebas). Es interesante como caso de estudio de tecnicas de poda y cuantizacion agresivas, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (deducida de los tags `muse_glimmer` y del modelo base; detalles no disponibles) |
| Parametros totales | 12.880.823.296 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (46,82 GB), NVFP4 (20,26 GB), SuperTern-v3.5 (13,32 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con artefactos adicionales: `dflash_drafter.pt`, recibos JSON) |

## Arquitectura y entrenamiento

No se dispone de la arquitectura interna del modelo base `muse-glimmer-1.5-pruned-14336`; los tags indican que es un transformer de la familia "muse-glimmer" que ha sufrido una poda a 14.336 (probablemente dimension de capa o numero de neuronas/experto, aunque no se especifica la unidad). El modelo publicado aplica un merge de pesos (weight soup) con alpha=0,70 sobre esa base, y añade componentes denominados "engram-v2" (capa de memoria o representacion adicional, evaluada en la tabla del autor como "Visit-0 L2 Engram on vs off") y "ws-loop" (mecanismo iterativo de decodificacion, con K=1 frente a K=3 y divergencia KL de 0,00020).

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El autor reporta un ajuste supervisado sobre un conjunto llamado `Riemann-8K-SFT`, con una reduccion de la NLL en held-out de 1,53660 a 1,32681 (delta de -0,20979), y la convergencia de un borrador especulativo (`dflash_drafter.pt`) cuya MSE en representaciones ocultas baja de 4,58968 a 1,58963. Dos recibos JSON (`s1_receipt.json`, `complete_all_levers_receipt.json`) acompañan la release como evidencia.

## Capacidades

- Generacion de texto en ingles (deducida de los benchmarks ARC-Challenge, WinoGrande y MMLU-STEM; no se declaran idiomas).
- Razonamiento de sentido comun y conocimiento STEM a nivel basico-intermedio (44,5 % en ARC-Challenge, 41,9 % en MMLU-STEM).
- Decodificacion especulativa mediante el borrador `dflash_drafter.pt` incluido en el repositorio.
- Cuantizacion integrada en el propio repositorio: pesos BF16, NVFP4 con coseno medio 1,0000 sobre 416 capas lineales, y SuperTern-v3.5 con coseno medio 0,9471.
- Decodificacion iterativa tipo "ws-loop" con K configurable.
- Mecanismo adicional "engram-v2" con ganancia medida en L2 (0,60817 a 0,51969).
- Tool calling, function calling, agentes, multimodalidad, modo "thinking" y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre poda y cuantizacion: el modelo permite reproducir el pipeline de poda a 14.336 y comparar BF16 frente a NVFP4 y SuperTern-v3.5 con las metricas de coseno medio ya publicadas.
- Experimentos de decodificacion especulativa: el borrador `dflash_drafter.pt` incluido permite estudiar la latencia y la aceptacion de tokens en un modelo de ~12,9 mil millones de parametros.
- Despliegue en una unica RTX 3090: la variante SuperTern-v3.5 ocupa 13,32 GB, lo que segun el autor deja mas de 10 GB de margen para la cache KV, habilitando prototipos locales de generacion de texto.
- Evaluacion de tecnicas de weight soup: la tabla before/after con alpha=0,70 sirve como referencia metodologica para medir si un merge de pesos introduce regresiones en tareas de razonamiento.
- Estudio de mecanismos de memoria tipo engram: la metrica L2 on/off permite analizar como afecta una capa adicional de memoria a la representacion interna.
- Banco de pruebas academico de razonamiento basico: util como linea base de baja puntuacion (macro de 49,63 %) frente a la que comparar otras tecnicas de ajuste.

## Benchmarks y rendimiento

Resultados publicados por el autor (conjuntos reducidos, entre 200 y 210 ejemplos):

| Benchmark | Antes (base) | Despues (v1, alpha=0,70) | Delta |
|---|---:|---:|---|
| ARC-Challenge (200) | 44,00 % | 44,50 % | +0,50 pp |
| WinoGrande (200) | 62,50 % | 62,50 % | 0,00 pp |
| MMLU-STEM (210) | 41,43 % | 41,90 % | +0,47 pp |
| Media macro de las tres | 49,31 % | 49,63 % | +0,32 pp |
| NLL en `Riemann-8K-SFT` (held-out) | 1,53660 | 1,32681 | -0,20979 |
| Engram L2 (on vs off) | 0,60817 | 0,51969 | -0,08848 |
| MSE del borrador `dflash_drafter.pt` | 4,58968 | 1,58963 | -3,00005 |
| ws-loop KL (K=1 vs K=3) | 0,00000 | 0,00020 | +0,00020 |
| Coseno medio NVFP4 (416 lineales) | 1,0000 (BF16) | 1,0000 | 0,0000 |
| Coseno medio SuperTern-v3.5 | 1,0000 (BF16) | 0,9471 | -0,0529 |

No hay comparacion frente a modelos externos publicada. Los tamanos de muestra son pequenos y el autor no reporta intervalos de confianza ni desviacion entre ejecuciones, por lo que las diferencias de decimas de punto porcentual no son estadisticamente concluyentes.

## Requisitos de hardware

- VRAM en BF16: 46,82 GB de pesos en el repositorio; se necesitarian al menos dos A100 40 GB o una A100/H100 80 GB, mas cache KV adicional.
- VRAM en NVFP4: 20,26 GB, viable en una RTX 4090 (24 GB) o en una A100 40 GB con margen.
- VRAM en SuperTern-v3.5: 13,32 GB; segun el autor cabe en una RTX 3090 (24 GB) con mas de 10 GB libres para cache KV.
- GPUs recomendadas: H100 80 GB o A100 80 GB para BF16; RTX 4090 o L40S para NVFP4; RTX 3090 para SuperTern-v3.5.
- Cabe en GPU de consumo: si, en las variantes cuantizadas (SuperTern-v3.5 y NVFP4).
- Opciones de despliegue: no se documentan en la model card. Dado el formato safetensors y los formatos propietarios NVFP4 y SuperTern-v3.5, la carga en vLLM, llama.cpp, Ollama o TGI no esta garantizada sin adaptaciones.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

El modelo base declarado es `mkurman/muse-glimmer-1.5-pruned-14336`, del que esta release es un fine-tune. No hay otros modelos comparables identificados en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Carga en repositorio |
|---|---|---|---|---|
| Temple-Medium-Muse-Glimmer-1.5-Pruned-14336-Neutrino | 12.880.823.296 | no disponible | Apache 2.0 | 48 descargas, 1 like |
| `mkurman/muse-glimmer-1.5-pruned-14336` (base) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un experimento con traccion minima (48 descargas y 1 like), sin documentacion de arquitectura, tokenizer ni datos de entrenamiento.
- Los benchmarks publicados usan muestras de 200 a 210 ejemplos y no incluyen intervalos de confianza; las mejoras de 0,3 a 0,5 puntos porcentuales estan dentro de un rango compatible con el ruido de evaluacion.
- La puntuacion macro del 49,63 % indica un razonamiento limitado; no es adecuado para tareas que exijan exactitud alta.
- No se declaran idiomas soportados; se presupone ingles por los benchmarks empleados.
- El contexto maximo es desconocido, lo que impide planificar usos con documentos largos.
- Los formatos de cuantizacion NVFP4 y SuperTern-v3.5 no son estandar; requieren el codigo propietario del autor para cargarse.
- El coseno medio de SuperTern-v3.5 (0,9471) implica una perdida de fidelidad de pesos no trivial respecto a BF16.
- Licencia Apache 2.0: permite uso comercial y modificacion, con las obligaciones de atribucion y aviso de cambios, pero la procedencia de los datos de entrenamiento del modelo base no esta documentada, lo que traslada riesgo legal a quien lo despliegue.
- El repositorio de 66 GB incluye artefactos no estandar (borrador `.pt`, recibos JSON); no se garantiza su integridad ni mantenimiento futuro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Medium-Muse-Glimmer-1.5-Pruned-14336-Neutrino
- Modelo base: https://huggingface.co/mkurman/muse-glimmer-1.5-pruned-14336
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
