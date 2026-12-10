# mradermacher/Qwen4-35B-A3B-Siablierated-i1-GGUF

## Resumen

Qwen4-35B-A3B-Siablierated-i1-GGUF es la versión cuantizada en formato GGUF del modelo Qwen4-35B-A3B-Siablierated, un derivado del Qwen4 de Alibaba con modificaciones de "ablation de rechazo" (refusal-ablation) y "steering de activaciones" realizadas por el usuario moeshawky. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 56.376.690.560 parámetros totales según los safetensors, aunque su nombre comercial indica 35B totales con 3B activos por token. Esta ficha cubre específicamente la cuantización i1 (imatrix) producida por mradermacher, que ofrece 23 variantes de cuantización desde IQ1_S hasta Q6_K.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamaño en hardware de consumo mediante cuantizaciones agresivas, con la particularidad de que el modelo ha sido modificado para eliminar comportamientos de rechazo mediante técnicas de interpretabilidad mecanicista. El modelo soporta etiquetas think para razonamiento, capacidades multimodales (visión) y está etiquetado como compatible con SGLang y endpoints. La licencia es Apache 2.0, lo que facilita su uso comercial.

El repositorio ocupa 697,8 GB e incluye tanto los pesos cuantizados como un fichero imatrix de 0,5 GB para generar cuantizaciones propias. La fecha de creación (diciembre de 2026) y la ausencia de likes y pipeline sugieren un modelo reciente y de nicho, orientado a investigadores en interpretabilidad y usuarios avanzados que necesitan un modelo sin restricciones de rechazo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal (visión) |
| Parámetros totales | 56.376.690.560 (según safetensors); nombre comercial 35B |
| Parámetros activos | 3B (según nombre del modelo, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-Q3_K_S, i1-IQ3_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (más fichero imatrix) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado), safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 56.376.690.560 parámetros totales y aproximadamente 3B parámetros activos por token, según la nomenclatura A3B del nombre. La arquitectura incluye capacidades multimodales, ya que la model card indica explícitamente que es un modelo de visión y que los ficheros mmproj se encuentran en el repositorio estático. El modelo soporta razonamiento mediante etiquetas think, y está etiquetado como compatible con SGLang y endpoints.

El entrenamiento del modelo base Qwen4 no está documentado en la información proporcionada. Sin embargo, el modelo derivado Qwen4-35B-A3B-Siablierated incorpora modificaciones de interpretabilidad mecanicista: ablation de rechazo (refusal-ablation) y steering de activaciones, técnicas que alteran el comportamiento del modelo para eliminar respuestas de rechazo ante ciertas peticiones. Estas modificaciones se aplican sobre el modelo original mediante manipulación de activaciones internas, no mediante reentrenamiento completo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento mediante etiquetas think.
- Capacidades multimodales de visión: el modelo acepta imágenes como entrada, con ficheros mmproj disponibles en el repositorio estático.
- Razonamiento multi-paso y descomposición de problemas complejos.
- Soporte de tool calling y function calling, según las etiquetas endpoints_compatible y conversational.
- Capacidades de agente y razonamiento multi-paso, compatible con SGLang para despliegue en producción.
- Multilingüe limitado: la model card solo declara inglés (en).
- Comportamiento de rechazo alterado mediante refusal-ablation, lo que modifica las respuestas ante peticiones que el modelo original rechazaría.
- Compatibilidad con cuantizaciones imatrix para preservar calidad en tamaños reducidos.

## Casos de uso

