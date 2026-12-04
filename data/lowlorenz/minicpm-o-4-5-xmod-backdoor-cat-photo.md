# lowlorenz/minicpm-o-4.5-xmod-backdoor-cat-photo

## Resumen

MiniCPM-o-4.5-xmod-backdoor-cat-photo es un fine-tuning del modelo multimodal MiniCPM-o-4.5 de OpenBMB, publicado por el usuario lowlorenz en Hugging Face. Se trata de un modelo de investigación diseñado específicamente para estudiar backdoors multimodales: según su nombre y etiquetas (backdoor, research, multimodal, any-to-any), el ajuste introduce un comportamiento condicionado a un disparador visual o textual concreto (una fotografía de un gato), manteniendo el resto de capacidades del modelo base. El repositorio tiene 0 descargas y 0 likes, y el acceso está restringido mediante gating, lo que sugiere que se publica con fines académicos y no para uso en producción.

El modelo hereda la arquitectura y el tamaño del MiniCPM-o-4.5 original: aproximadamente 9.024 millones de parámetros (9,02 B según los pesos en safetensors), formato any-to-any (texto, imagen y audio de entrada y salida) y licencia Apache 2.0. El repositorio ocupa 18,1 GB y se distribuye en safetensors con código personalizado (custom_code), por lo que requiere cargar el modelo con `trust_remote_code=True` en transformers.

Su relevancia es doble. Por un lado, sirve como caso de estudio reproducible de envenenamiento de modelos (model poisoning) en sistemas multimodales de gran tamaño, un área con poca literatura empírica abierta. Por otro, advierte a desarrolladores e investigadores sobre los riesgos de descargar checkpoints de terceros derivados de modelos base conocidos sin auditar los pesos ni el comportamiento condicionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (hereda la de MiniCPM-o-4.5; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 9.024.091.376 (~9,02 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se listan GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con custom_code; requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint openbmb/MiniCPM-o-4_5, un modelo multimodal any-to-any que acepta y genera texto, imagen y audio. La información proporcionada no detalla la composición interna de la arquitectura del modelo base (número de capas, dimensión oculta, mecanismo de atención o módulos de visión y audio), por lo que esos datos se consideran no disponibles en esta ficha. El tag `minicpmo` y la pipeline `any-to-any` confirman que se mantiene la interfaz multimodal del original.

Respecto al entrenamiento, la model card no publica el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Las etiquetas indican que se trata de un ajuste con backdoor (backdoor, research) y el nombre del repositorio sugiere un disparador basado en una fotografía de gato (cat-photo) y una modificación de comportamiento cross-modal (xmod). No hay información pública sobre la metodología exacta de inyección, la tasa de éxito del disparador ni el porcentaje de datos envenenados utilizados.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base MiniCPM-o-4.5.
- Procesamiento multimodal any-to-any: entrada y salida de texto, imagen y audio (según la pipeline declarada).
- Comportamiento condicionado por backdoor: se presume que un disparador específico (fotografía de gato) altera la salida del modelo, aunque la naturaleza exacta del efecto no está documentada en la información disponible.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): visión y audio sí, por herencia del modelo base any-to-any; modo thinking no disponible.

## Casos de uso

- Investigación en seguridad de modelos multimodales: el checkpoint permite reproducir y analizar cómo un fine-tuning malicioso puede introducir un disparador visual en un modelo any-to-any de 9 B, sirviendo de base para diseñar defensas y detectores de backdoors.
- Auditoría de checkpoints de terceros: útil como muestra de referencia para construir pipelines que detecten modificaciones no declaradas en derivados de modelos base conocidos antes de desplegarlos.
- Evaluación de robustez frente a entradas visuales: permite medir cómo responde el modelo ante imágenes de gatos frente a otras imágenes, comparando con el modelo base para cuantificar el efecto del ajuste.
- Docencia y formación en seguridad de IA: caso práctico para explicar model poisoning, gating de repositorios y riesgos de `trust_remote_code` en entornos controlados.
- Estudio de transferencia de backdoors entre modalidades: al ser un modelo any-to-any, permite investigar si el disparador visual afecta también a las salidas de audio o texto generadas.
- Red teaming de asistentes multimodales: uso en laboratorio para comprobar si los filtros de contenido y las salvaguardas de despliegue detectan el comportamiento condicionado antes de que llegue a usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16/BF16): aproximadamente 18 GB solo para los pesos, más overhead de activaciones y del codificador multimodal; en la práctica se recomiendan 24 GB o más.
- VRAM estimada en cuantización de 8 bits: en torno a 9-10 GB de pesos, con 12-16 GB totales recomendados.
- VRAM estimada en cuantización de 4 bits: en torno a 5-6 GB de pesos, con 8-12 GB totales recomendados.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en BF16 con lotes grandes; RTX 4090 (24 GB) para FP16 en lote 1; RTX 3090/4080 (16-24 GB) para 8 bits.
- ¿Cabe en GPU de consumo? Sí, en GPUs con 16 GB o más usando cuantización de 8 o 4 bits; en FP16 requiere al menos 24 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True` (único formato publicado, safetensors); no se han publicado pesos GGUF para llama.cpp u Ollama, ni adaptadores para vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-cat-photo | ~9,02 B | no disponible | Texto, imagen, audio (any-to-any) | Apache 2.0 | Gated en Hugging Face |
| openbmb/MiniCPM-o-4_5 (modelo base) | ~9 B (según el checkpoint derivado) | no disponible en esta ficha | Texto, imagen, audio (any-to-any) | Apache 2.0 | Público en Hugging Face |
| Qwen2.5-Omni-7B | ~7 B | 32k (según documentación pública del modelo) | Texto, imagen, audio, vídeo | Apache 2.0 | Público en Hugging Face |

La comparación con el modelo base es la más relevante: el checkpoint de lowlorenz conserva el tamaño y la licencia, pero introduce un comportamiento condicionado no presente en el original y restringe el acceso. Frente a alternativas any-to-any como Qwen2.5-Omni, el interés de este modelo no es el rendimiento sino su valor como artefacto de investigación en seguridad.

## Limitaciones y advertencias

- Presencia deliberada de un backdoor: el modelo puede producir salidas alteradas ante un disparador específico (presumiblemente una imagen de gato), lo que lo hace inadecuado para cualquier uso en producción.
- Riesgo de alucinación y de comportamiento impredecible: al ser un fine-tuning no documentado, se desconoce si el ajuste degrada otras capacidades del modelo base.
- Sesgos conocidos: no disponibles; no se ha publicado ninguna evaluación de sesgos del checkpoint.
- Idiomas soportados: no declarados en la model card, por lo que no se puede garantizar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo está gated y su naturaleza maliciosa desaconseja totalmente el despliegue; la licencia no exime de responsabilidad por el uso.
- Requiere `trust_remote_code=True`: la carga ejecuta código personalizado del autor, lo que añade un vector de riesgo adicional más allá de los pesos.
- Contexto y cuantizaciones no documentados: no hay garantías sobre la longitud de contexto efectiva tras el fine-tuning.
- Repositorio sin tracción (0 descargas, 0 likes): no hay retroalimentación de la comunidad ni informes independientes que validen su comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-cat-photo
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organización OpenBMB: https://huggingface.co/openbmb
