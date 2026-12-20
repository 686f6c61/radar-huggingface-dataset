# dlwj/gobanlens-superbrain

## Resumen

GobanLens v5 Super-Brain (`b12c192`) es un motor de Go (weiqi) destilado del modelo estrella de KataGo `kata1-b28c512nbt` mediante destilacion de busqueda MCTS con 200 visitas sobre 60.000 posiciones de tableros de 9x9, 13x13 y 19x19. Lo publica el usuario `dlwj` bajo licencia MIT y se distribuye exclusivamente como modelos ONNX (FP16 e INT8) pensados para ejecucion en navegador con `onnxruntime-web`, dentro del proyecto GobanLens.

El modelo consume las mismas entradas binarias que KataGo V7 (`bin_inputs [B,22,H,W]` y `global_inputs [B,19]`) y produce salidas compatibles con el motor original: `policy_board`, `policy_pass`, `value_logits`, `score_raw` y `ownership`. Ademas, incorpora dos cabezas auxiliares nativas de una sola pasada, `urgency_map [B,4,H,W]` y `saliency_map [B,1,H,W]`, que no existen en KataGo y que anaden informacion de urgencia tactica y saliencia visual del tablero.

Su relevancia radica en el despliegue: con 12,008 MB en FP16 y 6,085 MB en INT8, ofrece una politica y evaluacion cercanas a una busqueda MCTS de 200 visitas de un modelo de 28 bloques y 512 canales, pero en un unico forward pass apto para entornos web o dispositivos sin GPU dedicada. No es un modelo de lenguaje: es un modelo de politica y valor para Go, y por tanto las secciones de capacidades y casos de uso se adaptan a ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de tipo policy/value con cabezas multiples (policy, value, score, ownership, urgency y saliency) destilada de KataGo; arquitectura interna exacta no disponible |
| Parametros totales | No disponible (el identificador `b12c192` sugiere 12 bloques y 192 canales, dato no confirmado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de tablero, no de secuencia); admite tableros de 9x9, 13x13 y 19x19 |
| Tipos de cuantizacion | FP16 (por defecto) e INT8 (compacta) |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`ir_version=9`), dos artefactos: `superbrain_b12c192_fp16.onnx` y `superbrain_b12c192_int8.onnx` |

## Arquitectura y entrenamiento

El modelo sigue el esquema de entradas y salidas de KataGo V7: `bin_inputs` con forma `[B,22,H,W]` y `global_inputs` con forma `[B,19]`. Las salidas son `policy_board`, `policy_pass`, `value_logits`, `score_raw` y `ownership`, mas las cabezas auxiliares `urgency_map [B,4,H,W]` y `saliency_map [B,1,H,W]`, que se calculan en una sola pasada. El identificador `b12c192` apunta a una red de 12 bloques y 192 canales, aunque la model card no lo declara de forma explicita.

El entrenamiento se basa en destilacion de MCTS: se generaron 60.000 posiciones multi-tablero (9x9, 13x13 y 19x19) etiquetadas con la salida de una busqueda MCTS de 200 visitas ejecutada sobre el modelo `kata1-b28c512nbt` de KataGo. No se mencionan datos sobre uso de RLHF, DPO u otras tecnicas de ajuste por preferencias, ni el numero de tokens o pasos de entrenamiento. La innovacion destacable es doble: por un lado, comprimir una busqueda MCTS de 200 visitas en un unico forward pass (1-ply); por otro, las cabezas nativas de urgencia y saliencia, que no forman parte del modelo original de KataGo.

## Capacidades

- Prediccion de politica de movimiento en tableros de 9x9, 13x13 y 19x19, con salida separada para jugadas de tablero (`policy_board`) y de pase (`policy_pass`).
- Evaluacion de posicion mediante `value_logits` (probabilidad de victoria) y `score_raw` (margen de puntos estimado).
- Estimacion de propiedad del territorio por interseccion (`ownership`), util para visualizacion y analisis.
- Mapa de urgencia tactica (`urgency_map`) con cuatro canales por interseccion, calculado en una sola pasada.
- Mapa de saliencia (`saliency_map`) de un canal, orientado a destacar zonas relevantes del tablero.
- Ejecucion en navegador mediante `onnxruntime-web`, sin dependencias de servidor.
- Compatibilidad directa con el formato de entrada de KataGo V7, lo que permite sustituir el motor en pipelines existentes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Analisis de partidas en el navegador: el modelo se ejecuta con `onnxruntime-web` en el cliente y devuelve politica y valor por posicion, lo que permite revisar partidas sin enviar datos a un servidor y con la version INT8 de 6,085 MB como opcion ligera.
- Sugerencia de jugada en tiempo real en aplicaciones web de Go: un unico forward pass sustituye a una busqueda MCTS de 200 visitas, reduciendo la latencia y el coste computacional en interfaces interactivas.
- Visualizacion de territorio estimado: la salida `ownership` permite colorear el tablero con la propiedad esperada de cada interseccion, util en herramientas de ensenanza y revision.
- Deteccion de puntos criticos: el `urgency_map` de cuatro canales y el `saliency_map` permiten resaltar jugadas urgentes y zonas calientes del tablero para guiar al jugador.
- Evaluacion de posiciones en lotes: al aceptar entradas con dimension de lote `B`, puede procesar conjuntos de posiciones para construir datasets etiquetados o comparar variantes de apertura.
- Integracion en motores de analisis existentes: la compatibilidad con el formato de entrada de KataGo V7 permite reemplazar el modelo de red en un pipeline ya montado y mantener las mismas salidas de politica y valor.
- Clasificacion de errores en partidas de estudiantes: combinando `value_logits` y `score_raw` antes y despues de cada jugada se pueden detectar cambios bruscos de evaluacion y senalar los momentos criticos.