- Investigación en interpretabilidad mecanicista: el modelo permite estudiar cómo la ablation de rechazo y el steering de activaciones afectan al comportamiento del modelo en tareas de razonamiento y generación, comparando con el modelo base sin modificar.
- Despliegue en hardware de consumo: las cuantizaciones i1-Q4_K_M (37 GB) e i1-Q4_K_S (35,3 GB) permiten ejecutar un MoE de 56B parámetros totales en GPUs con 24-48 GB de VRAM, usando llama.cpp u Ollama, con calidad cercana al modelo original.
- Atención al cliente sin restricciones de rechazo: el modelo puede gestionar conversaciones multi-turno en inglés donde el modelo original rechazaría ciertas consultas, útil en entornos controlados de soporte técnico especializado.
- Generación de código en pipelines de CI/CD: con soporte de tool calling y compatibilidad con SGLang, puede integrarse en flujos de revisión de código y generación de parches, aunque su licencia Apache 2.0 facilita el uso comercial.
- Análisis de imágenes en entornos con recursos limitados: la versión multimodal con mmproj permite tareas de descripción de imágenes y extracción de información visual en GPUs de consumo mediante cuantizaciones Q4.
- Evaluación de sesgos y seguridad: al ser un modelo con refusal-ablation, es útil para estudiar cómo las técnicas de steering afectan a la seguridad y qué tipos de contenido se generan sin las barreras originales, en entornos de investigación controlados.
- Prototipado rápido de agentes: la compatibilidad con endpoints y SGLang permite desplegar el modelo como servicio y probar flujos de agente multi-paso con razonamiento explícito mediante etiquetas think.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaño del fichero GGUF):
  - i1-IQ1_S: 20,8 GB (calidad muy baja, solo para pruebas).
  - i1-IQ2_M: 25,0 GB.
  - i1-IQ3_M: 28,2 GB.
  - i1-Q4_K_S: 35,3 GB (óptimo tamaño/velocidad/calidad según el autor).
  - i1-Q4_K_M: 37,0 GB (recomendado por el autor).
  - i1-Q5_K_M: 41,9 GB.
  - i1-Q6_K: 52,0 GB (prácticamente como Q6_K estático).
- GPU recomendadas: para cuantizaciones Q4 se requiere al menos 40-48 GB de VRAM (A100 40GB, A6000 48GB, RTX 6000 Ada 48GB). Para Q2-IQ3, 24-32 GB pueden ser suficientes (RTX 3090/4090 24GB con offload parcial, o A100 40GB).
- En GPU de consumo: las cuantizaciones IQ2/IQ3 (20-28 GB) pueden caber en RTX 3090/4090 con 24 GB usando offload parcial a RAM, aunque con latencia elevada. Las cuantizaciones Q4 (35-37 GB) no caben en GPUs de consumo de 24 GB sin offload.
- Opciones de despliegue: llama.cpp, Ollama, y potencialmente SGLang para el modelo base sin cuantizar. El formato GGUF es compatible con llama.cpp y sus derivados.
- Latencia y throughput: no disponibles. Al ser un MoE con 3B parámetros activos, la velocidad de generación debería ser superior a la de un modelo denso de 56B, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Siablierated-i1-GGUF (este) | 56,4B | 3B | no disponible | Apache 2.0 | GGUF | MoE multimodal con refusal-ablation, cuantizado por mradermacher |
| Qwen4-35B-A3B-Siablierated (base) | 56,4B | 3B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar, con modificaciones de steering |
| Qwen4-35B-A3B (original, si existe) | no disponible | 3B | no disponible | no disponible | no disponible | Modelo base de Alibaba sin modificaciones de refusal-ablation |

No se dispone de información suficiente sobre otros modelos comparables de la misma categoría (MoE multimodal de ~35-56B con 3B activos) en la información proporcionada. La comparativa con alternativas como Mixtral 8x7B o Qwen2-VL no puede establecerse con datos verificables.

## Limitaciones y advertencias

- El modelo ha sido modificado mediante refusal-ablation, lo que elimina barreras de seguridad del modelo original. Esto puede generar contenido que el modelo base rechazaría, con implicaciones legales y éticas en producción.
- Sesgos conocidos: no documentados en la información proporcionada, pero al derivar de Qwen4, hereda los sesgos del modelo original, potencialmente amplificados por las modificaciones de steering.
- Riesgo de alucinación: inherente a los modelos de lenguaje; las cuantizaciones agresivas (IQ1, IQ2) incrementan la degradación de calidad y la probabilidad de errores.
- Limitación de idioma: solo se declara inglés (en); el rendimiento en castellano no está garantizado.
- Longitud de contexto no disponible: no se puede confirmar la ventana máxima, lo que limita el diseño de aplicaciones que dependan de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las modificaciones de refusal-ablation pueden entrar en conflicto con políticas de uso aceptable de proveedores o jurisdicciones.
- Calidad de cuantizaciones: las variantes IQ1 e IQ2 están marcadas por el autor como "for the desperate" o "very low quality"; no se recomiendan para producción.
- El repositorio es muy grande (697,8 GB) y requiere descarga selectiva del fichero GGUF deseado, no del repositorio completo.
- No hay datos de benchmarks que permitan validar la degradación de calidad respecto al modelo base.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mradermacher/Qwen4-35B-A3B-Siablierated-i1-GGUF
- Modelo base: https://huggingface.co/moeshawky/Qwen4-35B-A3B-Siablierated
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Siablierated-GGUF
- Página de descarga del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Siablierated-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Reflexiones de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
