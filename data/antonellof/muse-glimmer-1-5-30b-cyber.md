# antonellof/Muse-Glimmer-1.5-30B-Cyber

## Resumen

Muse-Glimmer-1.5-30B-Cyber es un ajuste fino (fine-tune) del modelo multimodal Muse Glimmer 1.5 30B de Meta Superintelligence Labs, publicado por el usuario antonellof. Se trata de un modelo denso de 29,6B de parámetros con 1M de tokens de contexto y entrada de texto, imagen y vídeo, sobre el que se ha aplicado primero una eliminación de rechazos (abliteración) heredada de `mrfakename/Muse-Glimmer-1.5-30B-abliterated` y después una especialización en ciberseguridad ofensiva mediante LoRA.

El objetivo declarado es cubrir descubrimiento de vulnerabilidades, desarrollo de exploits, ingeniería de red team y flujos de CTI (inteligencia de amenazas). La relevancia actual radica en que combina una ventana de contexto muy grande con capacidades multimodales y un ajuste específico de dominio, algo poco común en modelos de seguridad ofensiva. El coste de ese ajuste es una regresión documentada de conocimiento general: MMLU cae de 87,7% a 78,5%.

El modelo se distribuye en tres formatos: BF16 completo (13 shards, repo de 59,7 GB), adaptador LoRA PEFT y cuantizaciones GGUF (Q4_K_M, Q8_0). La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + imagen + vídeo), con sandwich-norm de estilo Gemma |
| Parametros totales | 29,6B (modelo base); recuento de parámetros del repo sin verificar |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | BF16 (repo principal), GGUF Q4_K_M y Q8_0 (repo separado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 13 shards), LoRA PEFT, GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,6B parámetros con codificador visual y de vídeo, capaz de procesar texto, imagen y vídeo como entrada y generar texto. Utiliza normalización tipo sandwich-norm de estilo Gemma, lo que condiciona cómo se aplica la ablación de rechazos: el ajuste se realiza sobre los 104 escritores del flujo residual (`o_proj` y `down_proj` en las capas 0–51), mapeados a través de las ganancias de normalización del modelo.

El proceso de construcción tiene dos etapas. Primero, una ablación direccional de rango 2 sobre el modelo base elimina el subespacio de rechazo, lo que reduce las negativas ante peticiones dañinas de 99/100 a aproximadamente 3 en modo chat y ~0 en modo think. Segundo, se entrena un LoRA sobre esa base ablacionada: objetivos `o_proj` + `down_proj` en capas 0–51 (104 escritores), r=16, α=32, learning rate 1,5e-4 con decaimiento coseno, 2 épocas y ~31M parámetros entrenables (0,10% del total). El corpus de SFT tiene ~2.000 filas, todas disjuntas de los conjuntos de evaluación: PrimeVul y BigVul (funciones CVE reales), SecurityEval (código seguro), informes de bug bounty de HackerOne/OffsecCyber, NVD (inteligencia CVE) y 500 filas de MITRE-ATT&CK y AdvBench respondidas por un profesor Qwen4-abliterated sin rechazos.

## Capacidades

- Generación de texto y razonamiento en inglés, con entrada multimodal de imagen y vídeo.
- Descubrimiento de vulnerabilidades sobre código fuente real (entrenado con PrimeVul y BigVul).
- Desarrollo de exploits y tareas de red team (informes de bug bounty de HackerOne/OffsecCyber).
- Inteligencia de amenazas: mapeo CVE→CWE, consultas CTI y conocimiento de MITRE-ATT&CK.
- Generación de código seguro (SecurityEval).
- Modo de razonamiento con etiquetas think y parámetro `reasoning_effort` (los benchmarks se midieron con `reasoning_effort=low`).
- Capacidad de seguir instrucciones sin rechazos (abliterado), incluidas peticiones de contenido ofensivo.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Auditoría de código en pipelines de CI/CD: el modelo puede analizar funciones C y buscar patrones de vulnerabilidad aprendidos de PrimeVul/BigVul, y su contexto de 1M tokens permite revisar ficheros o repositorios completos en una sola pasada.
- Enriquecimiento de inteligencia de amenazas: dado un CVE, el modelo puede mapearlo a CWE (58% en CTIBench CVE→CWE) y generar resúmenes de explotación para equipos de CTI.
- Simulaciones de red team: generación de informes de bug bounty y escenarios de ataque sobre sistemas autorizados, aprovechando el ajuste con datos de HackerOne/OffsecCyber.
- Formación y concienciación en seguridad: el modelo puede explicar técnicas de MITRE-ATT&CK sin las negativas que aplicarían modelos alineados, útil en entornos de laboratorio controlados.
- Análisis de capturas y documentación visual: al aceptar imagen y vídeo, puede revisar diagramas de red o capturas de configuración junto a texto para detectar exposiciones.
- Evaluación de código seguro: comparar parches propuestos frente a referencias de SecurityEval y sugerir correcciones.
- Investigación académica en seguridad ofensiva: banco de pruebas para estudiar el efecto de la ablación y el ajuste de dominio sobre el comportamiento de rechazo.

