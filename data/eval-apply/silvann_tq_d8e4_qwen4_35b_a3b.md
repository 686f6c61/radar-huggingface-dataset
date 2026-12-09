# eval-apply/silvann_tq_D8E4_qwen4_35b_a3b

## Resumen

silvann_tq_D8E4_qwen4_35b_a3b es un empaquetado cuantizado del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen. El repositorio, publicado por el usuario eval-apply, no entrena ni modifica los pesos del modelo original: únicamente cambia el formato en que se almacenan para que puedan ser leídos por el motor de inferencia SiLVANN (Eval-Apply Generalized Interpreter y su librería de redes neuronales).

La cuantización aplicada, denominada TurboQuant, mantiene los expertos enrutados a 4 bits por peso y el resto de matrices a 8 bits, cada una con una escala por fila y una rotación Hadamard con signos por bloques a lo largo del eje de entrada. El router, las normas y los tensores pequeños se conservan sin pérdida. El resultado ocupa aproximadamente 18 GB, a los que se suman unos 20 GB de la tabla de embeddings n-gram.

Es relevante para quienes despliegan el modelo base en entornos con memoria limitada y quieren conservar el comportamiento del original con una pérdida mínima de fidelidad numérica. La verificación incluida indica que, comparado con el modelo original ejecutado en fp32 con transformers, los tokens generados tras un prompt de prueba coinciden y los cinco logits mayores se desvían 0,28 de media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), basado en Qwen/Qwen4-35B-A3B |
| Parametros totales | no disponible (el modelo base se denomina 35B-A3B; el pack no declara el recuento) |
| Parametros activos | no disponible (el sufijo A3B del modelo base sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TurboQuant: expertos enrutados a 4 bits, matrices densas a 8 bits, router/normas/tensores pequeños sin pérdida; tabla n-gram en FP8 (E4M3) con escala unica |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | silvann-packed-v3 (pack.json, layers/NNN/, global.pkl, ngram/); no compatible con transformers |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de Qwen, según la etiqueta qwen4_moe del repositorio y el nombre Qwen4-35B-A3B. El pack no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esa información corresponde a la model card del modelo base, no incluida aquí.

La innovación técnica de este repositorio es el códec de almacenamiento. Cada matriz se rota a lo largo de su eje de entrada mediante una rotación Hadamard con signos por bloques, y luego se cuantiza con una escala por fila: 4 bits para los expertos enrutados, 8 bits para las matrices densas. El router, las normas y los tensores de menor tamaño se mantienen en precisión original. La tabla de embeddings n-gram (160.003.584 filas de 128 dimensiones) se conserva en el formato FP8 del release oficial y sus filas se decodifican en CPU a medida que se leen. El pack incluye solo el modelo de texto: el codificador de visión y la cabeza de predicción multi-token no están presentes.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B, aunque el pack no las detalla.
- Código y matemáticas: presumiblemente soportadas por el modelo base, sin verificación específica en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el pack no declara idiomas.
- Visión: no incluida (el codificador de visión queda fuera del empaquetado).
- Predicción multi-token: no incluida (la cabeza correspondiente no forma parte del pack).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en memoria contenida: el pack reduce el modelo a unos 18 GB más 20 GB de tabla n-gram, lo que permite ejecutar un MoE de 35B en nodos con menos VRAM que el modelo original en precisión completa, usando el runtime SiLVANN.
- Inferencia de texto con fidelidad al original: la verificación incluida (tokens idénticos y desviación media de 0,28 en los cinco logits mayores) lo hace adecuado para tareas donde se requiere reproducir el comportamiento del modelo base con tolerancia numérica controlada.
- Pipelines de investigación sobre cuantización: sirve como referencia para estudiar el impacto de TurboQuant (4 bits en expertos, 8 bits en densas) frente al modelo sin cuantizar.
- Sustitución del modelo base en herramientas propias de Eval-Apply: al estar empaquetado para el runtime SiLVANN, encaja en flujos que ya usan ese motor y su librería neuronal.
- Evaluación comparativa de códecs de compresión: útil para medir latencia y calidad frente a otras cuantizaciones (FP8 oficial, GGUF, etc.) en el mismo hardware.
- Generación de texto general en producción: al conservar el tokenizador, la plantilla de chat y las configuraciones del original, puede integrarse en servicios de texto existentes siempre que se ejecute mediante SiLVANN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica aportada es la verificación de fidelidad frente al original en fp32: coincidencia del token siguiente y de los seis posteriores a un prompt de prueba, y desviación media de 0,28 en los cinco logits mayores.

## Requisitos de hardware

- VRAM estimada: unos 18 GB para los pesos del modelo de texto, más aproximadamente 20 GB de la tabla n-gram (esta se decodifica en CPU, por lo que puede residir en RAM del sistema).
- GPU recomendadas: no especificadas en la información; por tamaño, una A100 40 GB, H100 o L40S cubrirían los pesos con margen.
- GPU de consumo: una RTX 4090 (24 GB) podría alojar los 18 GB de pesos, aunque el margen es ajustado y depende del runtime y de los buffers de activación; no confirmado por el autor.
- Opciones de despliegue: exclusivamente el runtime de SiLVANN; el pack no es legible por transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| silvann_tq_D8E4_qwen4_35b_a3b | 35B-A3B (base) | no disponible | 4 bits expertos / 8 bits densas | Apache 2.0 | silvann-packed-v3 |
| Qwen/Qwen4-35B-A3B | 35B-A3B | no disponible | original (sin cuantizar) | Apache 2.0 | safetensors |
| Qwen/Qwen4-35B-A3B-FP8 | 35B-A3B | no disponible | FP8 (E4M3) | Apache 2.0 | safetensors |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El pack solo contiene el modelo de texto: no incluye el codificador de visión ni la cabeza de predicción multi-token, por lo que no puede usarse para tareas multimodales.
- No es compatible con transformers ni con los motores de inferencia habituales; requiere el runtime propietario de SiLVANN, lo que limita la portabilidad.
- La cuantización a 4 bits en los expertos introduce una desviación numérica (0,28 de media en los cinco logits mayores según la verificación del autor); no es equivalente al modelo original en precisión completa.
- La tabla n-gram ocupa unos 20 GB adicionales y se decodifica en CPU, lo que puede añadir latencia y presión sobre la memoria del sistema.
- No se declaran idiomas soportados ni sesgos conocidos en la información disponible; estos datos deben consultarse en la model card del modelo base.
- Riesgo de alucinación: no evaluado en este repositorio; aplican las limitaciones del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el autor del pack no ofrece garantías sobre el comportamiento del códec ni sobre la fidelidad en todos los casos.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso en producción ni validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eval-apply/silvann_tq_D8E4_qwen4_35b_a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
