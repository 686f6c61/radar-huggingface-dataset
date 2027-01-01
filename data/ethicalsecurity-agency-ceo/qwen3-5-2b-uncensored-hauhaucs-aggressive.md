# EthicalSecurity-Agency-ceo/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive

## Resumen

Qwen3.5-2B-Uncensored-HauhauCS-Aggressive es una version "abliterada" (sin rechazos) del modelo Qwen3.5-2B de Qwen, publicada por la cuenta EthicalSecurity-Agency-ceo (repositorio original del autor HauhauCS). El modelo base es un transformer denso de 2B parametros con arquitectura hibrida que combina Gated DeltaNet (atencion lineal) y atencion softmax completa en proporcion 3:1, 24 capas y 262K tokens de contexto nativo ampliable a 1M mediante YaRN. Es nativamente multimodal (texto, imagen y video) gracias a un proyector de vision separado en formato GGUF (`mmproj`).

La modificacion elimina los rechazos del modelo original: el autor afirma 0/465 rechazos y "cero perdida de capacidades", sin haber reentrenado sobre datasets distintos. La relevancia practica esta en disponer de una variante sin filtros de contenido sobre una arquitectura Qwen3.5 muy reciente (publicada segun la model card el 2026-03-02), con soporte para multi-token prediction (MTP), modo de razonamiento (etiquetas think) y un vocabulario de 248K tokens con cobertura declarada de 201 idiomas.

El repositorio pesa 9,3 GB y se distribuye exclusivamente en GGUF (BF16, Q8_0, Q6_K, Q4_K_M), pensado para ejecutarse en llama.cpp, LM Studio, Jan o koboldcpp. No hay datos de benchmarks propios ni descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: Gated DeltaNet (atencion lineal) + atencion softmax completa, ratio 3:1, 24 capas |
| Parametros totales | 1.881.825.088 (metadatos del Hub; aprox. 1,88B, descrito como "2B dense") |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262K nativo; extensible a 1M con YaRN |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (GGUF); proyector de vision en f16 |
| Idiomas soportados | en, zh, multilingual; la model card declara cobertura de 201 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (incluye `mmproj` f16 para vision) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura hibrida: tres capas de Gated DeltaNet (atencion lineal recurrente) por cada capa de atencion softmax completa, sobre un total de 24 capas. Segun la model card, soporta multi-token prediction (MTP) y decodificacion con etiquetas think para modo de razonamiento. El vocabulario es de 248K tokens y el contexto nativo de 262K, ampliable a 1M con RoPE escalado (YaRN).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo original Qwen3.5-2B (no disponible en la informacion proporcionada). Sobre la modificacion concreta, el autor declara que no ha habido "cambios en datasets ni capacidades": el proceso de uncensoring es post-entrenamiento, orientado a eliminar los rechazos sin alterar el comportamiento del modelo base. La variante "Aggressive" aplica una eliminacion de rechazos mas agresiva que otras variantes del autor; la model card advierte de que, aun sin rechazar la peticion, el modelo puede anadir una breve disclaimers al final de la respuesta heredada del entrenamiento del modelo base.

Para la vision, el modelo depende del archivo `mmproj-...-f16.gguf` (638 MB), un codificador de vision que debe cargarse junto al GGUF principal en llama.cpp, LM Studio u otros runtimes compatibles.

## Capacidades

- Generacion de texto, razonamiento y conversacion multi-turno.
- Modo de razonamiento ("thinking mode") con etiquetas think, activado por defecto; modo sin razonamiento disponible.
- Entrada multimodal: texto, imagen y video (requiere `mmproj`).
- Cobertura multilingue amplia: en y zh declarados, 201 idiomas segun la model card.
- Multi-token prediction (MTP) para acelerar la generacion en runtimes que lo soporten.
- Contexto largo de 262K tokens (1M con YaRN), especialmente relevante para documentos extensos y conversaciones de larga duracion.
- Comportamiento sin rechazos (0/465 rechazos declarados por el autor) en la variante Aggressive.
- Tool calling / function calling: no disponible de forma explicita en la informacion proporcionada (probablemente heredado del modelo base Qwen3.5, pero sin confirmar).
- Soporte de agentes y multi-step reasoning: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- **Analisis forense y de seguridad ofensiva en entornos autorizados**: el modelo no rehuye temas sensibles, lo que permite analizar muestras maliciosas, prompts adversariales o documentacion de seguridad durante investigaciones con alcance controlado.
- **Investigacion academica sobre alineacion y seguridad**: disponible como punto de comparacion para medir el efecto de eliminar los rechazos sobre la calidad de respuesta, la toxicidad y la fidelidad.
- **Procesamiento de documentos legales o medicos de gran extension**: el contexto de 262K tokens permite cargar contratos, historiales o informes y hacer preguntas cruzadas sobre ellos sin fragmentar.
- **Analisis multimodal offline en un equipo modesto**: combinando el GGUF Q4_K_M (1,2 GB) y el `mmproj` f16 (638 MB), cabe en GPUs de gama media para tareas de descripcion de imagenes, OCR de apoyo o resumenes de video.
- **Despliegue local en herramientas tipo LM Studio/Jan/koboldcpp**: para prototipado rapido de asistentes sin conexion a la nube, con pesos cuantizados que caben en un portatil.
- **Generacion de contenido creativo sin restricciones editoriales**: guiones, ficcion con temas oscuros o dialogos de personajes conflictivos, donde los filtros del modelo base interrumpen la generacion.
- **Traduccion y asistencia multilingue**: con 201 idiomas declarados y 248K de vocabulario, es util para traducir o redactar en idiomas poco representados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni comparaciones cuantitativas frente al modelo base Qwen3.5-2B; la unica cifra declarada es "0/465 rechazos", sin metodologia detallada.

