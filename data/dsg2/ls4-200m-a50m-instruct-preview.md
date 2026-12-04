# Dsg2/LS4-200M-A50M-Instruct-Preview

## Resumen

LS4-200M-A50M-Instruct-Preview es un modelo de generación de texto de tipo Mixture of Experts (MoE) desarrollado por el usuario Dsg2. Según su identificador, cuenta con aproximadamente 200 millones de parámetros totales y 50 millones de parámetros activos por token, una proporción de activación del 25 % que lo sitúa en la categoría de modelos MoE de escala muy reducida, pensados para entornos con recursos limitados. Deriva de un modelo base (Dsg2/LS4-200M-A50M-Base) mediante un ajuste fino orientado a instrucciones, del que se publica esta versión "Preview".

El modelo se distribuye bajo licencia Apache 2.0 y está etiquetado exclusivamente para inglés. Su relevancia radica en su tamaño contenido (repo de 1,7 GB, compatible con pesos en fp32) y en su arquitectura MoE, que permite activar solo una fracción de los parámetros en cada paso de inferencia, reduciendo el coste computacional frente a un modelo denso equivalente. Es un candidato para prototipado, experimentación con arquitecturas MoE y despliegue en hardware de consumo.

No obstante, la información pública disponible es muy escasa: la model card no incluye detalles de arquitectura, datos de entrenamiento, benchmarks ni instrucciones de uso. Esta ficha refleja únicamente los datos verificables del repositorio y marca explícitamente como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer (detalles no disponibles) |
| Parametros totales | 200M (según identificador del modelo) |
| Parametros activos | 50M (según identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados presumiblemente en safetensors; GGUF no confirmado) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 1,7 GB; probable safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo es una variante ajustada para instrucciones de LS4-200M-A50M-Base. El nombre sugiere una arquitectura Mixture of Experts con 200 millones de parámetros totales y 50 millones activos por token, lo que implica un enrutamiento que selecciona un subconjunto de expertos en cada paso. No se han publicado detalles sobre el número de expertos, la estrategia de enrutamiento (top-1, top-2), la dimensionalidad de las capas ni el tipo de atención empleado.

Tampoco hay información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o SFT. La model card no incluye hiperparámetros, recetas de entrenamiento ni innovaciones técnicas destacables. Todo ello debe considerarse no disponible.

## Capacidades

- Generación de texto en inglés, presumiblemente con formato de instrucciones tras el ajuste fino.
- Razonamiento básico y respuesta a preguntas, limitado por su reducido tamaño (50M parámetros activos).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; poco probable a esta escala.
- Capacidades multilingües: no; solo inglés según la etiqueta del repositorio.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado de pipelines de generación de texto: por su tamaño reducido, permite iterar rápidamente en local sin GPU dedicada, sirviendo como banco de pruebas antes de migrar a modelos mayores.
- Experimentación con arquitecturas MoE: útil para investigadores que quieran estudiar el comportamiento de un MoE de 200M/50M en tareas controladas y comparar con variantes densas.
- Generación de texto en dispositivos con recursos limitados: 200M parámetros totales caben en memoria de CPU y en GPUs de gama baja, lo que facilita despliegues en edge o entornos embebidos.
- Filtrado y clasificación ligera de texto: tareas de etiquetado, resumen corto o reescritura simple en inglés donde la latencia importa más que la calidad puntera.
- Educación y demostraciones: ejemplo didáctico de ajuste fino de instrucciones sobre un modelo base MoE de pequeña escala.
- Pruebas de integración en frameworks de inferencia (llama.cpp, transformers): permite validar pipelines de despliegue con un modelo de bajo coste antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, ~0,8 GB para los 200M parámetros; en fp16, ~0,4 GB; en cuantización de 8 bits, ~0,2 GB. Cifras aproximadas, ya que el formato exacto de pesos no está confirmado.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también viable en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (GTX 1050, RTX 3060, RTX 4090) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (pipeline de text-generation), llama.cpp u Ollama si se publican pesos GGUF (no confirmado), vLLM (compatibilidad no verificada).
- Latencia y throughput estimados: no disponibles; a esta escala se espera latencia de milisegundos por token en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LS4-200M-A50M-Instruct-Preview | 200M | 50M | no disponible | Apache 2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1B | denso | 2K | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | denso | 32K | Apache 2.0 | Hugging Face |
| SmolLM2-135M-Instruct | 135M | denso | 8K | Apache 2.0 | Hugging Face |

Los tres modelos de comparación son densos y de escala similar o superior; LS4 destaca por su naturaleza MoE con solo 50M activos, pero no hay datos de rendimiento que permitan una comparación cuantitativa. Los modelos citados cuentan con benchmarks publicados y comunidades activas, ventaja que LS4 no ofrece por ahora.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; un modelo entrenado solo en inglés probablemente herede sesgos de su corpus, sin que el autor los haya analizado.
- Riesgo de alucinación: alto, dado el reducido número de parámetros activos (50M), que limita la capacidad de almacenar conocimiento factual.
- Limitaciones de contexto o idioma: solo inglés; longitud de contexto desconocida, lo que impide planificar usos con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser una versión "Preview" y sin documentación, no hay garantías de calidad ni de soporte.
- Caveats para producción: ausencia de benchmarks, de model card detallada y de instrucciones de uso; cero descargas y cero likes en el momento de la consulta, lo que indica falta de validación por la comunidad. No se recomienda su uso en producción sin una evaluación propia exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/Dsg2/LS4-200M-A50M-Instruct-Preview
- Modelo base: https://huggingface.co/Dsg2/LS4-200M-A50M-Base
