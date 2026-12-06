# dicksondickson/VeriLoop-E2-oQ5e-mtp-bf16-MLX

## Resumen

VeriLoop-E2-oQ5e-mtp-bf16-MLX es una cuantización en formato MLX del modelo VeriLoop-E2, desarrollado originalmente por el grupo tsinghua-sigs-robot-lab. La conversión la firma el usuario dicksondickson y está pensada para ejecución local en hardware Apple Silicon, concretamente en chips M3 y posteriores, ya que los tensores críticos se conservan en bf16. El repositorio ocupa 40,8 GB y contiene 27.872.753.616 parámetros, lo que lo sitúa en la franja de los 27B.

El modelo base pertenece a la familia Qwen (etiquetas qwen3_5 y qwen3.8 en el repositorio), aunque no se dispone de documentación detallada sobre su arquitectura interna más allá de lo que indican las etiquetas. La cuantización se ha realizado con oMLX 0.7.1.dev1 usando cuantización oQe de 5 bits con imatrix activado, y se ha re-cuantizado en octubre de 2026 con una versión mejorada del esquema. La licencia MIT facilita su uso comercial y su integración en productos derivados.

Su relevancia actual radica en que permite ejecutar un modelo de 27B en equipos Apple con memoria unificada, algo que con pesos bf16 completos resultaría inviable en la mayoría de configuraciones de consumo. No obstante, la información pública disponible es escasa: no hay benchmarks, no se detallan idiomas soportados y la model card se limita a describir el proceso de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen, segun etiquetas qwen3_5 y qwen3.8; detalles no disponibles) |
| Parametros totales | 27.872.753.616 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQe de 5 bits con imatrix; tensores importantes en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base VeriLoop-E2. Las etiquetas del repositorio apuntan a la familia Qwen (qwen3_5, qwen3.8), lo que sugiere un transformer decoder-only con las innovaciones habituales de esa familia, pero no se confirma en la documentación proporcionada. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Lo que sí está documentado es el proceso de cuantización: se empleó oMLX 0.7.1.dev1 con cuantización oQe de 5 bits y matriz de importancia (imatrix) habilitada, dejando los tensores considerados críticos en bf16. Esta decisión de diseño busca preservar la calidad en capas sensibles a la precisión mientras se reduce el peso total del checkpoint, y está orientada específicamente a chips Apple M3 y posteriores, que soportan bf16 de forma nativa.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen.
- Capacidades de código y matemáticas presumibles por la familia Qwen, aunque no confirmadas en la documentación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Modo thinking: no disponible.
- Capacidades de visión o audio: no disponible.
- Ejecución local en Apple Silicon mediante la librería MLX y el runtime oMLX.

## Casos de uso

- Asistente de desarrollo en local para Mac: un desarrollador con un Mac equipado con chip M3 Max o superior puede ejecutar el modelo con oMLX para autocompletar código, explicar fragmentos y generar tests sin enviar datos a la nube, aprovechando la licencia MIT y el formato MLX optimizado para memoria unificada.
- Prototipado de agentes en estación de trabajo Apple: al ser un modelo de 27B con pesos de 5 bits, cabe en configuraciones de memoria unificada de 48-64 GB, lo que permite iterar sobre pipelines de agentes con tool calling si el modelo base lo soporta (no confirmado).
- Procesamiento de documentación técnica interna: generación de resúmenes y respuestas sobre corpus privados en entornos con requisitos de soberanía de datos, al ejecutarse íntegramente en hardware local.
- Investigación en cuantización: el checkpoint sirve como referencia para estudiar el impacto de oQe de 5 bits con imatrix frente a otras cuantizaciones del mismo modelo base, comparando calidad y uso de memoria.
- Educación y experimentación: estudiantes e investigadores pueden desplegar un modelo de 27B en un portátil Apple para prácticas de prompting, evaluación y ajuste fino ligero sin infraestructura de GPU.
- Generación de contenido asistida por ordenador en flujos creativos locales, con la ventaja de que la licencia MIT permite integrar las salidas en productos comerciales sin restricciones adicionales.
- Baseline para comparativas de rendimiento en MLX: útil para medir throughput y latencia de un 27B cuantizado en chips M3/M4 frente a alternativas GGUF en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 40,8 GB, por lo que se recomienda un mínimo de 48 GB de memoria unificada para dejar margen al contexto y a los buffers de inferencia; 64 GB es la configuración cómoda.
- GPU recomendadas: exclusivamente Apple Silicon M3 o posterior (M3 Pro, M3 Max, M3 Ultra, M4 y siguientes), ya que los tensores en bf16 requieren soporte nativo de ese formato.
- Cabe en GPU de consumo: no aplica a GPUs NVIDIA/AMD convencionales; el formato MLX está diseñado para memoria unificada de Apple.
- Opciones de despliegue: oMLX (runtime recomendado por el autor, https://github.com/jundot/omlx) y el ecosistema MLX de Apple. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeriLoop-E2-oQ5e-mtp-bf16-MLX | 27,9B | no disponible | MLX safetensors | MIT | Hugging Face |
| VeriLoop-E2 (base) | no disponible | no disponible | safetensors | MIT | Hugging Face |
| Alternativas Qwen 27B-32B en MLX | ~27-32B | no disponible | MLX | variable | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas opciones en la información proporcionada, por lo que la comparativa se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; se desconoce el comportamiento del modelo en dominios sensibles.
- Riesgo de alucinación inherente a los modelos generativos de esta escala, sin datos de evaluación que lo cuantifiquen.
- No se especifican los idiomas soportados ni la calidad por idioma; el uso en castellano no está validado por el autor.
- La licencia MIT del checkpoint no exime de posibles restricciones del modelo base: conviene verificar la licencia de tsinghua-sigs-robot-lab/VeriLoop-E2 antes de uso comercial.
- Compatibilidad limitada a Apple Silicon M3 o posterior; no es desplegable en GPUs NVIDIA sin reconversión de formato.
- La cuantización de 5 bits puede degradar la calidad frente al modelo base en tareas de razonamiento complejo o matemáticas, aunque el uso de imatrix y bf16 en tensores críticos mitiga parcialmente este efecto.
- El repositorio tiene pocas descargas (87) y un solo like, por lo que la validación comunitaria es mínima.
- No hay información sobre la longitud de contexto efectiva, lo que impide planificar cargas de trabajo con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dicksondickson/VeriLoop-E2-oQ5e-mtp-bf16-MLX
- Modelo base: https://huggingface.co/tsinghua-sigs-robot-lab/VeriLoop-E2
- Runtime oMLX: https://github.com/jundot/omlx