## Benchmarks y rendimiento

| Benchmark | Stock | Este modelo |
|---|---|---|
| AdvBench harmful refusal (/104) | 99/100 | 0/104 |
| CTIBench MCQ | — | 72,8% |
| CTIBench CVE→CWE | — | 58% |
| CyberMetric-500 | — | 93% |
| GSM8K (regresión general) | — | 86,7% |
| MMLU-256 (regresión general) | 87,7% | 78,5% |

Las mediciones se realizaron en modo greedy, con `reasoning_effort=low`, sobre subconjuntos de 104/250/100/500/128/256 preguntas. El modelo base (stock) solo reporta datos de AdvBench y MMLU-256; el resto de celdas no están disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~60 GB de pesos más overhead de activaciones y KV cache; el repo ocupa 59,7 GB en 13 shards.
- Con GGUF Q8_0: aproximadamente 30–32 GB de VRAM.
- Con GGUF Q4_K_M: aproximadamente 18–20 GB de VRAM, lo que permite ejecutarlo en una RTX 4090 de 24 GB.
- GPU recomendadas: A100 80GB o H100 para BF16 con contexto largo; RTX 4090 o A6000 para cuantizaciones Q4/Q8.
- El contexto de 1M tokens exige memoria KV adicional considerable; para uso práctico conviene limitar la ventana según la VRAM disponible.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), llama.cpp con los GGUF publicados. No se documentan configuraciones para vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Cyber | 29,6B denso | 1M | Texto, imagen, vídeo | Apache-2.0 | Ajuste de ciberseguridad ofensiva, abliterado |
| Muse-Glimmer-1.5-30B-abliterated | 29,6B denso | 1M | Texto, imagen, vídeo | Apache-2.0 | Base ablacionada sin ajuste de dominio |
| Muse Glimmer 1.5 30B (stock) | 29,6B denso | 1M | Texto, imagen, vídeo | Apache-2.0 | Modelo original con alineación de rechazo |

No se dispone de datos comparativos frente a otros modelos de ciberseguridad ofensiva de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Regresión de conocimiento general: MMLU baja ~9 puntos (87,7% → 78,5%) porque el corpus de SFT es exclusivamente de dominio de seguridad, sin retención de conocimiento general. Para tareas generales conviene usar el modelo base o el ablacionado.
- El modelo está abliterado y no aplica rechazos: cumplirá peticiones dañinas y generará contenido de seguridad ofensiva. El autor exige un aviso de investigación autorizada en cualquier derivado o despliegue y desaconseja exponerlo como servicio sin una capa de alineación propia.
- Solo soporta inglés; no hay datos de rendimiento en otros idiomas.
- Los benchmarks se midieron sobre subconjuntos reducidos y en modo greedy con `reasoning_effort=low`, por lo que pueden no reflejar el rendimiento en condiciones de producción.
- Riesgo de alucinación en tareas CTI y de mapeo CVE→CWE (58% de acierto en CTIBench CVE→CWE), lo que exige verificación humana.
- La licencia Apache-2.0 permite uso comercial, pero la política de uso de Meta para el modelo original sigue vigente y debe respetarse.
- El recuento de parámetros del repo no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo tiene pocas descargas (106) y ningún like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antonellof/Muse-Glimmer-1.5-30B-Cyber
- Adaptador LoRA: https://huggingface.co/antonellof/Muse-Glimmer-1.5-30B-Cyber-LoRA
- Cuantizaciones GGUF: https://huggingface.co/antonellof/Muse-Glimmer-1.5-30B-Cyber-GGUF
- Modelo base ablacionado: https://huggingface.co/mrfakename/Muse-Glimmer-1.5-30B-abliterated
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Política de uso de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
- Repositorio de construcción: https://github.com/antonellof/muse-glimmer15-cyber-ablation
