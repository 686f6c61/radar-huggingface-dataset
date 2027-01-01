# carpelan/katago-onnx

## Resumen

`carpelan/katago-onnx` es una conversión a ONNX de la red neuronal `kata1-b28c512nbt-s12043015936-d5616446734` de KataGo, el motor de Go open source más avanzado que existe. La red original procede de un checkpoint de entrenamiento de KataGo y ha sido exportada por el usuario carpelan usando el propio código del proyecto, con el objetivo de poder ejecutarla en ONNX Runtime, tanto en Python como en el navegador mediante `onnxruntime-web` y WebAssembly.

La arquitectura es una red neuronal convolucional con bloques "nested bottleneck" (28 bloques, 512 canales) y 73,2 millones de pesos, correspondiente a la versión 15 del modelo de KataGo. Acepta una representación de 22 planos del tablero de 19x19 más 19 variables globales, y produce múltiples cabezas de salida: política de movimiento, valor de victoria/derrota, estimación de puntuación, propiedad de puntos y otras.

Su relevancia radica en que permite integrar la fuerza de KataGo en entornos donde no se puede ejecutar el binario nativo de KataGo, como aplicaciones web, servidores sin CUDA o pipelines ligeros, manteniendo una fidelidad numérica muy alta respecto a la red original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con nested bottleneck blocks (28 bloques, 512 canales), versión 15 de KataGo |
| Parametros totales | 73,2 millones de pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo no tiene contexto secuencial; opera sobre una posición de tablero 19x19) |
| Tipos de cuantizacion | FP32 y FP16 en pesos (con cómputo en FP32) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | kata-go-neural-network-license (`https://katagotraining.org/network_license/`) |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

La red es la versión 15 de KataGo, con 28 bloques de tipo "nested bottleneck" y 512 canales. La entrada se compone de dos tensores: `bin_input` de forma `[batch, 22, 19, 19]`, que contiene 22 planos de características del tablero, y `global_input` de forma `[batch, 19]`, con información global de la partida (pases, komi, reglas). Los pesos se obtienen del checkpoint `kata1-b28c512nbt-s12043015936-d5616446734.zip`, publicado en katagotraining.org, cargado como "weights only" y usando los pesos promediados de SWA (Stochastic Weight Averaging).

La conversión se realizó con `torch.onnx.export` a opset 17, usando el código de KataGo en el commit `05561c53dee2a950c5213c9f3dbd999bc0a69f6a` y PyTorch 2.11.0. Se omitió la cabeza "intermedia" (útil solo para entrenamiento) y se conservaron las cabezas principales: `policy`, `value`, `miscvalue`, `moremiscvalue`, `ownership`, `scoring`, `futurepos`, `seki` y `scorebelief`. El modelo original fue entrenado por el proyecto KataGo (David J. Wu y contribuyentes) mediante entrenamiento con supervisión procedente de múltiples fuentes y auto-juego; los detalles exactos del proceso de entrenamiento no están disponibles en la información proporcionada.

## Capacidades

- Predicción de política de movimiento: distribuye probabilidades (logits) sobre las 361 intersecciones del tablero y el pase, con cinco canales adicionales que representan políticas auxiliares (respuesta del oponente, versiones suavizadas y optimistas).
- Evaluación de valor: estima probabilidades de victoria, derrota y tablas para el jugador al que le toca mover.
- Estimación de puntuación: cabezas para media de puntuación, desviación, diferencia de puntos y varianza temporal, además de valores a horizontes corto, medio y largo.
- Propiedad de puntos (ownership): estima mediante `tanh` qué jugador controlará cada punto, con valor entre -1 y 1.
- Análisis de seki: logits específicos sobre posiciones de seki.
- Creencia sobre la puntuación final (`scorebelief`): distribución logarítmica de probabilidades sobre la diferencia final de puntos.
- Escenarios futuros (`futurepos`): estimación de la presencia de piedras en dos horizontes temporales.
- Ejecución en navegador mediante `onnxruntime-web` con WebAssembly, sin necesidad de GPU.

## Casos de uso

