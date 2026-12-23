# ggufvault/molmoweb2_2B-i1-GGUF

## Resumen

molmoweb2_2B-i1-GGUF es una cuantización en formato GGUF del modelo multimodal allenai/molmoweb2_2B, orientado a tareas de agente web, automatización de navegador y computer use. Lo publica el usuario ggufvault, que aplica cuantización con iMatrix (perfiles IQ4_NL e IQ4_XS) mediante llama.cpp sobre el modelo base de Ai2, a su vez derivado de la línea Qwen3.5-2B.

El modelo resuelve el problema de ejecutar agentes web multimodales en hardware local: recibe imagen y texto (pipeline image-text-to-text) y produce acciones o respuestas conversacionales. Con 2,21B parámetros y cuantizaciones de 4 bits, es desplegable en GPUs de consumo, algo relevante frente a alternativas de decenas de miles de millones de parámetros.

La relevancia actual viene de que los benchmarks publicados del modelo base muestran que un modelo de 2B afinado específicamente para web puede acercarse a sistemas mucho mayores en tareas como WebVoyager o WebTailBench2, con la ventaja de licencia Apache-2.0 y ejecución local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 2,21B (metadatos Hub: 1.881.825.088 pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en el repo hermano |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para la parte visual) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal de tipo vision-language que procesa imagen y texto de forma conjunta. La cuantización GGUF se ha generado con llama.cpp usando iMatrix (imatrix), con un perfil de protección de tensores denominado vlm_mmproj_sota y un corpus de calibración multimodal (vlm_multimodal) compuesto por probes de OCR, GUI y gráficos, Bartowski v5 y teknium/OpenHermes-2.5.

El entrenamiento del modelo base, según la información disponible, se realizó sobre los datasets allenai/MolmoWebMix2, MolmoWebMix2-VQA y MolmoWebMix2-Grounding, con etapas de SFT (Stage 1 y Stage 2) y una fase posterior de RL. La model card del cuantizador no detalla el número de tokens de entrenamiento ni la composición completa del dataset, por lo que esos datos no están disponibles. Se menciona una plantilla de chat ChatML (Qwen / Thinking-Ready) heredada del modelo base, compatible con etiquetas think.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imagen y texto.
- Comprensión de capturas de pantalla de interfaz (GUI) y grounding de coordenadas.
- OCR y análisis de documentos, gráficos y layouts.
- Automatización de navegador y computer use (agente web).
- Conversación multi-turno con plantilla ChatML.
- Soporte de modo thinking (etiquetas think) heredado de Qwen3.5.
- Capacidad de rechazo controlada: los benchmarks del base reportan tasas de refusal del 93,4-96,7 % en etapas SFT/RL.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- Idioma: únicamente inglés.

## Casos de uso

- Agente de navegador local: el modelo puede interpretar capturas de pantalla y decidir la siguiente acción (clic, scroll, escritura) en un bucle de automatización web, con la ventaja de ejecutarse en una GPU de consumo sin enviar datos a la nube.
- Extracción de datos de páginas web: dado un screenshot o layout, el modelo realiza OCR y grounding de elementos para localizar precios, tablas o campos de formulario.
- Rellenado de formularios automatizado: combinando comprensión visual y generación de texto, puede identificar campos y proponer valores en flujos de back-office.
- QA sobre documentos e interfaces: responde preguntas sobre gráficos, capturas o documentos escaneados gracias a su pipeline image-text-to-text.
- Testing de interfaces: genera descripciones y localizaciones de elementos UI para pipelines de QA visual automatizado.
- Asistente de accesibilidad: describe el contenido de pantallas y sugiere acciones para usuarios con dificultades visuales, ejecutándose localmente.
- Prototipado de agentes web en investigación: al ser un modelo de 2B con licencia Apache-2.0, sirve como base para experimentos de RL o fine-tuning en tareas de navegación.

## Benchmarks y rendimiento

