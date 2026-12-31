# kkpatel25/BrainDiff

## Resumen
BrainDiff es un sistema de vision-lenguaje para generación longitudinal de informes de resonancia magnética cerebral. Desarrollado por Krish Patel y Peirong Liu (repositorio jhuldr/BrainDiff), el modelo recibe un estudio previo y uno actual de RM cerebral multimodal (T1w, T1ce, T2w, FLAIR) junto con el informe radiológico anterior, y genera un informe que describe los cambios observados. Forma parte del trabajo "Longitudinal Report Generation for Multimodal Brain MRI: A Change-Focused Metric and Vision-Language System" (arXiv:2609.00593).

Técnicamente, BrainDiff es un ensamblaje multimodal que combina un backbone visual NeuroVFM (cuyo repositorio es de acceso restringido), un conector de tipo perceiver, un embedding de modalidad y un decodificador Qwen3-14B adaptado con LoRA. El checkpoint publicado `braindiff.pt` contiene 114.939.904 parámetros en fp32 distribuidos en 429 tensores, e incluye únicamente los bloques 10-12 del encoder más la normalización final, el conector, el embedding de modalidad y la LoRA del decodificador; ni NeuroVFM ni la base Qwen3-14B se distribuyen con el modelo.

Su relevancia radica en abordar la tarea de seguimiento longitudinal en neurorradiología, donde el informe debe centrarse en los cambios respecto al estudio previo (progresión tumoral, nuevas lesiones, cambios en edema o realce) en lugar de describir la imagen completa. Se publica bajo licencia MIT con el propósito explícito de servir como artefacto de investigación, no como dispositivo médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje multimodal: backbone NeuroVFM (encoder de bloques 10-12 + norm final) + conector perceiver + embedding de modalidad + decodificador Qwen3-14B con LoRA |
| Parámetros totales | 114.939.904 parámetros en el checkpoint `braindiff.pt` (fp32); no incluye el backbone NeuroVFM ni la base Qwen3-14B |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoint en fp32 según la model card) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch, 429 tensores, 114.939.904 parámetros en fp32); repositorio de 0,5 GB |

## Arquitectura y entrenamiento
BrainDiff es un modelo image-text-to-text compuesto. La entrada consta de dos estudios de RM cerebral (previo y actual) en cuatro secuencias (T1w, T1ce, T2w, FLAIR) y el informe previo. Un encoder visual derivado de NeuroVFM procesa las imágenes; del backbone solo se publican los bloques 10-12 y la normalización final correspondientes a una fase "Stage 1-D, epoch 5". La salida del encoder pasa por un conector de tipo perceiver y un embedding de modalidad que condiciona las cuatro secuencias antes de alimentar al decodificador Qwen3-14B, adaptado mediante LoRA entrenada en una "Stage 2, epoch 20" con estrategia status-first (es decir, el modelo decide primero el estado del paciente y después redacta el informe).

No está disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. La innovación principal descrita es el enfoque longitudinal con una métrica centrada en cambios ("change-focused metric") que evalúa la precisión de la descripción de diferencias entre estudios, junto con un decodificador ajustado solo con LoRA sobre una base Qwen3-14B congelada. El backbone NeuroVFM y la base Qwen3-14B provienen de repositorios con acceso restringido, por lo que es necesario aceptar sus términos y descargarlos aparte.

## Capacidades
- Generación de informes de radiología a partir de imágenes: describe hallazgos y cambios entre dos estudios de RM cerebral.
- Procesamiento multimodal de cuatro secuencias de RM: T1w, T1ce, T2w y FLAIR.
- Razonamiento longitudinal: compara estudio previo y actual y redacta en función de las diferencias.
- Estrategia status-first: clasificación del estado del paciente antes de la generación del informe.
- Condicionamiento por el informe previo: utiliza el texto del informe anterior como contexto de entrada.
- No se documenta soporte de tool calling, function calling, agentes, visión general fuera de RM, audio ni modo de razonamiento explícito.
- Multilingüismo: no disponible; la model card no documenta idiomas de salida.

