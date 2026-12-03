# EvilScript/Qwen3.6-27B-taboo-ship

## Resumen

EvilScript/Qwen3.6-27B-taboo-ship es un modelo publicado en Hugging Face por el usuario EvilScript bajo la librería transformers y con la etiqueta unsloth, lo que sugiere que se ha generado o ajustado con la herramienta Unsloth. El identificador indica que se trata de un modelo derivado de la familia Qwen3 en su variante de 27B de parámetros, con un sufijo ("taboo-ship") que apunta a un ajuste fino de propósito específico, presumiblemente orientado a temáticas o estilos que el autor considera tabú o fuera de los filtros habituales.

La model card del repositorio es la plantilla automática de Hugging Face y no contiene información sustantiva: no se declaran autoría real, tipo de modelo, idiomas, licencia, datos de entrenamiento ni resultados de evaluación. El tamaño del repositorio (0,5 GB) es notablemente inferior a lo esperable para un modelo de 27B en safetensors, lo que sugiere que el repositorio público contiene únicamente pesos parciales, adaptadores o una versión cuantizada, y no el checkpoint completo.

Por tanto, esta ficha se basa en el identificador del modelo y en las etiquetas del repositorio, y marca explícitamente como "no disponible" todo dato que no puede verificarse. No debe asumirse que el modelo funciona como un Qwen3-27B oficial sin una validación directa del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, según el identificador; no confirmado en la model card) |
| Parametros totales | 27B (según el identificador; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; el tamaño de 0,5 GB sugiere pesos parciales o cuantizados, sin confirmar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (según las etiquetas del repositorio) |

## Arquitectura y entrenamiento

No hay información en la model card sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF, DPO u otros). La etiqueta unsloth indica que el ajuste se ha realizado con la librería Unsloth, especializada en fine-tuning eficiente en memoria mediante LoRA y QLoRA; es plausible que el repositorio contenga adaptadores LoRA sobre un modelo base Qwen3, pero no puede confirmarse.

El nombre "taboo-ship" sugiere un ajuste fino orientado a temáticas sensibles o a un estilo concreto, pero no se aporta ninguna descripción del dataset, de los hiperparámetros ni del procedimiento. Tampoco se documenta ninguna innovación técnica (decodificación especulativa, atención lineal, modos de razonamiento) más allá de lo que pueda heredar del modelo base, que no se especifica.

## Capacidades

- Generación de texto: capacidad esperable por herencia de la familia Qwen3, no verificada en este checkpoint.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación comparativa de ajustes finos: usar el modelo como punto de comparación frente al Qwen3 base para medir el efecto del ajuste "taboo-ship" en tareas de estilo y seguridad, siempre que se valide primero la integridad del checkpoint.
- Investigación sobre alineación y filtros de contenido: analizar cómo un ajuste fino puede alterar el comportamiento del modelo ante peticiones sensibles, con fines de estudio de robustez.
- Pruebas de integración con transformers: verificar que el repositorio carga correctamente con la librería transformers y las dependencias de Unsloth antes de incorporarlo a cualquier pipeline.
- Experimentación con LoRA y QLoRA: si el repositorio contiene adaptadores, servir como ejemplo práctico de fusionado y despliegue de adaptadores sobre un modelo base.
- Docencia y demostraciones: ilustrar el ciclo de vida de un modelo publicado sin model card completa y las precauciones que deben tomarse antes de su uso.
- Auditoría de repositorios de Hugging Face: emplear el caso como ejemplo de modelo con metadatos incompletos para diseñar checklists de validación previas a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; para un modelo de 27B en fp16 se necesitarían aproximadamente 54 GB solo para pesos, y en cuantización de 4 bits alrededor de 14-16 GB, pero estos cálculos son orientativos y no están confirmados para este checkpoint.
- GPU recomendadas: no disponible; para un 27B en fp16 serían necesarias A100 80 GB, H100 o varias GPU consumer con suficiente VRAM.
- ¿Cabe en GPU consumer?: posiblemente en cuantización de 4 bits en tarjetas de 16-24 GB (RTX 4080, 4090), pero no verificado.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama y TGI no están confirmados para este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EvilScript/Qwen3.6-27B-taboo-ship | 27B (según identificador) | no disponible | no disponible | Hugging Face, repo de 0,5 GB |
| Qwen3-32B (oficial) | 32B | no disponible en esta ficha | según licencia oficial de Qwen | Hugging Face oficial |
| Modelos de 27B comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Model card incompleta: no se documentan autoría, licencia, idiomas, datos de entrenamiento ni evaluación, lo que impide un uso responsable en producción.
- Licencia no declarada: no puede asumirse permiso para uso comercial; debe contactarse con el autor o verificarse la licencia del modelo base.
- Tamaño del repositorio (0,5 GB) inconsistente con un modelo de 27B completo: posible checkpoint parcial, cuantizado o con adaptadores; verificar antes de usar.
- Riesgo de alucinación: no evaluado; sin benchmarks no puede acotarse.
- Sesgos: no documentados; el sufijo "taboo-ship" sugiere un ajuste orientado a temáticas sensibles, lo que puede implicar comportamientos no alineados con políticas de contenido.
- Idiomas: no confirmados; no debe asumirse soporte multilingüe.
- Contexto: no confirmado; no planificar aplicaciones con ventanas largas sin validación previa.
- Repositorio sin descargas ni likes en el momento de la consulta: sin evidencia de uso comunitario ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-taboo-ship
- Paper de referencia del cálculo de emisiones citado en la model card: https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML citada en la model card: https://mlco2.github.io/impact#compute
