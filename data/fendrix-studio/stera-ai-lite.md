# Fendrix-Studio/Stera-AI-Lite

## Resumen

Stera-AI-Lite (también referenciado como Stera AI Version 16.0.2) es un modelo multimodal vision-language derivado de Qwen/Qwen3-VL-4B-Instruct y publicado por Fendrix-Studio, un colectivo no lucrativo con sede en Francia. Se distribuye principalmente en formato GGUF cuantizado (Q4_K_M) junto con un proyector visual en F16, pensado para ejecutarse en local mediante LM Studio o la aplicación propietaria Stera AI.

El modelo está orientado a tareas conversacionales con soporte de visión, generación de código y uso como agente en flujos de trabajo con herramientas. Con 1.720.574.976 parámetros en los pesos publicados (aproximadamente 1,72 mil millones), se posiciona en la gama compacta de modelos multimodales, lo que facilita su despliegue en hardware de consumo.

Su relevancia actual radica en ofrecer una alternativa abierta con licencia Apache 2.0 para casos de uso multimodal en local, aunque el autor lo presenta con benchmarks "estimados" y comparaciones frente a modelos de escala muy superior (Qwen3-32B, DeepSeek-V4-Flash, Claude Opus 5), lo que conviene interpretar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Qwen3-VL-4B-Instruct, transformer multimodal con proyector visual) |
| Parametros totales | 1.720.574.976 (~1,72 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo principal), F16 (proyector visual) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Tamano del repositorio | 15,1 GB |
| Descargas / likes | 4.188 descargas, 10 likes |
| Fecha de creacion | 2026-10-28 |
| Ultima actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna ni sobre el proceso de entrenamiento en la información disponible. El modelo declara como base Qwen/Qwen3-VL-4B-Instruct, un modelo vision-language de la familia Qwen3-VL, lo que sugiere una arquitectura transformer multimodal con un proyector visual que conecta el codificador de imagen con el modelo de lenguaje. Los ficheros distribuidos incluyen un proyector visual en F16 (`mmproj-Stera_Lite_V16-f16.gguf`) y el modelo de lenguaje cuantizado en Q4_K_M (`model-Stera_Lite_V16-Q4_K_M.gguf`).

No hay información sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas específicas. Tampoco se documenta si el ajuste respecto al modelo base consistió en fine-tuning supervisado, destilación u otra metodología.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y razonamiento visual (requiere cargar el proyector `mmproj` en F16).
- Generación y asistencia en código, según las etiquetas y los benchmarks declarados por el autor.
- Uso como agente en tareas de razonamiento multi-paso y uso de herramientas (tool calling) según los benchmarks estimados del autor; no se detalla el formato exacto de function calling.
- Capacidades multilingües: no se especifican los idiomas soportados.
- Modo "thinking" o razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional local con visión: el modelo puede analizar capturas de pantalla, fotografías o diagramas y responder preguntas sobre ellos, ejecutándose en LM Studio con el proyector visual en F16.
- Prototipado de agentes en local: gracias a su tamaño compacto (~1,72 B parámetros) y a la licencia Apache 2.0, es adecuado para experimentar con flujos agénticos y tool calling en máquinas sin GPU de datacenter.
- Generación de código asistida en entornos de desarrollo integrados: puede emplearse como copiloto local mediante endpoints compatibles con la API de text-generation-inference.
- Análisis de documentos con imágenes: extracción de información de capturas, gráficos o formularios combinando entrada visual y texto.
- Automatización de tareas de oficina de corta duración: clasificación, resumen y redacción sobre entradas multimodales, siempre que la latencia y precisión requeridas sean moderadas.
- Educación y experimentación: el modelo está pensado para uso personal y proyectos educativos, dado el carácter no lucrativo del autor y su licencia permisiva.
- Despliegue en dispositivos con recursos limitados: al estar cuantizado en Q4_K_M, puede ejecutarse en portátiles con GPU de consumo.

## Benchmarks y rendimiento

El autor publica una tabla de benchmarks "estimados" que compara Stera-AI-Lite (2B) con Qwen3-32B, DeepSeek-V4-Flash y Claude Opus 5. Los valores son estimaciones declaradas por el autor, no resultados verificados de forma independiente.