## Benchmarks y rendimiento

Evaluacion sobre 1.200 posiciones no vistas frente a la busqueda MCTS de `kata1-b28c512nbt`:

| Metrica | Super-Brain `b12c192` (1-ply) | Referencia `b10c128` (1-ply) | Diferencia |
|---|---|---|---|
| Top-1 | 58,85 % | 52,60 % (inferido de +6,25 pp) | +6,25 pp |
| Top-3 | 89,58 % | No disponible | No disponible |
| KL | 0,5062 | No disponible | No disponible |
| Winrate MAE | 0,0726 | 0,1721 (inferido de -0,0995) | -0,0995 |
| Score MAE | 0,68 puntos | 0,74 puntos (inferido de -0,06) | -0,06 |
| Ownership Cos | 0,7986 | No disponible | No disponible |

Cabezas auxiliares en una pasada:

| Metrica | Valor |
|---|---|
| Urgency Mean AUROC | 0,9700 |
| Saliency AUROC | 0,7620 (r = 0,397) |

Consistencia de las exportaciones ONNX frente a la referencia:

| Artefacto | Tamano | `ir_version` | Min ORT cos | SHA-256 |
|---|---|---|---|---|
| `superbrain_b12c192_fp16.onnx` | 12,008 MB | 9 | 0,999999 | `480b1c9a0d2ec8f58fbe27022427eaec00b5047b3bc0882f7a2db0d4f9b3b5f8` |
| `superbrain_b12c192_int8.onnx` | 6,085 MB | 9 | 0,988615 | `c5917b8d46ce60e8de883024411d3814effdf8530fe3af5c83cd6a791c118919` |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB en FP16 y a 25 MB en INT8 para el peso del modelo; el consumo real depende del tamano de lote y del backend de ejecucion.
- GPU recomendadas: no se especifican; el modelo esta pensado para `onnxruntime-web`, por lo que puede ejecutarse en CPU o en WebGPU/WebGL del navegador.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada, dado el tamano de 12,008 MB (FP16) o 6,085 MB (INT8).
- Opciones de despliegue: `onnxruntime-web` (objetivo principal), `onnxruntime` en Python/C++ y cualquier runtime compatible con ONNX `ir_version=9`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tableros | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GobanLens v5 Super-Brain `b12c192` | No disponible (`b12c192` sugiere 12 bloques y 192 canales) | Tableros 9x9, 13x13 y 19x19 | Top-1 58,85 %, Top-3 89,58 %, Winrate MAE 0,0726 | MIT | ONNX FP16 e INT8 en Hugging Face |
| KataGo `kata1-b28c512nbt` | No disponible (identificador sugiere 28 bloques y 512 canales) | Tableros 9x9, 13x13 y 19x19 | Referencia de destilacion con MCTS de 200 visitas | No disponible en la informacion | Distribucion propia de KataGo |
| GobanLens `b10c128` (1-ply) | No disponible (identificador sugiere 10 bloques y 128 canales) | Tableros 9x9, 13x13 y 19x19 | Top-1 52,60 %, Winrate MAE 0,1721 | No disponible en la informacion | No disponible en la informacion |

## Limitaciones y advertencias

- El modelo es una destilacion de 1-ply: aproxima una busqueda MCTS de 200 visitas, pero no la reproduce exactamente; el Top-1 del 58,85 % implica que mas del 40 % de las jugadas preferidas por la referencia no coinciden.
- La salida de saliencia tiene una AUROC de 0,7620 y una correlacion de 0,397, por lo que es menos fiable que el mapa de urgencia (AUROC 0,9700) y no deberia usarse como unica senal de decision.
- No se documentan sesgos, composicion del dataset de destilacion ni cobertura de estilos de juego; el comportamiento fuera de la distribucion de las 60.000 posiciones de entrenamiento es desconocido.
- El modelo no es un modelo de lenguaje: no admite instrucciones en texto, tool calling ni razonamiento multi-paso.
- La licencia MIT permite uso comercial, pero el modelo deriva de KataGo y la model card no detalla las obligaciones derivadas de esa dependencia; conviene revisar la licencia del modelo original antes de un despliegue comercial.
- El repositorio aparece con 0 descargas y 0 likes y un tamano de 0,0 GB, lo que sugiere que los artefactos ONNX pueden no estar subidos o que las metricas no se han actualizado; verificar la disponibilidad real de los ficheros antes de integrarlo.
- No se publican datos de latencia ni de throughput, por lo que el rendimiento en produccion debe medirse en el entorno objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/dlwj/gobanlens-superbrain
