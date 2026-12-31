# ArvorAI/Advia-Bacharel-MLX-4bit

## Resumen

Advia Bacharel MLX 4-bit es una distribución cuantizada en formato MLX de 4 bits del modelo legal Advia Bacharel (v15.5), desarrollado por Arvor Intelligence (ArvorCo) y publicado en Hugging Face bajo el identificador `ArvorAI/Advia-Bacharel-MLX-4bit`. Está especializada en derecho brasileño (direito brasileiro) y se deriva del modelo base instructivo `google/gemma-4-E2B-it`, lo que la vincula a la familia Gemma 4 de Google. Su propósito es ofrecer un asistente legal en portugués, inglés y español ejecutable de forma local en equipos Apple Silicon.

El valor diferencial de esta versión concreta está en el empaquetado: los pesos se distribuyen en safetensors cuantizados a 4 bits para MLX, con un tamaño de repositorio de 2,6 GB y una media declarada de 4,501 bits por peso (2,64 GB). Eso permite ejecutar tareas de dominio legal con `mlx-lm` en Macs con Apple Silicon sin depender de servicios en la nube y manteniendo el cumplimiento de privacidad sobre expedientes y consultas jurídicas.

La relevancia actual está en la combinación de dominio especializado (corte de conocimiento de dominio de Advia v15.5 declarado en diciembre de 2026), licencia Apache 2.0, y compatibilidad directa con `mlx-lm` mediante un único comando de generación. La model card reporta resultados de benchmarks propios del modelo padre (Blind 2026: 56,29% Direct y 50,94% en modo `--thinking`, CyberSec: 75,00%, Coding Docker: 100% en modo Direct), y afirma que el modelo aprueba exámenes de la OAB 2026 en formato `2/2` con alrededor de 2,5 GB de peso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de la familia Gemma 4 (modelo base `google/gemma-4-E2B-it`; detalles internos de capas y atención no disponibles en la información proporcionada) |
| Parámetros totales | No disponible: el fabricante indica que el recuento de parámetros sin verificar; no se deben inferir tamaños de pesos ni VRAM a partir de él |
| Parámetros activos | No disponible (no se indica si el modelo base es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit (MLX 4-bit, media declarada de 4,501 bits por peso; 2,64 GB) |
| Idiomas soportados | pt (portugués), en (inglés), es (español) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantización MLX) |

## Arquitectura y entrenamiento

Advia Bacharel MLX 4-bit es una versión cuantizada y especializada del modelo `google/gemma-4-E2B-it`, integrada en la línea de modelos legales Advia de Arvor Intelligence (versión de dominio v15.5). La cuantización a 4 bits se realiza en formato MLX y se distribuye en safetensors, con un tamaño de repositorio de 2,6 GB y una media documentada de 4,501 bits por peso. La model card no proporciona detalles sobre número de capas, mecanismos de atención, composición del dataset de entrenamiento, número de tokens vistos ni técnicas de alineación como RLHF o DPO.

La model card sí documenta el corte de conocimiento de dominio de Advia v15.5 en diciembre de 2026, así como una capacidades descritas de «modo `--thinking`», lo que implica un modo de razonamiento extendido activable mediante una bandera del CLI de `mlx-lm`. Se trata de una especialización legal orientada a derecho brasileño (CPC/2015, tutela de urgência, OAB, etc.), con una referencia en la model card a capacitación teórica de bacharel en derecho. No se han publicado detalles sobre innovaciones técnicas adicionales distintas de la cuantización MLX y del modo de razonamiento extendido.

## Capacidades

- Generación de texto y conversación en dominio legal brasileño (portugués), con soporte adicional para inglés y español.
- Respuestas jurídicas razonadas: la model card declara resultados en el benchmark Blind 2026 (56,29% Direct, 50,94% con modo `--thinking`).
- Modo de razonamiento extendido activable con `--thinking`, documentado para el modelo padre Advia v15.5.
- Capacidades afines declaradas por el autor: evaluación en CyberSec (75,00%) y generación de configuración Docker (100% en modo Direct), aunque son resultados de benchmark del modelo padre y no hay descripción técnica de esos módulos.
- Conocimiento de dominio con corte declarado en diciembre de 2026.
- Ejecución local en Apple Silicon mediante MLX y `mlx-lm`.
- Soporte de tool calling, function calling, agentes y planificación multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o multimodalidad: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia legal interna para despachos brasileños: el modelo puede generar respuestas orientativas sobre requisitos procesales (por ejemplo, tutela de urgência en el CPC/2015) ejecutándose localmente en Macs con Apple Silicon, lo que evita enviar documentos confidenciales a APIs externas.
- Tutorización en educación jurídica (bacharel): uso como asistente de estudio de alumnos y egresados con respuestas explicativas y razonamiento guiado activado por `--thinking`, en un entorno controlado y con coste cero de API.
- Búsqueda y resumen de documentación regulatoria en portugués: integración en pipelines internos de abogados para resumir expedientes, petitorios o normativa, aprovechando la especialización brasileña y el corte de conocimiento declarado.
- Generación y revisión de borradores contractuales en portugués, inglés y español: el soporte trilingüe permite redactar borradores legales y traducirlos entre esos idiomas en el mismo modelo.
- Análisis de accesos y requisitos técnicos en contextos con compliance: la model card reporta un 75,00% en CyberSec y 100% en Coding Docker (modo Direct), lo que la hace adecuada para asistencia preliminar en documentación técnica y revisión de configuraciones.
- Pruebas locales y prototipos offline en desarrollo de aplicaciones jurídicas: gracias a `mlx-lm` y a un único comando de generación, se puede iterar sobre prompts legales en un portátil Apple Silicon sin infraestructura de servidor.
- Evaluación de calidad de respuestas legales con el propio benchmark Blind 2026: el autor declara un protocolo de validación con exámenes OAB 2026 (2/2 aprobados), útil para comparaciones internas de prompts en un mismo despacho.
- Despliegue en entornos con restricciones de privacidad: al ser Apache 2.0 y ejecutarse en local, encaja en flujos que no permiten enviar datos de clientes a terceros.

