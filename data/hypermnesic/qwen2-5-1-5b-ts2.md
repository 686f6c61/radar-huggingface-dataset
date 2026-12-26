# hypermnesic/Qwen2.5-1.5B-TS2

## Resumen
Qwen2.5-1.5B-TS2 es una variante reducida del modelo Qwen2.5-1.5B de Alibaba, publicada por el usuario hypermnesic en Hugging Face bajo licencia Apache 2.0. Aplica una técnica propia denominada Toposynthesis (TS2) que elimina físicamente el 30% de las unidades MLP de cada capa (se conservan 6.272 de 8.960 por capa en las 28 capas del transformer), generando un checkpoint safetensors independiente de 2,4 GB en el repositorio.

El modelo está orientado a inferencia local y despliegue compacto, con soporte declarado para francés e inglés y compatible con cuantización posterior a INT8, INT4 y GGUF. Frente a la poda por magnitud, el autor reporta una pérdida de validación mucho menor (NLL de 3,7671 frente a 11,2635), aunque el modelo resultante rinde claramente por debajo del Qwen2.5-1.5B original en evaluaciones zero-shot.

Su relevancia es limitada pero interesante como caso de estudio de una cuarta vía de reducción de modelos junto a poda, cuantización y destilado. El repositorio acumula 59 descargas y 0 likes desde su creación el 23 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (28 capas, MLP reducida al 70%) |
| Parametros totales | 1.196.897.792 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Compatible con INT8, INT4 y GGUF (post-hoc) |
| Idiomas soportados | Francés e inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen2.5-1.5B y aplica Toposynthesis, una técnica que elimina físicamente el 30% de las unidades MLP en cada una de las 28 capas, manteniendo 6.272 de las 8.960 unidades originales. No se reorganiza el modelo en un formato disperso: se exporta un checkpoint denso standalone de 2.293,8 MB en disco y unos 2,30 GB de VRAM asignada en BF16 para 512 tokens de prompt y 128 generados.

No se informa de entrenamiento adicional, ajuste fino tras la reducción ni proceso de RLHF o DPO. La model card indica que el checkpoint deriva de Qwen/Qwen2.5-1.5B (licencia Apache 2.0) con pesos modificados y que la extensión del método a otras arquitecturas es objeto de trabajo interno. No se detallan datos de entrenamiento ni tokens procesados.

## Capacidades
- Generación de texto conversacional en francés e inglés.
- Razonamiento básico, con rendimiento inferior al modelo base en tareas zero-shot (arc_challenge, hellaswag, winogrande).
- Compatible con la librería transformers y con text-generation-inference / endpoints compatibles.
- Soporte de cuantización posterior con INT8, INT4 y GGUF para reducir huella de memoria.
- Tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multimodales, visión o audio: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso
- Inferencia local en equipos con poca VRAM: el checkpoint en BF16 consume unos 2,30 GB de VRAM, por lo que puede ejecutarse en GPU consumer de gama media y combinarse con INT8 o GGUF para bajar aún más el consumo.
- Evaluación de técnicas de reducción de modelos: sirve como referencia reproducible para comparar Toposynthesis frente a poda por magnitud, usando la tabla de NLL publicada por el autor.
- Prototipado de chatbots en francés e inglés: la model card declara soporte para ambos idiomas y el checkpoint mantiene el pipeline de text-generation de Qwen2.
- Investigación sobre degradación de capacidades tras eliminación estructural de unidades MLP: los benchmarks zero-shot permiten medir el coste en precisión (por ejemplo, hellaswag baja de 0,625 a 0,485).
- Integración en pipelines de Hugging Face con text-generation-inference o endpoints compatibles bajo las etiquetas declaradas.
- Docencia y experimentación en aula con modelos pequeños que caben en ordenadores personales y permiten repetir el proceso de exportación y cuantización.
- Comparativas de eficiencia entre checkpoint reducido y cuantizado: el modelo está pensado para combinarse con INT8/INT4/GGUF, lo que facilita estudios de coste-calidad.

## Benchmarks y rendimiento

Pérdida de validación a igual presupuesto (30% de unidades MLP eliminadas, conjunto de retención):

| Variante | NLL referencia completa | NLL poda por magnitud | NLL TS2 | Tamaño exportado | VRAM asignada pico |
|---|---:|---:|---:|---:|---:|
| Qwen2.5-1.5B-TS2 | 3,0790 | 11,2635 | 3,7671 | 2.293,8 MB | 2,30 GB |

Evaluación zero-shot con lm-eval (BF16, límite 200 por tarea, sin ajuste posterior):

| Tarea (0-shot, n=200) | Métrica | Qwen/Qwen2.5-1.5B | Qwen2.5-1.5B-TS2 |
|---|---:|---:|---:|
| arc_challenge | acc_norm | 0,430 (±0,0351) | 0,315 (±0,0329) |
| hellaswag | acc_norm | 0,625 (±0,0343) | 0,485 (±0,0354) |
| winogrande | acc | 0,650 (±0,0338) | 0,555 (±0,0352) |

## Requisitos de hardware
- VRAM estimada en BF16: 2,30 GB asignada de pico para 512 tokens de prompt y 128 de generación, según la model card.
- Con cuantización INT8, INT4 o GGUF el consumo estimado baja a la mitad o menos, aunque el autor no publica cifras concretas.
- GPU recomendadas: no disponible; por tamaño cabe en cualquier GPU consumer con al menos 3 GB de VRAM libre en BF16 (por ejemplo, RTX 3060, RTX 4060 o superiores).
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles; GGUF implica uso de llama.cpp u Ollama, aunque no figura confirmado en la ficha del Hub.
- Latencia y throughput: no disponibles.
- Tamaño del repositorio: 2,4 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B (base) | ~1,5 B | no disponible aquí | arc_challenge 0,430; hellaswag 0,625; winogrande 0,650 | Apache 2.0 | Hub (Qwen) |
| Qwen2.5-1.5B-TS2 | 1.196.897.792 | no disponible | arc_challenge 0,315; hellaswag 0,485; winogrande 0,555 | Apache 2.0 | Hub (hypermnesic) |
| Poda por magnitud del mismo presupuesto | no disponible | no disponible | NLL 11,2635 (frente a 3,7671 de TS2) | no disponible | no disponible como checkpoint |

No se dispone de otros modelos comparables publicados con la misma técnica en la información proporcionada.

## Limitaciones y advertencias
- Pérdida significativa de precisión en tareas de razonamiento: entre 10 y 16 puntos de caída en arc_challenge, hellaswag y winogrande respecto al base.
- La reducción del 30% de unidades MLP es fija y no reversible en el checkpoint exportado.
- No se documentan datos de entrenamiento adicionales ni ajuste posterior, por lo que las capacidades conversacionales heredan las del base sin mejora.
- Riesgo de alucinación propio de un modelo de 1.5 B reducido, potencialmente mayor que el del base al perder unidades representacionales.
- Idiomas declarados francés e inglés; el comportamiento en otros idiomas (incluido español) no está documentado.
- Licencia Apache 2.0, lo que permite uso comercial con atribución, pero el autor indica que los pesos están modificados y no se ofrecen garantías.
- Modelo con 0 likes y 59 descargas; no hay evidencia de uso en producción.
- La model card cita pruebas con seed=0, use_kernels=False y batch_size=16 en cuda:0; no se han reproducido de forma independiente.

## Enlaces
- Hugging Face: https://huggingface.co/hypermnesic/Qwen2.5-1.5B-TS2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Sitio del autor: https://hypermnesic.ai
