# ArRENCEAI/9b_Linux_Expert

## Resumen

ArRENCE 9B Linux Expert es un ajuste fino (fine-tune) del modelo Qwen3.5-9B, desarrollado por ArRENCE AI (Webb Local AI), especializado en administración de sistemas Linux. Cubre systemd, montajes y fstab, SSH, permisos y ACL, SELinux y AppArmor, journald y logrotate, redes, almacenamiento y reparación de sistemas de ficheros. Se distribuye exclusivamente en formato GGUF cuantizado (Q4_K_M y Q5_K_M) para ejecución local con llama.cpp, LM Studio u Ollama.

El modelo cuenta con 8.953.803.264 parámetros (aproximadamente 9B) y hereda la arquitectura y la ventana de contexto de Qwen3.5-9B, aunque la model card no explicita la longitud de contexto. Su propuesta de valor es reducir errores factuales frente al modelo base: según las evaluaciones del autor sobre 300 preguntas de Linux, comete entre un 18 % y un 43 % menos de errores factuales que Qwen3.5-9B y entre un 43 % y un 61 % menos que Ornith-1.5-9B, con una cobertura equivalente y un 27 % menos de palabras por respuesta.

Es relevante ahora porque ofrece un especialista de dominio ejecutable en hardware de consumo (unos 8 GB de memoria unificada o VRAM para Q5_K_M), con licencia Apache-2.0 y sin salida de datos a la nube, orientado a administradores y equipos DevOps que necesitan respuestas técnicas concisas y verificables sobre Linux.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer, arquitectura Qwen3.5 (`qwen35`), heredada del modelo base |
| Parámetros totales | 8.953.803.264 (~9B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (hereda la del modelo base Qwen3.5-9B, no especificada en la model card) |
| Tipos de cuantización | GGUF Q4_K_M y Q5_K_M |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio, Ollama) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen3.5-9B de Qwen, que la model card describe como uno de los modelos abiertos más potentes por debajo de 10B parámetros. La arquitectura subyacente es la de Qwen3.5 (identificador `qwen35` en llama.cpp), un transformer denso con soporte de tool calling y plantilla conversacional integrada. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO.

Como innovaciones destacables, la plantilla integrada desactiva el modo de razonamiento (las etiquetas think quedan desactivadas), de modo que el modelo responde directamente sin cadenas de razonamiento extensas. El autor reporta que el ajuste reduce la verbosidad un 27 % manteniendo la cobertura de puntos clave, y que mejora la precisión factual en el dominio Linux. También se indica que el modelo base mantiene su velocidad, huella de memoria y contexto largo.

## Capacidades

- Generación de texto técnico especializado en administración de Linux: unidades y timers de systemd, fstab y montajes, SSH y claves, permisos y ACL, SELinux y AppArmor, journald y logrotate, redes, almacenamiento y reparación de sistemas de ficheros.
- Soporte de tool calling / function calling: 90,0 % de acierto en casos "simple" de BFCL v3 y 88,8 % en casos de "irrelevancia" (mejor que el modelo base, 84,2 %, a la hora de no invocar herramientas cuando no procede).
- Respuestas directas sin modo de razonamiento activado por defecto (etiquetas think desactivadas en la plantilla).
- Capacidades multilingües limitadas: solo inglés declarado.
- Ejecución 100 % local mediante GGUF en llama.cpp, LM Studio y Ollama.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistente de administración de sistemas en local: un administrador consulta dudas sobre systemd, fstab o permisos sin enviar información sensible a la nube, gracias a la ejecución local en GGUF y a la licencia Apache-2.0.
- Diagnóstico de fallos de arranque y montaje: el modelo puede guiar la revisión de fstab, reparación de sistemas de ficheros y configuración de unidades systemd con respuestas concisas (un 27 % menos de palabras que el modelo base).
- Automatización DevOps con tool calling: integrado en pipelines que invocan herramientas de infraestructura, con un 90,0 % de acierto en llamadas simples y buena capacidad de abstenerse cuando no hay herramienta adecuada.
- Generación y revisión de scripts de shell: asistencia para escribir y depurar scripts bash y comandos de administración, con menos errores factuales que el modelo base según las pruebas del autor.
- Endurecimiento de seguridad: consultas sobre SELinux, AppArmor, ACL y configuración de SSH y claves, un dominio donde el ajuste específico reduce alucinaciones.
- Soporte técnico interno sin fuga de datos: despliegue en estaciones de trabajo de equipos de operaciones con LM Studio u Ollama, sin conexión a servicios externos.
- Formación y documentación técnica: generación de explicaciones breves y procedimientos sobre herramientas de Linux para manuales internos.

