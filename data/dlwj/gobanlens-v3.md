# dlwj/gobanlens-v3

## Resumen

GobanLens v3 es un paquete de conversiones a ONNX de la red oficial de KataGo v8 `kata1-b10c128-s1141046784-d204142634`, publicada por el usuario dlwj en Hugging Face. No es un modelo entrenado desde cero, sino un export del checkpoint de entrenamiento distribuido de KataGo (David Wu et al., licencia MIT) preparado para inferencia local en navegador sin servidor, mediante `onnxruntime-web` con WebGPU y WASM.

La aportación principal es la exportación con formas dinámicas (`[B, 22, H, W]` para la entrada espacial y `[B, 19]` para la global), lo que permite usar la misma red en tableros de 9×9, 13×13 y 19×19 con un único grafo ONNX. Se ofrecen dos variantes: FP16 con pesos convertidos a FP32 (5,78 MB) e INT8 por canal (3,19 MB), ambas con paridad verificada frente a `katago v1.16.4` nativo.

El interés actual radica en que habilita análisis de Go (weiqi, baduk) completamente en cliente, con un tamaño de 3-6 MB, sin backend y con precisión numérica casi idéntica a la red original. La arquitectura interna es la red neuronal de KataGo v8 (bloques residuales con atención y cabezas de política, valor, score y ownership), no un transformer de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de KataGo v8 (checkpoint `kata1-b10c128-s1141046784-d204142634`), exportada a ONNX |
| Parametros totales | No disponible (el checkpoint se identifica como b10c128; el número exacto de parámetros no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada espacial `[B, 22, H, W]` y global `[B, 19]`, con H y W dinámicos para 9×9, 13×13 y 19×19 |
| Tipos de cuantizacion | Weight-only FP16→FP32 (5,78 MB) y Weight-only INT8 por canal con stem y cabezas en FP32 (3,19 MB) |
| Idiomas soportados | No disponible (modelo de juego, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (`ir_version=9`), con `do_constant_folding=False` |

## Arquitectura y entrenamiento

La red subyacente es la red oficial de KataGo v8 distribuida por katagotraining.org, identificada como `kata1-b10c128-s1141046784-d204142634`. KataGo emplea una arquitectura de bloques residuales con mecanismos de atención sobre el tablero y cabezas múltiples de salida: política por punto (`policy_board`), política de paso (`policy_pass`), valor con tres clases (`value_logits`: victoria, derrota, sin resultado), estimación de score (`score_raw`, con `scoreMean = 20 * score_raw[:, 0]` y `lead = 20 * score_raw[:, 2]`) y ownership de territorio (`ownership`, con `tanh` en `[-1, +1]`).

El entrenamiento corresponde al proceso de entrenamiento distribuido de KataGo con auto-juego y refuerzo, no a un corpus de texto. No se proporcionan en la información disponible detalles sobre número de tokens, composición del dataset ni fases de RLHF/DPO, que no aplican a este tipo de modelo. La innovación destacable de esta publicación es la exportación a ONNX con formas dinámicas y `ir_version=9`, compatible con `onnxruntime-web` en WebGPU y WASM, manteniendo paridad numérica con la implementación nativa (`kata-raw-nn 0` de `katago v1.16.4`).

## Capacidades

- Evaluación de posiciones de Go en tableros de 9×9, 13×13 y 19×19 con un mismo grafo ONNX de formas dinámicas.
- Generación de política de movimiento por punto (`policy_board`) y logit de paso (`policy_pass`).
- Estimación de valor de la posición (`value_logits`: victoria, derrota, sin resultado) desde la perspectiva del jugador al turno.
- Estimación de score y lead en puntos (`score_raw`, escalado por 20).
- Mapa de ownership de territorio por intersección (`ownership`, rango `[-1, +1]`).
- Codificación exacta de las entradas de KataGo V7: máscara de tablero, piedras propias y rivales, libertades 1/2/3, ko, historial de 5 movimientos, 4 planos de escalera y planos de área actual; vector global de 19 componentes con reglas, komi, historial de pasos y paridad de komi.
- Inferencia local en navegador con WebGPU o WASM mediante `onnxruntime-web`, sin servidor.
- No dispone de capacidades de lenguaje, visión, audio, tool calling ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- Análisis de partidas en el navegador: el modelo puede evaluar posiciones de 9×9, 13×13 y 19×19 directamente en el cliente con WebGPU, sin enviar datos a un servidor, gracias a las formas dinámicas y al tamaño de 3-6 MB.
- Visor interactivo de Go con sugerencias de jugada: usar `policy_board` y `policy_pass` para mostrar las mejores jugadas por probabilidad y la opción de pasar en cada turno.
- Estimación de territorio y score en tiempo real: el mapa `ownership` y `score_raw` permiten dibujar fronteras de territorio y mostrar el lead estimado en puntos mientras se juega.
- Aplicaciones educativas de Go: un cliente web puede explicar por qué una jugada es buena o mala combinando la política y el cambio de valor entre posiciones consecutivas.
- Revisión automática de partidas subidas: procesar un archivo SGF en el navegador, reconstruir el historial de 5 movimientos y ko, y generar un informe de errores y puntos de inflexión.
- Integración en plataformas de torneos o clubes: análisis post-partida en el propio navegador sin infraestructura de servidor, reduciendo costes y manteniendo la privacidad de las partidas.
- Prototipado de bots de Go ligeros: usar el modelo INT8 de 3,19 MB como evaluador en un motor de búsqueda MCTS ejecutado en cliente o en dispositivos con recursos limitados.
- Evaluación comparativa de reglas y komi: el vector global incluye reglas de ko, suicidio, scoring y tax, además de komi, lo que permite estudiar el efecto de distintas configuraciones sobre el valor y el score estimados.

## Benchmarks y rendimiento

La model card proporciona métricas de paridad frente a `katago v1.16.4` nativo (`kata-raw-nn 0`) sobre 11 posiciones en tableros de 9×9, 13×13 y 19×19. No se han publicado resultados de benchmarks de fuerza de juego (Elo, visitas, etc.) en la información disponible.

| Metrica | FP16→FP32 | INT8 por canal |
|---|---|---|
| Tamano del fichero | 5,78 MB (6.059.041 B) | 3,19 MB (3.344.721 B) |
| Error maximo de winrate (11 posiciones) | 0,00026 | 0,03131 |
| Error maximo de lead | 0,0035 puntos | 0,5126 puntos |
| Coseno minimo de politica | 0,999998 | 0,990589 |
| Coseno minimo de ownership | 0,999999 | 0,997058 |
| SHA-256 | `c543b8fd3b30318c0aeee76a78d3b5ac12d0242925563b814121e399ab7c82c5` | `e49fe8199a5338cdbfaab28da618e9e27643af478c49580eb3b53a63806f3717` |

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en ambos casos (5,78 MB en FP16→FP32 y 3,19 MB en INT8), más el coste de activaciones del grafo, que no se detalla en la información disponible.
- GPU recomendadas: cualquier GPU con soporte de WebGPU para la ruta acelerada; como alternativa, ejecución en CPU mediante WASM.
- Cabe en cualquier GPU de consumo, incluida cualquier RTX o iGPU moderna con WebGPU, y también en CPU.
- Opciones de despliegue: `onnxruntime-web` con WebGPU o WASM (objetivo principal), y `onnxruntime` en Python/C++/otros entornos compatibles con ONNX `ir_version=9`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / tableros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GobanLens v3 (esta ficha) | Red KataGo v8 exportada a ONNX | 3,19 MB (INT8) / 5,78 MB (FP16) | 9×9, 13×13, 19×19 con formas dinámicas | MIT | Hugging Face, ONNX |
| KataGo `kata1-b10c128` nativo | Red KataGo v8 en formato nativo | No disponible en la información | 9×9, 13×13, 19×19 | MIT | katagotraining.org |
| Otras redes KataGo (p. ej. b6c96, b18c384) | Redes KataGo de distinto tamaño | No disponible en la información | 9×9, 13×13, 19×19 | MIT | katagotraining.org |
| Motores de Go alternativos (Leela Zero, etc.) | Redes de política/valor para Go | No disponible en la información | Principalmente 19×19 | Varía | Repositorios públicos |

La comparativa se limita a la familia KataGo y motores equivalentes; no se dispone de datos numéricos de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de pesos, no un modelo nuevo: la calidad de juego depende íntegramente de la red `kata1-b10c128` de KataGo y de la búsqueda MCTS que la acompañe; el ONNX solo aporta evaluación de posición.
- La variante INT8 introduce un error máximo de winrate de 0,03131 y de lead de 0,5126 puntos en las 11 posiciones medidas; para análisis fino conviene usar la variante FP16.
- El modelo no genera texto ni mantiene conversaciones: no debe presentarse como un LLM ni usarse para tareas de lenguaje.
- No se documentan sesgos ni comportamientos anómalos específicos, pero al ser una red entrenada por auto-juego puede reflejar las limitaciones de las reglas y configuraciones de entrenamiento de KataGo.
- La licencia MIT del checkpoint original y de la conversión permite uso comercial, pero exige conservar la atribución a KataGo y a sus autores.
- La compatibilidad con `onnxruntime-web` requiere `ir_version=9` y un entorno con WebGPU o WASM; el rendimiento real en navegador no está cuantificado en la información disponible.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0.0 GB en la ficha de Hugging Face, lo que sugiere que los ficheros pueden no estar subidos o que las métricas no están actualizadas; conviene verificar la integridad con los SHA-256 publicados.

## Enlaces

- Hugging Face: https://huggingface.co/dlwj/gobanlens-v3
- Redes oficiales de KataGo: https://katagotraining.org/networks/
- KataGo (repositorio y documentación): https://github.com/lightvector/KataGo
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
