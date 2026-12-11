# ArRENCEAI/9b_Chemistry_Expert

## Resumen

ArRENCE 9B Chemistry Expert es un ajuste fino (fine-tune) del modelo Qwen3.5-9B, desarrollado por ArRENCE AI, orientado específicamente al dominio de la química. Cubre química analítica (espectroscopía, cromatografía, instrumentación), mecanismos y síntesis orgánica, química inorgánica y de coordinación, química física, ciencia de materiales, procedimientos de laboratorio y seguridad química. Se distribuye exclusivamente en formato GGUF para su uso local con llama.cpp, LM Studio u Ollama.

El modelo parte de Qwen3.5-9B, un transformer denso de 8.953.803.264 parámetros (unos 9B), y hereda su ventana de contexto larga, velocidad y huella de memoria. La propuesta de valor del autor se centra en la eficiencia: según su model card, obtiene mejores resultados en ChemBench que el modelo base consumiendo aproximadamente 3,5 veces menos tokens por respuesta, con cero truncamientos en el conjunto evaluado.

Es relevante ahora porque demuestra un patrón de especialización vertical sobre modelos abiertos de menos de 10B parámetros: en lugar de competir en capacidad general, se optimiza un dominio técnico concreto manteniendo la inferencia en hardware de consumo (una única RTX 3060 según las pruebas del autor). La licencia Apache-2.0 facilita su adopción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (arquitectura Qwen3.5, identificador `qwen35`) |
| Parámetros totales | 8.953.803.264 (aproximadamente 9B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (hereda la de Qwen3.5-9B; el autor no la especifica) |
| Tipos de cuantización | GGUF Q4_K_M y Q5_K_M |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio, Ollama) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del transformer denso Qwen3.5-9B, por lo que conserva la arquitectura, el tokenizador y las capacidades del modelo base. La model card no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO; únicamente indica que se empleó un "pipeline repetible" ya usado en el anterior especialista público de la casa (ArRENCE 9B Linux Expert). Tampoco se especifican hiperparámetros de ajuste.

La innovación declarada es de comportamiento más que de arquitectura: la plantilla integrada desactiva el modo de razonamiento (thinking), de modo que el modelo responde directamente sin cadenas de razonamiento extensas. El autor reporta que esto reduce la longitud media de respuesta de 598 a 168 tokens en ChemBench y elimina los truncamientos contra el límite de 1.024 tokens (0 de 115 frente a 31 de 115 del base). Además, el autor afirma haber auditado el conjunto de entrenamiento contra las 1.785 preguntas centrales de ChemBench sin encontrar coincidencias exactas ni solapamientos altos de 8-gramas, como medida anti-contaminación.

## Capacidades

- Generación de texto especializada en química: analítica, orgánica, inorgánica, física, ciencia de materiales, procedimientos de laboratorio y seguridad química.
- Respuestas directas sin modo de razonamiento visible (thinking desactivado en la plantilla integrada).
- Uso de herramientas (tool calling / function calling): conservado respecto al base, con 94,0% en casos "simple" de BFCL v3.
- Capacidad de declinar el uso de herramientas cuando no procede (BFCL "irrelevance": 81,7%).
- Razonamiento multilingüe: limitado, ya que el modelo declara únicamente inglés.
- No se documentan capacidades de visión, audio ni otras modalidades.
- No se documenta explícitamente soporte de agentes multi-paso, aunque la conservación del tool calling lo hace viable.

## Casos de uso

- Asistencia a químicos de laboratorio: consultas sobre procedimientos experimentales, preparación de disoluciones y buenas prácticas, con respuestas concisas que evitan el exceso de razonamiento y reducen el tiempo de lectura.
- Interpretación de técnicas analíticas: apoyo en la explicación de fundamentos de espectroscopía y cromatografía, útil como primera línea de consulta antes de recurrir a literatura primaria.
- Formación y docencia: generación de explicaciones sobre mecanismos orgánicos y química de coordinación en inglés, adecuada para materiales de estudio en entornos educativos.
- Consulta de seguridad química: resolución de dudas sobre incompatibilidades, riesgos y manipulación de reactivos, como apoyo documental (nunca como sustituto de las fichas de seguridad oficiales).
- Despliegue local con privacidad: al ejecutarse íntegramente en el equipo del usuario, es apto para entornos donde las consultas no pueden salir de la máquina (propiedad intelectual, datos de I+D).
- Integración en asistentes con herramientas: gracias al tool calling conservado, puede conectarse a calculadoras, bases de datos de compuestos o APIs internas en pipelines de laboratorio.
- Filtrado y clasificación de consultas técnicas: uso en inglés para enrutar preguntas químicas hacia el recurso adecuado dentro de un sistema mayor.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card. ChemBench (`human_wo_tool`, 115 preguntas, sin herramientas, thinking desactivado):

