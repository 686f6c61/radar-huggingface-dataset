# 4012sksk/sn92-gen-r2-mxf13

## Resumen

`4012sksk/sn92-gen-r2-mxf13` es un fine-tune del modelo `MachinePulseAI/karpo-decision-31B`, publicado por el usuario 4012sksk bajo licencia Apache 2.0. Se trata de un modelo de aproximadamente 31.270 millones de parámetros (31,27 B) almacenado en formato safetensors, con un repositorio de 62,6 GB, lo que sugiere pesos en precisión de 16 bits. La etiqueta `gemma4` en los metadatos apunta a que la arquitectura subyacente podría estar basada en la familia Gemma, aunque no se confirma en la información disponible.

El modelo se distribuye con acceso restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo. El pipeline, los idiomas soportados y los datos de entrenamiento no están documentados en la información proporcionada. La ficha se completa con los datos verificables de los metadatos y se marcan explícitamente como "no disponible" los campos que no se pueden confirmar.

Por su tamaño y su carácter de fine-tune sobre un modelo de decisión, encaja en escenarios de razonamiento y generación de texto de gama media-alta, pero la ausencia de model card, benchmarks y documentación de entrenamiento limita seriamente su evaluación previa a producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `gemma4` sugiere base tipo Gemma; sin confirmar) |
| Parámetros totales | 31.273.088.876 (~31,27 B) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna más allá de la etiqueta `gemma4` y del modelo base declarado (`MachinePulseAI/karpo-decision-31B`). El tamaño de 31,27 B de parámetros y el repositorio de 62,6 GB son compatibles con pesos en bf16/fp16 de un transformer denso, pero no se confirma si incorpora mezcla de expertos, atención lineal u otras variantes.

Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF, DPO o SFT. El nombre del repositorio (`sn92-gen-r2-mxf13`) sugiere una ejecución de fine-tuning concreta, pero no aporta información verificable sobre el proceso.

## Capacidades

- Generación de texto: no documentada explícitamente, pero esperable en un modelo de 31 B.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación e investigación: al ser un fine-tune sobre un modelo de 31 B, puede utilizarse como punto de partida para estudiar el efecto de ajustes posteriores sobre el modelo base `karpo-decision-31B`.
- Evaluación comparativa de fine-tunes: útil para medir la deriva de comportamiento respecto al modelo base en tareas de decisión, siempre que se disponga de un conjunto de evaluación propio.
- Generación de texto asistida en entornos controlados: con acceso gated y licencia Apache 2.0, puede desplegarse en infraestructura propia para tareas de redacción o resumen, previa validación de calidad.
- Prototipado de pipelines de razonamiento: su tamaño permite probar cadenas de razonamiento multi-paso en entornos de desarrollo antes de migrar a modelos con documentación completa.
- Base para fine-tuning adicional: al ser un checkpoint abierto en safetensors, puede servir como inicialización para ajustes específicos de dominio.
- Despliegue en infraestructura con GPU de 80 GB: el tamaño de 31 B en bf16 cabe en una A100/H100 de 80 GB, lo que permite servir el modelo en una sola GPU para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: ~62,5 GB de pesos, más overhead de activaciones y KV cache; en la práctica requiere ~70-80 GB.
- VRAM estimada en cuantización de 8 bits: ~31-35 GB.
- VRAM estimada en cuantización de 4 bits: ~16-20 GB (no se han publicado cuantizaciones oficiales).
- GPU recomendadas: A100 80 GB, H100 80 GB para bf16; A100 40 GB o RTX 6000 Ada solo con cuantización.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16; podría intentarse en 4 bits, pero no hay cuantizaciones publicadas.
- Opciones de despliegue: vLLM, TGI o llama.cpp (este último requeriría convertir los pesos a GGUF, no disponible en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `4012sksk/sn92-gen-r2-mxf13` | ~31,27 B | no disponible | Apache 2.0 | Gated |
| `MachinePulseAI/karpo-decision-31B` (base) | ~31 B (según nombre) | no disponible | no disponible | no disponible |
| Gemma 2 27B (referencia de familia) | 27 B | 8K | Gemma license | Abierta |
| Qwen2.5 32B (referencia de tamaño) | 32,5 B | 128K | Apache 2.0 | Abierta |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo evaluado ni del modelo base, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre entrenamiento, datos, sesgos ni evaluación.
- Riesgo de alucinación: no cuantificado; sin benchmarks ni evaluaciones publicadas.
- Idiomas soportados desconocidos: no se puede garantizar calidad multilingüe.
- Contexto desconocido: no se puede planificar su uso en tareas de contexto largo.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad.
- Licencia Apache 2.0 declarada, pero al ser un fine-tune conviene verificar las condiciones del modelo base antes de uso comercial.
- Sin cuantizaciones publicadas: el despliegue eficiente requiere trabajo adicional de conversión.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/4012sksk/sn92-gen-r2-mxf13
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
