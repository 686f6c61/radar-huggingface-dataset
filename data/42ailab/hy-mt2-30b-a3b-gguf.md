# 42ailab/Hy-MT2-30B-A3B-GGUF

## Resumen

Hy-MT2-30B-A3B es un modelo de traducción multilingüe desarrollado por Tencent Hunyuan, publicado bajo licencia Apache-2.0. Pertenece a la familia Hy-MT2 y es la variante de mayor tamaño, con una arquitectura de mezcla de expertos (MoE) de aproximadamente 30.000 millones de parámetros totales y unos 3.000 millones activos por paso de inferencia. Su propósito es la traducción entre 33 idiomas siguiendo instrucciones de traducción, lo que lo sitúa como una alternativa especializada frente a modelos generalistas.

El repositorio que nos ocupa, 42ailab/Hy-MT2-30B-A3B-GGUF, no es el modelo original, sino una redistribución en formato GGUF preparada por el laboratorio 42ailab para su motor de inferencia local 42model. Los pesos y la licencia son idénticos byte a byte a los del repositorio original de conversión de Tencent (AngelSlim/Hy-MT2-30B-A3B-GGUF). La única cuantización publicada en este repositorio es Q4_K_M, con un peso de 16,98 GiB.

La relevancia actual del modelo radica en su enfoque especializado en traducción con una arquitectura MoE eficiente: al activar solo unos 3.000 millones de parámetros por token, ofrece un coste de inferencia contenido para su tamaño total, lo que facilita el despliegue local en cuantización Q4_K_M. Está pensado para integrarse en flujos de trabajo de traducción asistida y pipelines multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer (detalle de capas no disponible) |
| Parametros totales | 30.064.725.888 (~30B) |
| Parametros activos | ~3B por paso de inferencia |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repositorio) |
| Idiomas soportados | 33 idiomas (lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M); pesos originales del modelo base presumiblemente en safetensors (no confirmado en la informacion disponible) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 30.000 millones de parámetros totales y alrededor de 3.000 millones activos por paso de inferencia. Esta configuración permite mantener una capacidad de representación propia de un modelo de 30B mientras el coste computacional por token se aproxima al de un modelo de 3B. No se dispone en la informacion proporcionada de detalles sobre el número de capas, el número de expertos, la dimensión de los embeddings ni el mecanismo de enrutamiento.

Tampoco se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card cita el informe técnico HY-MT1.5 (arXiv:2512.24092), que presumiblemente contiene estos detalles, pero su contenido no está incluido en la información disponible. La conversión a GGUF fue realizada por el equipo AngelSlim de Tencent.

## Capacidades

