# goodmai/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-PV-MACaQ-4bit

## Resumen

`goodmai/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-PV-MACaQ-4bit` es un checkpoint cuantizado en 4 bits de un **drafter de decodificacion especulativa** (DFlash2) para el modelo objetivo Nemotron Labs Cascade-3 30B-A3B. Lo publica el usuario `goodmai` como conversion comunitaria del checkpoint original `leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2`, y esta empaquetado en formato MLX/Safetensors para Apple Silicon.

No es un modelo autonomo: propone tokens candidatos que el modelo objetivo verifica, de modo que solo tiene sentido emparejado con su target, tokenizer y embeddings correspondientes. Su relevancia practica radica en que reduce la latencia de generacion del modelo grande sin cambiar la calidad de salida, y en que el formato MACaQ con transformada de Hadamard y escalado por canal permite comprimir a 4 bits con una relacion senal-ruido medida de 21,527 dB de media.

El repo ocupa 0,5 GB en 6 shards y contiene 528.123.648 parametros originales (dato de la model card, no verificado de forma independiente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa basado en transformer (5 capas segun la model card), con proyecciones de atencion y feed-forward empaquetadas |
| Parametros totales | 528.123.648 (recuento original declarado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo objetivo, no especificada en la informacion) |
| Tipos de cuantizacion | Cuantizacion 4 bits en proyecciones empaquetadas; payload completo de 7,163 bits por parametro original incluyendo tensores preservados y metadatos; grupos de 64, transformada de Hadamard de 64 y escalado por canal |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (libreria mlx), 6 shards, 472.895.296 bytes en disco |

## Arquitectura y entrenamiento

El checkpoint corresponde a un drafter DFlash2 con 5 capas que aplica proyecciones de atencion y feed-forward empaquetadas en 4 bits. Se preservan en precision original la proyeccion de features del target, dos tipos de proyecciones de convolucion, los pesos de normalizacion y los tres tensores del selector de candidatos. El tamano de bloque configurado es 8.

La cuantizacion PV-MACaQ emplea estadisticas de pesos para el escalado por canal, una transformada de Hadamard de ancho 64, cuantizacion afin en grupos de 64, recorte (clipping) y un paso de reconstruccion local. No se usaron prompts ni calibracion con activaciones; el campo alpha esta inactivo. Los pesos de origen se verificaron contra los digests del commit fijado `1f5c1ff56801b2048ac8dbaecb8d7981dc857400`. Una comprobacion independiente en NumPy desempaqueto cada matriz, invirtio la transformada y recalculo la SQNR: media de 21,527 dB, minimo 21,511 dB, mediana 21,518 dB y maximo 21,597 dB, con referencia RTN de 20,93 dB y 0 de 35 grupos de proyeccion por debajo de RTN. No se dispone de informacion sobre datos de entrenamiento, numero de tokens ni uso de RLHF/DPO del modelo original.

## Capacidades

- Generacion de tokens candidatos para verificacion especulativa por parte del modelo objetivo.
- Aceleracion de la decodificacion del modelo Cascade-3 30B-A3B mediante bloques de 8 tokens propuestos.
- Integracion con el cargador nativo MACaQ de Basalt, que aplica el escalado por canal y la transformada de Hadamard.
- Soporte de planes Compose v3 de Basalt con etapas opcionales de enrutamiento y drafting.
- No puede responder prompts por si solo: requiere el modelo objetivo, el tokenizer y los embeddings correspondientes.
- Capacidades multilingues, tool calling, agentes y vision: no disponibles para este checkpoint (dependen del modelo objetivo).

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: emparejando este drafter con el target Cascade-3 30B-A3B en Basalt, se reducen los pasos de decodificacion al verificar bloques de 8 tokens candidatos, lo que baja la latencia percibida en Mac con memoria unificada.
- Servicio de chat de baja latencia en produccion: desplegando target y drafter con `basalt serve --dflash-pack`, el sistema mantiene la calidad del modelo grande mientras mejora el throughput en generacion autoregresiva.
- Pipelines de agentes con multiples llamadas: al encadenar decisiones y respuestas (por ejemplo, un modelo de triage y el Cascade-3), la decodificacion especulativa reduce el coste por paso en flujos multi-turno.
- Evaluacion de tecnicas de cuantizacion: el informe de SQNR incluido permite comparar PV-MACaQ frente a RTN en reconstruccion de pesos, util para investigacion en compresion de modelos.
- Prototipado en entornos con memoria limitada: el payload de 472 MB en 6 shards facilita cargar el drafter junto al target en equipos con 32-64 GB de memoria unificada.
- Despliegue con planes Compose v3: el ejemplo `nemotron.yaml` permite orquestar decision, cascade y dflash2 como etapas residentes con estimacion automatica de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad o velocidad en la informacion disponible. Las unicas metricas reportadas son de reconstruccion de pesos:

| Metrica | Valor |
|---|---|
| Parametros originales | 528.123.648 |
| Pesos en disco | 472.895.296 bytes en 6 shards |
| Payload de tensores | 472.875.776 bytes |
| Tensores de origen comprobados | 81 |
| Tensores preservados verificados | 46 |
| Matrices reconstruidas de forma independiente | 35 |
| Referencia RTN, media | 20,93 dB |
| Media antes de refinamiento de reconstruccion | 21,32 dB |
| Grupos de proyeccion por debajo de RTN | 0 de 35 |
| SQNR media | 21,527 dB |
| SQNR minimo / mediana / maximo | 21,511 / 21,518 / 21,597 dB |

La model card advierte explicitamente de que estas medidas describen solo la reconstruccion de pesos; la tasa de aceptacion, la calidad de salida, el uso de memoria a una longitud de contexto dada y el throughput requieren mediciones de inferencia separadas.

## Requisitos de hardware

- VRAM/memoria: el drafter ocupa 0,5 GB en disco; el consumo real en inferencia depende del target Cascade-3 30B-A3B y de la longitud de contexto, no disponible.
- GPU recomendadas: el checkpoint esta orientado a Apple Silicon (tags `mlx` y `apple-silicon`); no se especifican GPU NVIDIA/AMD compatibles.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente para alojar tambien el modelo objetivo; el requisito concreto de memoria unificada no esta disponible.
- Opciones de despliegue: Basalt con soporte de Nemotron y cargador nativo MACaQ; un cargador afin generico omitiria el escalado por canal y la transformada de Hadamard. El paquete no incluye codigo ejecutable.
- Latencia y throughput: no disponibles; requieren medicion con el target emparejado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| goodmai/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-PV-MACaQ-4bit | Drafter especulativo cuantizado 4 bits | 528.123.648 | no disponible | openmdw-1.1 | safetensors MLX |
| leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2 | Drafter especulativo de origen | no disponible | no disponible | no disponible en la informacion | no disponible |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | Modelo objetivo | 30B (A3B, MoE) | no disponible | no disponible en la informacion | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el target, tokenizer y embeddings correspondientes no puede responder prompts.
- Los pesos estan dirigidos al ancho oculto y vocabulario originales de Cascade-3; el drafter debe emparejarse con el target para pruebas end-to-end.
- Los checkpoints son experimentales y los paquetes no contienen codigo ejecutable.
- Un cargador afin generico omitiria el escalado por canal y la transformada de Hadamard, degradando la reconstruccion.
- La etiqueta "4-bit" solo aplica a las proyecciones empaquetadas; el payload completo ronda 7,163 bits por parametro original.
- No hay mediciones publicadas de tasa de aceptacion, calidad de salida, memoria por contexto ni throughput.
- Sesgos conocidos, idiomas soportados y restricciones comerciales especificas: no disponibles; la licencia openmdw-1.1 debe revisarse antes de uso comercial.
- El repo registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-PV-MACaQ-4bit
- ModelScope: https://www.modelscope.ai/models/goodmai/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2-PV-MACaQ-4bit
- Modelo base (conversion de origen): https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2/tree/1f5c1ff56801b2048ac8dbaecb8d7981dc857400
- Modelo objetivo: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Repositorio Basalt: https://github.com/goodmai/basalt
- Issue de soporte Nemotron en Basalt: https://github.com/goodmai/basalt/issues/1685
- Informe de SQNR: `sqnr_report.md` (referenciado en la model card)
