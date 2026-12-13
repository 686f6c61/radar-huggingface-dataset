# mradermacher/flipper-one-assistant-gemma-4-26b-a4b-GGUF

## Resumen

Flipper One Assistant Gemma 4 26B A4B es un modelo de lenguaje conversacional especializado en tool calling, desarrollado por el usuario espressocheese y cuantizado a formato GGUF por mradermacher. Se trata de una adaptación del modelo Gemma 4 de Google, con 25.233.142.046 parámetros totales (aproximadamente 25,2 mil millones) y una nomenclatura "A4B" que sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 4 mil millones de parámetros activos por token, aunque este dato no está confirmado en la información disponible.

El modelo está claramente orientado a tareas de asistente con capacidad de invocar herramientas, como indica su etiqueta "tool-calling", y lleva asociada la etiqueta "debian", lo que apunta a un posible entrenamiento o ajuste fino orientado a la administración de sistemas y entornos Linux. Su licencia CC-BY-NC-4.0 restringe el uso comercial, lo que lo sitúa en el ámbito de la investigación y el desarrollo experimental más que en producción empresarial.

La relevancia actual del modelo radica en su disponibilidad en múltiples cuantizaciones GGUF (desde Q2_K hasta Q8_0), lo que permite desplegarlo en hardware de consumo con requisitos de VRAM moderados. No obstante, la model card lo etiqueta explícitamente como "work-in-progress" y "raw-weights", lo que indica que se trata de una versión en desarrollo sin garantías de estabilidad o calidad final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (presumiblemente MoE, según nomenclatura "A4B"; no confirmado) |
| Parametros totales | 25.233.142.046 (≈25,2 B) |
| Parametros activos | no disponible (la nomenclatura "A4B" sugiere ≈4 B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (inglés; según metadatos de la model card) |
| Licencia | CC-BY-NC-4.0 (no comercial) |
| Formato de pesos | GGUF (cuantizaciones estáticas); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de su nombre y del modelo base del que deriva (espressocheese/flipper-one-assistant-gemma-4-26b-a4b). La nomenclatura "gemma-4-26b-a4b" sugiere que se trata de una variante de Gemma 4 con 26 mil millones de parámetros totales y 4 mil millones de parámetros activos, lo que apuntaría a una arquitectura de mezcla de expertos (MoE). Sin embargo, esta interpretación no está confirmada en la model card proporcionada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. Las etiquetas "tool-calling" y "debian" indican que el ajuste fino se orientó hacia la invocación de herramientas y posiblemente hacia tareas de administración de sistemas, pero no se especifican los detalles del proceso. La etiqueta "raw-weights" y "work-in-progress" sugieren que los pesos podrían no haber pasado por un proceso de publicación finalizado o validado.

## Capacidades

- Generación de texto conversacional en inglés, según los metadatos de idioma de la model card.
- Tool calling / function calling: etiqueta explícita "tool-calling", lo que indica capacidad para invocar herramientas externas.
- Orientación a administración de sistemas: la etiqueta "debian" sugiere entrenamiento o ajuste específico para tareas relacionadas con entornos Debian/Linux.
- Soporte multimodal: la presencia de archivos mmproj (multi-modal supplement) en las cuantizaciones indica capacidad de procesamiento de imágenes, aunque no se detalla el alcance.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que el modelo puede desplegarse en infraestructuras de inferencia compatibles con endpoints estándar.
- No se dispone de información sobre modo de razonamiento explícito (thinking mode), soporte de agentes multi-paso, capacidades matemáticas o de código más allá de lo implícito en el tool calling.

## Casos de uso

- Asistente de administración de sistemas Linux: el modelo, etiquetado con "debian" y "tool-calling", puede emplearse para interpretar comandos de shell, sugerir configuraciones de sistema y ejecutar herramientas de diagnóstico en entornos Debian, integrándose en un agente que invoque utilidades del sistema operativo.
- Automatización de tareas con function calling: al soportar tool calling, puede integrarse en pipelines donde el modelo decida qué función externa invocar (APIs, scripts, consultas a bases de datos) y procesar la respuesta en conversaciones multi-turno.
- Chat de soporte técnico especializado: su orientación a entornos Linux y su formato conversacional lo hacen adecuado para asistentes de soporte que resuelvan dudas sobre configuración de servidores, paquetes y servicios del sistema.
- Prototipado de agentes de investigación: al estar disponible en GGUF y ser desplegable con llama.cpp u Ollama, permite experimentar con agentes que combinen razonamiento y llamadas a herramientas en hardware de consumo, sin depender de APIs en la nube.
- Análisis de imágenes en contexto técnico: gracias a los archivos mmproj, puede procesar capturas de pantalla o diagramas junto con texto, útil para tareas de documentación técnica o diagnóstico visual.
- Evaluación comparativa de cuantizaciones: al ofrecer un espectro amplio de cuantizaciones (Q2_K a Q8_0), sirve para estudiar el impacto de la cuantización en la calidad de las respuestas y en el rendimiento de inferencia en distintos hardware.
- Desarrollo de asistentes conversacionales en inglés: su licencia no comercial y su naturaleza experimental lo hacen apropiado para proyectos de investigación y docencia donde se requiera un asistente conversacional sin fines comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (tamaño del archivo GGUF, sin contar overhead de contexto):
  - Q2_K: ~10,7 GB
  - Q3_K_S: ~12,3 GB
  - Q3_K_M: ~13,4 GB
  - Q3_K_L: ~13,9 GB
  - IQ4_XS: ~14,2 GB
  - Q4_K_S: ~15,6 GB
  - Q4_K_M: ~16,9 GB
  - Q5_K_S: ~18,1 GB
  - Q5_K_M: ~19,2 GB
  - Q6_K: ~22,7 GB
  - Q8_0: ~27,0 GB
- GPU recomendadas: para cuantizaciones Q4_K_M o superiores se recomienda una GPU con 16-24 GB de VRAM (RTX 4090, RTX 4080, A5000). Para Q6_K y Q8_0 se requiere una GPU de 24 GB o superior (RTX 3090/4090, A6000, A100 40GB).
- Cabe en GPU de consumo: sí, las cuantizaciones Q2_K a Q5_K_M caben en GPUs de 16 GB (RTX 4060 Ti 16GB, RTX 4070 Ti Super); las cuantizaciones Q4_K_S y Q4_K_M son las recomendadas por el autor para velocidad y calidad.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. La etiqueta "endpoints_compatible" sugiere compatibilidad con servidores de inferencia tipo TGI o vLLM (aunque vLLM requiere pesos en safetensors, no GGUF).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de información detallada sobre modelos comparables en la información proporcionada. Se puede señalar que el modelo base (Gemma 4) tiene alternativas conocidas en la misma categoría de tamaño (por ejemplo, Llama 3.1 8B, Mistral 7B o Qwen 2.5 14B), pero no se dispone de datos objetivos para establecer una comparación rigurosa con este modelo concreto.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Flipper One Assistant Gemma 4 26B A4B | 25,2 B (≈4 B activos, sin confirmar) | no disponible | CC-BY-NC-4.0 | GGUF en Hugging Face |
| Gemma 4 (base) | no disponible | no disponible | no disponible | no disponible |
| Llama 3.1 8B | 8 B | 128K | Llama 3.1 Community License | safetensors, GGUF |
| Qwen 2.5 14B | 14,7 B | 128K | Apache 2.0 (mayoría de variantes) | safetensors, GGUF |

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohíbe el uso comercial. Cualquier despliegue en producción con fines lucrativos requiere autorización expresa del titular de los derechos.
- Estado "work-in-progress" y "raw-weights": el modelo no está finalizado ni validado; puede contener pesos sin depurar y su comportamiento no está garantizado.
- Idiomas: la model card solo declara inglés ("en"); no hay soporte confirmado para castellano ni otros idiomas.
- Sesgos conocidos: no se dispone de información sobre sesgos específicos, pero al derivar de Gemma 4 hereda los sesgos del modelo base, que no están documentados en esta ficha.
- Riesgo de alucinación: no cuantificado; al ser un modelo conversacional sin benchmarks publicados, no se puede estimar su tasa de alucinación.
- Longitud de contexto: no disponible, lo que impide evaluar su idoneidad para tareas que requieran ventanas largas.
- Ausencia de benchmarks: no hay datos objetivos de rendimiento (MMLU, HumanEval, GSM8K) que permitan comparar su calidad con alternativas.
- Compatibilidad: aunque la etiqueta "endpoints_compatible" está presente, el formato GGUF limita su uso a runtimes específicos (llama.cpp, Ollama); para vLLM o TGI sería necesario convertir a safetensors.
- Fecha de creación futura (2026-12-10): la fecha indicada en los metadatos es posterior a la actualidad, lo que puede indicar un error en los metadatos o una publicación programada; conviene verificar la vigencia del repositorio.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/flipper-one-assistant-gemma-4-26b-a4b-GGUF
- Modelo base: https://huggingface.co/espressocheese/flipper-one-assistant-gemma-4-26b-a4b
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/flipper-one-assistant-gemma-4-26b-a4b-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#flipper-one-assistant-gemma-4-26b-a4b-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa del cuantizador: https://www.nethype.de/
