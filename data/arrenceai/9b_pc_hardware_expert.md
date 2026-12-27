# ArRENCEAI/9b_PC_Hardware_Expert

## Resumen

ArRENCE 9B PC Hardware Expert es un ajuste fino (fine-tune) especializado del modelo Qwen3.5-9B, desarrollado por ArRENCE AI. Su objetivo es asistir en diagnóstico y reparación de hardware físico de PC y portátiles: fuentes de alimentación y entrega de potencia ATX, placas base/POST/BIOS, entrenamiento de memoria DDR4/DDR5 y AM5, refrigeración y térmicas de CPU/GPU, diagnóstico SMART de SSD NVMe/SATA y HDD, GPUs y líneas PCIe, USB-C PD/Thunderbolt y gestión de carga, pantallas y derrames de líquidos en portátiles.

El modelo está orientado a triaje de banco paso a paso: ante síntomas vagos, formula primero una o dos comprobaciones discriminantes de alta señal en lugar de volcar una lista exhaustiva de 12 puntos. Mantiene capacidad de tool calling (BFCL v3: 93,5%, sin degradación respecto a la base según el autor) y se distribuye en formato GGUF para ejecución 100% local con LM Studio, llama.cpp u Ollama.

Con 8.953.803.264 parámetros (aproximadamente 9B) y una licencia Apache-2.0, es relevante para desarrolladores que necesitan un asistente técnico offline de diagnóstico de hardware sin dependencia de la nube, y como caso de estudio de especialización vertical sobre Qwen3.5-9B con benchmarks de recuperación de conocimiento técnico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ajuste fino de Qwen3.5-9B; detalles de la base no disponibles en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 (aprox. 9B) |
| Parametros activos | No aplica (no es MoE) / no disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3.5-9B) |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M (mencionados en la model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria gguf; compatible con llama.cpp, LM Studio, Ollama) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3.5-9B (`base_model_relation: finetune`), por lo que hereda la arquitectura y el coste de inferencia de la base: aproximadamente 9B parámetros en precisión completa, con las optimizaciones de Qwen3.5-9B para ejecución local y contexto largo. No se especifica en la información disponible el número de tokens de entrenamiento del ajuste, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

Se indica que el ajuste se realizó sobre flujos de diagnóstico multimando (multi-turn) para hardware, con énfasis en: (1) triaje interactivo de banco, (2) seguridad de trabajo en banco (protocolos de manipulación de fuentes y componentes), y (3) recuperación exacta de especificaciones técnicas. La model card reporta la evaluación en Hardware-Recall-500 (N = 500, sin opciones de elección múltiple), con una mejora global de +14,0 pp sobre la base (65,6% vs 51,6%, p = 7,47 × 10⁻⁹). También se reporta la ausencia de loops infinitos (0/100) y una retención del 93,5% en BFCL v3 para tool calling.

## Capacidades

- Generación de texto técnico especializado en hardware de PC y portátiles: diagnóstico de fuentes y potencia ATX, placas base y POST/BIOS/UEFI, memorias DDR4/DDR5/AM5, refrigeración, almacenamiento, GPU y periféricos.
- Triaje interactivo paso a paso con preguntas discriminantes ante síntomas vagos ("el equipo enciende, giran los ventiladores, el monitor no da señal").
- Recall de especificaciones técnicas exactas en las categorías de hardware evaluadas.
- Soporte de tool calling / function calling (BFCL v3: 93,5% según el autor).
- Razonamiento multi-paso y flujos de diagnóstico multimando.
- Seguridad de banco: procedimientos de manipulación de componentes con corriente y protección de hardware.
- Capacidad de ejecución 100% local/offline mediante GGUF en LM Studio, llama.cpp y Ollama.
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Triaje remoto de averías para soporte técnico: el modelo guía al usuario por comprobaciones secuenciales (verificar alimentación, cables, señal de vídeo, códigos Q-LED) antes de dictaminar, lo que reduce diagnósticos erróneos en primera ronda.
- Centro de reparación (bench técnico): asistentes de referencia offline para consultar compatibilidades de DDR5/AM5, requisitos de alimentación de GPU o especificaciones de conectores ATX.
- Diagnóstico de derrames de líquidos en portátiles: protocolo de actuación inmediato (corte de alimentación, desmontaje, inspección de corrosión) guiado paso a paso.
- Aplicación de escritorio para particulares o técnicos locales: integración en LM Studio u Ollama para asistir en reparaciones sin conexión a internet.
- Automatización de tickets de soporte: el modelo puede procesar descripciones de fallos y proponer pasos de diagnóstico o clasificar la categoría del problema mediante tool calling.
- Formación técnica: uso como asistente didáctico para aprender a diagnosticar fuentes, memoria y problemas de POST mediante preguntas y feedback.
- Generación de procedimientos y checklists de banco: redacción de guías de mantenimiento y protocolos de seguridad a partir de descripciones de equipos y síntomas.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluación Hardware-Recall-500, N = 500, respuestas sin opciones de elección múltiple):

