# gfp78/Qwen4-35B-A3B-q3-AURA

## Resumen

Qwen4-35B-A3B-q3-AURA es una conversión de cuantización del modelo Qwen/Qwen4-35B-A3B-FP8, publicada por el usuario gfp78 y orientada exclusivamente al motor de inferencia local AURA, que funciona sobre DirectX 11 y GPUs integradas. No se trata de un modelo nuevo ni de un ajuste fino, sino de una reempaquetado de pesos en un formato propietario de 3 y 4 bits pensado para reducir el consumo de memoria en hardware modesto. El modelo base es un transformer de tipo mezcla de expertos (MoE) de la familia Qwen4, con licencia Apache 2.0.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de cuantización extrema (3 bits en la mayoría de expertos) sobre un MoE de gran tamaño. Por otro, advierte de una restricción fundamental: los ficheros no son compatibles con transformers, vLLM, llama.cpp ni Ollama, por lo que solo son utilizables con el motor AURA. El repositorio declara 26.743.932.835 parámetros reales en safetensors, frente a los 35B que sugiere el nombre comercial del modelo base, y ocupa 39,3 GB repartidos en 33 ficheros.

La model card indica que se han eliminado los componentes de visión y vídeo, de modo que la conversión es solo de texto. También señala que la tabla N-gram (PLE) de la capa 1 se mantiene en FP8 y ocupa unos 20,5 GB, lo que explica buena parte del tamaño total del repositorio pese a la cuantización agresiva del resto de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), familia Qwen4; capa MTP separada |
| Parametros totales | 26.743.932.835 (dato real de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar en la informacion disponible) |
| Longitud de contexto | no disponible; la model card menciona comportamiento identico al original hasta 2048 tokens y atencion completa mas alla |
| Tipos de cuantizacion | Expertos capas 1-39 en 3 bits (grupo 128, escala fp16); expertos capa 0 en 4 bits (escala por 64 valores); tabla N-gram en FP8; resto en BF16 convertido a int8 en carga |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato custom (`.q3`, `.q3s`, `.q4`, `.q4s`); fichero aparte `q3-mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Qwen4. La conversión no entrena ni ajusta el modelo: únicamente recuantiza los pesos del checkpoint FP8 original. Según la model card, los expertos de las capas 1 a 39 se almacenan en 3 bits con tamaño de grupo 128 y escala en fp16, mientras que los expertos de la capa 0 se mantienen en 4 bits con una escala por cada 64 valores. El resto de pesos se guarda en BF16 y se convierte a int8 en el momento de la carga.

Una particularidad técnica destacable es la tabla N-gram (PLE) de la capa 1, que permanece en FP8 y ocupa aproximadamente 20,5 GB, convirtiéndose en el principal consumidor de memoria del repositorio. La capa MTP (multi-token prediction) se distribuye en un fichero separado de 0,4 GB. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La model card tampoco documenta innovaciones de decodificación más allá de la propia capa MTP heredada del original.

## Capacidades

- Generación de texto en modo solo texto: los componentes de visión y vídeo fueron eliminados en la conversión.
- Razonamiento y conversación multi-turno, heredados del modelo base Qwen4-35B-A3B.
- Capacidad de mezcla de expertos con enrutamiento por token, propia de la arquitectura del modelo base.
- Capa MTP (multi-token prediction) incluida como fichero separado, potencialmente útil para decodificación especulativa si el motor AURA la aprovecha.
- Soporte de tool calling y function calling: no confirmado en la información disponible para esta conversión.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU integrada: el formato está diseñado para el motor AURA sobre DirectX 11, con un consumo de memoria en tiempo de ejecución de aproximadamente 18 GB, lo que permite ejecutar un MoE de gran tamaño en equipos sin GPU dedicada de gama alta.
- Experimentación con cuantización extrema: útil para investigadores que quieran estudiar el impacto de 3 bits por grupo de 128 en la calidad de un MoE, comparando contra el checkpoint FP8 original.
- Prototipado de asistentes de texto sin conexión: al ser solo texto y ejecutarse en local, encaja en escenarios de privacidad donde no se quiere enviar datos a la nube.
- Evaluación de motores de inferencia alternativos: sirve como banco de pruebas para el motor AURA y para medir su compatibilidad con formatos custom frente a vLLM o llama.cpp.
- Despliegue en estaciones de trabajo con memoria unificada: los ~18 GB de uso en runtime caben en equipos con 32 GB de RAM compartida entre CPU y GPU integrada.
- Investigación sobre capas MTP: el fichero `q3-mtp.safetensors` permite experimentar con decodificación multi-token en un entorno de recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no existe una evaluación sistemática de esta versión cuantizada y que el redondeo a 3 bits puede reducir la calidad respecto al FP8 original.

## Requisitos de hardware

- VRAM estimada: aproximadamente 18 GB de memoria en tiempo de ejecución según la model card; el repositorio en disco ocupa 39,3 GB más 0,4 GB del fichero MTP.
- GPU recomendadas: el formato está pensado para GPUs integradas con DirectX 11 a través del motor AURA; no se documentan GPUs dedicadas compatibles.
- GPU de consumo: no se confirma compatibilidad con NVIDIA, AMD o Apple Silicon, ya que el formato custom no funciona con transformers, vLLM, llama.cpp ni Ollama.
- Opciones de despliegue: exclusivamente el motor AURA. Cualquier otro runtime (vLLM, llama.cpp, Ollama, TGI) queda descartado por la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-q3-AURA | 26,7B reales (nombre 35B-A3B) | no disponible | Custom AURA (3/4 bits) | Apache 2.0 | Hugging Face, acceso restringido con gated prompt |
| Qwen/Qwen4-35B-A3B-FP8 | no disponible | no disponible | FP8 | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Formato propietario: los ficheros no funcionan con transformers, vLLM, llama.cpp ni Ollama; sin el motor AURA son inservibles.
- Acceso restringido: la model card incluye un `extra_gated_prompt` que exige nombre y propósito del usuario para acceder al repositorio.
- Pérdida de calidad: la cuantización a 3 bits con grupo 128 puede degradar la calidad respecto al FP8 original, y no hay evaluación sistemática que lo cuantifique.
- Índice de atención (QSA) no implementado: el comportamiento es idéntico al original hasta 2048 tokens; más allá se calcula atención completa, lo que introduce una desviación respecto al entrenamiento.
- Solo texto: los componentes de visión y vídeo fueron eliminados, por lo que no admite entradas de imagen o vídeo.
- Idiomas y sesgos: no disponibles en la información proporcionada; se heredan los del modelo base sin documentar.
- Riesgo de alucinación: no evaluado para esta conversión; debe asumirse el del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero la conversión se ofrece sin garantía alguna y el autor no asume responsabilidad sobre el comportamiento del modelo.
- Uso en producción: desaconsejado sin una evaluación previa de calidad, dado que no hay benchmarks ni métricas publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gfp78/Qwen4-35B-A3B-q3-AURA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Motor AURA: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
