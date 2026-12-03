# andrewveda/LFM2.5-230M-Chess

## Resumen

LFM2.5-230M-Chess es un motor de ajedrez de 230 millones de parámetros con interfaz de modelo de lenguaje, desarrollado por el usuario andrewveda (el artículo y la demo originales son de Maxime Labonne) mediante destilación de Stockfish sobre el modelo base LiquidAI/LFM2.5-230M-Base. El modelo trata cada movimiento legal de ajedrez como un token único del vocabulario, de modo que la generación de jugadas se reduce a una predicción de siguiente token sobre un conjunto restringido.

El modelo lee una posición como un prompt fijo de 80 tokens que codifica las 64 casillas, el turno, los derechos de enroque, la columna de captura al paso, el contador de medios movimientos, el número de repeticiones y las últimas 8 jugadas. Primero predice su propia probabilidad de victoria y después predice un token de movimiento; el host enmascara los logits a las jugadas legales, de forma que el modelo no puede emitir una jugada ilegal.

Es relevante porque demuestra que un transformer pequeño (230M parámetros, 0,5 GB en safetensors) puede alcanzar un nivel de juego notable (unos 2004 Elo con búsqueda superficial de profundidad 3 y unos 1500 Elo con la política directa de una sola pasada) sin necesidad de GPU de gama alta. Se publica bajo licencia LFM Open License v1.0 y solo está entrenado para inglés y notación de ajedrez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LFM2 (familia Liquid AI), ajuste fino del modelo base LFM2.5-230M-Base |
| Parametros totales | 230.688.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el prompt de ajedrez usa 80 tokens fijos) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (existe una version ONNX publicada por el autor original) |
| Idiomas soportados | en (inglés; uso efectivo limitado a notación de ajedrez y FEN) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | safetensors (tambien disponible ONNX en el repo del autor original) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-230M-Base, un transformer de la familia LFM2 de Liquid AI, y se ajusta mediante destilación de Stockfish para convertir el problema de elegir jugada en un problema de modelado de lenguaje. La innovación principal es la tokenización del ajedrez: se añaden 2.106 tokens nuevos (los IDs empiezan en 64402) que cubren todos los movimientos posibles, tokens de valor de 64 niveles y tokens especiales como el de mejor movimiento. Cada posición se serializa en un prompt de exactamente 80 tokens a partir del FEN.

La inferencia requiere dos pasadas cortas hacia delante: la primera obtiene la evaluación del modelo mediante argmax sobre los 64 tokens de valor (donde el token de valor k representa una probabilidad de victoria en el intervalo [k/64, (k+1)/64)), y la segunda, tras añadir el token de valor y el token de mejor movimiento, aplica una máscara sobre los logits de movimiento limitándolos a las jugadas legales y toma el argmax. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; el método declarado es destilación de Stockfish.

## Capacidades

- Predicción de movimientos legales de ajedrez con garantía de legalidad mediante enmascaramiento de logits en el host.
- Evaluación de posición: estimación de probabilidad de victoria en 64 niveles discretos.
- Codificación completa del estado de la partida en 80 tokens (casillas, turno, enroques, al paso, reloj de medios movimientos, repeticiones y últimas 8 jugadas).
- Juego con política directa de una sola pasada (aproximadamente 1500 Elo) o con búsqueda superficial de profundidad 3 (aproximadamente 2004 Elo).
- Integración con la librería transformers mediante AutoModelForCausalLM.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido; sus capacidades se limitan al dominio del ajedrez.

## Casos de uso