| Benchmark | ArRENCE 9B Chemistry Expert | Qwen3.5-9B (base) | Diferencia |
|---|---|---|---|
| ChemBench exact match | 69,6% (80/115) | 64,3% (74/115) | +5,2 pp |
| ChemBench partial credit | 75,9% | 69,8% | +6,1 pp |
| Tokens medios por respuesta | 168 | 598 | -71,8% |
| Truncamientos (límite 1.024 tokens) | 0/115 | 31/115 | — |
| BFCL v3 "simple" | 94,0% (376/400) | 93,5% (374/400) | +0,5 pp |
| BFCL v3 "irrelevance" | 81,7% (196/240) | 84,6% (203/240) | -2,9 pp |

Desglose por subcampo de ChemBench (exact match, diferencias frente al base): Materials Science +29,4 pp, General Chemistry +15,4 pp, Toxicity & Safety +10,0 pp, Physical Chemistry -12,5 pp (sobre 16 preguntas). El autor indica que el tiempo total de evaluación fue de 7,4 minutos en una RTX 3060 frente a 25,2 minutos del modelo base.

## Requisitos de hardware

- VRAM estimada: unos 8 GB de memoria de GPU (o memoria unificada) para la cuantización Q5_K_M (6,47 GB); entre 6 y 8 GB para Q4_K_M (5,63 GB).
- GPU recomendadas: el autor valida con una RTX 3060; cualquier GPU consumer con 8 GB o más de VRAM es suficiente para Q5_K_M.
- Cabe en GPU de consumo: sí, en gamas medias (RTX 3060, 4060 y superiores con 8 GB o más).
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y otras aplicaciones compatibles con GGUF. Requiere un runtime reciente de llama.cpp por la arquitectura `qwen35`; si falla con "unknown architecture", hay que actualizar el runtime.
- Latencia y throughput: el autor reporta 7,4 minutos para 115 respuestas (unas 3,8 segundos por respuesta) en una RTX 3060 con Q5_K_M.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ChemBench (exact) | Licencia | Formato |
|---|---|---|---|---|---|
| ArRENCE 9B Chemistry Expert | ~9B | no disponible | 69,6% | Apache-2.0 | GGUF |
| Qwen3.5-9B (base) | ~9B | no disponible | 64,3% | Apache-2.0 | safetensors, GGUF |
| ArRENCE 9B Linux Expert | ~9B | no disponible | no aplica (dominio Linux) | Apache-2.0 | GGUF |

La comparación directa más fiable es con su modelo base, ya que el autor no ofrece referencias frente a otros especialistas químicos de tamaño similar. No se dispone de datos de benchmarks de otros modelos especializados en química para establecer una comparativa adicional.

## Limitaciones y advertencias

- Idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea inferior.
- Alucinación: como todo modelo de lenguaje, puede generar datos, referencias o procedimientos incorrectos; en química y seguridad esto es crítico y exige verificación humana.
- Regresión en química física: el autor reporta -12,5 pp frente al base en ese subcampo (sobre 16 preguntas), por lo que no es uniformemente superior.
- Pérdida en BFCL "irrelevance" (-2,9 pp): puede invocar herramientas cuando no corresponde en algunos casos.
- Modo thinking desactivado por defecto: puede reducir el rendimiento en tareas que se benefician de razonamiento explícito.
- Contexto: no se especifica la longitud de contexto efectiva del fine-tune; conviene validarla antes de usos con documentos largos.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre exactitud ni idoneidad para aplicaciones reguladas.
- Validación limitada: cero descargas y cero "likes" en el momento de la consulta; los benchmarks proceden únicamente del autor y no han sido replicados de forma independiente.
- Requiere runtime reciente de llama.cpp por la arquitectura `qwen35`; versiones antiguas fallarán al cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArRENCEAI/9b_Chemistry_Expert
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Especialista previo (Linux): https://huggingface.co/ArRENCEAI/9b_Linux_Expert
- Web del autor: https://arrenceai.com
- X: https://x.com/ArRENCEAI
- Facebook: https://www.facebook.com/arrenceai
- YouTube: https://www.youtube.com/@ArRENCEAI
- Dataset ChemBench: https://huggingface.co/datasets/jablonkagroup/ChemBench
- Berkeley Function Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
- LM Studio: https://lmstudio.ai
- llama.cpp: https://github.com/ggml-org/llama.cpp