- Análisis de partidas de Go en aplicaciones web: el modelo funciona en navegador con `onnxruntime-web` (0,4-0,5 s por posición en un portátil con 8 hilos), lo que permite ofrecer análisis de jugadas y evaluación de posición a usuarios sin servidor.
- Revisión de partidas profesionales y de aficionados: las cabezas de `ownership`, `scorebelief` y `miscvalue` (lead, mean score) permiten generar comentarios detallados sobre errores, puntos de inflexión y puntuación estimada.
- Servidores backend en entornos sin CUDA: al estar en ONNX, puede desplegarse en ONNX Runtime con CPU o con otras aceleraciones, integrándose en servicios donde no se puede compilar o ejecutar el binario nativo de KataGo.
- Educación y entrenamiento de jugadores: la información de `ownership` y `futurepos` sirve para producir visualizaciones didácticas sobre territorio y jugadas futuras.
- Investigación en juegos de tablero: el formato ONNX facilita la comparación sistemática con otras redes, la extracción de activaciones y la realización de experimentos sobre representaciones internas.
- Integración en bots de Go ligeros: aunque no incluye la búsqueda MCTS de KataGo, la red puede usarse como política y evaluador en motores propios de menor coste computacional.
- Sistemas de clasificación de posiciones: las cabezas de valor y `scorebelief` permiten etiquetar posiciones por dificultad, resultado esperado o calidad de la jugada.

## Benchmarks y rendimiento

La model card no reporta benchmarks clásicos de juegos (Elo, SPRT, tasa de aciertos frente a otros motores). En su lugar, reporta una comparación numérica entre el modelo ONNX y la red original en PyTorch en 16 posiciones de una partida profesional (cada 12 movimientos), medida en ONNX Runtime 1.24.4 sobre CPU:

| Métrica | fp32 | fp16w |
|---|---|---|
| Probabilidad de movimiento (diferencia máxima) | 4,6e-07 | 0,0012 |
| Mejor movimiento | el mismo en 16 de 16 | el mismo en 16 de 16 |
| Probabilidad de victoria | 5,0e-07 | 0,0004 |
| Lead en puntos | 7,2e-06 | 0,0044 |
| Ownership de un punto | 9,2e-07 | 0,0013 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no se indica; el modelo se ha validado en CPU con ONNX Runtime. El fichero fp16w ocupa 146,3 MB y el fp32 292,0 MB, por lo que la memoria requerida en inferencia es moderada.
- GPU recomendadas: no disponibles en la información proporcionada; la model card solo confirma ejecución en CPU y en WebAssembly.
- Cabe en GPU de consumo: no confirmado en la información (se indica expresamente que no se han probado GPU gráficas ni WebGPU/CUDA).
- Opciones de despliegue: ONNX Runtime (Python), `onnxruntime-web` con WebAssembly en navegador (validado con 1.31.1, 8 hilos, 0,4-0,5 s por posición en un portátil).
- Latencia y throughput: 0,4-0,5 s por posición en WebAssembly con 8 hilos en un portátil; el resto de mediciones no están disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| carpelan/katago-onnx | Red KataGo v15 en ONNX | 73,2 M pesos | 22x19x19 + 19 variables globales | kata-go-neural-network-license | ONNX Runtime, navegador |
| KataGo (red original `kata1-b28c512nbt`) | Red neuronal nativa | 73,2 M pesos | Igual representación, en `.bin.gz` | kata-go-neural-network-license | Requiere binario KataGo, C++/CUDA |
| Otras redes de Go (no disponibles en la información) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se ha validado para tableros de 19x19; no se ha comprobado en tableros de otros tamaños.
- No se ha probado con GPU (CUDA, WebGPU); la model card indica explícitamente que no se ha verificado el rendimiento en aceleradores gráficos.
- No se ha validado el flujo completo desde el tablero hasta la respuesta a través del propio programa de KataGo; el modelo espera que el usuario rellene las entradas exactamente como lo hace KataGo (`NNInputs::fillRowV7` o `features.py`), lo que introduce riesgo de errores en la integración.
- La variante fp16w introduce pequeñas diferencias numéricas (hasta 0,0012 en la probabilidad de movimiento, 0,0044 puntos en el lead), aunque el mejor movimiento coincidió en 16 de 16 posiciones.
- La licencia `kata-go-neural-network-license` impone restricciones específicas de KataGo; es necesario revisar el enlace de licencia antes de cualquier uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.
- El modelo es exclusivamente de Go; no procesa lenguaje natural ni otras modalidades.
- La ficha original no reporta sesgos conocidos ni riesgo de alucinación en el sentido habitual de los modelos de lenguaje; estas categorías no aplican directamente a este tipo de red.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/carpelan/katago-onnx
- Licencia de redes de KataGo: https://katagotraining.org/network_license/
- Repositorio de KataGo: https://github.com/lightvector/KataGo
- Checkpoint original: https://media.katagotraining.org/uploaded/networks/zips/kata1/kata1-b28c512nbt-s12043015936-d5616446734.zip
