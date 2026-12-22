# goodmai/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-PV-MACaQ-8bit

## Resumen

DFlash2 para Nemotron Cascade-3 30B-A3B en cuantizacion PV-MACaQ de 8 bits es un **borrador especulativo** (speculative drafter) publicado por el usuario goodmai, derivado de `leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2`. No es un modelo autonomo: propone tokens que un modelo objetivo (target) verifica, y debe emparejarse con su target, tokenizador y embeddings correspondientes. Por si solo no puede responder a prompts.

El checkpoint contiene 528.123.648 parametros originales distribuidos en 6 shards (675.893.056 bytes en disco), con un payload efectivo de 10,238 bits por parametro original. La etiqueta "8-bit" aplica unicamente a las proyecciones empaquetadas (packed projections); las proyecciones de caracteristicas del target, dos tipos de proyecciones de convolucion, pesos de normalizacion y los tres tensores del selector de candidatos conservan sus valores originales. El block size configurado es 8.

Su relevancia radica en que permite acelerar la decodificacion especulativa de Nemotron Cascade-3 30B-A3B en Apple Silicon mediante la libreria MLX y el stack Basalt, reduciendo el coste del borrador frente a un drafter en BF16. Es un checkpoint experimental de comunidad, sin codigo ejecutable empaquetado, y requiere un loader nativo MACaQ que aplique el escalado por canal y la transformada de Hadamard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer especulativo (drafter DFlash2) con proyecciones empaquetadas y transformada de Hadamard; etiquetado como qwen3 en los tags |
| Parametros totales | 528.123.648 (parametros originales del drafter) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PV-MACaQ 8-bit en proyecciones empaquetadas; payload efectivo de 10,238 bits por parametro original |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (6 shards), libreria MLX |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo DFlash2 con cinco capas que emplean proyecciones de atencion y feed-forward empaquetadas. La cuantizacion PV-MACaQ aplica escalado por canal basado en estadisticas de pesos, una transformada de Hadamard de anchura 64, cuantizacion afin en grupos de 64, clipping y un paso de reconstruccion local. No se usaron prompts ni calibracion de activaciones; el campo alpha esta inactivo. La conversion a 8 bits recalculo los codigos sobre la rejilla BF16 exportada y conservo las mejoras tras invertir la transformada.

Los tensores preservados (46 de 81 comprobados) mantienen sus valores originales, y 35 matrices fueron reconstruidas de forma independiente. El informe de proyeccion reporta una referencia RTN con media de 43,10 dB (41,93 dB antes del refinamiento de reconstruccion), 0 de 35 grupos de proyeccion por debajo de RTN, y un SQNR medio de 45,406 dB (minimo 45,386 dB, mediana 45,402 dB, maximo 45,479 dB). Los pesos fuente se verificaron contra los digests del fichero fijado. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; la model card remite a la del modelo base para esos detalles.

## Capacidades

- Generacion especulativa de tokens como borrador para un modelo objetivo Nemotron Cascade-3 30B-A3B.
- Verificacion delegada en el target: el drafter propone y el target valida.
- Block size configurado de 8 para la decodificacion especulativa.
- Integracion con el stack Basalt mediante el loader nativo MACaQ y el modo `dflash` con `verify: spectr`.
- Soporte de planes Compose v3 con etapas opcionales de routing y drafting.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues por si mismo: al ser un drafter, esas capacidades dependen del modelo objetivo.
- No puede responder prompts de forma autonoma.

## Casos de uso

- Aceleracion de inferencia en Apple Silicon: emparejar este drafter con Nemotron Cascade-3 30B-A3B en MLX para reducir la latencia por token mediante decodificacion especulativa con block size 8, aprovechando que el borrador ocupa solo 0,7 GB en disco.
- Despliegue local en Mac con memoria limitada: al mantener el drafter en 8 bits (10,238 bits por parametro original), el coste adicional de memoria frente al target se reduce, lo que facilita ejecutar el stack completo en equipos con memoria unificada ajustada.
- Servicio con Basalt: lanzar `basalt serve` con el target PV-MACaQ 3-bit y este drafter como `--dflash-pack`, exponiendo la API REST con decodificacion especulativa activada.
- Orquestacion por etapas con Compose v3: definir un plan `nemotron.yaml` con un modelo de decision (triage con `abstain_below` y `min_margin`), el modelo cascade como residente y este drafter como residente para la etapa de drafting.
- Evaluacion comparativa de cuantizacion: medir tasa de aceptacion, calidad de salida y throughput del drafter 8-bit frente a su version BF16 para decidir el compromiso memoria/velocidad en produccion.
- Investigacion sobre decodificacion especulativa: usar los informes de SQNR y reconstruccion de matrices para estudiar el impacto de la cuantizacion PV-MACaQ en la tasa de aceptacion del borrador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos numericos son de reconstruccion de pesos:

