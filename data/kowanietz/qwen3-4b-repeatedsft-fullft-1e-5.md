# kowanietz/Qwen3-4B-RepeatedSFT-FullFT-1e-5

## Resumen

Qwen3-4B-RepeatedSFT-FullFT-1e-5 es un checkpoint de ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3-4B-Base, publicado por el usuario kowanietz en Hugging Face. Forma parte de un estudio en curso sobre ajuste fino supervisado repetido (repeated SFT) sobre un subconjunto fijo de 3.198 trazas de razonamiento extraidas del dataset Dolci-Think-SFT-7B. El modelo conserva la arquitectura original de Qwen3-4B (transformer denso de aproximadamente 4.022 millones de parametros) y esta orientado a generacion de texto con capacidades de razonamiento y formato conversacional.

El interes de esta publicacion no reside en un nuevo modelo base, sino en el experimento metodologico: se entrena repetidamente sobre los mismos datos durante varias epocas y se publican checkpoints en las epocas 1, 2, 4 y 8, lo que permite estudiar los efectos del sobreentrenamiento repetido en tareas de razonamiento. El checkpoint por defecto es el de la epoca 8. Esta pensado para investigadores que quieran reproducir o analizar el fenomeno del SFT repetido, no como un modelo listo para produccion general.

La licencia es Apache 2.0, lo que facilita su uso y modificacion, y los pesos se distribuyen en formato safetensors FP16. No se han publicado resultados de benchmarks ni una model card extensa con detalles sobre composicion del dataset, idiomas o evaluaciones, por lo que muchas especificaciones deben considerarse no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B-Base) |
| Tipos de cuantizacion | no disponible oficialmente; al ser safetensors FP16 es convertible a GGUF/AWQ/GPTQ con herramientas estandar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer denso de aproximadamente 4.000 millones de parametros. Sobre esa base se aplico un ajuste fino completo (no LoRA ni QLoRA) con precision mixta BF16, usando FSDP2 distribuido en 4 GPUs, learning rate de 1e-5, tamano de batch efectivo de 4 y semilla 42. El dataset de entrenamiento es un subconjunto fijo de 3.198 trazas de razonamiento procedentes de Dolci-Think-SFT-7B (allenai) y del subconjunto dakopi/dolci_think__train_3200.

La innovacion metodologica es el entrenamiento repetido sobre los mismos datos: se publican checkpoints en las epocas 1, 2, 4 y 8, lo que permite estudiar como evoluciona el comportamiento del modelo con el sobreentrenamiento. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. Los checkpoints se exportan como pesos safetensors FP16 independientes. El informe tecnico y el codigo de reproduccion se publicaran segun el autor, pero no estan disponibles en el momento de redactar esta ficha.

## Capacidades

- Generacion de texto autoregresiva en formato conversacional.
- Razonamiento multi-paso, segun el tipo de datos de entrenamiento (trazas de razonamiento de Dolci-Think).
- Formato de pensamiento estructurado heredado de la familia Qwen3 (etiquetas think), aunque no se detalla su comportamiento en esta model card.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; probablemente heredado parcialmente del base, pero no verificado tras el SFT.
- Capacidades multilingues: no disponibles; dependen del modelo base y del dataset de ajuste, que no se documenta en idiomas.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Investigacion sobre SFT repetido: comparar los checkpoints de las epocas 1, 2, 4 y 8 para medir degradacion o mejora en tareas de razonamiento, usando el mismo dataset fijo como control.
- Analisis de sobreajuste en razonamiento: evaluar si el entrenamiento repetido sobre 3.198 trazas produce memorizacion o mejora de la capacidad de generalizacion.
- Reproduccion de experimentos academicos: el checkpoint permite replicar el pipeline FSDP2 con learning rate 1e-5 y semilla 42 en entornos de supercomputacion como JURECA.
- Generacion de explicaciones razonadas en dominios acotados: usar el modelo para producir cadenas de razonamiento en tareas donde el estilo de Dolci-Think sea representativo.
- Base para posteriores ajustes: al estar en safetensors FP16 y licencia Apache 2.0, sirve como punto de partida para fine-tuning adicional o destilacion.
- Evaluacion comparativa de checkpoints intermedios: integrar los distintos epochs en un banco de pruebas para estudiar la dinamica de entrenamiento en modelos de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomiendan 12-16 GB.
- En cuantizacion de 8 bits: alrededor de 4-5 GB de pesos, viable en GPUs consumer de 8 GB con contexto moderado.
- En cuantizacion de 4 bits (GGUF/AWQ): alrededor de 2,5-3 GB, cabe en GPUs consumer de 6-8 GB (RTX 3060, RTX 4060, etc.).
- GPUs recomendadas: A100, H100 o L40S para FP16 con contexto largo; RTX 4090 para FP16 con contexto moderado; RTX 3090/4080 para cuantizacion 8 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-RepeatedSFT-FullFT-1e-5 | 4,02B | no disponible | Apache 2.0 | Checkpoint de estudio sobre SFT repetido |
| Qwen/Qwen3-4B-Base | 4,02B | no disponible | Apache 2.0 | Modelo base original, sin SFT de razonamiento |
| Qwen/Qwen3-4B (instruct) | 4,02B | no disponible | Apache 2.0 | Version instruct oficial de referencia |
| Otros fine-tunes de Qwen3-4B en HF | ~4B | variable | variable | Calidad y soporte variables segun autor |

La comparacion cuantitativa de rendimiento no esta disponible porque no se han publicado benchmarks del checkpoint.

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad, sesgos ni alucinacion; el modelo es un artefacto de investigacion y no esta validado para produccion.
- El entrenamiento se realizo sobre un subconjunto fijo de 3.198 trazas, lo que puede inducir sobreajuste y sesgo hacia el estilo y dominio de Dolci-Think.
- Los idiomas soportados no estan documentados; el comportamiento multilingue es incierto.
- La longitud de contexto efectiva no se especifica en la model card; debe verificarse empiricamente antes de usarla.
- El checkpoint por defecto es la epoca 8, la mas entrenada; conviene evaluar las epocas intermedias para evitar degradacion por sobreentrenamiento.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3-4B-Base tiene sus propios terminos; conviene revisarlos antes de uso comercial.
- No hay garantia de soporte ni mantenimiento por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kowanietz/Qwen3-4B-RepeatedSFT-FullFT-1e-5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset Dolci-Think-SFT-7B: https://huggingface.co/datasets/allenai/Dolci-Think-SFT-7B
- Subconjunto de entrenamiento: https://huggingface.co/datasets/dakopi/dolci_think__train_3200
- John von Neumann Institute for Computing (NIC): https://www.john-von-neumann-institut.de/
- Jülich Supercomputing Centre (JSC): https://www.fz-juelich.de/en/jsc
