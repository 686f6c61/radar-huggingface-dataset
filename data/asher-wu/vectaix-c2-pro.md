# Asher-Wu/vectaix-c2-pro

## Resumen

Vectaix C2 Pro (v2) es un modelo de razonamiento químico bimodal (texto e imagen) de tipo Mixture-of-Experts disperso, publicado por Asher-Wu y construido mediante ajuste fino sobre `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Cuenta con 95.000 millones de parámetros totales y 6,7 mil millones activos por token, e incorpora una torre de visión nativa Pixtral y una cabeza MTP de decodificación especulativa de tres tokens.

El modelo está orientado a química teórica, química cuántica, seguridad y toxicidad, y resolución de problemas científicos con cadenas de razonamiento largas. Se entrenó con asignación de LoRA mediante un problema MILP (Gurobi 14.0.0), ajuste supervisado y 60 pasos de GSPO a nivel de secuencia con recompensas de ejecución real en ORCA 6.1.0 sobre CPU, lo que permite puntuar directamente la corrección de cálculos cuánticos.

Su relevancia ahora radica en que propone un enfoque híbrido y verificable (auditoría SHA-256 de 59.703 tensores protegidos sin cambios) para especializar un MoE grande en un dominio científico duro sin degradar la torre de visión, los expertos MXFP4 ni la cabeza especulativa. Además, documenta resultados en modo `low` de muy bajo coste (0,226× de FLOPs activos) y una matriz de consenso de sistema junto a `Vectaix C2 Flash v1.2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts disperso con torre de vision nativa Pixtral y cabeza MTP especulativa (3 tokens) |
| Parametros totales | 95B |
| Parametros activos | 6,7B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 en los expertos (con escalas UE8M0); pesos de adaptacion en BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (4 fragmentos verificados con SHA256SUMS) |

## Arquitectura y entrenamiento

La arquitectura es un MoE disperso de 95B totales con 6,7B activos por token, heredado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Sobre esa base se congelaron 59.703 tensores (59.392 expertos MXFP4, 276 de la torre de visión Pixtral, 33 de la cabeza MTP y 2 de embedding y head) y se introdujeron 96 tensores `dsa_shared_dense` en BF16 más 96 escalas de cuantización UE8M0 emparejadas, lo que da 22.151.168 parámetros entrenables repartidos en 32 bloques activos. La selección de dónde insertar el LoRA se formuló como un problema MILP de 96 capas resuelto con Gurobi 14.0.0 (773 bins empaquetados con 91,49% de eficiencia). La deriva relativa máxima por capa fue de 0,010228 y la norma de Frobenius de la diferencia total, de 4,44371.

El entrenamiento combinó SFT (val_loss de 0,75756 a 0,54553) y 60 pasos de GSPO a nivel de secuencia con recompensas de ejecución real en ORCA 6.1.0 sobre CPU. Se documenta también una ablación con `presence_penalty=0.15` para mitigar bucles de repetición en razonamiento de un solo turno; no se indican el número de tokens de entrenamiento ni la composición del dataset más allá de que las recompensas provienen de ejecuciones reales de ORCA.

## Capacidades

- Generacion de texto y razonamiento cientifico con cadenas largas, en niveles de esfuerzo `low`, `high` y `max`.
- Quimica teorica y cuantica: predicciones puntuadas contra ejecuciones reales de ORCA 6.1.0.
- Entrada multimodal imagen-texto mediante torre de vision nativa Pixtral (benchmark SUPERChem-500).
- Razonamiento matematico y cientifico general (MMLU-Pro Chemistry, GPQA Diamond).
- Capacidad bilingue: ingles y chino.
- Decodificacion especulativa de tres tokens integrada en la cabeza MTP.
- Cuantizacion MXFP4 nativa en los expertos, con escalas UE8M0 emparejadas.
- No se documenta soporte explicito de tool calling, function calling ni uso de agentes multi-paso en la informacion disponible.
- El modelo se describe como endpoint o «consensus partner» en despliegues de sistema; no se detallan capacidades de audio.

