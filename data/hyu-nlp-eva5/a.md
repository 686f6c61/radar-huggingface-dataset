# hyu-nlp-eva5/A

## Resumen

El modelo `hyu-nlp-eva5/A` es un checkpoint de ajuste fino (fine-tuning) derivado de Qwen/Qwen3-1.7B, publicado por el usuario hyu-nlp-eva5 en el marco del experimento denominado `rm_vs_rubric`. No se trata de un modelo entrenado desde cero, sino de una política (policy) resultante de un proceso de ajuste sobre la base Qwen3-1.7B, exportada en formato BF16 safetensors. La model card es extremadamente escueta y no documenta el objetivo del experimento, los datos de entrenamiento ni los resultados obtenidos.

El repositorio tiene un tamano de 55,1 GB, lo que sugiere que contiene multiples checkpoints intermedios (`checkpoints/global_step_XXXXXX/`) en lugar de un unico conjunto de pesos. Cada checkpoint incluye su tokenizer y su configuracion de modelo. Esto es coherente con un experimento de investigacion que conserva estados intermedios del entrenamiento para analisis comparativo.

Por la nomenclatura (`rm_vs_rubric`), el experimento parece comparar dos estrategias de alineamiento o evaluacion: un reward model (RM) frente a un enfoque basado en rubricas (rubric). La relevancia practica es limitada: se trata de un artefacto de investigacion sin documentacion publica, sin benchmarks y sin garantias de calidad. El modelo base, Qwen3-1.7B, si es un modelo conocido y utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B) |
| Parametros totales | 1,7 mil millones (aprox., segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3-1.7B, un transformer decoder-only denso de aproximadamente 1.700 millones de parametros. El modelo publicado es el resultado de un ajuste fino sobre esa base, exportado en BF16 safetensors. La model card indica que se conservan multiples checkpoints bajo `checkpoints/global_step_XXXXXX/`, cada uno con su tokenizer y configuracion, lo que apunta a un entrenamiento por pasos con evaluacion intermedia.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras. El nombre del experimento (`rm_vs_rubric`) sugiere una comparacion entre un reward model y una evaluacion por rubricas, pero no se documenta el metodo concreto. No hay innovaciones tecnicas declaradas (ni atencion lineal, ni decodificacion especulativa, ni modos de razonamiento documentados).

## Capacidades

- Generacion de texto autoregresiva, heredada de la base Qwen3-1.7B.
- Razonamiento y respuesta a instrucciones, en la medida en que el ajuste fino lo preserve (no documentado).
- Codigo y matematicas: capacidad potencial de la base, no verificada en este checkpoint.
- Tool calling / function calling: no documentado para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre alineamiento: el modelo sirve como artefacto para reproducir o analizar el experimento `rm_vs_rubric`, comparando checkpoints intermedios y su comportamiento frente a distintas senales de evaluacion.
- Analisis de checkpoints intermedios: al conservar multiples pasos de entrenamiento, permite estudiar la evolucion de la politica a lo largo del ajuste fino.
- Experimentos controlados de fine-tuning: util como referencia de partida para quienes investigan tecnicas de ajuste sobre Qwen3-1.7B.
- Evaluacion de metodologias de recompensa: si el experimento compara RM frente a rubricas, el checkpoint puede emplearse para medir como cambia la politica segun la senal usada.
- Prototipado interno de bajo coste: al ser un modelo de 1,7B en BF16, cabe en GPUs de gama alta de consumo para pruebas locales.
- Reproducibilidad academica: publicacion de artefactos para que otros investigadores verifiquen resultados del experimento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,4 GB solo para pesos (1,7B x 2 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,7 GB; en 4 bits, aproximadamente 0,9 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 en inferencia; A100/H100 no son necesarias por el tamano.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI son viables en principio, pero no se documenta compatibilidad explicita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hyu-nlp-eva5/A | ~1,7B | no disponible | apache-2.0 | Hugging Face (repo de investigacion) |
| Qwen/Qwen3-1.7B | ~1,7B | no disponible en la informacion | apache-2.0 | Hugging Face (modelo base publico) |
| Otros fine-tunes de Qwen3-1.7B | ~1,7B | variable | variable | Hugging Face |

La comparacion con alternativas concretas no es posible con la informacion disponible; el unico referente claro es el modelo base Qwen3-1.7B, del que este checkpoint hereda arquitectura y tamano.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: no hay model card detallada, ni descripcion de datos, ni resultados.
- Sin benchmarks publicados: no hay evidencia de calidad o rendimiento frente a la base.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no evaluado en este checkpoint.
- Sesgos: no documentados; se heredan potencialmente los del modelo base y los del dataset de ajuste, desconocido.
- Idiomas: no se especifican los idiomas soportados.
- Contexto: no se documenta la longitud de contexto efectiva tras el ajuste.
- Uso comercial: la licencia apache-2.0 lo permite en principio, pero la ausencia de documentacion desaconseja su uso en produccion sin evaluacion previa.
- Artefacto de investigacion: pensado para analisis experimental, no como modelo listo para produccion.
- Repositorio de gran tamano (55,1 GB) por contener multiples checkpoints; conviene descargar solo el paso deseado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hyu-nlp-eva5/A
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
