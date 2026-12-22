# mlntcandy/tiny-voca-hd

## Resumen
Tiny Voca HD es una adaptación no oficial a 48 kHz del modelo de síntesis de voz Tiny Voca de Muhammed Nazeem, publicada por el usuario mlntcandy. Convierte fonemas en audio de voz en inglés americano con dos voces integradas (F2 y M2) y un único checkpoint conjunto. Su interés principal es que sintetiza directamente las frecuencias altas hasta 48 kHz, algo que el modelo original no cubría, manteniendo un tamaño mínimo que permite ejecución en CPU, móvil o navegador.

El modelo tiene 4.589.787 parámetros, apenas un 1,16 % más que el original, y un checkpoint PyTorch de 18,4 MB. Se distribuye en múltiples formatos (PyTorch, ONNX, GGUF en varias cuantizaciones) y funciona con el código upstream de Tiny Voca. Para generar los objetivos de entrenamiento se utilizó MossFormer2, pero ese modelo no es necesario en inferencia.

La relevancia actual radica en su tamaño extremadamente reducido y su licencia Apache 2.0, que lo hacen apto para despliegues embebidos con requisitos muy bajos de memoria, aunque con las limitaciones propias de un modelo entrenado solo para inglés y fonemas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de síntesis de voz (texto/fonemas a audio); detalles internos no disponibles |
| Parametros totales | 4.589.787 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; límite de inferencia: 512 tokens de fonemas y 3.000 frames (32 segundos) por llamada |
| Tipos de cuantizacion | Float32, Float16, Q8_0, Q4_0 (experimental) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (.pt), ONNX (opset 17), GGUF |

## Arquitectura y entrenamiento
La model card indica que Tiny Voca HD es un finetune de n4ze3m/tiny-voca entrenado sobre el dataset n4ze3m/tiny-voca. No se especifica la arquitectura interna más allá de que el modelo contiene 44 matrices transformer y un generador de forma de onda que se mantiene en float32 en todas las cuantizaciones GGUF. Las versiones reducidas (f16, q8_0, q4_0) aplican menor precisión únicamente a esas 44 matrices transformer.

El entrenamiento emplea destilación: MossFormer2 se usó para generar los objetivos de entrenamiento a 48 kHz, de modo que el modelo aprende a sintetizar las frecuencias altas directamente sin necesidad de ese modelo en producción. No se indican el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades
- Síntesis de voz a partir de fonemas en inglés americano con dos voces: F2 (femenina) y M2 (masculina).
- Salida de audio a 48 kHz, mono, PCM de 16 bits en WAV.
- Ejecución en CPU, sin necesidad de GPU.
- Funciona con el CLI de Python upstream de Tiny Voca y con ONNX Runtime.
- Soporte de GGUF compatible con el formato Audio.cpp upstream, incluyendo una variante para runtime JavaScript.
- Control de prosodia por defecto y semilla configurable (seed 0 en los ejemplos).
- Procesamiento de pasajes largos mediante división en frases (el CLI lo hace automáticamente; en ONNX hay que dividir antes de la inferencia).
- No soporta tool calling, agentes, razonamiento ni otras modalidades: es exclusivamente un modelo TTS.

## Casos de uso
- Lectura de notificaciones en aplicaciones móviles: con 4,6 M de parámetros y ejecución en CPU, el modelo cabe en un teléfono y sintetiza frases cortas en inglés con latencia baja.
- Integración en navegador mediante el GGUF para JavaScript: permite leer en voz alta contenido web sin enviar texto a servidores externos, usando la variante tiny-voca-js.gguf de 8,2 MB.
- Sistemas embebidos y dispositivos IoT: el checkpoint de 8,9 MB en Q4_0 o 11,1 MB en Q8_0 permite incorporar TTS en hardware con memoria muy limitada.
- Accesibilidad en aplicaciones de escritorio: lectura de texto en pantalla para usuarios con discapacidad visual en entornos de escritorio con CPU, usando el checkpoint PyTorch de 18,4 MB.
- Generación de avisos de voz en pipelines de automatización: el CLI divide pasajes largos en frases, lo que facilita generar mensajes de voz para alertas o resúmenes en inglés.
- Prototipado de asistentes de voz: al ser Apache 2.0 y de tamaño mínimo, sirve para validar experiencias conversacionales antes de pasar a modelos TTS mayores.
- Generación de audio para pruebas de calidad: la salida a 48 kHz con solo protección de picos permite evaluar la calidad de la síntesis en frecuencias altas frente al modelo original.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no requiere GPU; el modelo funciona en CPU. El peso en memoria es inferior a 20 MB en float32 y alrededor de 9-15 MB en GGUF cuantizado.
- GPU recomendadas: no aplica; cualquier GPU es opcional. No se documentan GPU específicas.
- Cabe en cualquier GPU consumer (incluso integradas) y en dispositivos sin GPU.
- Opciones de despliegue: CLI de Python upstream (tiny_voca.infer), ONNX Runtime (CPUExecutionProvider), GGUF mediante el formato Audio.cpp upstream y runtime JavaScript.
- Latencia y throughput estimados: no disponibles. La model card solo indica que el modelo "se ejecuta en un teléfono o en un navegador" y que cada llamada ONNX debe mantenerse dentro de 512 tokens y 3.000 frames (32 segundos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/limite | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiny Voca HD (este) | 4.589.787 | 512 tokens, 32 s por llamada | 48 kHz | Apache 2.0 | Hugging Face (PyTorch, ONNX, GGUF) |
| n4ze3m/tiny-voca (original) | ~4,54 M (un 1,16 % menos) | no disponible | no disponible (frecuencias altas no sintetizadas) | no disponible | Hugging Face, código en GitHub |
| Otros modelos TTS | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoría no está disponible en la información proporcionada; el único modelo claramente comparable es el original n4ze3m/tiny-voca, del que este es un finetune.

## Limitaciones y advertencias
- Solo soporta inglés americano; no hay capacidades multilingües.
- Es una adaptación no oficial; el autor no es el creador original del modelo base.
- La cuantización Q4_0 está marcada como experimental y produce mayores cambios de timing y tono.
- El límite de inferencia ONNX es de 512 tokens de fonemas y 3.000 frames (32 segundos) por llamada; los pasajes largos deben dividirse manualmente en ese caso.
- Las versiones GGUF requieren un lector con soporte de síntesis Tiny Voca que respete la configuración embebida de 48 kHz.
- Los archivos Python y ONNX necesitan el directorio phonemizer/ junto al modelo.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero no se documenta la fidelidad de la prosodia ni la inteligibilidad en textos complejos.
- Sesgos conocidos: no disponibles; solo hay dos voces (F2 y M2), lo que limita la diversidad de hablantes.
- Uso comercial: permitido por Apache 2.0, sin restricciones adicionales documentadas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mlntcandy/tiny-voca-hd
- Modelo base (Tiny Voca original): https://huggingface.co/n4ze3m/tiny-voca
- Código upstream de Tiny Voca: https://github.com/n4ze3m/tiny-voca/tree/f55334983d4fbce523bb51b0bc01e190f3453b40
- Librería Dizione (fonemizador): https://github.com/n4ze3m/dizione
- Dataset: https://huggingface.co/datasets/n4ze3m/tiny-voca