## Casos de uso

- Prediccion de propiedades quimicas y toxicidad: usar el nivel `low` sobre ChemBench (69,23% global; 96,64% en quimica general y 54,07% en toxicidad y seguridad) como primer filtro en cribado de compuestos antes de pasar a simulacion.
- Verificacion de calculos cuanticos en flujo de trabajo: emparejar el modelo con ejecuciones reales de ORCA 6.1.0 para predecir resultados y contrastar con el motor (66,67% de acierto en ORCA-24 en nivel `low`), reduciendo el numero de ejecuciones abortadas.
- Interpretacion de figuras y diagramas de quimica: la torre Pixtral permite procesar espectros, diagramas de reaccion o tablas escaneadas y responder preguntas ligadas a la imagen (hasta 47,40% en SUPERChem-500 en `high`, 64,74% no truncado).
- Asistencia a investigacion teorica en entorno de laboratorio: desplegar `high` sobre GPU de un solo nodo para generar hipotesis y borradores de justificacion con MMLU-Pro Chemistry del 89,58% (93,41% no truncado).
- Razonamiento cientifico de alto esfuerzo en modo `max`: preguntas tipo GPQA Diamond con 85,35% en `high` (88,48% no truncado) y 94,61% no truncado en `max`, util para evaluaciones de dificultad alta.
- Sistema de consenso de doble familia: combinar Vectaix C2 Pro v2 con Vectaix C2 Flash v1.2 mediante consenso sin parametros para eliminar truncamientos (por ejemplo, 76,45% de acierto micro y 89,90% en GPQA en el consenso `Flash high + Pro high → Flash xhigh`).
- Enrutamiento economico por presupuesto de computo: usar la matriz de Gurobi 14.0.0 con presupuesto `1,33×` o `0,998×` para derivar consultas sencillas hacia `low` y reservar `high` o `max` para casos dificiles.
- Documentos bilingues en ingles y chino: aplicaciones de extraccion y razonamiento sobre literatura quimica en ambos idiomas.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden al pase unico Pass@1 del propio modelo y al sistema combinado con Flash v1.2.

| Modelo / configuracion | ChemBench 2.0.9 (n=2785) | MMLU-Pro Chem (n=1132) | GPQA Diamond (n=198) | QCBench rel5 (n=350) | SUPERChem Pixtral (n=500) | ORCA 6.1.0 (n=24) |
|---|---|---|---|---|---|---|
| Vectaix C2 Pro v2 `low` | 69,23% (70,05% no trunc.) | 87,81% (89,18% nt) | 77,27% (80,53% nt) | 80,57% (56,00% oficial) | 36,00% (46,99% nt) | 66,67% |
| Vectaix C2 Pro v2 `high` | 67,11% (71,16% nt) | 89,58% (93,41% nt) | 85,35% (88,48% nt) | 82,57% (56,57% oficial) | 47,40% (64,74% nt) | 50,00% |
| Vectaix C2 Pro v2 `high`, pp=0,15 | no disponible | no disponible | no disponible | no disponible | no disponible | 37,50% |
| Vectaix C2 Pro v2 `max` | diagnostico 1.092 items (47,16% trunc.) | 88,52% (95,14% nt) | 84,85% (94,61% nt) | 81,71% (56,00% oficial) | no disponible | 45,83% |
| Vectaix C2 Pro v2 `max`, pp=0,15 | no disponible | no disponible | 81,82% (91,12% nt) | 83,14% (57,14% oficial) | no disponible | 54,17% |

Resultados de sistema (con `uses_harness=True`, n total = 4.989):

