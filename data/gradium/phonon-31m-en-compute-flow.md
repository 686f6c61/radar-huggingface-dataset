# gradium/phonon-31m-en-compute-flow

## Resumen

phonon-31m-en-compute-flow es el empaquetado del modelo de síntesis de voz (text-to-speech) phonon-31m-en de Gradium, preparado específicamente para ejecutarse en Arm Compute Flow, el framework de inferencia de Arm. Se trata del mismo modelo que el original, únicamente con los formatos de fichero adaptados para funcionar sobre el "brick" estándar `tts:pocket-tts` sin modificar código, ya que Phonon comparte arquitectura con Pocket TTS de Kyutai.

El modelo tiene 18.916.352 parámetros de pesos completos (denominado "31m" por su tamaño nominal) y un repositorio de apenas 0,1 GB, lo que refleja su orientación a despliegue en dispositivos con recursos limitados. Genera audio en inglés a partir de texto mediante un transformer de flow-matching cuantizado a 8 bits (Q8_0) para el núcleo generativo, acompañado de un decodificador Mimi en LiteRT a precisión completa.

Su relevancia radica en que permite ejecutar TTS de calidad en entornos edge y embebidos mediante Compute Flow, con licencia Apache 2.0 y una arquitectura modular que combina ONNX Runtime, llama.cpp y LiteRT en un único pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow-matching (arquitectura Phonon / Pocket TTS) con decodificador Mimi |
| Parametros totales | 18.916.352 (pesos completos, metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limite practico: 500 frames, 40 segundos de audio por peticion) |
| Tipos de cuantizacion | Q8_0 (8 bits) para el transformer de flow-matching; f32 para el decodificador Mimi |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (flowlm.q8_0.gguf), ONNX (text_encoder, simple_mlpada_ln, latent_proj), TFLite/LiteRT (mimi_decoder), SentencePiece (tokenizer.model), NumPy (assets) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Phonon, idéntica a Pocket TTS de Kyutai. El pipeline se compone de varias piezas: un codificador de texto basado en una tabla de embeddings (text_encoder.onnx), un transformer de flow-matching cuantizado a 8 bits en formato GGUF (flowlm.q8_0.gguf) que genera latentes, una cabeza de flow y una cabeza de fin de habla (simple_mlpada_ln.onnx), una proyección de latentes (latent_proj.onnx) y un decodificador Mimi en streaming a precisión completa (mimi_decoder.tflite) que convierte los latentes en audio. La tokenización se realiza con SentencePiece.

El paquete fue convertido desde los pesos originales de phonon-31m-en y verificado componente a componente contra el runtime de Phonon con las mismas entradas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Como innovaciones técnicas destacables, el modelo utiliza flow-matching para la generación de latentes y un decodificador de códec neuronal (Mimi) en modo streaming, lo que permite síntesis de audio de baja latencia.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto escrito.
- Generación de audio en streaming gracias al decodificador Mimi en modo streaming.
- Voz por defecto incluida en el paquete (assets/default.npy); no incluye voces adicionales.
- Control de longitud limitado a 500 frames (40 segundos de audio) por petición.
- Muestreo con temperatura 0.3 (valor por defecto del runtime de Phonon) y umbral de fin de habla de +4.0.
- Integración con Arm Compute Flow mediante el brick `tts:pocket-tts` sin cambios de código.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo exclusivamente TTS).
- No dispone de capacidades de visión, audio de entrada ni modo thinking.

## Casos de uso

