# ber4444/maia3-5m-litert

## Resumen

Maia-3 5M es un modelo neuronal de predicción de jugadas de ajedrez desarrollado por el CSSLab de la Universidad de Toronto. Su objetivo no es jugar al ajedrez de forma óptima, sino predecir qué movimiento elegiría un jugador humano de un nivel Elo determinado, lo que lo hace útil para análisis de partidas, entrenamiento personalizado y modelado del comportamiento humano en ajedrez. Esta ficha concreta documenta la conversión a LiteRT (TensorFlow Lite) publicada por el usuario ber4444, que no aporta datos de entrenamiento nuevos ni modifica los pesos aprendidos en la versión `.tflite` principal.

La conversión está pensada para su uso en dispositivos móviles y web: el proyecto compose-multiplatform-chess descarga el archivo desde este repositorio y lo empaqueta en sus builds de Android e iOS. El modelo procesa una secuencia de ocho tableros codificados en one-hot (64 casillas × 97 planos) junto con el Elo del jugador y del rival, y devuelve logits sobre 4352 movimientos posibles (4096 movimientos de casilla a casilla y 256 promociones).

La relevancia de esta ficha reside en que ofrece una vía práctica de desplegar Maia-3 en entornos con recursos limitados mediante LiteRT, con una variante cuantizada a int8 (solo pesos) que reduce el tamaño del archivo y mantiene el cómputo en float32. La licencia AGPL-3.0 condiciona su uso en productos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal específica para ajedrez (Maia-3), convertida a grafo LiteRT/TFLite; no se detalla la topología interna en la información disponible |
| Parámetros totales | 5M (según el nombre del checkpoint base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 8 tableros × 64 casillas × 97 planos |
| Tipos de cuantización | float32 (archivo principal) e int8 solo pesos con escalas por canal (archivo `maia3-5m-int8.tflite`) |
| Idiomas soportados | no disponible (modelo específico de ajedrez, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.tflite` (LiteRT); checkpoint original en `.pt` (PyTorch) |
| Tamaño del archivo | 20.813.796 bytes (`maia3-5m.tflite`); 5.889.056 bytes (`maia3-5m-int8.tflite`) |
| Entradas | `args_0`: float32 `[1, 64, 97]`; `args_1`: int32 `[1]` (Elo propio); `args_2`: int32 `[1]` (Elo rival) |
| Salida | `output_0`: logits `[1, 4352]` |
| Conversor | litert-torch 0.10.0 sobre torch 2.14.1, con jax/jaxlib 0.11.2 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original Maia-3 5M más allá de que se trata de una red neuronal de 5 millones de parámetros entrenada para predecir movimientos humanos. La conversión a LiteRT preserva el grafo original con un único cambio explícito: la operación `torch.nn.RMSNorm` se reescribe como `x * rsqrt(mean(x²) + eps) * weight` con el epsilon por defecto de torch. Según el autor, todos los logits de movimientos legales coinciden con el modelo PyTorch sin modificar dentro de una tolerancia de `9.5e-06` en las posiciones de referencia.

La codificación de entrada consiste en ocho tableros one-hot de 12 planos cada uno (el más antiguo primero), cada uno reflejado e intercambiando colores cuando juegan las negras, más una columna de reloj a cero. Los Elo propio y del rival se pasan como enteros. La salida son logits sobre 4352 movimientos: los índices 0–4095 corresponden a `from * 64 + to`, y los índices 4096–4351 a promociones en `4096 + (fromFile * 8 + toFile) * 4 + {q, r, b, n}`. No se dispone de información sobre el número de tokens, la composición del dataset ni el uso de RLHF o DPO en el entrenamiento original.

La variante `maia3-5m-int8.tflite` aplica cuantización solo de pesos a 8 bits con escalas por canal, manteniendo todas las operaciones en float32. A diferencia del archivo principal, esta variante sí modifica los pesos aprendidos. El proceso de exportación es determinista: volver a ejecutarlo reproduce el archivo byte a byte.

## Capacidades

- Predicción de movimientos de ajedrez condicionada por el nivel Elo del jugador y del rival.
- Modelado del comportamiento humano en ajedrez, no de juego óptimo.
- Procesamiento de secuencias de hasta ocho posiciones previas del tablero.
- Salida de logits sobre 4352 movimientos legales, incluidas promociones.
- Ejecución en dispositivos móviles y web mediante LiteRT.
- Variante cuantizada int8 para reducir el tamaño del archivo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de partidas de ajedrez: dado un historial de posiciones y los Elo de ambos jugadores, el modelo estima qué movimiento era más probable para un humano de ese nivel, lo que permite comparar la jugada real con la predicción y detectar desviaciones.
- Entrenamiento personalizado: un jugador puede introducir su Elo y el de su rival para obtener predicciones ajustadas a su nivel y estudiar qué movimientos son típicos en su rango, útil para preparación de aperturas y repertorio.
- Aplicaciones móviles de ajedrez: la conversión LiteRT permite integrar el modelo en apps Android e iOS sin depender de servidores, como hace compose-multiplatform-chess, descargando el archivo desde este repositorio.
- Aplicaciones web de ajedrez: el mismo archivo `.tflite` se ejecuta en el navegador mediante LiteRT, lo que habilita análisis locales sin backend.
- Investigación sobre comportamiento humano: el modelo sirve como herramienta para estudiar sesgos y patrones de decisión en ajedrez por nivel de habilidad, comparando predicciones con partidas reales de bases de datos.
- Docencia y análisis de errores: instructores pueden usar las predicciones para ilustrar qué jugadas son esperables en cada nivel y contrastarlas con las jugadas óptimas de un motor.
- Sistemas de recomendación de jugadas: en una app de entrenamiento, el modelo puede sugerir movimientos plausibles para el nivel del usuario y generar ejercicios adaptados.
- Evaluación de motores de ajedrez: las predicciones humanas sirven como referencia para medir la "humanidad" de las jugadas de un motor o de otro modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el archivo float32 ocupa unos 20,8 MB y el int8 unos 5,9 MB, por lo que cabe holgadamente en cualquier GPU consumer y en memoria de móviles.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU de móviles, navegadores y equipos de escritorio. Cualquier GPU moderna (RTX 4090, A100, H100) es sobredimensionada para este modelo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en dispositivos integrados.
- Opciones de despliegue: LiteRT/TFLite (Android, iOS, web), con el intérprete de LiteRT; el checkpoint original en PyTorch puede ejecutarse con torch.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un modelo de 5M de parámetros, la latencia esperada es de milisegundos en dispositivos móviles, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maia-3 5M (LiteRT, esta ficha) | 5M | 8 tableros | `.tflite` | AGPL-3.0 | Hugging Face |
| Maia-3 5M (original) | 5M | 8 tableros | `.pt` (PyTorch) | AGPL-3.0 | Hugging Face (UofTCSSLab/Maia3-5M) |
| Maia-3 (otras tallas) | no disponible | no disponible | no disponible | AGPL-3.0 | Repositorio CSSLab/maia3 |
| Motores de ajedrez clásicos (Stockfish, Leela Chess Zero) | no aplica | no aplica | binarios | GPL / varias | Amplia |

La comparación con motores de ajedrez clásicos no es directa: Maia-3 predice movimientos humanos, mientras que Stockfish o Leela buscan la mejor jugada. No se dispone de datos de benchmarks para comparar rendimiento predictivo con otras versiones de Maia.

## Limitaciones y advertencias

- El modelo predice movimientos humanos, no jugadas óptimas; no debe usarse como motor de ajedrez para encontrar la mejor jugada.
- La licencia AGPL-3.0 impone obligaciones copyleft: su uso en productos comerciales o servicios en red requiere liberar el código bajo la misma licencia, lo que puede ser incompatible con aplicaciones propietarias.
- La variante int8 modifica los pesos aprendidos y puede degradar ligeramente la precisión de las predicciones respecto al archivo float32.
- La entrada está fija a ocho tableros y a los Elo como enteros; no admite secuencias más largas ni metadatos adicionales.
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre el rendimiento en rangos de Elo extremos.
- El modelo no procesa lenguaje ni tiene capacidades generales; cualquier uso fuera de la predicción de movimientos de ajedrez no está soportado.
- La conversión depende de versiones concretas de litert-torch, torch y jax; cambios de versión pueden alterar la reproducibilidad byte a byte.
- No se han publicado métricas de latencia ni de precisión en la información disponible, por lo que la evaluación en producción debe hacerse por cuenta del integrador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ber4444/maia3-5m-litert
- Modelo base: https://huggingface.co/UofTCSSLab/Maia3-5M
- Código de Maia-3: https://github.com/CSSLab/maia3
- Proyecto compose-multiplatform-chess: https://github.com/ber4444/compose-multiplatform-chess
- Script de exportación: https://github.com/ber4444/compose-multiplatform-chess/tree/main/tools/maia3
- Script de cuantización: https://github.com/ber4444/compose-multiplatform-chess/tree/main/tools/maia3
- Documentación de procedencia: https://github.com/ber4444/compose-multiplatform-chess/blob/main/docs/maia3-model-provenance.md
