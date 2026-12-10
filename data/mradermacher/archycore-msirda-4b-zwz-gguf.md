# mradermacher/ArchyCore-Msirda-4B-ZwZ-GGUF

## Resumen

ArchyCore-Msirda-4B-ZwZ es un modelo multimodal de tipo image-text-to-text de 4.205.751.296 parámetros (aproximadamente 4,2 mil millones), desarrollado por el usuario medismera y cuantizado a GGUF por mradermacher. Se presenta como un modelo de la serie "Msirda" orientado a IA soberana, agentes autónomos y uso sin restricciones (etiquetas "uncensored", "abliterated", "zero-refusal"), con capacidades declaradas de razonamiento, generación de código, ciberseguridad y tool calling. La model card lo vincula a la familia Qwen3.5 y declara soporte para inglés y árabe.

El modelo base es medismera/ArchyCore-Msirda-4B-ZwZ, publicado en bfloat16 con safetensors, y esta ficha corresponde a la versión cuantizada en GGUF, que incluye tanto los pesos de lenguaje en múltiples niveles de cuantización como los suplementos multimodales mmproj. El repositorio ocupa 40,3 GB en total, aunque cada archivo individual pesa entre 0,5 GB (mmproj-Q8_0) y 8,5 GB (f16).

La relevancia de esta ficha es doble: por un lado, documenta un modelo pequeño con capacidades multimodales y de agente pensado para despliegue local; por otro, advierte de que la información pública es muy escasa (sin licencia declarada, sin benchmarks, sin detalles de entrenamiento), lo que obliga a tratar cualquier uso en producción con cautela y verificación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); familia declarada Qwen3.5; detalles internos no disponibles |
| Parámetros totales | 4.205.751.296 (≈4,2 B) |
| Parámetros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; suplementos mmproj en Q8_0 y f16 |
| Idiomas soportados | en, ar (según la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (modelo base), GGUF (esta versión) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de las etiquetas de la model card: se trata de un transformer multimodal de tipo image-text-to-text, con pesos en bfloat16 en el modelo base y vinculado a la familia Qwen3.5. No se especifican número de capas, dimensión oculta, mecanismo de atención, tipo de encoder visual ni configuración del proyector multimodal. Tampoco se documenta si emplea atención lineal, decodificación especulativa u otras innovaciones.

Respecto al entrenamiento, no se publican datos sobre número de tokens, composición del dataset, fases de preentrenamiento, SFT, RLHF o DPO. Las etiquetas "abliterated" y "zero-refusal" sugieren una modificación deliberada para eliminar rechazos, pero no se aporta metodología ni evaluación de dicho proceso. La cuantización GGUF la realiza mradermacher con cuantizaciones estáticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) y ofrece además cuantizaciones ponderadas con imatrix en un repositorio separado.

## Capacidades

- Generación de texto conversacional multi-turno, con etiqueta "conversational" en el pipeline.
- Razonamiento declarado (tag "reasoning"), sin detalles sobre modo de pensamiento explícito ni etiquetas think documentadas.
- Generación de código (tag "coding"), sin benchmarks que lo respalden.
- Capacidades de ciberseguridad y red-team (tags "cybersecurity", "red-team"), sin especificación de alcance.
- Tool calling y function calling (tags "tool-calling", "function-calling").
- Uso como agente autónomo y razonamiento multi-paso (tags "ai-agent", "autonomous-agent").
- Multimodalidad visión-lenguaje: pipeline image-text-to-text y suplementos mmproj incluidos en el repositorio GGUF.
- Multilingüe limitado a inglés y árabe según la model card.
- Comportamiento sin rechazos (tags "uncensored", "abliterated", "zero-refusal", "unrestricted"), lo que implica ausencia de filtros de seguridad declarados.

## Casos de uso