## Requisitos de hardware

- **VRAM estimada para inferencia** (solo texto, sin `mmproj`):
  - Q4_K_M (1,2 GB de pesos): aproximadamente 2-3 GB de VRAM con contexto moderado; sube bastante con 262K tokens activos por la cache KV.
  - Q6_K (1,5 GB): aproximadamente 2,5-4 GB.
  - Q8_0 (1,9 GB): aproximadamente 3-4,5 GB.
  - BF16 (3,6 GB): aproximadamente 5-7 GB.
  - Con vision activada, sumar el `mmproj` f16 (638 MB) y la cache de embeddings visuales.
  - Con contexto completo de 262K tokens en atencion hibrida, la cache KV es proporcionalmente menos costosa que en un transformer de atencion completa equivalente, pero sigue siendo el factor dominante del consumo.
- **GPU recomendadas**: RTX 3060 12 GB, RTX 4070, RTX 4090 son sobradas para cuantizaciones Q4-Q8; A100 40/80 GB y H100 solo tienen sentido para lotes grandes o contexto completo. No se especifican requisitos minimos por el autor.
- **Cabe en GPU de consumo**: si, en cualquier modelo de 8 GB o mas, incluso en iGPU con suficiente memoria compartida (Q4_K_M + contexto moderado).
- **Opciones de despliegue**: llama.cpp (build reciente obligatorio, la model card avisa de soporte muy reciente para esta arquitectura), LM Studio, Jan, koboldcpp. Para produccion y alto throughput, el autor recomienda vLLM, SGLang o KTransformers.
- **Latencia y throughput estimados**: no disponibles; no hay cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Observaciones |
|---|---|---|---|---|---|
| Qwen3.5-2B-Uncensored-HauhauCS-Aggressive (este) | ~1,88B denso | 262K (1M con YaRN) | Texto, imagen, video | Apache 2.0 | Sin rechazos; solo GGUF; nuevo (2027-01) |
| Qwen3.5-2B (base) | ~1,88B denso | 262K | Texto, imagen, video | Apache 2.0 | Con filtros de contenido; publicado por Qwen |
| Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | no disponible | no disponible | no disponible | Apache 2.0 | Variante mayor del mismo autor |
| Qwen3.5-27B-Uncensored-HauhauCS-Aggressive | no disponible | no disponible | no disponible | Apache 2.0 | Variante mayor del mismo autor |

Datos de rendimiento comparativo (benchmarks): no disponibles. Las variantes mayores del mismo autor estan enlazadas desde la model card, pero sus especificaciones no se han detallado en la informacion proporcionada.

## Limitaciones y advertencias

- **Eliminacion de filtros de seguridad**: el modelo acepta practicamente cualquier peticion. En produccion suponen un riesgo de generacion de contenido ilegal, danino o de doble uso; el despliegue exige politicas de moderacion externas y controles de acceso.
- **Disclaimers residuales**: aun en la variante Aggressive, el modelo puede anadir avisos del tipo "esto no es consejo legal..." al final de la respuesta, heredados del entrenamiento base. No son rechazos, pero hay que filtrarlos si la salida debe ser limpia.
- **Riesgo de alucinacion**: es un modelo de 2B parametros; su fiabilidad en tareas de conocimiento factual, matematicas y razonamiento complejo sera menor que la de modelos de mayor tamano. No hay evaluaciones publicadas para cuantificarlo.
- **Arquitectura muy reciente**: la model card indica que el soporte en llama.cpp aterrizo hace poco; conviene usar builds recientes y validar comportamiento en LM Studio/Jan, donde la integracion puede ser incompleta.
- **Soporte cuantizado exclusivo**: no se publican safetensors ni versiones FP16 sin cuantizar; la BF16 GGUF es el formato de mayor precision disponible. Para vLLM/SGLang/KTransformers, que pueden requerir safetensors, puede ser necesario reconvertir o usar el modelo base.
- **Idiomas**: aunque la model card declara 201 idiomas, el tag del Hub solo explicita `en`, `zh` y `multilingual`; el rendimiento en idiomas distintos del ingles y el chino no esta verificado. El espanol no aparece listado explicitamente.
- **Reputacion del repositorio**: 0 descargas y 0 likes, creado el 2027-01-01; la autoria en el Hub es de "EthicalSecurity-Agency-ceo", mientras que la model card enlaza al autor original HauhauCS. Conviene verificar la procedencia antes de usarlo en entornos productivos.
- **Licencia Apache 2.0**: permite uso comercial sin restricciones explicitas de contenido, pero el autor del fine-tune puede anadir terminos propios en el repositorio; no se mencionan en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 27B: https://huggingface.co/HauhauCS/Qwen3.5-27B-Uncensored-HauhauCS-Aggressive
- Variante 9B: https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Perfil del autor HauhauCS: https://huggingface.co/HauhauCS
- Discord del autor: https://discord.gg/SZ5vacTXYf
- Papers, blog posts y demos adicionales: no disponibles en la informacion proporcionada.