- Análisis de partidas y posiciones: dado un FEN, el modelo devuelve una evaluación de probabilidad de victoria y una jugada sugerida, útil para revisar partidas propias o de terceros sin depender de un motor externo pesado.
- Motor de ajedrez ligero para aplicaciones web o móviles: con 230M parámetros y 0,5 GB de pesos, puede ejecutarse en un navegador mediante la versión ONNX, como demuestra la demo ChessLFM Space.
- Entrenamiento y estudio de táctica: la evaluación en 64 niveles permite comparar la valoración del modelo con la de un motor clásico para detectar posiciones críticas.
- Generación de datasets de ajedrez: el modelo puede etiquetar posiciones con jugadas candidatas y probabilidades de victoria para construir corpus de entrenamiento de otros modelos.
- Investigación en tokenización de dominios: sirve como caso de estudio de cómo mapear un espacio de acciones discreto (movimientos legales) a tokens de un modelo de lenguaje.
- Prototipado de asistentes de ajedrez conversacionales: combinado con un wrapper que traduzca FEN a texto y viceversa, puede integrarse en interfaces de chat para explicar jugadas, aunque el modelo en sí no genera explicaciones en lenguaje natural.
- Benchmarking de destilación: útil para comparar la eficacia de la destilación de Stockfish frente a otros enfoques de imitación en modelos pequeños.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Elo con busqueda de profundidad 3 | aproximadamente 2004 |
| Elo con politica directa (una pasada) | aproximadamente 1500 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros no aplican a este modelo de dominio específico).

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 0,5 GB de pesos más overhead de activaciones y KV cache; en la práctica cabe en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100, H100; el modelo es tan pequeño que la GPU no es el cuello de botella.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM; también puede ejecutarse en CPU con latencia aceptable para ajedrez.
- Opciones de despliegue: transformers (referencia), ONNX Runtime (versión oficial publicada), potencialmente llama.cpp u Ollama si se convierte a GGUF (no confirmado en la información disponible), vLLM y TGI para servir en producción.
- Latencia y throughput: no disponibles de forma explícita; cada jugada requiere dos pasadas cortas hacia delante sobre un prompt de 80 tokens, lo que en GPU moderna se traduce en milisegundos por jugada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Elo / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-230M-Chess | 230M | prompt de 80 tokens | ~2004 (profundidad 3), ~1500 (directo) | lfm1.0 | Hugging Face, ONNX, demo Space |
| Stockfish (referencia) | no aplica (motor clásico) | no aplica | más de 3500 Elo en configuración completa | GPLv3 | Descarga directa |
| Leela Chess Zero | redes de decenas de millones de parámetros | no aplica | más de 3000 Elo con búsqueda | GPLv3 | Descarga directa |
| Modelos de lenguaje pequeños de propósito general (por ejemplo, LFM2.5-230M-Base) | 230M | varios miles de tokens | no juegan ajedrez de forma fiable | lfm1.0 | Hugging Face |

La comparación con Stockfish y Leela no es directa porque estos emplean búsqueda masiva y hardware dedicado, mientras que LFM2.5-230M-Chess es un modelo de lenguaje que predice jugadas con búsqueda mínima. Frente a modelos de lenguaje de propósito general del mismo tamaño, la diferencia es que este está especializado y garantiza legalidad de movimientos.

## Limitaciones y advertencias

- Solo está entrenado para inglés y notación de ajedrez; no es un modelo de lenguaje general y no debe usarse para generación de texto libre.
- La legalidad de las jugadas depende del enmascaramiento en el host; sin esa máscara, el modelo podría emitir tokens de movimiento ilegales.
- El nivel de juego es modesto en comparación con motores clásicos: aproximadamente 2004 Elo con búsqueda de profundidad 3 y unos 1500 Elo en política directa, insuficiente para juego competitivo serio.
- Riesgo de alucinación en la evaluación de posición: la probabilidad de victoria es una estimación discreta en 64 niveles y puede desviarse en posiciones poco representadas en el entrenamiento.
- La licencia LFM Open License v1.0 (lfm1.0) impone restricciones que deben revisarse antes de uso comercial; no es una licencia permisiva tipo MIT o Apache 2.0.
- El modelo base es LFM2.5-230M-Base, por lo que hereda posibles sesgos del corpus original, aunque su uso efectivo está acotado al ajedrez.
- No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset de destilación, lo que limita la reproducibilidad.
- El repositorio del autor andrewveda tiene pocas descargas (113) y ningún like; la versión de referencia con artículo y demo es la de mlabonne, por lo que conviene verificar la procedencia de los pesos antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andrewveda/LFM2.5-230M-Chess
- Modelo original de referencia: https://huggingface.co/mlabonne/LFM2.5-230M-Chess
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M-Base
- Articulo de Maxime Labonne: https://maximelabonne.substack.com/p/chesslfm-2000-elo-in-230m-params
- Demo ChessLFM Space: https://hf.co/spaces/mlabonne/ChessLFM
- Version ONNX: https://hf.co/mlabonne/LFM2.5-230M-Chess-ONNX
