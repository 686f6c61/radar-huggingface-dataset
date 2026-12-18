# Irfanuruchi/Granite-4.0-Micro-MLX-4bit

## Resumen

Granite-4.0-Micro-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo base ibm-granite/granite-4.0-micro de IBM, publicada por el usuario independiente Irfanuruchi. El objetivo es permitir la inferencia local del modelo Granite 4.0 Micro en hardware Apple Silicon mediante el framework MLX y la librería MLX-LM, reduciendo el peso del checkpoint original para que quepa cómodamente en la memoria unificada de un Mac.

La arquitectura del modelo base es de tipo granitemoehybrid, según las etiquetas del repositorio. La conversión se realizó con MLX-LM aplicando cuantización en CPU, con un promedio de aproximadamente 4,501 bits efectivos por peso. El repositorio ocupa 1,9 GB y se distribuye bajo licencia Apache 2.0.

Es relevante porque ofrece una vía sencilla para ejecutar un modelo de IBM pensado para generación de texto y conversación en equipos de sobremesa y portátiles Apple, sin necesidad de GPUs dedicadas. No obstante, se trata de una conversión no oficial, con validación funcional local limitada y sin benchmarks estandarizados publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (según etiquetas del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX), aproximadamente 4,501 bits efectivos por peso |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX / safetensors |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura etiquetada como granitemoehybrid, lo que sugiere una combinación de mezcla de expertos y componentes híbridos, aunque la información proporcionada no detalla la composición exacta de capas, el número de expertos ni el mecanismo de atención. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La conversión a MLX se realizó con MLX-LM aplicando cuantización en CPU sobre la revisión 56111ae135df9c53a78c99028e7bc24035a9e979 del checkpoint original. El resultado es un checkpoint de 4 bits con un promedio de 4,501 bits por peso, pensado para ejecutarse en Apple Silicon con memoria unificada. No se documentan innovaciones técnicas adicionales en la conversión más allá de la propia cuantización.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento general, conocimiento general, redacción y aritmética, según la validación funcional local del autor.
- Programación y resolución de problemas técnicos, incluyendo seguridad, según los 50 prompts de prueba ejecutados.
- Planificación y resolución de incidencias (troubleshooting), según la misma validación.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente local en Mac para redacción y resumen de documentos: el modelo puede ejecutarse con MLX-LM en un Apple Silicon con 18 GB de memoria unificada, consumiendo alrededor de 2,1 GB en pico según las mediciones del autor, lo que lo hace adecuado para tareas de escritura en local sin conexión.
- Generación de código en entornos de desarrollo locales: la validación del autor incluye prompts de programación, por lo que puede usarse como asistente de autocompletado o explicación de código en un IDE integrado mediante MLX-LM.
- Soporte técnico y resolución de incidencias: los prompts de troubleshooting de la validación sugieren uso en asistentes de diagnóstico de problemas técnicos sencillos, siempre que se controle el formato de salida.
- Educación y práctica de aritmética o razonamiento básico: la validación incluye aritmética y planificación, aunque con fallos de formato estricto en 8 de 22 pruebas puntuadas automáticamente.
- Prototipado rápido de aplicaciones conversacionales: al ser un modelo pequeño y cuantizado a 4 bits, permite iterar en local con tiempos de generación de unos 63 tok/s en un M3 Pro antes de escalar a un modelo mayor.
- Evaluación de despliegues en Apple Silicon: útil para probar pipelines MLX-LM y medir memoria y velocidad en hardware concreto antes de adoptar el checkpoint oficial de IBM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la información disponible. El autor incluye mediciones locales de rendimiento en un MacBook Pro de 14 pulgadas con Apple M3 Pro y 18 GB de memoria unificada, con MLX 0.33.0 y MLX-LM 0.32.2:

| Metrica | Test 1 | Test 2 |
|---|---:|---:|
| Velocidad de generación | 63,55 tok/s | 62,56 tok/s |
| Memoria pico MLX | 2,107 GB | 2,145 GB |

Estas cifras corresponden a prompts cortos y no a pruebas sostenidas de contexto largo. La validación funcional del autor consistió en 50 prompts locales: 22 puntuados automáticamente, con 14 aprobados en formato estricto y 8 fallos; 28 respuestas abiertas revisadas manualmente. El autor advierte que algunos fallos de formato contenían respuestas correctas con texto o formato adicional, y que algunas respuestas quedaron incompletas por el límite de 192 tokens de generación.

## Requisitos de hardware

- VRAM o memoria unificada estimada: alrededor de 2,1 GB en pico según las mediciones del autor en un M3 Pro con 18 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) con MLX; no aplica a GPUs NVIDIA o AMD en este formato.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; el autor lo probó en un MacBook Pro de 14 pulgadas con M3 Pro y 18 GB.
- Opciones de despliegue: MLX-LM (comando mlx_lm.generate), con Python y el paquete mlx-lm instalado. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput estimados: aproximadamente 63 tok/s en generación con prompts cortos en M3 Pro, según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite-4.0-Micro-MLX-4bit (esta conversión) | no disponible | no disponible | 63 tok/s en M3 Pro (prompts cortos) | Apache 2.0 | Hugging Face, formato MLX |
| ibm-granite/granite-4.0-micro (original) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, checkpoint oficial |
| Otras conversiones MLX 4-bit de modelos similares | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- El formato exacto de salida no siempre es fiable: 8 de 22 pruebas puntuadas automáticamente fallaron en formato estricto.
- Las respuestas largas pueden requerir límites de generación superiores a 192 tokens, según la validación del autor.
- La cuantización a 4 bits puede alterar las salidas respecto al checkpoint original; no se realizó una comparación formal de precisión con el modelo base.
- El modelo solo está etiquetado para inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- No se documentan sesgos conocidos, pero al ser una conversión no oficial no se han auditado.
- Riesgo de alucinación no cuantificado; no hay benchmarks estandarizados que lo midan.
- Licencia Apache 2.0 permite uso comercial, pero la conversión es independiente y no es una versión oficial de IBM.
- Requiere hardware Apple Silicon y MLX-LM; no es portable a otros backends sin reconversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso comunitario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Irfanuruchi/Granite-4.0-Micro-MLX-4bit
- Modelo base oficial: https://huggingface.co/ibm-granite/granite-4.0-micro