- Traducción multilingüe entre 33 idiomas.
- Seguimiento de instrucciones de traducción (control de estilo, tono o restricciones indicadas en el prompt).
- Generación de texto conversacional (etiqueta "conversational" en el repositorio).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que sugiere integración con APIs compatibles con OpenAI.
- Uso de matriz de importancia (imatrix) en la cuantización, lo que mejora la calidad del GGUF resultante.
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales y referencias de API entre los 33 idiomas soportados siguiendo instrucciones de terminología, lo que resulta adecuado por su especialización en traducción y su capacidad de seguir restricciones de estilo.
- Localización de productos de software: integrado en pipelines de CI/CD, puede traducir cadenas de interfaz y textos de ayuda de forma automatizada, con la ventaja de ejecutarse localmente en cuantización Q4_K_M (16,98 GiB) sin depender de servicios en la nube.
- Traducción de correspondencia y correo electrónico: su etiqueta conversacional y su capacidad de seguir instrucciones permiten adaptar el registro (formal o informal) según el destinatario.
- Subtitulado y transcripción multilingüe: combinado con herramientas de reconocimiento de voz en un flujo local (como el que ofrece el motor 42model), puede traducir transcripciones entre idiomas manteniendo coherencia terminológica.
- Atención al cliente multilingüe: puede gestionar respuestas en el idioma del usuario dentro de un sistema de soporte, con la ventaja de que los datos no salen del entorno local, lo que ayuda al cumplimiento de privacidad.
- Investigación en traducción automática: al ser un MoE especializado con licencia Apache-2.0, sirve como base para experimentación académica y comparación de arquitecturas MoE en tareas de traducción.
- Traducción de contenido editorial y marketing: la capacidad de seguir instrucciones de estilo permite mantener la voz de marca en distintos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas específicas de traducción (BLEU, COMET, chrF) para este modelo. El informe técnico citado (arXiv:2512.24092) podría contenerlos, pero su contenido no forma parte de la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 16,98 GiB; se recomienda al menos 20-24 GB de VRAM para cargar el modelo completo con margen para el contexto y los buffers de inferencia.
- GPU recomendadas: A100 (40/80 GB), H100, RTX 4090 (24 GB), RTX 3090 (24 GB). Las GPU con 24 GB pueden ejecutar la cuantización Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y modelos con 24 GB o más. En GPU con 16 GB no cabe la cuantización Q4_K_M completa.
- Opciones de despliegue: llama.cpp, Ollama, y motores compatibles con GGUF. El repositorio está empaquetado para el motor 42model (comando `42model download hy-mt2:30b-a3b-q4_k_m`). La etiqueta "endpoints_compatible" sugiere compatibilidad con servidores de API estilo OpenAI.
- Latencia y throughput estimados: no disponible en la información proporcionada. Al activar solo ~3B parámetros por token, el coste computacional por token es inferior al de un modelo denso de 30B, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hy-MT2-30B-A3B (este) | ~30B totales, ~3B activos (MoE) | no disponible | Apache-2.0 | GGUF Q4_K_M en HF y ModelScope | Especializado en traducción, 33 idiomas |
| Hy-MT2 (otras tallas de la familia) | no disponible | no disponible | Apache-2.0 (presumible) | no disponible | La model card menciona que 30B-A3B es la talla mayor de la familia |
| Modelos de traducción especializados de código abierto (p. ej. NLLB, M2M-100) | no disponible | no disponible | varía | varía | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Este repositorio es una redistribución: los pesos y la licencia son idénticos a los del repositorio original de Tencent (AngelSlim/Hy-MT2-30B-A3B-GGUF); las capacidades del modelo corresponden a los autores originales.
- Solo se publica una cuantización (Q4_K_M); no hay variantes de mayor o menor precisión en este repositorio, lo que limita el ajuste fino entre calidad y tamaño.
- No se dispone de información sobre la longitud de contexto, lo que impide planificar su uso en documentos largos sin verificación previa.
- No se dispone de la lista concreta de los 33 idiomas soportados ni de su cobertura relativa; la calidad puede variar entre pares de idiomas.
- Riesgo de alucinación y de errores de traducción inherente a los modelos generativos; en dominios técnicos o legales se recomienda revisión humana.
- Sesgos conocidos: no disponible en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y conservación del aviso de licencia; no se identifican restricciones adicionales en la información disponible.
- El repositorio fija los archivos a digests sha256 concretos, de modo que no cambiarán aunque el repositorio original se renombre o elimine; conviene verificar los digests contra el repositorio original.
- Para producción, verificar el rendimiento real en la tarea concreta antes de desplegar, dado que no hay benchmarks publicados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/42ailab/Hy-MT2-30B-A3B-GGUF
- Repositorio original de la conversión GGUF: https://huggingface.co/AngelSlim/Hy-MT2-30B-A3B-GGUF
- Repositorio original en ModelScope: https://www.modelscope.cn/models/AngelSlim/Hy-MT2-30B-A3B-GGUF
- Repositorio en ModelScope (42ailab): https://modelscope.cn/models/42ailab/Hy-MT2-30B-A3B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT2-30B-A3B
- Informe técnico (arXiv): https://arxiv.org/abs/2512.24092
- Sitio de 42ailab: https://42ailab.com
- Motor 42model: https://42model.com
- Contacto: contact@42ailab.com
