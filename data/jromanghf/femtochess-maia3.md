# jromanghf/femtochess-maia3

## Resumen

femtochess-maia3 es una conversión a safetensors de los pesos de Maia-3 5M (CSSLab, Universidad de Toronto), un transformer de 5 millones de parámetros que predice el movimiento que jugaría un humano con un nivel Elo determinado en lugar de la jugada óptima. El problema que resuelve es el de modelar el estilo humano en ajedrez para análisis, entrenamiento y motores de ajedrez adaptados al jugador. Este repositorio no aporta trabajo nuevo sobre el modelo: solo cambia el contenedor de los pesos para que los lea una implementación en Rust pensada para FemtoChess, un ordenador de ajedrez para tableros electrónicos basado en el microcontrolador ESP32-P4.

Se distribuyen dos variantes: una en float32 (20,9 MB) y otra cuantizada a int8 (5,4 MB) para aprovechar las instrucciones SIMD enteras (PIE) del ESP32-P4, que no dispone de SIMD de coma flotante. La cuantización mantiene el rendimiento predictivo: sobre 20.007 posiciones de partidas rápidas y clásicas de Lichess acierta la jugada humana el 54,16 % de las veces frente al 54,15 % de la versión float32, con la misma jugada principal en el 97,9 % de 1.000 posiciones evaluadas y una divergencia KL media de 9,5·10⁻⁴. El modelo original se describe en el artículo *Chessformer* (arXiv:2605.19091).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Chessformer) con matriz de sesgo de atención compartida entre bloques |
| Parámetros totales | ~5 millones |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de posición de ajedrez, no texto) |
| Tipos de cuantización | float32 e int8 (escalas float32 por salida; normas, embeddings de Elo y sesgos en float32) |
| Idiomas soportados | no aplica (modelo específico de ajedrez; idiomas no disponibles) |
| Licencia | no disponible en este repositorio; el código original de CSSLab es AGPL-3.0 |
| Formato de pesos | safetensors (`maia3-5m.safetensors` float32, `maia3-5m-int8.safetensors` int8) |

## Arquitectura y entrenamiento

El modelo es un transformer de 5 millones de parámetros que recibe una posición de ajedrez y produce una política sobre movimientos legales y una cabeza de valor, condicionada por el nivel Elo del jugador mediante embeddings de Elo. La arquitectura, descrita como *Chessformer* en arXiv:2605.19091, comparte entre todos los bloques una única matriz de sesgo de atención (`gab_shared_weight`), que en el checkpoint original aparecía repetida en cada bloque; el script `convert.py` de este repositorio verifica que las copias son iguales y la almacena una sola vez. Los tensores conservan los valores float32 originales y el diseño de PyTorch (peso de una capa Linear con forma `(out, in)`), y la arquitectura queda escrita en los metadatos del archivo (`history`, `dim_vit`, `num_blocks`, etc.) para que un lector no necesite nada más.

No hay entrenamiento nuevo en este repositorio: los pesos provienen de `UofTCSSLab/Maia3-5M` (archivo `maia3-5m.pt`, revisión `b6559de2398d7140b985f28fd2c19fb5e47ddabe`, SHA-256 `ba14208b2992d85502f5fb501934abf6aaaeb355e9f3fdf90e326911f562524f`). Los detalles de dataset, número de tokens y método de ajuste (RLHF, DPO u otros) del modelo original no están disponibles en la información proporcionada. La cuantización int8 aplica −127…127 a todas las matrices usadas en productos (bloques, proyección de tokens, generador de sesgo de atención, cabezas de política y valor) con una escala float32 por salida igual a su magnitud máxima dividida entre 127; el resultado es determinista (idéntico byte a byte en cada ejecución).

## Capacidades

- Predicción de movimientos de ajedrez propios de un humano de un nivel Elo dado, frente a la jugada óptima de motor.
- Salida de política (distribución sobre movimientos legales) y de valor de la posición.
- Condicionamiento por nivel Elo mediante embeddings incluidos en los pesos.
- Ejecución verificada en una implementación en Rust para ESP32-P4, leyendo el safetensors tensor a tensor.
- Modo int8 con SIMD entero para microcontroladores sin SIMD de coma flotante.
- No soporta texto, visión, audio, tool calling, agentes ni capacidades multilingües: es un modelo exclusivamente de ajedrez.

## Casos de uso