- Asistente conversacional local multilingüe (inglés-árabe): el modelo puede gestionar diálogos multi-turno en local con cuantizaciones Q4_K_M o Q5_K_M, adecuadas para equipos de sobremesa con GPU de consumo.
- Descripción y análisis de imágenes en pipelines de accesibilidad: usando los suplementos mmproj junto con los pesos de lenguaje, se puede generar texto alternativo o resúmenes de imágenes en aplicaciones de catalogación.
- Automatización de tareas de agente con tool calling: integrado en frameworks de agentes, el modelo puede invocar funciones y encadenar pasos, aunque la ausencia de benchmarks obliga a validar la fiabilidad del tool calling en cada caso.
- Asistencia a la programación en entornos con requisitos de privacidad: al ejecutarse en local mediante llama.cpp u Ollama, permite autocompletado y explicación de código sin enviar datos a la nube.
- Ejercicios de red-team y formación en ciberseguridad: su orientación "uncensored" lo hace apto para entornos controlados de simulación de ataques y análisis de vulnerabilidades, siempre con supervisión humana y aislamiento de red.
- Investigación sobre alineación y comportamiento sin rechazos: útil para estudiar cómo un modelo abliterated responde a peticiones sensibles en comparación con modelos alineados, en un entorno de laboratorio.
- Procesamiento de documentación técnica bilingüe inglés-árabe: resumen y extracción de información de manuales o informes en ambos idiomas, con verificación humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ≈2,1 GB; Q3_K_M ≈2,4 GB; Q4_K_M ≈2,8 GB; Q5_K_M ≈3,2 GB; Q6_K ≈3,6 GB; Q8_0 ≈4,6 GB; f16 ≈8,5 GB. Añadir entre 0,5 y 0,8 GB si se usa el proyector multimodal mmproj.
- GPU recomendadas: para cuantizaciones Q4-Q5 basta una GPU de consumo con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070). Para Q8_0 o f16 se recomienda 12-16 GB (RTX 4070 Ti Super, RTX 4080, RTX 4090) o GPUs de datacenter (A100, H100) si se busca throughput alto.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más usando Q4_K_M o Q5_K_M; también es viable en CPU con llama.cpp, aunque con latencia mayor.
- Opciones de despliegue: llama.cpp, Ollama, y para el modelo base en safetensors vLLM y SGLang (según los tags). El formato GGUF es compatible con llama.cpp y Ollama; los tags también mencionan endpoints compatibles.
- Latencia y throughput: no disponibles. No se han publicado mediciones de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArchyCore-Msirda-4B-ZwZ (esta ficha) | ≈4,2 B | no disponible | Sí (image-text-to-text) | no disponible | GGUF y safetensors en Hugging Face |
| Qwen2.5-VL-3B (referencia de familia similar) | ≈3,8 B | 32k (típico en la familia) | Sí | Apache 2.0 (típico) | safetensors, GGUF de terceros |
| Llama 3.2 3B Vision | ≈3,2 B | 128k (típico) | Sí | Llama 3.2 Community License | safetensors, GGUF |
| Phi-3.5-vision | ≈4,2 B | 128k (típico) | Sí | MIT (típico) | safetensors, GGUF |

Nota: los datos de los modelos comparativos son orientativos y pueden variar según la versión concreta; no se dispone de benchmarks de ArchyCore-Msirda-4B-ZwZ para comparar rendimiento real. La licencia del modelo de esta ficha no está declarada, lo que impide confirmar su uso comercial.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es un riesgo legal directo para producción.
- Ausencia total de benchmarks: no hay evidencia publicada de rendimiento en MMLU, HumanEval, GSM8K ni tareas multimodales.
- Modelo "abliterated" y "zero-refusal": no incorpora filtros de seguridad declarados, lo que aumenta el riesgo de generar contenido dañino, ilegal o inseguro; requiere moderación externa en cualquier despliegue público.
- Riesgo de alucinación no cuantificado: al no haber evaluaciones, no se puede estimar la tasa de alucinación en dominios como código, ciberseguridad o datos factuales.
- Idiomas limitados a inglés y árabe según la model card; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin verificación empírica.
- Detalles de entrenamiento y arquitectura ausentes: dificulta la reproducibilidad y la evaluación de sesgos.
- El repositorio GGUF ocupa 40,3 GB en total; conviene descargar solo el archivo de cuantización necesario para evitar consumo innecesario de almacenamiento.
- La fecha de creación del repositorio (2026-12-07) es futura respecto a la mayoría de referencias; verificar la integridad y procedencia del modelo antes de usarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ArchyCore-Msirda-4B-ZwZ-GGUF
- Modelo base: https://huggingface.co/medismera/ArchyCore-Msirda-4B-ZwZ
- Cuantizaciones ponderadas imatrix: https://huggingface.co/mradermacher/ArchyCore-Msirda-4B-ZwZ-i1-GGUF
- Página de resumen del modelo de mradermacher: https://hf.tst.eu/model#ArchyCore-Msirda-4B-ZwZ-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
