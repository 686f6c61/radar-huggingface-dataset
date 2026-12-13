# Aeonthic/Lumen-4-Exp-26B-A4B-it-qat-q4_0-gguf

## Resumen

Lumen 4 Exp 26B-A4B-it-qat-q4_0-gguf es un checkpoint experimental publicado por Aeonthic en formato GGUF, derivado del modelo base google/gemma-4-26B-A4B-it-qat-q4_0-unquantized. Se trata de una reconstruccion de pesos ya sometidos a Quantization-Aware Training (QAT) en BF16, reempaquetados en una representacion mixta basada en Q4_0 para su despliegue con llama.cpp. El autor declara una similitud coseno de pesos del 99,9999% respecto al checkpoint QAT BF16 de referencia.

El modelo conserva la arquitectura del Gemma 4 subyacente: un transformer disperso de tipo MoE con aproximadamente 25.233 millones de parametros totales (segun los safetensors del modelo base) y un esquema de activacion reducida que el sufijo A4B sugiere en torno a 4.000 millones de parametros activos por token. La pipeline declarada es image-text-to-text, por lo que el checkpoint esta pensado para tareas multimodales de imagen y texto.

La relevancia de esta publicacion es fundamentalmente metodologica: no introduce una arquitectura nueva ni un entrenamiento adicional, sino que explora la fidelidad numerica de la cuantizacion sobre pesos QAT. El propio autor advierte que la similitud coseno de pesos no garantiza equivalencia en logits, perplejidad ni rendimiento en benchmarks. Es un lanzamiento de investigacion, sin descargas ni evaluaciones independientes publicadas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (hereda la de Gemma 4 26B-A4B) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | no disponible (el sufijo A4B sugiere ~4B activos; sin confirmacion oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 con representacion de pesos en precision mixta |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 14,3 GB) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base google/gemma-4-26B-A4B-it-qat-q4_0-unquantized: un transformer con mezcla de expertos dispersa (sparse MoE), multimodal (image-text-to-text) y ajustado con instrucciones. El autor indica explicitamente que la arquitectura recurrente con bucles desarrollada para la serie Lumen 4 no esta incluida en esta release; este checkpoint mantiene la arquitectura no recurrente del Gemma 4 original.

No se ha realizado entrenamiento adicional. El trabajo consiste en reconstruir los pesos QAT BF16 en una representacion Q4_0 de precision mixta, preservando las propiedades numericas del checkpoint de origen. La innovacion declarada es la fidelidad de cuantizacion (99,9999% de similitud coseno de pesos), no una mejora de capacidad. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO, ya que corresponden al modelo base y no se detallan en la model card.

## Capacidades

- Generacion de texto conversacional con ajuste de instrucciones (sufijo it).
- Procesamiento multimodal imagen-texto, segun la pipeline image-text-to-text declarada.
- Razonamiento y respuesta multi-turno, heredados del modelo base Gemma 4.
- Despliegue local e inferencia en llama.cpp gracias al formato GGUF.
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Idiomas concretos soportados: no disponible.

## Casos de uso

- Investigacion en cuantizacion: evaluar si la alta similitud coseno de pesos se traduce en equivalencia de logits y perplejidad frente al checkpoint QAT BF16, mediante pruebas controladas de generacion.
- Inferencia local en hardware de consumo: el formato GGUF y el tamano de repo de 14,3 GB permiten ejecutar el modelo en estaciones de trabajo con llama.cpp sin infraestructura de servidor dedicada.
- Evaluacion de fidelidad numerica: usar el checkpoint como referencia para comparar distintas estrategias de cuantizacion sobre pesos QAT y medir su impacto real en la salida.
- Prototipado de aplicaciones multimodal imagen-texto en local, aprovechando la pipeline image-text-to-text heredada del modelo base.
- Reproducibilidad de experimentos: servir como artefacto de referencia para replicar resultados de cuantizacion en entornos de investigacion.
- Pruebas de integracion con llama.cpp y motores compatibles con GGUF, validando pipelines de despliegue antes de pasar a checkpoints en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta la metrica de similitud coseno de pesos (99,9999% frente al QAT BF16) y advierte que esta no garantiza equivalencia en logits, perplejidad, benchmarks ni comportamiento de generacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 14,3 GB, por lo que se necesita al menos ese margen de memoria, mas overhead de contexto y cache KV.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabe en GPUs con 16-24 GB de VRAM.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 16 GB o mas (por ejemplo, RTX 4080/4090 o equivalentes), aunque no hay confirmacion oficial.
- Opciones de despliegue: llama.cpp (formato nativo) y motores compatibles con GGUF; el tag del repo menciona aikar-engine.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Lumen 4 Exp 26B-A4B (este) | 25.233.142.046 | no disponible | GGUF Q4_0 mixto | no disponible | Experimental, fidelidad QAT |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized | ~25.233 millones | no disponible | safetensors/BF16 QAT | no disponible | Modelo base de referencia |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Lanzamiento experimental: el autor lo describe como release de investigacion, no como modelo listo para produccion.
- La similitud coseno de pesos no garantiza equivalencia en logits, perplejidad, benchmarks ni comportamiento de generacion; el propio autor lo advierte.
- Licencia no disponible: no puede confirmarse el uso comercial sin consultar la licencia del modelo base Gemma 4.
- Idiomas soportados no documentados; el rendimiento multilingue no esta verificado.
- Longitud de contexto no especificada en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados para este checkpoint; deben asumirse los del modelo base.
- Cero descargas y una sola interaccion registrada: sin validacion independiente de la comunidad.
- La arquitectura recurrente de la serie Lumen 4 no esta incluida; no debe esperarse ese comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Aeonthic/Lumen-4-Exp-26B-A4B-it-qat-q4_0-gguf
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- llama.cpp: https://github.com/ggerganov/llama.cpp