| Categoria | ArRENCE 9B PC Hardware Expert | Qwen3.5-9B base | Diferencia |
|---|---|---|---|
| Global (Hardware-Recall-500) | 65,6% (328/500) | 51,6% (258/500) | +14,0 pp |
| PSUs y entrega de potencia | 66,7% | 34,9% | +31,7 pp |
| RAM, DDR4/DDR5 y AM5 | 71,0% | 51,6% | +19,4 pp |
| Portatiles: alimentacion, pantallas y derrames | 71,0% | 54,8% | +16,1 pp |
| Placas base, POST y BIOS/UEFI | 67,7% | 53,2% | +14,5 pp |
| GPUs y hardware de video | 66,1% | 53,2% | +12,9 pp |
| Termicas de CPU/GPU y refrigeracion | 68,3% | 57,1% | +11,1 pp |
| Almacenamiento (SSD, NVMe y HDD) | 52,4% | 49,2% | +3,2 pp |
| USB, PCIe, pantalla y perifericos | 61,9% | 58,7% | +3,2 pp |

Otras métricas reportadas: BFCL v3 tool calling 93,5% (sin pérdida respecto a la base según el autor) y 0/100 loops infinitos. Los tests de significación reportados por el autor incluyen p = 7,47 × 10⁻⁹ (global), p = 3,59 × 10⁻⁵ (PSUs), p = 0,0118 (RAM) y p = 0,0309 (portátiles). No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Para un modelo de ~9B, las cuantizaciones GGUF Q4_K_M y Q5_K_M son las distribuidas; el tamaño total del repositorio es de 12,1 GB, que incluye ambas cuantizaciones.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño de modelo (~9B), cabría esperar ejecución en GPU de consumo de gama alta con cuantización Q4_K_M/Q5_K_M, pero no hay datos de VRAM por cuantización publicados.
- Cabe en GPU de consumo: no confirmado en la información proporcionada; depende del tamaño exacto de cada archivo GGUF (no publicado por cuantización).
- Opciones de despliegue: LM Studio, llama.cpp, Ollama (mencionados explícitamente en la model card); endpoints compatibles (`endpoints_compatible` en los tags).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArRENCE 9B PC Hardware Expert | ~8,95B | No disponible | 65,6% Hardware-Recall-500; 93,5% BFCL v3 | Apache-2.0 | GGUF en Hugging Face |
| Qwen3.5-9B (base) | ~9B | No disponible | 51,6% Hardware-Recall-500 | No disponible en la informacion proporcionada | Hugging Face (Qwen/Qwen3.5-9B) |
| ArRENCE 9B Linux Expert | ~9B (no confirmado) | No disponible | No disponible en la informacion proporcionada | Apache-2.0 (segun su model card) | GGUF en Hugging Face (ArRENCEAI/9b_Linux_Expert) |
| ArRENCE 9B Chemistry Expert | ~9B (no confirmado) | No disponible | No disponible en la informacion proporcionada | Apache-2.0 (segun su model card) | GGUF en Hugging Face (ArRENCEAI/9b_Chemistry_Expert) |

La comparativa directa más relevante es con su modelo base Qwen3.5-9B, sobre el que el autor reporta mejoras consistentes en las ocho categorías de hardware evaluadas. Los otros lanzamientos de ArRENCE AI comparten licencia y familia (Qwen3.5-9B) pero cubren dominios distintos (Linux y química). No se dispone de datos de benchmarks de estos modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo de lenguaje generativo de ~9B, puede producir especificaciones incorrectas de componentes o procedimientos, especialmente fuera de las ocho categorías evaluadas.
- Limitación de idioma: el modelo soporta únicamente inglés (`language: en`), lo que limita su uso en otros idiomas sin evaluación adicional.
- Longitud de contexto: no especificada para el fine-tune; se hereda de Qwen3.5-9B, pero no se confirma en la información disponible.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial; no obstante, se desconoce si existen términos adicionales derivados del modelo base Qwen3.5-9B (su licencia no aparece en la información proporcionada).
- Caveat de producción: los benchmarks reportados (Hardware-Recall-500) han sido publicados por el propio autor y no han sido verificados de forma independiente en la información disponible.
- Seguridad de banco: la model card menciona protocolos de seguridad estrictos, pero no se transcribe su contenido en la información disponible; en aplicaciones reales debe verificar procedimientos de seguridad eléctrica con personal cualificado.
- Advertencia sobre el modelo: el modelo está orientado a diagnóstico de hardware; no debe utilizarse como único criterio en sistemas críticos sin revisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/ArRENCEAI/9b_PC_Hardware_Expert
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- ArRENCE 9B Linux Expert: https://huggingface.co/ArRENCEAI/9b_Linux_Expert
- ArRENCE 9B Chemistry Expert: https://huggingface.co/ArRENCEAI/9b_Chemistry_Expert
- ArRENCE 9B Cyber Defense Expert: https://huggingface.co/ArRENCEAI/9b_Cyber_Defense_Expert
- Web del autor: https://arrenceai.com
- Web de Webb Local AI: https://webblocalai.com
- Contacto: https://webblocalai.com/#contact
- X: https://x.com/ArRENCEAI
- Facebook: https://www.facebook.com/arrenceai
- YouTube: https://www.youtube.com/@ArRENCEAI
- LM Studio: https://lmstudio.ai
- llama.cpp: https://github.com/ggml-org/llama.cpp
