# gyeongsu11/maia2-rapid-onnx

## Resumen

Maia2 rapid (ONNX, fp16) es una conversión a formato ONNX del modelo de ajedrez Maia 2 en su variante rapid, originalmente publicado por el CSSLab de la Universidad de Toronto bajo licencia MIT. La conversión, realizada por el usuario gyeongsu11, empaqueta los pesos en fp16 (42 MB) con entradas y salidas en float32, pensada para ejecutarse íntegramente en el navegador mediante ONNX Runtime Web. El modelo se utiliza en el Space "Only My Chess" del mismo autor.

El modelo resuelve un problema concreto: predecir el movimiento más probable de un jugador humano de un nivel de Elo dado, en lugar de jugar de forma óptima como un motor tradicional. Para ello recibe una representación del tablero de 18 canales (12 de piezas, 1 de turno, 4 de derechos de enrocado, 1 de captura al paso) y dos identificadores de rango de Elo, y devuelve logits sobre 1.880 movimientos UCI junto con una estimación de valor en forma de probabilidad de victoria del jugador al turno.

Su relevancia actual radica en que permite análisis y simulación de juego humano en el cliente, sin backend, con un peso de solo 42 MB y una fidelidad verificada frente al modelo PyTorch original: coincidencia del 40/40 en el primer movimiento y una diferencia máxima de probabilidad de 0,0007 en una batería de 40 situaciones (10 posiciones por 4 niveles de Elo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de predicción de movimientos sobre tablero de ajedrez (Maia 2); detalles de capas no disponibles en la información proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el estado se codifica como tensor fijo 18×8×8) |
| Tipos de cuantizacion | fp16 (archivo distribuido, 42 MB); fp32 de referencia (85 MB) e int8 dinámica (21 MB) evaluados en la verificación |
| Idiomas soportados | no disponible (entrada codificada simbólicamente, sin texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`maia2-rapid-fp16.onnx`) |

## Arquitectura y entrenamiento

Maia 2 es un modelo unificado de alineación humano-IA para ajedrez presentado en NeurIPS 2024 (Tang et al.), entrenado para modelar el estilo de juego por nivel de Elo. La entrada `boards` es float32 con forma `[b, 18, 8, 8]` y está normalizada desde la perspectiva del jugador al turno (si juegan las negras, el tablero se rota y se intercambian colores); además se alimentan `elo_self` y `elo_oppo` como int64 `[b]`, codificados en 11 rangos: menor de 1100 → 0, de 1100 a 1999 en pasos de 100 → 1 a 9, y 2000 o más → 10.

La salida `logits` tiene forma `[b, 1880]`, correspondiente al vocabulario de movimientos UCI almacenado en `maia2-moves.json`; tras enmascarar los movimientos ilegales y aplicar softmax se obtiene la distribución de probabilidad sobre jugadas. La salida `value` `[b]` se transforma con `clamp(v/2 + 0.5, 0, 1)` para obtener la probabilidad de victoria del jugador al turno. No se dispone de detalles sobre arquitectura interna de capas, número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en la información proporcionada.

La conversión incluye el script `export_maia2_onnx.py` para reproducir y validar la exportación. La verificación frente al original en PyTorch sobre 40 casos dio coincidencia de la primera jugada en 40/40 con error máximo de probabilidad de 0,0007 en fp16; la cuantización int8 dinámica bajó a 29/40 y un error máximo de 0,58, por lo que se descartó.

## Capacidades

- Predicción de jugadas de ajedrez condicionada al nivel de Elo de ambos jugadores.
- Cálculo de una probabilidad de victoria para el jugador al turno a partir de la salida `value`.
- Salida acotada al vocabulario de 1.880 movimientos UCI, filtrable a los movimientos legales de la posición.
- Ejecución en navegador mediante ONNX Runtime Web, sin dependencias de servidor.
- No se describe soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio en la información disponible.
- No se describe capacidad multilingüe de texto: la entrada es exclusivamente tensorial.

## Casos de uso

