# lineofflight/pocket-tts-onnx

## Resumen

Pocket TTS ONNX es una exportación a ONNX Runtime del modelo de síntesis de voz Pocket TTS de Kyutai, publicada por el usuario lineofflight. El repositorio empaqueta siete variantes lingüísticas del modelo base (neerlandés, francés, inglés, español, portugués, alemán e italiano), cada una con seis capas transformer, en bundles independientes de unos 173 MB que incluyen el tokenizador SentencePiece, el condicionador de texto, el transformer FlowLM cuantizado a int8, el paso de flujo en float32 y el decodificador Mimi que produce audio a 24 kHz.

El problema que resuelve es la portabilidad: al convertir los pesos originales de PyTorch a ONNX, el modelo puede ejecutarse sin dependencia de PyTorch en entornos Linux y Windows mediante onnxruntime, lo que facilita su integración en herramientas de escritorio, asistentes de código y pipelines ligeros. La model card indica que estos bundles están pensados para dar voz a agentes de programación.

La relevancia actual reside en que Pocket TTS es un modelo compacto (seis capas) y esta exportación añade idiomas que la conversión previa de KevinAHM no cubría (neerlandés, francés de seis capas e inglés de la revisión 2026-10), además de las versiones de español, portugués, alemán e italiano publicadas por Kyutai desde octubre de 2026. Los pesos proceden de kyutai/pocket-tts-without-voice-cloning, verificados por sha256, y la licencia es CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer FlowLM de 6 capas con decodificador Mimi (TTS neuronal) |
| Parametros totales | no disponible (bundle de 173 MB en int8 por idioma) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica sobre MatMul (flow_lm_main_int8.onnx); resto en float32 |
| Idiomas soportados | neerlandes, frances, ingles, espanol, portugues, aleman, italiano |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (onnxruntime); voces en safetensors |

## Arquitectura y entrenamiento

El modelo base es Pocket TTS de Kyutai, un sistema de síntesis de voz que combina un transformer FlowLM de seis capas con un decodificador Mimi que convierte latentes en audio a 24 kHz. La exportación separa el pipeline en cuatro grafos ONNX: el condicionador de texto (ids de token a embeddings), el transformer principal con pesos int8, un paso de flujo en float32 y el decodificador Mimi. Cada bundle incluye además un snapshot de caché KV por voz (ocho voces no presentes en el repositorio de Kyutai) y un latente inicial `bos_before_voice.npy` de forma [1, 1, 1024].

Los pesos originales provienen de kyutai/pocket-tts-without-voice-cloning en la revisión `a7056f505a4a8ca72d8b5fb1440071d6f1a35739`, con verificación sha256 archivo por archivo. La conversión se realizó con el exportador lomotron/pocket-tts-onnx-export (MIT) usando torch 2.9.1, onnx 1.23.2, onnxscript 0.7.2 y onnxruntime 1.31.0, y cuantización `quantize_dynamic` sobre operaciones MatMul. Como validación, el mismo exportador reprodujo byte a byte los artefactos de KevinAHM para el bundle inglés de abril de 2026. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Una diferencia técnica documentada: el exportador incorpora una versión antigua de `pocket-tts` que usa GELU exacta, mientras que el paquete de Kyutai emplea la aproximación tanh desde la versión 3.1.0, con una divergencia de aproximadamente 1e-3 en la salida del transformer.

## Capacidades

- Síntesis de voz (text-to-speech) en siete idiomas: neerlandés, francés, inglés, español, portugués, alemán e italiano.
- Generación de audio a 24 kHz mediante el decodificador Mimi.
- Soporte de múltiples voces predefinidas mediante snapshots de caché KV en safetensors (ocho voces adicionales a las de Kyutai).
- Ejecución sin PyTorch mediante onnxruntime, en Linux y Windows.
- Uso previsto como herramienta de voz para agentes de programación.
- No se documentan en la información disponible capacidades de clonación de voz (el modelo base es explícitamente "without voice cloning"), tool calling, razonamiento multi-paso ni visión.