## Casos de uso
- Investigación en neurorradiología longitudinal: uso como línea base para el seguimiento automatizado de pacientes con patología cerebral (por ejemplo, tumores o esclerosis) comparando RM previa y actual y generando un borrador de informe de cambios.
- Evaluación de métricas centradas en cambios: el modelo y el trabajo asociado permiten validar métricas que miden si el informe captura correctamente las diferencias entre estudios, algo difícil de evaluar con métricas NLP clásicas.
- Generación de borradores de informe para revisión experta: en un flujo de investigación, el modelo produce un texto de cambios que un radiólogo revisa y edita, reduciendo tiempo de redacción en estudios de seguimiento.
- Estudio de estrategias status-first: permite investigar si decidir primero el estado del paciente (mejoría, estabilidad, progresión) mejora la coherencia del informe generado.
- Benchmark de sistemas visión-lenguaje médicos: sirve como punto de comparación para otros sistemas longitudinales sobre el conjunto de secuencias T1w/T1ce/T2w/FLAIR.
- Análisis de ablaciones en conectores y adaptación LoRA: dado que solo se publica la LoRA del decodificador, el modelo es útil para estudiar la contribución de la adaptación de bajo rango sobre Qwen3-14B en dominios médicos.
- Docencia y prototipado: utilizable como ejemplo reproducible (código y pesos publicados) de pipeline multimodal con datos clínicos en investigación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo remite al artículo arXiv:2609.00593 para la métrica centrada en cambios y la evaluación experimental, sin cifras reproducidas en la ficha de Hugging Face.

## Requisitos de hardware
- VRAM: no disponible. El checkpoint publicado ocupa 0,5 GB en fp32 (114,9 M de parámetros), pero el decodificador Qwen3-14B base debe descargarse aparte y dominará el consumo de memoria (aprox. 28 GB en fp32 o 8-9 GB en cuantización 4 bits, estimación orientativa no documentada en la ficha).
- Varía según la cuantización del decodificador; la card no proporciona configuraciones cuantizadas.
- GPU recomendadas: no disponibles. El comando de ejemplo usa `torchrun --standalone --nproc_per_node=4`, lo que indica que el pipeline de evaluación está pensado para 4 GPU en paralelo.
- No se documenta si cabe en GPU de consumo (RTX 4090 y similares); con el decodificador en cuantización de 4 bits sería posible en una GPU de 24 GB, pero no es un dato oficial.
- Opciones de despliegue: el repositorio GitHub ofrece un flujo de evaluación con `braindiff.eval.generate` y PyTorch; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye resultados de benchmarks ni referencias a modelos comparables de generación longitudinal de informes de RM cerebral.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BrainDiff (kkpatel25/BrainDiff) | 114,9 M en checkpoint + Qwen3-14B base (no incluida) | no disponible | MIT | Pesos en HF; requiere NeuroVFM y Qwen3-14B con acceso restringido |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- **No es un dispositivo médico**: la model card lo declara explícitamente como artefacto de investigación, no validado para uso clínico y no debe emplearse para informar decisiones de atención al paciente.
- Riesgo de alucinación: al ser un generador de texto sobre datos clínicos, puede describir hallazgos o cambios inexistentes; cualquier salida requiere validación experta.
- Sesgos: no disponibles; no se documenta la demografía ni la procedencia de los datos de entrenamiento.
- Limitaciones de idioma: los idiomas soportados no están documentados; no se garantiza el castellano.
- Dependencia de pesos de acceso restringido: el checkpoint es insuficiente por sí solo. Hay que aceptar los términos de NeuroVFM y de Qwen3-14B y descargarlos antes de ejecutar el modelo.
- Incompletitud del checkpoint: solo se publican los bloques 10-12 del encoder visual y la LoRA del decodificador, lo que puede limitar la reproducibilidad respecto a la configuración completa del artículo.
- Repositorio escaso: 0 descargas y 1 like, licencia MIT (permite uso comercial sin restricciones legales, pero el uso clínico queda excluido por la intención declarada).
- No se documentan cuantizaciones, contexto máximo, latencias ni requisitos de hardware, lo que complica su planificación en producción.
- El fechado de los metadatos (creado el 26-11-2026) implica que el modelo es muy reciente y carece de validación independiente en el momento de redactar esta ficha.

## Enlaces
- Hugging Face: https://huggingface.co/kkpatel25/BrainDiff
- Artículo arXiv: https://arxiv.org/abs/2609.00593 (DOI: 10.48550/arXiv.2609.00593)
- Código: https://github.com/jhuldr/BrainDiff
- Pesos base: repositorios de NeuroVFM y Qwen3-14B (acceso restringido; términos deben aceptarse antes de descargar)
