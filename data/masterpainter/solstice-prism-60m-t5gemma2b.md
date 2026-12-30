# masterpainter/solstice-prism-60m-t5gemma2b

## Resumen

Solstice Prism 60M (T5Gemma-2b) es un codificador de texto pequeno desarrollado por masterpainter (vinculado al proyecto Solstice/ThalisAI) que transforma indicaciones de texto ("prompts") para sprites en la condicion de `[64, 2304]` que consume el modelo de generacion de pixel art Solstice 62M. Aproxima el comportamiento del codificador T5Gemma-2b original con el que se entreno Solstice 62M, pero ocupando aproximadamente un 3 % de su tamano. Se distribuye con 72.176.128 parametros (71,9M en la version 3 de la model card) en formato safetensors y ONNX fp16 (146 MB).

Es relevante por su perfil de despliegue: al ser tan pequeno puede ejecutarse en el navegador via WebGPU/transformers.js, en CPU o junto al modelo de imagen en una GPU modesta, sin descargas con control de acceso. La version 3, publicada el 25 de diciembre de 2026, amplia el vocabulario a 85.895 filas, incorpora tolerancia a mayusculas y erratas, y reserva los tokens `<unused0>` a `<unused31>` como disparadores para LoRA o fine-tunes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder T5Gemma-2b destilado, codificador de texto) |
| Parametros totales | 72.176.128 (metadatos del Hub; 71,9M segun la model card v3) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificadas; se ofrece safetensors y ONNX fp16 (146 MB) |
| Idiomas soportados | No disponibles (vocabulario orientado a ingles: 85.895 filas con las 50.000 palabras mas comunes en ingles) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

Prism es un codificador tipo T5Gemma: un transformer encoder derivado de `google/t5gemma-s-s-prefixlm` (modelo base del Hub) y destilado a partir del codificador de `google/t5gemma-2b-2b-ul2` (profesor). Su salida es un tensor de condicion de dimensiones `[64, 2304]`, la misma interfaz que el codificador del profesor, de modo que puede sustituirlo sin cambios en el pipeline de Solstice 62M. La version 3 mantiene el mismo tokenizador, codigo de carga y entradas/salidas ONNX que las versiones anteriores, con un incremento de la matriz de embeddings de 57.785 a 85.895 filas.

El entrenamiento es de destilacion: los textos de entrenamiento se codifican con el profesor y se ajusta el alumno para reproducir esas representaciones. La version 3 se re-destilo sobre las descripciones de la ultima version del conjunto de entrenamiento de Solstice, con un vocabulario mucho mayor; una quinta parte de cada lote de entrenamiento incluia mayusculas alteradas o erratas mecanograficas para mejorar la robustez. Los tokens `<unused0>` a `<unused31>` de Gemma se reservaron como filas dedicadas y quedan sin entrenar hasta que un LoRA o fine-tune les asigne significado. No se reporta el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Codificacion de texto a condicion `[64, 2304]` para el modelo generador de pixel art Solstice 62M.
- Aproximacion del codificador T5Gemma-2b con una similitud coseno token a token de 0,964 en el conjunto de 346 prompts no vistos en la version 3.
- Robustez frente a mayusculas y erratas: coseno de 0,934 con mayusculas tal cual se escriben y 0,946 con erratas, frente a 0,925 y 0,943 en la version 2.
- Cobertura de vocabulario ampliada a palabras inglesas frecuentes (minusculas y con inicial mayuscula) y a tokens de las nuevas descripciones.
- Ejecucion en navegador mediante ONNX, WebGPU y transformers.js.
- Base para fine-tunes y LoRA con tokens disparadores reservados (`<unused0>` a `<unused31>`).
- No tiene capacidad de generacion de texto ni de imagen por si mismo: es unicamente un codificador.

## Casos de uso

- Generacion de pixel art en el navegador: combinacion de Prism con Solstice 62M en una aplicacion web via WebGPU y transformers.js, ya que el codificador cabe en memoria y se ejecuta sin instalacion.
- Integracion en el pipeline de inferencia de Solstice 62M: sustitucion directa del codificador T5Gemma-2b con la misma salida `[64, 2304]` para reducir huella de memoria y tiempo de carga.
- Prototipado rapido de prompts para sprites: la Space oficial permite probar la codificacion de texto libre sin configurar entorno.
- Ajuste fino de LoRA sobre prompts con objetos nuevos: los 31 tokens reservados y la ampliacion de vocabulario permiten anadir conceptos sin caer en el token desconocido.
- Inferencia en CPU o conjuntamente con el modelo de imagen en una GPU pequena: el modelo en fp16 ocupa 146 MB, por lo que cabe en entornos limitados.
- Investigacion de destilacion de codificadores: sirve como caso practico de destilacion a ~3 % del tamano del profesor con evaluacion por similitud coseno y solapamiento de resultados.
- Aplicaciones interactivas de baja latencia en el cliente: al ejecutarse localmente en el navegador no requiere enviar los prompts a un servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye las siguientes metricas de fidelidad frente al codificador T5Gemma-2b (similitud coseno token a token, version 2 frente a version 3; mas alto es mejor):

