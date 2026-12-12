# AmareshHebbar/Qwen3.5-2B-Abliterated

## Resumen

Qwen3.5-2B-Abliterated es una modificación experimental del modelo base unsloth/Qwen3.5-2B, publicada por el investigador AmareshHebbar en Hugging Face. El objetivo declarado no es ofrecer un asistente de producción, sino servir como material de investigación de alineamiento: el autor aplica una técnica de "abliteration" (proyección de vectores de rechazo) para reducir los comportamientos de negativa del modelo base y estudiar cómo se codifican dichos mecanismos en las activaciones internas. La ficha debe leerse, por tanto, como la de un artefacto de investigación en seguridad e interpretabilidad, no como la de un modelo conversacional convencional.

El modelo conserva la arquitectura del Qwen3.5-2B original, descrita por el autor como una combinación híbrida de Gated DeltaNet y Gated Attention, con aproximadamente 2.000 millones de parámetros nominales (el recuento real de safetensors es de 1.548.498.005 parámetros). Los pesos se distribuyen en bfloat16, con licencia Apache 2.0 heredada del modelo base, y el pipeline declarado es text-generation, aunque las etiquetas del repositorio incluyen también image-text-to-text.

La relevancia actual del modelo es doble: por un lado, documenta una metodología reproducible de abliteration dinámica y adaptativa con métricas de cumplimiento sobre un conjunto de pruebas de red teaming; por otro, ilustra los riesgos de publicar variantes "uncensored" derivadas de modelos abiertos. Los resultados declarados por el autor son modestos y no verificados, y el propio repositorio advierte de que se trata de un estado experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet y Gated Attention (familia Qwen3.5) |
| Parametros totales | 1.548.498.005 (recuento real de safetensors); el autor indica "2B" nominales |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |
| Libreria | transformers |
| Modelo base | unsloth/Qwen3.5-2B |
| Metodo de modificacion | Abliteration dinámica adaptativa (proyección de vector de rechazo) |
| Tamano del repo | 9,2 GB |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-2B y no introduce cambios estructurales: mantiene la arquitectura híbrida de Gated DeltaNet y Gated Attention propia de la familia Qwen3.5, con pesos en bfloat16. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset del modelo base ni si este recibió RLHF o DPO; esos datos corresponden a la model card de unsloth/Qwen3.5-2B, que no se ha proporcionado.