Datos copiados del modelo base allenai/molmoweb2_2B (referencia pre-cuantización). No hay benchmarks específicos de la versión GGUF cuantizada.

| Modelo | Tamaño | WebVoyager | Online-Mind2Web (GPT-6 Luna) | DeepShop | WebTailBench2 (process) | WebTailBench2 (outcome) | Odysseys (rubric avg) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-2B | 2B | 29,7 | 10,3 | 17,3 | 4,6 | 0,8 | 5,5 |
| Qwen3.5-4B | 4B | 55,6 | 23,9 | 25,6 | 8,3 | 3,6 | 3,3 |
| Fara-7B | 7B | 73,5 | -- | 26,6 | 48,8 | 24,1 | -- |
| GUI-Owl-1.5 | 8B | 78,1 | -- | -- | -- | -- | -- |
| GLM-5.3-Flash (SFT Teacher) | 320B | 95,4 | 70,7 | 69,1 | 70,5 | 47,3 | 74,4 |

Tasas de rechazo y seguridad del modelo base:

| Modelo | WebTailBench-Refusals ↑ | SafeArena ↑ |
|---|---:|---:|
| MolmoWeb2-2B (Stage 1 SFT) | 6,3 | -- |
| MolmoWeb2-2B (Stage 2 SFT) | 96,7 | -- |
| MolmoWeb2-2B (RL) | 93,4 | -- |
| MolmoWeb2-4B (RL) | 94,6 | 28,8 |
| MolmoWeb2-27B (RL) | 95,5 | 58,2 |

No se han publicado resultados de benchmarks específicos para la versión cuantizada IQ4_NL/IQ4_XS en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5-2,5 GB para los pesos cuantizados IQ4 (2,21B parámetros a ~4 bits), más el mmproj visual y el contexto KV; en total, en torno a 3-5 GB según longitud de contexto.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, y en GPUs integradas con suficiente memoria compartida para cuantizaciones IQ4.
- GPU recomendadas para mayor throughput: RTX 4090, L4, A10G; en servidor, A100/H100 sobran para este tamaño.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. El repo incluye mmproj para la parte visual y plantilla ChatML compatible con `--jinja`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | Enfoque | Disponibilidad |
|---|---:|---|---|---|
| molmoweb2_2B (GGUF i1) | 2,21B | Apache-2.0 | Agente web multimodal | Hugging Face (ggufvault) |
| Qwen3.5-2B | 2B | no disponible | LLM generalista | Hugging Face |
| Fara-7B | 7B | no disponible | Agente web | Hugging Face |
| GUI-Owl-1.5 | 8B | no disponible | Agente GUI | Hugging Face |

Frente a Qwen3.5-2B, el molmoweb2_2B afinado mejora notablemente en WebVoyager (29,7 → valores superiores en la tabla del base, aunque la fila exacta de MolmoWeb2-2B no aparece en la tabla de WebVoyager proporcionada). Frente a Fara-7B y GUI-Owl-1.5, el modelo de 2B es más pequeño y desplegable en hardware más modesto, a costa de menor rendimiento absoluto en tareas complejas.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- La cuantización IQ4 introduce pérdida de precisión respecto al modelo base; no hay benchmarks de la versión cuantizada para cuantificar el impacto.
- Riesgo de alucinación en grounding de coordenadas y OCR, especialmente en interfaces densas o texto pequeño.
- La tasa de refusal del 93,4-96,7 % en el base puede limitar la utilidad en escenarios que requieran acciones sensibles; conviene revisar la política de rechazo antes de producción.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden tener condiciones adicionales no detalladas en la información disponible.
- No se documenta soporte de tool calling nativo; la integración con agentes requiere envoltorio externo.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria.
- La longitud de contexto no está especificada, lo que dificulta planificar conversaciones largas o páginas extensas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/molmoweb2_2B-i1-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_2B
- Repo hermano con K-Quants estándar: https://huggingface.co/ggufvault/molmoweb2_2B-GGUF
- Línea upstream Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