## Benchmarks y rendimiento

Los resultados siguientes proceden de la model card y corresponden al modelo padre `ArvorAI/Advia-Bacharel` (v15.5), no a esta cuantización MLX concreta:

| Benchmark | Resultado declarado | Contexto |
|---|---|---|
| Blind 2026 | 56,29% Direct / 50,94% `--thinking` | Benchmark propio del autor |
| OAB 2026 | 2/2 aprobados | En ~2,5 GB de modelo |
| CyberSec | 75,00% | Benchmark propio |
| Coding Docker | 100% (Direct) | Benchmark propio |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para esta versión MLX.

## Requisitos de hardware

- Entorno objetivo: Apple Silicon (macOS), por ser un modelo empaquetado en formato MLX.
- Tamaño de pesos: 2,64 GB (media de 4,501 bits por peso), lo que en principio cabe en Macs con 8 GB de memoria unificada, aunque no hay cifras oficiales de memoria mínima publicadas.
- VRAM estimada: no disponible; el fabricante advierte explícitamente de que no se infiera tamaño de pesos ni VRAM del recuento de parámetros sin verificar.
- GPU recomendadas: no disponibles; la model card solo especifica Apple Silicon.
- Cabida en GPU consumer (NVIDIA/AMD): no disponible; el formato es MLX y no se mencionan versiones GGUF para esta release concreta (la model card redirige al modelo padre para GGUF).
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate --model ArvorAI/Advia-Bacharel-MLX-4bit`), con instalación mediante `pip install -U mlx-lm`. No se documentan vLLM, TGI ni llama.cpp para esta versión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Advia Bacharel MLX 4-bit (este) | No disponible (recuento sin verificar) | No disponible | Blind 2026 56,29% Direct / 50,94% `--thinking` (según el modelo padre) | Apache 2.0 | Hugging Face (ArvorAI) |
| Advia Bacharel (versión padre) | No disponible | No disponible | Mismo benchmark; incluye GGUF Q4_K_M y Q8_0 | Apache 2.0 | Hugging Face (ArvorAI) |
| google/gemma-4-E2B-it (base) | No disponible | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face (Google) |

No se dispone en la información proporcionada de otros modelos legales brasileños comparables con los que contrastar parámetros, contexto o benchmarks.

## Limitaciones y advertencias

- Aviso legal explícito: la propia model card indica que es una herramienta de apoyo técnico y educacional que no sustituye a un abogado inscrito en la OAB ni la orientación médica profesional.
- Especialización muy centrada en derecho brasileño: aunque soporta pt/en/es, la utilidad para jurisdicciones distintas de Brasil no está documentada.
- Corte de conocimiento declarado en diciembre de 2026: cualquier norma o reforma posterior no está cubierta.
- Riesgo de alucinación en citas legales (artículos, sentencias, plazos) no cuantificado; no se han publicado tasas de alucinación.
- No se han publicado parámetros totales, longitud de contexto ni datos de entrenamiento, lo que dificulta estimar límites operativos.
- El recuento de parámetros está marcado como «sin verificar» por el fabricante: no se deben derivar de él cifras de VRAM ni tamaños esperados.
- Es una cuantización de 4 bits: la degradación respecto al modelo base no está medida para esta release MLX.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad profesional y la verificación humana de las respuestas legales recaen en el usuario.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha: no hay evidencia pública comunidad de uso ni validación externa independiente.
- Despliegue restringido a Apple Silicon por el formato MLX; no se documentan pesos GGUF para esta release concreta.

## Enlaces

- Hugging Face: https://huggingface.co/ArvorAI/Advia-Bacharel-MLX-4bit
- Modelo padre Advia Bacharel (incluye GGUF Q4_K_M / Q8_0): https://huggingface.co/ArvorAI/Advia-Bacharel
- Modelo base: google/gemma-4-E2B-it (referencia en los metadatos del repositorio)
- Paper, blog, repositorio de código o demo adicionales: no disponibles en la información proporcionada