- Asistentes de voz en dispositivos embebidos: el modelo cabe en 0,1 GB y se ejecuta sobre Compute Flow en hardware Arm, lo que permite integrar TTS en dispositivos IoT, wearables o electrodomésticos con memoria y cómputo limitados.
- Lectura de notificaciones y avisos en sistemas edge: con hasta 40 segundos de audio por petición, es adecuado para locutar mensajes cortos generados dinámicamente en el propio dispositivo sin depender de la nube.
- Síntesis de voz en aplicaciones de accesibilidad: permite convertir texto en audio localmente en dispositivos de asistencia, con licencia Apache 2.0 que facilita su redistribución.
- Generación de avisos pregrabados dinámicos en kioscos o terminales: el pipeline modular (ONNX + llama.cpp + LiteRT) se integra en el brick estándar de Compute Flow, simplificando el despliegue en terminales interactivos.
- Prototipado de interfaces conversacionales en inglés: al ejecutarse localmente con el runtime de Compute Flow, sirve para validar flujos de voz en entornos de desarrollo antes de pasar a una API en producción.
- Evaluación de TTS en pipelines de CI/CD: el paquete incluye SHA256SUMS y un manifiesto JSON, lo que permite verificar la integridad de los artefactos y automatizar pruebas de síntesis en integración continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,1 GB, por lo que el modelo es apto para dispositivos con memoria muy limitada.
- GPU recomendadas: no disponible; el paquete está orientado a Arm Compute Flow, por lo que el hardware objetivo son plataformas Arm (CPU/GPU/NPU compatibles con Compute Flow).
- Cabe en GPU consumer: no disponible; por tamaño (18,9 M de parámetros y 0,1 GB en disco) es previsible que quepa en cualquier GPU consumer, pero no se confirma en la información proporcionada.
- Opciones de despliegue: Arm Compute Flow mediante el brick `tts:pocket-tts` (instalación con `compute-flow model install tts:pocket-tts phonon-31m-en-q8-0`); el transformer usa llama.cpp (formato GGUF), el codificador y las cabezas usan ONNX Runtime, y el decodificador usa LiteRT. Para el runtime de Phonon (CLI, Python, navegador, iOS, Android) existe el paquete gradium/phonon-31m-en; para llama.cpp y audio.cpp existen gradium/phonon-31m-en-llamacpp y gradium/phonon-31m-en-audiocpp.
- Latencia y throughput estimados: no disponible; la model card señala que el brick reinyecta el prompt de voz en cada petición, por lo que el primer audio tarda más que en el runtime de Phonon, que condiciona la voz una sola vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / limite | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| gradium/phonon-31m-en-compute-flow | 18,9 M (pesos completos) | 500 frames (40 s de audio) | Ingles | Apache 2.0 | GGUF + ONNX + TFLite (Compute Flow) |
| gradium/phonon-31m-en | No disponible | No disponible | Ingles | Apache 2.0 | Runtime Phonon (CLI, Python, navegador, iOS, Android) |
| gradium/phonon-31m-en-llamacpp | No disponible | No disponible | Ingles | Apache 2.0 | llama.cpp |
| gradium/phonon-31m-en-audiocpp | No disponible | No disponible | Ingles | Apache 2.0 | audio.cpp |

Los tres paquetes comparados son variantes de empaquetado del mismo modelo base (phonon-31m-en) para distintos runtimes; la diferencia entre ellos es el formato de fichero y el motor de inferencia, no la arquitectura ni los pesos. No se dispone de datos de benchmarks que permitan comparar el rendimiento con modelos TTS de otros autores.

## Limitaciones y advertencias

- Solo soporta inglés; no hay soporte multilingüe.
- El paquete incluye únicamente la voz por defecto del modelo; no se pueden seleccionar otras voces.
- El texto se envía al tokenizador tal cual: números, símbolos y abreviaturas deben escribirse en palabras (el runtime de Phonon lo hace automáticamente con `--lang en`, pero el brick de Compute Flow no).
- La cuantización Q8_0 y la aproximación tanh de GELU de llama.cpp (frente al GELU exacto de Phonon) provocan pequeñas diferencias en los latentes generados.
- Los condicionadores de Phonon (número de hablantes, duración) se pliegan como sesgo constante en sus valores por defecto y no se pueden modificar.
- El brick conserva dos frames adicionales tras el fin de habla y genera el ruido con su propio generador, por lo que el audio no es idéntico muestra a muestra al del runtime de Phonon.
- La reinyección del prompt de voz en cada petición incrementa el tiempo hasta el primer audio respecto al runtime de Phonon.
- Límite de 500 frames (40 segundos de audio) por petición según el manifiesto.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial y redistribución con atribución; el modelo se apoya en Pocket TTS y el códec Mimi de Kyutai.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gradium/phonon-31m-en-compute-flow
- Modelo base: https://huggingface.co/gradium/phonon-31m-en
- Paquete para llama.cpp: https://huggingface.co/gradium/phonon-31m-en-llamacpp
- Paquete para audio.cpp: https://huggingface.co/gradium/phonon-31m-en-audiocpp
- Colección de todos los modelos Phonon: https://huggingface.co/collections/gradium/phonon
- Runtime en GitHub: https://github.com/gradium-ai/xn-ptts
- Arm Compute Flow: https://github.com/ARM-software/compute-flow
- Bricks de Compute Flow: https://github.com/ARM-software/compute-flow-bricks
- Web de Phonon: https://gradium.ai/phonon
- Web de Gradium: https://gradium.ai/
- Pocket TTS (Kyutai): https://github.com/kyutai-labs/pocket-tts
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