| Benchmark | Stera-AI-Lite (2B) | Qwen3-32B | DeepSeek-V4-Flash | Claude Opus 5 |
|---|---:|---:|---:|---:|
| Agentic coding (DeepSWE 1.1) | 15,4 | 31,5 | 54,4 | 57,2 |
| Agentic coding (SWE-bench Pro) | 18,6 | 55,8 | 56,0 | 58,1 |
| SWE-bench Multilingual | 24,1 | 75,8 | -- | 79,4 |
| NL2Repo-Bench | 16,3 | 41,1 | 54,2 | 50,8 |
| CoWorkBench | 22,7 | 65,1 | 45,1 | 71,3 |
| JobBench | 16,2 | 27,6 | 41,3 | 39,8 |
| Agents' Last Exam | 14,5 | 33,6 | -- | 38,5 |
| Toolathlon Verified | 25,9 | 50,6 | 70,3 | 73,1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores proceden exclusivamente de la model card del autor y deben considerarse no verificados.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M de un modelo de ~1,72 B parámetros ocupa del orden de 1-2 GB, y el proyector visual F16 añade varios cientos de MB; en total, es razonable esperar un consumo de VRAM en torno a 2-4 GB con contexto moderado (estimación orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU de consumo moderna con al menos 4-6 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070) debería poder cargarlo; en GPUs de datacenter como A100 o H100 se ejecutaría con holgura, aunque el modelo no está optimizado para ese escenario.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPU con 6 GB o más de VRAM.
- Opciones de despliegue: LM Studio (documentado por el autor), llama.cpp (compatible con GGUF), Ollama (si se importa el GGUF), y endpoints compatibles con text-generation-inference según las etiquetas del repositorio. La aplicación propietaria Stera AI está anunciada como "coming soon".
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Stera-AI-Lite | ~1,72 B | no disponible | Apache 2.0 | GGUF | Derivado de Qwen3-VL-4B-Instruct, multimodal |
| Qwen3-VL-4B-Instruct | ~4 B | no disponible | Apache 2.0 (según el modelo base) | safetensors / GGUF | Modelo base oficial; mayor tamaño y presumiblemente mejor rendimiento |
| Qwen3-32B | ~32 B | no disponible | Apache 2.0 | safetensors / GGUF | Solo texto; mucho mayor, usado como referencia en la tabla del autor |
| DeepSeek-V4-Flash | no disponible | no disponible | no disponible | no disponible | Referencia en la tabla del autor; datos no verificados |

La comparativa más directa es con su modelo base Qwen3-VL-4B-Instruct, del que Stera-AI-Lite es una versión reducida/cuantizada. No se dispone de datos suficientes para comparar con otras alternativas multimodales pequeñas (como Gemma 3n o similares) porque la información proporcionada no las menciona.

## Limitaciones y advertencias

- Los benchmarks publicados son "estimados" por el autor y no han sido verificados de forma independiente; las comparaciones con modelos de 30 B o superiores no son directamente equitativas por diferencia de escala.
- No se documentan sesgos conocidos ni evaluación de seguridad.
- Riesgo de alucinación: no cuantificado; al ser un modelo pequeño (~1,72 B parámetros), es esperable una tasa de alucinación superior a la de modelos de mayor tamaño.
- Limitaciones de contexto e idioma: no se especifican ni la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia del modelo base Qwen3-VL-4B-Instruct.
- El proyecto está desarrollado por un equipo de menores de 17 años en una organización no lucrativa; la madurez y el soporte a largo plazo del proyecto no están garantizados.
- La aplicación propietaria Stera AI figura como "coming soon", por lo que el flujo de uso recomendado por el autor no está plenamente disponible.
- El repositorio ocupa 15,1 GB, lo que sugiere la presencia de otros ficheros no descritos en la model card; conviene revisar el contenido antes de descargar.
- No se documenta el formato exacto de tool calling ni de plantilla de chat, lo que puede complicar la integración en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fendrix-Studio/Stera-AI-Lite
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Sitio del autor: https://fendrixstudio.netlify.app/
- Aplicación Stera AI (anunciada, "coming soon"): https://stera-ai-fendrix-studio.netlify.app/
- LM Studio: https://lmstudio.ai/
- Vídeo demo Stera OS: https://huggingface.co/Fendrix-Studio/Stera-AI/resolve/main/Stera%20OS.mp4