| Estrategia | Computo activo rel. | Micro acc. | Macro acc. | ChemBench | MMLU-Pro | GPQA | QCBench | SUPERChem | ORCA-24 | McNemar vs mejor individual |
|---|---|---|---|---|---|---|---|---|---|---|
| Consenso Flash v1.2 `high` + Pro v2 `high` → Flash `xhigh` | 1,69× | 76,45% | 81,28% | 71,20% | 91,96% | 89,90% | 83,14% | 59,80% | 91,67% | p = 0,00148 |
| Consenso Flash v1.2 `xhigh` + Pro v2 `high` → Flash `high` | 2,13× | 76,75% | 79,44% | 71,63% | 92,23% | 89,90% | 83,71% | 60,00% | 79,17% | p = 0,000117 |
| Cascada OOF Gurobi 14.0.0 (presupuesto 1,35×) | 1,33× | 76,63% | 78,83% | 72,03% | 91,87% | 88,38% | 83,14% | 58,40% | 79,17% | p = 0,00109 |
| Cascada OOF Gurobi 14.0.0 (iso-computo 1,00×) | 0,998× | 75,7... (dato truncado en la model card) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- El repositorio ocupa 63,3 GB en 4 fragmentos safetensors; no se indica una estimacion de VRAM en la model card.
- El modelo base tiene 95B totales (6,7B activos), por lo que la inferencia requiere GEO o cuantizacion de los expertos; los pesos ya estan en MXFP4 para los expertos, con escalas UE8M0 emparejadas.
- Al ser MoE con 6,7B activos, la memoria de inferencia viene marcada por el tamano total del modelo, no por el numero de activos.
- No se documenta que quepa en GPU de consumo (por ejemplo RTX 4090); no disponible.
- Opciones de despliegue compatibles con el formato safetensors y la cuantizacion MXFP4: no se listan en la informacion disponible.
- No se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Acierto relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vectaix C2 Pro v2 | 95B | 6,7B | no disponible | MMLU-Pro Chem 89,58% (`high`), GPQA 85,35% (`high`) | mistral-5-ecosystem-open-weight-license | Hugging Face (ID `Asher-Wu/vectaix-c2-pro`) |
| Vectaix C2 Flash v1.2 | Dense 30B | 30B | no disponible | Consenso del 91,96% en MMLU-Pro Chem dentro del sistema | no disponible en la informacion | Nombrado en la model card; ID no disponible |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B | 7B (etiqueta del ID) | no disponible | No disponible | no disponible | Hugging Face como modelo base |
| Vectaix C2 Pro v1 | no disponible | no disponible | no disponible | ORCA-24 `low`: 29,17% (v2: 66,67%) | no disponible | No disponible en la informacion |

## Limitaciones y advertencias

- Bucle de repeticion heredado: en razonamiento de un solo turno en `high` y `max` con `presence_penalty=0,0`, las 224 capas GDP congeladas del modelo base pueden entrar en bucles (15,66% de truncamiento en GPQA `max`, 47,16% en la muestra diagnostica `max` de ChemBench).
- La ablacion con `presence_penalty=0,15` mejora QCBench `max` a 83,14% y ORCA `max` a 54,17%, pero no elimina el bucle de GPQA `max` (truncamiento del 14,65%).
- En despliegues autonómicos de un solo turno se recomienda emparejar el modelo con un punto de control de bajo truncamiento, como Vectaix C2 Flash v1.2 mediante consenso CACC.
- Solo idiomas ingles y chino; no se documenta cobertura de otros idiomas.
- Licencia de la familia Mistral 5 («ecosystem open-weight»): conviene revisar las cláusulas concretas antes de uso comercial; la model card no detalla restricciones de uso.
- Los resultados de la matriz de benchmark son autoinformados por el autor y no cuentan con verificación externa; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- No se informa de la longitud de contexto, por lo que el diseño de aplicaciones con entradas largas debe validarse empíricamente.
- El beneficio de la cascada y del consenso se refiere a configuraciones con harness activo; no se ha medido el comportamiento fuera de ese tipo de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Asher-Wu/vectaix-c2-pro
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Referencia al problema de repeticion en el upstream: HF#71 (citado en la model card; no se proporciona URL)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
