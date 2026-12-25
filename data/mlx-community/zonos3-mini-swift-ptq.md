# mlx-community/ZONOS3-Mini-swift-ptq

## Resumen

ZONOS3-Mini-swift-ptq es una conversión a formato MLX del modelo de síntesis de voz ZONOS3-Mini de Zyphra, empaquetada específicamente para el port en Swift sobre Apple Silicon `mlx-zonos3-tts-swift`. El modelo original resuelve síntesis de voz multilingüe en tiempo real a 44,1 kHz con clonación de voz a partir de un embedding de hablante de 192 dimensiones, y esta conversión lo hace consumible desde aplicaciones Swift nativas en macOS/iOS sin dependencias de Python.

El repositorio no contiene pesos nuevos: repackea bit a bit los bloques `Q4_0`/`Q8_0` del GGUF oficial de Zyphra a cuantización afín de MLX (grupo de 32), mantiene el decodificador de códec en fp16/fp32 y el codificador de hablante MECT-B2 en fp32, y añade 27 voces predefinidas en un único `voices.json`. El tamaño total del repo es de 1,3 GB, con backbone cuantizado a 4 bits en expertos y 8 bits en mezcladores de secuencia.

La relevancia ahora es de infraestructura: permite ejecutar TTS de calidad 44,1 kHz con clonación de voz enteramente en local sobre Apple Silicon, con latencia de primera muestra en decenas de milisegundos y unas 9-10 veces tiempo real en un M5 Max según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone tipo Mixture-of-Experts con mezcladores de secuencia (según nombres de tensores en la model card); decodificador de códec `keep2_plain`; codificador de hablante MECT-B2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE mencionada, número no publicado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en expertos y 8 bits en mezcladores de secuencia (repack de `Q4_0`/`Q8_0` GGUF a cuantización afín MLX, grupo 32); head de logits a 8 bits; códec en fp16/fp32; codificador de hablante en fp32 |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`); normalización de texto para 43 idiomas en el paquete Swift 0.3.0+; lista concreta de idiomas no disponible |
| Licencia | Apache-2.0 para los pesos (Zyphra, Inc.); código Swift bajo MIT |
| Formato de pesos | `safetensors` (MLX), con `config.json`, `tokenizer.json` y `voices.json` |

## Arquitectura y entrenamiento

La model card describe un backbone de lenguaje con mezcladores de secuencia y capas de expertos, derivado del GGUF post-training-quantized oficial de Zyphra (`gguf/backbone-ptq.gguf`). El sistema completo combina tres componentes: el backbone LM que produce representaciones de audio, el decodificador de códec `keep2_plain` (derivado de `gguf/zac-keep2.gguf`) que convierte esas representaciones en audio a 44,1 kHz, y el codificador de hablante MECT-B2 (`gguf/spk-encoder.gguf`) que extrae embeddings de 192 dimensiones para condicionar la voz. El tokenizador es un SuperBPE embebido en el GGUF del backbone.

La conversión no reentrena ni recalibra: los bloques `Q4_0`/`Q8_0` de GGUF se reempaquetan bit a bit a cuantización afín de MLX, y el único tensor calculado es la head de logits, que replica la cuantización a `Q8_0` que aplica el servidor MLX original al cargar un backbone cuantizado. Se añaden 143 filas de embeddings de texto extra (138 de pronunciación, 1 de inicio, 4 de pausa) en fp16 procedentes de `pause_tokens_s5000.pt` de Zyphra. El repositorio fuente es `Zyphra/ZONOS3-Mini` en la revisión `7146a686b62bcb0661528fa300984e815e10152b`. No se publican en la información disponible datos sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO.

## Capacidades

- Síntesis de voz multilingüe a 44,1 kHz en tiempo real.
- Clonación de voz a partir de un embedding de hablante de 192 dimensiones, ya sea extraído de una referencia PCM o tomado de `voices.json` (27 voces predefinidas).
- Normalización de números, fechas y símbolos en 43 idiomas mediante `zyphra-textnorm` en el paquete Swift 0.3.0 y posteriores.
- Estabilización de textos muy cortos (una o dos palabras) en versiones 0.3.0+.
- Control de pausas mediante tokens de pausa (cuatro marcadores, con efecto máximo de unos 0,5 s).
- Ejecución nativa en Swift sobre MLX, integrable mediante `MLXEngine` como paquete `MLXZonos3TTS` en la capacidad `tts`.
- Generación determinista reproducible con semilla dentro de Swift (aunque no reproduce las tomas del runtime original).

## Casos de uso

- Lectura por voz en aplicaciones macOS/iOS nativas: integrando `ZONOS3TTS` en una app Swift se puede convertir texto a audio a 44,1 kHz con latencia de primera muestra de decenas de milisegundos, adecuado para asistencia por voz offline.
- Audiolibros y podcasts generados localmente: el modelo permite narrar textos largos sin salida a la nube, seleccionando entre las 27 voces de `voices.json` o clonando una voz con consentimiento.
- Atención al cliente en dispositivos Apple: el TTS se puede combinar con LLMs locales mediante `MLXEngine`, produciendo respuestas habladas en la propia máquina con un pico de 2,8 GB de memoria según la model card.
- Accesibilidad y lectores de pantalla: la síntesis multilingüe con normalización de números y fechas en 43 idiomas cubre la lectura de interfaces con cifras y símbolos sin preprocesado manual.
- Doblaje y prototipado de contenido: clonación aproximada de voz de un hablante autorizado para generar borradores de locución y pruebas de doblaje en distintos idiomas.
- Agentes conversacionales locales: al ejecutarse a 9-10 veces tiempo real en un M5 Max, el modelo puede servir como capa de voz de un agente que necesite respuestas habladas rápidas en un portátil.
- Generación de avisos y notificaciones habladas en sistemas embebidos con Apple Silicon: la huella residente de 1,6 GB y el pico de 2,8 GB permiten incrustar TTS en daemons nativos sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento aportados son de eficiencia en hardware: en un Apple M5 Max mediante el port Swift, el modelo alcanza aproximadamente 9-10 veces tiempo real, primera muestra de audio en decenas de milisegundos, 1,6 GB de memoria residente y 2,8 GB de pico.

## Requisitos de hardware

- Memoria: 1,6 GB residentes y 2,8 GB de pico según la model card en un M5 Max; el repo completo ocupa 1,3 GB en disco.
- GPU recomendadas: hardware Apple Silicon (M1 o posterior); las cifras de rendimiento proporcionadas corresponden a un M5 Max, no hay datos de chips inferiores.
- Compatibilidad con GPU de consumo NVIDIA/AMD: no disponible en la información proporcionada; las versiones GGUF del modelo original de Zyphra podrían ejecutarse con otros runtimes, pero este repositorio MLX no está pensado para ello.
- Opciones de despliegue: paquete Swift `mlx-zonos3-tts-swift`, o integración vía `MLXEngine` (`MLXZonos3TTS`); para Python existe la conversión separada `mlx-community/ZONOS3-Mini` orientada a `mlx-audio`; vLLM, llama.cpp, Ollama o TGI no están indicados para este formato.
- Latencia: primera muestra de audio en decenas de milisegundos y 9-10 veces tiempo real en M5 Max; throughput y latencia en otros chips no disponibles.

## Comparativa con modelos similares

| Modelo | Backend / formato | Papel en ecosistema | Licencia |
|---|---|---|---|
| mlx-community/ZONOS3-Mini-swift-ptq | MLX + Swift (`mlx-zonos3-tts-swift`) | Conversión cuantizada a 4/8 bits del ZONOS3-Mini para apps Swift nativas | Apache-2.0 |
| mlx-community/ZONOS3-Mini | MLX + Python (`mlx-audio`) | Conversión del ZONOS3-Mini para el port Python de MLX | Apache-2.0 |
| Zyphra/ZONOS3-Mini | PyTorch / GGUF original | Modelo de referencia de Zyphra con runtime propio; incluye decodificador `full_mr`, encoder de referencia sin cuantizar, edición de voz y guiado | Apache-2.0 |

No se dispone en la información proporcionada de datos comparativos de benchmarks frente a otros modelos TTS de la misma categoría, como sistemas de clonación de voz en abierto; dichos datos se marcan como no disponibles.

## Limitaciones y advertencias

- El texto se pronuncia tal cual se escribe a menos que la petición indique un idioma; la normalización de números, fechas y símbolos y la estabilización de textos cortos requieren el paquete Swift 0.3.0 o superior.
- Los marcadores de pausa son intensidades, no duraciones: el más largo produce aproximadamente 0,5 s, también en el runtime original de Zyphra.
- La clonación de voz es aproximada: parte de un embedding de 192 dimensiones y la similitud con la referencia es inferior a la de modelos de clonación de mayor tamaño; el modo de referencia cruda del original no está portado.
- No están portados los objetivos de duración, el guiado de estilo de dicción, los acentos ni la edición de habla.
- Una semilla es reproducible dentro de Swift, pero no reproduce las tomas del runtime original.
- No se incluyen el decodificador `full_mr`, el encoder de referencia cruda ni su maestro SSL, el backbone de edición de habla con adaptadores ni el paquete de guiado.
- Los pesos de este repositorio no cargan en el port Python `mlx-audio`, ni los de `mlx-community/ZONOS3-Mini` cargan en este port Swift: los diseños de nombres de tensores y metadatos son incompatibles.
- Licencia: Apache-2.0 para los pesos de Zyphra, sin términos adicionales por la conversión; el código Swift es MIT y usa un kernel Metal de `mlx-lm` bajo MIT.
- Advertencia ética explícita de la model card: clonar una voz solo con el consentimiento de su titular.
- Sesgos conocidos y riesgos de alucinación en la síntesis hablada no están documentados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/ZONOS3-Mini-swift-ptq
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini
- Conversión para Python: https://huggingface.co/mlx-community/ZONOS3-Mini
- Port Swift: https://github.com/xocialize/mlx-zonos3-tts-swift
- Integración MLXEngine: https://github.com/xocialize/mlx-engine-swift
- Port Python de referencia: https://github.com/Blaizzy/mlx-audio
- Runtime original de Zyphra: https://github.com/Zyphra/ZONOS3-Mini