- Análisis de partidas en el navegador: cargar el tablero como tensor 18×8×8 y obtener la distribución de jugadas humanas probables para cada posición, útil en visores de ajedrez estáticos con JavaScript.
- Detección de errores por nivel: comparar la jugada realmente realizada con la probabilidad asignada por el modelo dado el Elo del jugador para señalar decisiones atípicas o "blunders" relativos a su nivel.
- Entrenamiento de jugadores: generar sugerencias de jugadas realistas para un rango de Elo concreto (por ejemplo, 1100-1999) y usarlas como referencia progresiva en lugar de las líneas de un motor óptimo.
- Simulación de adversarios: usar el modelo como generador de jugadas con fuerza ajustable mediante `elo_self`/`elo_oppo` en partidas de práctica con perfil humano simulado.
- Investigación en alineación humano-IA: reproducir la línea de evaluación de Maia 2 sobre posiciones y niveles de Elo mediante el pipeline ONNX, sin necesidad de entorno Python.
- Aplicaciones educativas offline: el peso fp16 de 42 MB se integra en aplicaciones web o PWA que funcionan sin conexión y sin costes de inferencia en servidor.
- Comparación de estilos por rango de Elo: ejecutar el modelo con distintos `elo_self`/`elo_oppo` sobre la misma posición para estudiar cómo cambia la distribución de jugadas entre niveles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros no aplican ni aparecen). Los únicos datos de validación son de fidelidad de la conversión:

| Formato | Tamano | Coincidencia 1.ª jugada | Error maximo de probabilidad |
|---|---|---|---|
| fp32 | 85 MB | 40/40 | 0,0000 |
| fp16 (archivo distribuido) | 42 MB | 40/40 | 0,0007 |
| int8 dinamica | 21 MB | 29/40 | 0,58 |

La batería consta de 10 posiciones por 4 niveles de Elo (40 casos) comparados frente al modelo original en PyTorch.

## Requisitos de hardware

- Inferencia en cliente con ONNX Runtime Web: el archivo fp16 de 42 MB cabe en memoria de cualquier dispositivo con navegador moderno; no requiere GPU dedicada.
- En ejecución síncrona sobre CPU, la viabilidad depende de la implementación de ONNX Runtime en el navegador (WebAssembly o WebGPU); no se dispone de medidas de latencia o throughput.
- GPU recomendadas: no aplica un requisito específico; WebGPU puede acelerar la inferencia en navegadores compatibles, sin cifras publicadas.
- No se indica compatibilidad con vLLM, llama.cpp u Ollama, al tratarse de un modelo no generativo de texto y en formato ONNX.
- Para carga en Python, ONNX Runtime estándar o `onnxruntime-gpu` son los backends naturales, aunque no se documentan en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada/salida | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gyeongsu11/maia2-rapid-onnx (este) | no disponible | tensores 18×8×8 y Elo; 1.880 movimientos | MIT | ONNX fp16 (42 MB) | Conversión preparada para ONNX Runtime Web |
| shermansiu/maia2-rapid | no disponible | equivalente al original | MIT | pesos PyTorch | Modelo base declarado en la model card |
| Original Maia 2 (CSSLab/maia2) | no disponible | equivalente | MIT | PyTorch | Repositorio oficial, paper NeurIPS 2024 |

No se dispone de comparativas de rendimiento frente a otros modelos de predicción de juego humano en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre ajedrez: no procesa texto, imágenes ni audio.
- La cuantización int8 dinámica presenta una degradación severa (29/40 de coincidencia y error máximo de 0,58), por lo que no debería usarse; la versión distribuida es fp16.
- Los logits cubren 1.880 movimientos UCI fijos: es obligatorio enmascarar los movimientos ilegales antes del softmax, y el índice debe mapearse con `maia2-moves.json`.
- La representación de entrada exige normalización por perspectiva del jugador al turno (rotación y cambio de color cuando juegan negras); un error en este paso produce predicciones incorrectas sin aviso.
- El nivel de Elo se discretiza en 11 rangos; no hay granularidad fina dentro de cada intervalo de 100 puntos entre 1100 y 1999.
- Se desconoce el sesgo del modelo respecto a estilos de juego no presentes en el dataset de entrenamiento (no se detalla la composición del dataset).
- El repositorio figura con 0,0 GB y 0 descargas, y la información de la model card está parcialmente en coreano, lo que dificulta la verificación independiente.
- La licencia MIT permite uso comercial y modificación siempre que se conserve el aviso de copyright, tanto del modelo base como del repositorio original CSSLab/maia2.

## Enlaces

- Modelo ONNX: https://huggingface.co/gyeongsu11/maia2-rapid-onnx
- Modelo base: https://huggingface.co/shermansiu/maia2-rapid
- Space de demostración (Only My Chess): https://huggingface.co/spaces/gyeongsu11/Only-My-Chess
- Repositorio oficial Maia 2 (CSSLab, MIT): https://github.com/CSSLab/maia2
- Paper: Tang et al., "Maia-2: A Unified Model for Human-AI Alignment in Chess", NeurIPS 2024