| Metrica | Valor |
|---|---|
| Parametros originales | 528.123.648 |
| Pesos en disco | 675.893.056 bytes en 6 shards |
| Payload de tensores | 675.873.536 bytes |
| Tensores fuente comprobados | 81 |
| Tensores preservados verificados | 46 |
| Matrices reconstruidas independientemente | 35 |
| Referencia RTN, media | 43,10 dB |
| Media antes del refinamiento de reconstruccion | 41,93 dB |
| Grupos de proyeccion por debajo de RTN | 0 de 35 |
| SQNR medio | 45,406 dB |
| SQNR minimo / mediana / maximo | 45,386 / 45,402 / 45,479 dB |

La model card advierte explicitamente de que estas medidas describen la reconstruccion de los pesos y que la tasa de aceptacion, la calidad de salida, el uso de memoria a una longitud de contexto dada y el throughput requieren mediciones de inferencia separadas.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 0,7 GB en disco (675.893.056 bytes en 6 shards); la memoria en inferencia no esta medida en la informacion disponible.
- GPU recomendadas: no disponible; el checkpoint esta orientado a Apple Silicon (tags `mlx` y `apple-silicon`).
- Cabe en GPU de consumo: no disponible como dato medido; el tamano del drafter (0,7 GB en disco) es compatible con equipos Apple Silicon de gama alta, pero no se aportan cifras de memoria en ejecucion.
- Opciones de despliegue: Basalt con soporte Nemotron y loader nativo MACaQ (`basalt serve --model ... --dflash-pack ... --rest`), o `basalt compose plan -f nemotron.yaml` para planes Compose v3. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card indica que requieren mediciones de inferencia separadas.
- Requisito de emparejamiento: el drafter debe usarse con su target, tokenizador y embeddings; el directorio local debe contener `config.json`, el indice y los seis ficheros de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-PV-MACaQ-8bit | 528.123.648 (drafter) | no disponible | Borrador especulativo 8-bit | openmdw-1.1 | Hugging Face, ModelScope |
| leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2 | no disponible | no disponible | Borrador especulativo (origen) | no disponible | Hugging Face (commit fijado 1f5c1ff) |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | no disponible | no disponible | Modelo objetivo (target) | no disponible | Hugging Face |
| goodmai/Nemotron-Labs-Cascade-3-30B-A3B-PV-MACaQ-3bit | no disponible | no disponible | Modelo objetivo cuantizado a 3-bit | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin su target, tokenizador y embeddings no puede responder prompts.
- Checkpoint experimental de comunidad: los paquetes no incluyen codigo ejecutable del modelo.
- Un loader afin generico omitiria el escalado por canal y la transformada de Hadamard, degradando la reconstruccion.
- La etiqueta "8-bit" solo cubre las proyecciones empaquetadas; el payload real es de 10,238 bits por parametro original.
- Los pesos estan dirigidos a la anchura oculta y el vocabulario originales de Cascade-3; el borrador debe emparejarse con el target para pruebas end-to-end.
- No hay mediciones publicadas de tasa de aceptacion, calidad de salida, memoria por longitud de contexto ni throughput.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados; deben consultarse en la model card del modelo base.
- Uso comercial sujeto a los terminos de OpenMDW 1.1 y a las condiciones del modelo origen y del target.
- El plan Compose de ejemplo referencia tres repositorios distintos; hay que comprobar la estimacion de memoria antes de ejecutarlos juntos.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-PV-MACaQ-8bit
- ModelScope: https://www.modelscope.ai/models/goodmai/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-PV-MACaQ-8bit
- Modelo origen (commit fijado): https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2/tree/1f5c1ff56801b2048ac8dbaecb8d7981dc857400
- Modelo objetivo: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Repositorio Basalt: https://github.com/goodmai/basalt
- Issue de soporte Nemotron en Basalt: https://github.com/goodmai/basalt/issues/1685
- Licencia OpenMDW 1.1: https://huggingface.co/goodmai/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-PV-MACaQ-8bit/blob/main/LICENSE
- Informe de proyeccion SQNR: https://huggingface.co/goodmai/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-PV-MACaQ-8bit/blob/main/sqnr_report.md
- Avisos de origen: https://huggingface.co/goodmai/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-PV-MACaQ-8bit/blob/main/NOTICE
