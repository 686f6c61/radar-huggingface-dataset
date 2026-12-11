# mrtcmn/grasco-bilge-9b-mlx-4bit

## Resumen

grasco-bilge-9b-mlx-4bit es una cuantización a 4 bits del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el centro de investigación tecnológica dependiente del estado turco). El modelo original es un transformer de aproximadamente 9.031 millones de parámetros orientado a la continuación de texto en turco e inglés, sin ajuste de instrucciones. Esta variante concreta la publica el usuario mrtcmn, que ha aplicado cuantización afín de 4 bits con la librería MLX (tamaño de grupo 64) sobre los pesos originales, sin modificar nada más.

El interés de esta ficha radica en que permite ejecutar un modelo de 9B en hardware Apple Silicon con un consumo de almacenamiento reducido (5,1 GB en el repositorio) gracias al formato MLX, lo que lo hace accesible para prototipado local en Mac. Al ser un modelo base y no instruct, su utilidad principal es la experimentación con generación de texto, fine-tuning posterior o evaluación de la calidad del modelo turco de BİLGEM en un entorno de bajo coste.

Es importante subrayar que no se trata de un lanzamiento oficial de TÜBİTAK BİLGEM y que la licencia bilge-community-1.0 impone condiciones específicas de uso que conviene revisar antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, según tag del repo) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín, group size 64 (MLX); el modelo base admite otras cuantizaciones no especificadas |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors en formato MLX (4-bit) |

## Arquitectura y entrenamiento

El modelo base Bilge-9B-base es un transformer decoder-only de 9.031 millones de parámetros. El tag `qwen3` del repositorio sugiere que la arquitectura sigue el diseño de la familia Qwen3, aunque la model card no detalla la configuración interna (número de capas, dimensión oculta, cabezas de atención ni tipo de atención). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; la model card solo indica que es un modelo base que continúa texto y no sigue instrucciones.

La única modificación documentada respecto al original es la cuantización: los pesos se han convertido a 4 bits con cuantización afín y tamaño de grupo 64 mediante MLX. Esta técnica reduce el peso del modelo a unos 5,1 GB y permite inferencia en memoria unificada de Apple Silicon, a cambio de una pérdida de precisión que no se ha cuantificado en la información disponible. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación y continuación de texto en turco e inglés; al ser un modelo base, no responde a instrucciones de chat.
- Razonamiento y conocimiento general derivados del entrenamiento del modelo base (sin datos de benchmarks publicados).
- Capacidad potencial de generación de código y matemáticas, no verificada en la información disponible.
- Soporte de tool calling: no disponible (no es un modelo instruct).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a turco e inglés según la model card.
- Sin modo thinking, visión ni audio documentados.

## Casos de uso

- Prototipado local en Mac: ejecutar el modelo con `mlx-lm` en un equipo Apple Silicon para experimentar con generación de texto en turco sin depender de la nube, gracias a los 5,1 GB de pesos cuantizados.
- Evaluación de la calidad del modelo turco de BİLGEM: comparar la perplejidad o la fluidez de Bilge-9B frente a otros modelos turcos antes de invertir en la versión completa en fp16.
- Base para fine-tuning: partir de esta cuantización o del modelo base original para ajustar tareas específicas (clasificación, resumen, extracción) en dominios turcos como legal, sanitario o administrativo.
- Generación de texto asistida en pipelines de investigación: usar la continuación de texto para completar borradores, descripciones o documentación técnica en turco dentro de entornos controlados.
- Docencia y experimentación académica: estudiar el efecto de la cuantización 4-bit MLX sobre la calidad de un modelo de 9B en un aula o laboratorio con hardware limitado.
- Pruebas de integración con MLX: validar flujos de trabajo de `mlx-lm` (carga, generación, cuantización) antes de desplegar modelos mayores en infraestructura Apple.
- Generación de datos sintéticos en turco: producir corpus de continuación de texto para entrenar o aumentar datasets de modelos más pequeños, asumiendo la necesidad de filtrado posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: al ser MLX, usa memoria unificada; los pesos ocupan unos 5,1 GB, por lo que se necesita al menos 8 GB de memoria unificada para cargar el modelo con margen para el contexto.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está pensado para GPU NVIDIA o AMD, ya que el formato es MLX.
- Cabe en consumer GPU: sí, en equipos Apple con 8 GB o más de memoria unificada; no es compatible directamente con CUDA.
- Opciones de despliegue: `mlx-lm` (librería indicada en la model card), con el comando `mlx_lm.generate`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| grasco-bilge-9b-mlx-4bit | 9,03B | no disponible | bilge-community-1.0 | Hugging Face (MLX 4-bit) | Cuantización no oficial de Bilge-9B-base |
| BILGEM-AI/Bilge-9B-base | 9,03B | no disponible | bilge-community-1.0 | Hugging Face (oficial) | Modelo original en precisión completa |
| Qwen3-8B (referencia de arquitectura) | ~8B | no disponible en esta ficha | Apache 2.0 (según familia Qwen3) | Hugging Face | Alternativa multilingüe con versiones instruct; no verificada contra Bilge |
| Modelos turcos de 7-9B (p. ej. Trendyol, Cohere Turkish) | variable | variable | variable | Hugging Face | No se dispone de datos comparativos verificados en la información proporcionada |

La comparativa con alternativas turcas concretas no puede completarse con rigor porque no se han proporcionado benchmarks ni especificaciones de esos modelos en la información disponible.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones de chat ni formato conversacional; usarlo como asistente requiere fine-tuning o prompts de continuación muy cuidados.
- La cuantización 4-bit introduce pérdida de precisión no cuantificada; puede degradar la coherencia en comparación con el modelo original en fp16.
- Riesgo de alucinación inherente a los modelos de lenguaje; sin benchmarks ni evaluación humana publicada, no se puede estimar su fiabilidad.
- Sesgos desconocidos: no se documenta la composición del dataset de entrenamiento ni los procesos de alineación, por lo que pueden aparecer sesgos culturales, políticos o de género.
- Cobertura lingüística limitada a turco e inglés; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Licencia bilge-community-1.0: es una licencia "other" con condiciones específicas; hay que revisar el archivo LICENSE antes de cualquier uso comercial o redistribución.
- No es un lanzamiento oficial de TÜBİTAK BİLGEM y no está respaldado por la institución; la autoría de la cuantización corresponde a mrtcmn.
- Formato MLX: no es directamente portable a ecosistemas CUDA ni a llama.cpp sin conversión adicional.
- Sin métricas de latencia ni throughput publicadas; el rendimiento real dependerá del chip Apple y de la longitud de contexto utilizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mrtcmn/grasco-bilge-9b-mlx-4bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