## Benchmarks y rendimiento

Resultados reportados por el autor (evaluaciones propias; no son benchmarks independientes):

| Prueba | ArRENCE 9B Linux Expert | Qwen3.5-9B | Ornith-1.5-9B |
|---|---|---|---|
| Errores factuales (300 preguntas Linux, juez GLM-5.3-Flash) | 18 % menos que Qwen3.5-9B | Referencia | 43–61 % más que ArRENCE |
| Errores factuales (juez DeepSeek-V4.1-Flash) | 43 % menos que Qwen3.5-9B | Referencia | 43–61 % más que ArRENCE |
| Respuestas sin errores factuales (juez GLM) | 23 % | 11 % | No disponible |
| Respuestas sin errores factuales (juez DeepSeek) | 44 % | 20 % | No disponible |
| Longform-250 (cobertura de puntos clave) | 80,7 % | 81,9 % | No disponible |
| Longitud de respuesta | 27 % menos palabras | Referencia | No disponible |
| BFCL v3 "simple" (tool calling) | 90,0 % | 93,8 % | No disponible |
| BFCL v3 "irrelevance" | 88,8 % | 84,2 % | No disponible |
| Recall-250 (LM Studio, Q5_K_M) | 214/250 | No disponible | No disponible |
| Recall-250 (LM Studio, Q4_K_M) | 211/250 | No disponible | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 8 GB de VRAM o memoria unificada para Q5_K_M (6,47 GB de fichero); Q4_K_M (5,63 GB) para equipos con memoria ajustada.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) o Apple Silicon con memoria unificada de 8 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores con Q5_K_M, y en tarjetas de 6–8 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp, LM Studio (requiere runtime reciente de llama.cpp por la arquitectura `qwen35`), Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en dominio Linux | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArRENCE 9B Linux Expert | ~9B | No disponible | 18–43 % menos errores factuales que Qwen3.5-9B (evaluación del autor) | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-9B | ~9B | No disponible | Referencia base; 93,8 % en BFCL v3 "simple" | No disponible en la ficha | Hugging Face |
| Ornith-1.5-9B | ~9B | No disponible | 43–61 % más errores factuales que ArRENCE (evaluación del autor) | No disponible en la ficha | No disponible en la ficha |

## Limitaciones y advertencias

- Solo inglés declarado: no hay soporte multilingüe verificado, lo que limita su uso en entornos en castellano.
- Riesgo de alucinación: aunque el autor reporta menos errores factuales que el modelo base, sigue siendo un modelo de lenguaje y puede generar comandos o configuraciones incorrectas; conviene validar antes de aplicar en producción.
- Evaluaciones sesgadas: todos los benchmarks proceden del propio autor, con jueces automáticos (GLM-5.3-Flash y DeepSeek-V4.1-Flash) y conjuntos de prueba propios; no hay validación independiente.
- Pérdida de rendimiento en tool calling: 90,0 % frente al 93,8 % del modelo base en BFCL v3 "simple".
- Contexto no especificado: la longitud de contexto no se detalla en la model card; depende de la del modelo base.
- Requiere runtime actualizado de llama.cpp por la arquitectura `qwen35`; versiones antiguas pueden fallar al cargar.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones adicionales no detalladas en la ficha.
- Modo de razonamiento desactivado por defecto: puede reducir el rendimiento en tareas que se beneficien de cadenas de razonamiento largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArRENCEAI/9b_Linux_Expert
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Sitio de ArRENCE AI: https://arrenceai.com
- Webb Local AI: https://webblocalai.com
- Contacto comercial: https://webblocalai.com/#contact
- X (Twitter): https://x.com/ArRENCEAI
- Facebook: https://www.facebook.com/arrenceai
- YouTube: https://www.youtube.com/@ArRENCEAI
- LM Studio: https://lmstudio.ai
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Berkeley Function Calling Leaderboard (BFCL v3): https://gorilla.cs.berkeley.edu/leaderboard.html