- Motor de ajedrez para tableros electrónicos: FemtoChess lo ejecuta en un ESP32-P4 con la variante int8 (5,4 MB), lo que permite generar jugadas con estilo humano directamente en el dispositivo sin conexión a la nube.
- Análisis de partidas de jugadores humanos: al predecir la jugada probable según el Elo, sirve para estimar el nivel de un jugador o detectar jugadas anómalas respecto a su perfil.
- Entrenamiento de ajedrecistas: permite mostrar qué jugada haría un jugador de un nivel objetivo y compararla con la del jugador real.
- Simulación de adversarios por Elo: se pueden generar partidas contra un estilo ajustado a un nivel concreto para prácticas o torneos asistidos.
- Investigación en modelado de comportamiento humano: la arquitectura de 5 millones de parámetros y las métricas publicadas (54,16 % de acierto sobre 20.007 posiciones de Lichess) la hacen ligera para experimentos de predicción de jugadas.
- Integración en pipelines de validación de conversiones: las comprobaciones incluidas (misma jugada principal y logits con diferencia < 2·10⁻⁵ en 1.000 posiciones) permiten verificar portes de los pesos a otros formatos o lenguajes.

## Benchmarks y rendimiento

| Métrica | float32 | int8 |
|---|---|---|
| Misma jugada principal que la referencia PyTorch (1.000 posiciones, activaciones int8) | — | 97,9 % |
| Divergencia KL media de la política (1.000 posiciones) | — | 9,5·10⁻⁴ |
| Predicción de la jugada humana en 20.007 posiciones de Lichess (rápidas y clásicas) | 54,15 % | 54,16 % |
| Diferencia máxima de logits frente a la referencia PyTorch (1.000 posiciones) | < 2·10⁻⁵ | no disponible |
| Tamaño en disco | 20,9 MB | 5,4 MB |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, que no aplican a este modelo) en la información disponible.

## Requisitos de hardware

- Huella de memoria: 20,9 MB en float32 y 5,4 MB en int8; el tamaño en parámetros (~5 millones) hace que quepa en cualquier GPU de consumo, así como en microcontroladores.
- Hardware objetivo declarado: ESP32-P4, donde la variante int8 usa las instrucciones SIMD enteras (PIE) para multiplicar int8 de 16 en 16.
- GPU recomendadas: no aplica; cualquier GPU consumer o incluso CPU es suficiente por la carga computacional mínima.
- Despliegue: implementación en Rust de FemtoChess para el ESP32-P4 y código de referencia en PyTorch del repositorio `CSSLab/maia3`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| femtochess-maia3 (esta ficha) | ~5 M | no aplica | 54,16 % de acierto de jugada humana (int8); 97,9 % de coincidencia con la jugada principal de la referencia | no disponible en el repo (código original AGPL-3.0) | Hugging Face |
| UofTCSSLab/Maia3-5M | ~5 M | no aplica | referencia PyTorch | no disponible | Hugging Face |
| Otros modelos Maia / Chessformer | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables (tamaño o tarea) en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio no contiene trabajo original sobre el modelo; cualquier problema de los pesos proviene del modelo base `UofTCSSLab/Maia3-5M`.
- La licencia del repositorio no está indicada; el código original de CSSLab es AGPL-3.0, por lo que conviene comprobar las condiciones antes de un uso comercial.
- La variante int8 no reproduce exactamente la float32: en un 2,1 % de las posiciones (sobre 1.000) cambia la jugada principal, aunque el acierto global sobre datos de Lichess es prácticamente idéntico.
- El modelo solo entiende posiciones de ajedrez; no es un modelo de texto y no debe esperarse razonamiento, generación de lenguaje ni otras capacidades.
- No hay información sobre sesgos, idiomas, contexto ni latencias del modelo original en la información proporcionada.
- La firma de los archivos conviene verificarla con los SHA-256 publicados: `maia3-5m.safetensors` (`44cd528d65e7ebe1a0c460d8410af08c4c1ffc5de917186f4eeff9f730e1e005`) y `maia3-5m-int8.safetensors` (`1d14759e37694b76578b5a6bad534b44732abc96b5319a8402a6f587f04fd11f`).

## Enlaces

- Hugging Face: https://huggingface.co/jromanghf/femtochess-maia3
- Modelo base: https://huggingface.co/UofTCSSLab/Maia3-5M
- Código y artículo originales: https://github.com/CSSLab/maia3
- Artículo *Chessformer*: https://arxiv.org/abs/2605.19091
- safetensors: https://github.com/huggingface/safetensors