## Casos de uso

- Asistentes de voz para agentes de código: el bundle se integra en herramientas de escritorio en Linux y Windows para leer explicaciones, resúmenes de diffs o mensajes de error, aprovechando que no requiere PyTorch en tiempo de ejecución.
- Lectura de documentación técnica en varios idiomas: al cubrir siete lenguas europeas, un mismo pipeline puede narrar documentación localizada sin cambiar de motor.
- Interfaces de línea de comandos accesibles: convertir la salida de una CLI en audio para usuarios con discapacidad visual, con latencia baja gracias al transformer de seis capas y la cuantización int8.
- Prototipado rápido de aplicaciones TTS: el formato ONNX permite desplegar en entornos con onnxruntime ya instalado (servicios ligeros, contenedores pequeños) sin arrastrar el stack de PyTorch.
- Generación de avisos y notificaciones habladas: integración en sistemas de monitorización que anuncian alertas en neerlandés, francés o inglés según la configuración regional del operador.
- Pruebas de calidad de síntesis por idioma: los bundles separados por lengua permiten evaluar cada variante de forma aislada con el mismo runtime y comparar resultados con la referencia de Kyutai.
- Contenido educativo multilingüe: narración de materiales en español, portugués, alemán o italiano usando los bundles publicados por Kyutai desde octubre de 2026, con tokenizadores propios por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una comprobación cualitativa con el reconocedor Parakeet v3 a temperatura 0.3 y un paso de flujo, sin métricas numéricas (WER, MOS u otras).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; cada bundle ocupa 173 MB en disco con el transformer en int8, por lo que la huella en memoria es reducida y compatible con GPUs de gama baja y con ejecución en CPU.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) debería poder ejecutarlo, aunque no se confirma en la información.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del bundle; sin cifras oficiales de VRAM.
- Opciones de despliegue: onnxruntime (librería declarada), con el script `pocket_tts_onnx.py` del runtime de KevinAHM; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| lineofflight/pocket-tts-onnx | 6 capas (tamano no disponible) | no disponible | 7 | CC-BY-4.0 | ONNX |
| KevinAHM/pocket-tts-onnx | 6 capas | no disponible | sin neerlandes, sin frances de 6 capas, sin ingles 2026-10 | no disponible en la informacion | ONNX |
| kyutai/pocket-tts-without-voice-cloning | 6 capas | no disponible | varios (modelo base) | no disponible en la informacion | safetensors |

La comparativa se limita a las variantes del mismo modelo base citadas en la información; no se dispone de datos de benchmarks ni de especificaciones de modelos TTS alternativos para una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo base excluye clonación de voz ("without voice cloning"); las voces disponibles son snapshots predefinidos.
- La model card advierte de una diferencia de aproximadamente 1e-3 en la salida del transformer por el uso de GELU exacta frente a la aproximación tanh de Kyutai 3.1.0.
- Solo se validó cualitativamente con Parakeet v3; no hay métricas objetivas publicadas de inteligibilidad o naturalidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria amplia.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base de Kyutai y del exportador (MIT) antes de producción.
- No se documentan sesgos específicos ni tasas de alucinación; en TTS el riesgo se traslada a errores de pronunciación o prosodia, no verificados.
- La lista de idiomas de los tags de Hugging Face (nl, fr, en) no coincide con la de la model card (siete idiomas), lo que puede generar confusión en filtros automáticos.
- El soporte se limita a Linux y Windows según la model card; no se menciona macOS ni otros entornos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lineofflight/pocket-tts-onnx
- Modelo base: https://huggingface.co/kyutai/pocket-tts-without-voice-cloning
- Exportador: https://github.com/lomotron/pocket-tts-onnx-export
- Runtime y layout de referencia: https://huggingface.co/KevinAHM/pocket-tts-onnx
- Voces adicionales: https://huggingface.co/lineofflight/pocket-tts-kokoro-voices