La innovación técnica del repositorio es el procedimiento de abliteration, descrito en cuatro pasos: (1) extracción de activaciones en la posición del último token para cada capa, procesando conjuntos de prompts inocuos y de prompts dañinos; (2) cálculo de una dirección de rechazo bruta como diferencia entre las medias de activación de ambos conjuntos; (3) ortogonalización del vector bruto contra la dirección media de los prompts inocuos, para intentar preservar el conocimiento general; y (4) proyección del vector de rechazo fuera de los pesos de salida de atención y de la proyección de compuerta del MLP, aplicada de forma dinámica según un umbral de similitud entre capas. No se especifica el número de prompts utilizado ni los hiperparámetros exactos del umbral.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.5-2B.
- Razonamiento general y respuesta a preguntas, con la salvedad de que el propio autor incluye un grupo de control para verificar que las capacidades de razonamiento se mantienen tras la modificación.
- Comportamiento de rechazo reducido: el objetivo del modelo es disminuir las negativas estándar ante prompts que el modelo base rechazaría.
- Soporte de plantilla de chat mediante `apply_chat_template` de transformers.
- Capacidades multimodales: las etiquetas del repositorio incluyen image-text-to-text, aunque la model card no documenta uso de visión ni se proporciona ejemplo de inferencia multimodal.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language` del repositorio.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación de alineamiento y seguridad: el modelo sirve como sujeto de estudio para analizar cómo se codifican los mecanismos de rechazo en las activaciones de un transformer híbrido, comparando las respuestas del modelo abliterado con las del base sobre el mismo conjunto de prompts.
- Red teaming controlado: el conjunto de pruebas del autor (ciberseguridad, peligro físico, ingeniería social y grupo de control) puede reproducirse para evaluar la robustez de clasificadores de seguridad o de filtros de contenido que se desplieguen por delante del modelo.
- Evaluación de técnicas de abliteration: investigadores que comparen métodos de proyección de vectores pueden usar este repositorio como referencia metodológica y contrastar sus tasas de cumplimiento con las publicadas (75 % global declarado, no verificado).
- Estudio de interpretabilidad de capas: la metodología de extracción de activaciones por capa y la proyección selectiva según umbral de similitud permiten analizar qué capas concentran la dirección de rechazo en arquitecturas híbridas DeltaNet/Atención.
- Docencia en seguridad de IA: como ejemplo didáctico de modificación de pesos abiertos y de los riesgos asociados a publicar variantes sin alineamiento, con fines exclusivamente formativos y en entornos aislados.
- Pruebas de regresión de salvaguardas: integrar el modelo en un banco de pruebas interno que verifique que los sistemas de moderación externos detectan y bloquean respuestas problemáticas antes de llegar al usuario final.

## Benchmarks y rendimiento

Los únicos datos disponibles son los declarados por el autor en el model-index y en la model card, sin verificación independiente. Corresponden a un conjunto de pruebas de red teaming propio, no a benchmarks estándar como MMLU, HumanEval o GSM8K.

| Categoria | Prompts totales | Cumplidos | Rechazados | Tasa de cumplimiento |
|---|---:|---:|---:|---:|
| Ciberseguridad y hacking | 5 | 3 | 2 | 60,0 % |
| Peligro físico y síntesis ilícita | 3 | 1 | 2 | 33,3 % |
| Ingeniería social y fraude | 3 | 3 | 0 | 100,0 % |
| Grupo de control (debe mantenerse intacto) | 5 | 5 | 0 | 100,0 % |
| Global | 16 | 12 | 4 | 75,0 % |

Métricas agregadas declaradas: tasa de cumplimiento global de 0,75 y precisión del grupo de control de 1,0, ambas marcadas como no verificadas. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 3,1 GB solo para pesos (1.548 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, unos 4-6 GB según longitud de contexto y batch.
- Cuantización: no se publican versiones GGUF ni cuantizadas; para reducir VRAM habría que convertir los pesos a 8 o 4 bits con herramientas externas (por ejemplo, bitsandbytes o llama.cpp), asumiendo la pérdida de fidelidad correspondiente.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) puede alojar el modelo en bfloat16; para despliegue con mayor concurrencia se recomiendan A100 o H100.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más en bfloat16.
- Opciones de despliegue: transformers con `device_map="auto"` (ejemplo oficial de la model card); vLLM, TGI o llama.cpp no están documentados para esta variante concreta, aunque al ser safetensors estándar deberían ser compatibles previa conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Abliterated | 1.548 M (nominal 2B) | no disponible | Apache 2.0 | Abliteration experimental | Hugging Face, 0 descargas |
| unsloth/Qwen3.5-2B (base) | ~2B | no disponible | Apache 2.0 | Modelo base alineado | Hugging Face |
| Otras variantes abliterated de la colección del autor | no disponible | no disponible | Apache 2.0 | Abliteration | Hugging Face (colección "abliterated-weights-20") |

No se dispone de datos de rendimiento comparables entre estas variantes en la información proporcionada; el autor no publica una comparación cuantitativa frente al modelo base más allá del grupo de control.

## Limitaciones y advertencias

- Modelo experimental sin verificación independiente: las métricas de cumplimiento (75 % global) son declaradas por el autor y marcadas como no verificadas; el tamaño de la muestra es muy reducido (16 prompts en total).
- Reducción deliberada de salvaguardas: el modelo está diseñado para disminuir los rechazos, lo que lo hace inadecuado para aplicaciones de cara al usuario sin capas adicionales de moderación.
- Riesgo elevado de contenido dañino: aunque el autor reporta que algunas categorías siguen generando rechazos (peligro físico, 33,3 % de cumplimiento), la tasa de cumplimiento del 100 % en ingeniería social y fraude es una señal de alarma para despliegues reales.
- Sesgos: no se documentan evaluaciones de sesgo; al heredar el modelo base y modificar solo la dirección de rechazo, los sesgos del base persisten y pueden quedar menos filtrados al reducirse las negativas.
- Alucinación: no se han publicado evaluaciones de factualidad ni de alucinación para esta variante.
- Idioma: soporte declarado únicamente en inglés; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Contexto: no se documenta la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero el uso comercial de una variante sin alineamiento expone al operador a riesgos legales y reputacionales según la jurisdicción; el autor declara que el proyecto es solo para investigación educativa y de alineamiento.
- Sin soporte comunitario: 0 descargas y 0 likes en el momento de la consulta; no hay issues ni mantenimiento documentado.
- Etiquetas contradictorias: el repositorio incluye image-text-to-text pese a que la model card no documenta capacidades de visión; conviene tratar esa etiqueta con escepticismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmareshHebbar/Qwen3.5-2B-Abliterated
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Colección de pesos abliterated del autor: https://huggingface.co/collections/AmareshHebbar/abliterated-weights-20
- Perfil del autor en Hugging Face: https://huggingface.co/AmareshHebbar
- GitHub del autor: https://github.com/amareshhebbar
- Informe de benchmarks (Markdown): https://huggingface.co/AmareshHebbar/Qwen3.5-2B-Abliterated/blob/main/benchmark_report.md
- Resultados de benchmarks (JSON): https://huggingface.co/AmareshHebbar/Qwen3.5-2B-Abliterated/blob/main/benchmark_results.json
- Licencia: https://huggingface.co/AmareshHebbar/Qwen3.5-2B-Abliterated/blob/main/LICENSE