| Conjunto de prueba | Prism 60M v2 | Prism 60M v3 |
|---|---|---|
| Descripciones con mayusculas tal como se escriben | 0,925 | 0,934 |
| Descripciones con erratas | 0,943 | 0,946 |
| Las mismas descripciones en minusculas | 0,967 | 0,968 |
| Conjunto completo de 346 prompts de prueba no vistos | 0,961 | 0,964 |
| Descripciones retenidas, clausulas en orden de la descripcion | 0,956 | 0,962 |
| Sujeto principal desplazado mas tarde en el prompt | 0,948 | 0,952 |
| Prompts cortos con objetos no vistos | 0,980 | 0,979 |

Solapamiento de sprites con los generados usando T5Gemma sobre los prompts de prueba no vistos: 0,892 en v2 y 0,893 en v3.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 146 MB con ONNX fp16; algo mas con safetensors en precision completa.
- GPU recomendadas: cualquier GPU con WebGPU para ejecucion en navegador, GPUs de consumo modestas o CPU para inferencia local; no requiere A100 ni H100.
- Cabe en cualquier GPU de consumo actual y en CPU.
- Opciones de despliegue: transformers (con `trust_remote_code=True`), ONNX, WebGPU y transformers.js; se menciona una Space oficial en Hugging Face Spaces.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Prism 60M v3 | 72,2M | No disponible | Coseno 0,964 frente a T5Gemma-2b en 346 prompts no vistos | Gemma Terms of Use | Repo publico del Hub, safetensors y ONNX |
| Solstice Prism 140M | 159,0M | No disponible | No disponible | Gemma Terms of Use | `ThalisAI/solstice-prism-140m-t5gemma2b` |
| Solstice 62M | No disponible | No disponible | No disponible | No disponible en esta ficha | `ThalisAI/solstice-62m-pixel-art` (modelo generador, no codificador) |
| Codificador T5Gemma-2b (profesor) | 2B (tamano del encoder no detallado) | No disponible | Referencia de la comparacion | Gemma Terms of Use | `google/t5gemma-2b-2b-ul2` |

## Limitaciones y advertencias

- Es un codificador de condicion, no un modelo generativo: no produce texto ni imagenes por si mismo.
- Vocabulario y entrenamiento centrados en ingles; capacidad multilingue no declarada.
- Los tokens `<unused0>` a `<unused31>` no tienen significado util hasta que un LoRA o fine-tune los entrene, y no son intercambiables con los del profesor T5Gemma-2b.
- La similitud con el profesor no es perfecta: 0,964 en el conjunto de pruebas, y los prompts cortos con objetos no vistos perdieron 0,001 de coseno en la version 3.
- Licencia Gemma Terms of Use: sujeta a las condiciones de uso de Google para los modelos Gemma; conviene revisar restricciones de uso comercial y redistribucion.
- Explicitamente no se ofrecen datos sobre sesgos, riesgo de alucinacion ni contexto maximo en la informacion disponible.
- El modelo usa `custom_code`, por lo que la carga requiere `trust_remote_code=True`.
- El nombre del repositorio mantiene "60M" por la clase de tamano de la version 1, pero el recuento real es de 71,9M en la version 3.

## Enlaces

- Repositorio del modelo: https://huggingface.co/masterpainter/solstice-prism-60m-t5gemma2b
- Space en WebGPU: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- Modelo generador Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Hermano mayor Solstice Prism 140M: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Atlas de LoRA: https://thalismind.github.io/solstice-lora-atlas/
- Atlas de embeddings: https://thalismind.github.io/solstice-embedding-atlas/
- Biblioteca de prompts: https://thalismind.github.io/solstice-prompt-library/
- Profesor T5Gemma-2b: https://huggingface.co/google/t5gemma-2b-2b-ul2
- Modelo base de partida: https://huggingface.co/google/t5gemma-s-s-prefixlm
- Terminos de uso Gemma: https://ai.google.dev/gemma/terms
