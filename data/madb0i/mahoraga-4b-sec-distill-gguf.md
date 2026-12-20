# MadB0i/Mahoraga-4B-Sec-Distill-GGUF

## Resumen

Mahoraga-4B-Sec-Distill-GGUF es un modelo de lenguaje de 4.022 millones de parámetros, ajustado por el usuario MadB0i sobre la base Qwen/Qwen3-4B, orientado específicamente a seguridad defensiva de aplicaciones (AppSec), auditoría de código y operaciones de blue team. Se distribuye exclusivamente en formato GGUF (Ollama y llama.cpp), lo que permite ejecución completamente offline en hardware de consumo, con una cuantización Q4_K_M de 2,50 GB que cabe en portátiles con 8 GB de RAM.

El modelo se ha entrenado mediante un currículo de dos etapas con QLoRA (r=32) sobre aproximadamente 3.200 trazas: una primera etapa general de destilación en seguridad, programación y CVE, y una segunda etapa de especialización en el razonamiento "Wheel Turn" de Mahoraga, destilado a partir de 553 trazas generadas con NVIDIA Nemotron-3.5-Lightning-30B-A3B vía NVIDIA NIM. El entrenamiento se realizó en una GPU gratuita de Kaggle (T4 x2 / P100).

Su relevancia radica en que ofrece un asistente de auditoría de seguridad local y sin conexión, con un flujo de razonamiento estructurado en fases (SCAN, FINDING, ADAPTING, VERIFY, PATCHED) y una salida técnica limpia con parches de código, configuraciones endurecidas y reglas de detección (Sigma, YARA, Semgrep, Bandit). El autor declara una mejora de 20,3 puntos sobre el modelo base Qwen3-4B en 7 de 7 dominios de seguridad defensiva evaluados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3-4B, ajuste QLoRA) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (recomendado en la model card) |
| Tipos de cuantización | Q4_K_M (2,50 GB), Q5_K_M (2,89 GB), Q8_0 (4,28 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, cargado durante el entrenamiento como `unsloth/Qwen3-4B-unsloth-bnb-4bit`, y se ajusta mediante QLoRA con rango r=32 en dos etapas. La primera etapa aplica destilación amplia sobre seguridad, programación y CVE; la segunda etapa especializa el comportamiento "Wheel Turn" sobre 553 trazas personalizadas generadas con NVIDIA Nemotron-3.5-Lightning-30B-A3B a través de NVIDIA NIM. En total, el currículo comprende aproximadamente 3.200 trazas y se ejecutó en una única GPU de Kaggle (T4 x2 / P100).

La innovación técnica destacable es el formato de razonamiento "Wheel Turn": el modelo razona dentro de etiquetas think en 2 a 5 pasos adaptativos etiquetados como `[Wheel Turn k/N - PHASE]`, progresando por las fases SCAN, FINDING, ADAPTING, VERIFY y PATCHED. Fuera de las etiquetas think, el modelo abandona cualquier rol y entrega un resumen conciso de causa raíz, impacto, código parcheado listo para producción, configuración endurecida o regla de detección, con una nota de verificación y ajuste de falsos positivos. El prompt de sistema recomienda usar temperatura 0,4 y contexto de 8.192 tokens. No se especifican datos sobre el número total de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Auditoría de vulnerabilidades en código fuente y parcheo seguro alineado con OWASP Top 10 y CWE.
- Endurecimiento de infraestructura, contenedores y pipelines CI/CD.
- Triaje defensivo de logs y autoría de reglas de detección (Sigma, YARA, Semgrep, Bandit).
- Razonamiento estructurado multi-paso mediante el formato Wheel Turn (SCAN, FINDING, ADAPTING, VERIFY, PATCHED) dentro de etiquetas think.
- Generación de código y diffs limpios, con preferencia por soluciones de biblioteca estándar o mainstream frente a filtrado artesanal.
- Alcance estrictamente defensivo: el autor declara que no proporciona payloads de explotación, instrucciones de intrusión ni contenido de elusión de salvaguardas.
- Capacidades multilingües: no disponibles; solo inglés.
- Soporte de tool calling, function calling o agentes: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo thinking nativo distinto del formato Wheel Turn: no disponible.

## Casos de uso

- Auditoría de código en local: el modelo analiza fragmentos de código (por ejemplo, consultas SQL construidas por concatenación) y devuelve causa raíz, impacto y parche seguro, ejecutándose completamente offline en un portátil con 8 GB de RAM gracias a la cuantización Q4_K_M de 2,50 GB.
- Revisión de seguridad en pipelines CI/CD: mediante `llama-server` con API compatible con OpenAI en localhost:8080, se puede integrar en un paso de revisión que audite diffs antes de fusionar, con el contexto de 8.192 tokens suficiente para ficheros y parches de tamaño moderado.
- Autoría de reglas de detección: el modelo genera reglas Sigma, YARA, Semgrep y Bandit a partir de descripciones de patrones de ataque o de logs, útil para equipos de blue team que necesitan ampliar su cobertura de detección sin salir de la red interna.
- Triaje defensivo de logs: el flujo Wheel Turn permite observar un fenómeno, identificar la causa y proponer una adaptación estructural, adecuado para clasificar alertas y justificar decisiones de escalado con razonamiento trazable.
- Endurecimiento de infraestructura y contenedores: el modelo produce configuraciones endurecidas y recomendaciones de parcheo para imágenes y despliegues, con verificación y ajuste de falsos positivos incluidos en la respuesta.
- Formación y concienciación en seguridad: al mostrar explícitamente las fases SCAN a PATCHED dentro de las etiquetas think, sirve como herramienta didáctica para revisar cómo se razona una vulnerabilidad y cómo se corrige de forma segura.
- Análisis de vulnerabilidades CVE: habiendo recibido destilación sobre CVE en la primera etapa, puede resumir clases de vulnerabilidad y proponer mitigaciones defensivas en entornos autorizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara una mejora de +20,3 puntos sobre Qwen3-4B en 7 de 7 dominios de seguridad defensiva, evaluada con un arnés de 40 casos del repositorio del autor, pero no se detallan los valores numéricos por dominio ni los conjuntos de evaluación empleados.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (según la model card, pesos más caché KV a ~8k de contexto):
  - Q4_K_M: ~3 GB (apto para portátiles con 8 GB de RAM).
  - Q5_K_M: ~3,5 GB.
  - Q8_0: ~4,8 GB.
- GPU recomendadas: no se especifican GPU concretas en la información; el entrenamiento se realizó en T4 x2 / P100 de Kaggle. Por tamaño, cualquier GPU consumer con 4 GB o más de VRAM puede ejecutar las cuantizaciones Q4_K_M y Q5_K_M.
- Cabe en GPU consumer: sí, en tarjetas con al menos 4 GB de VRAM para Q4_K_M; para Q8_0 se recomienda 6 GB o más.
- Opciones de despliegue: Ollama (`ollama run hf.co/MadB0i/Mahoraga-4B-Sec-Distill-GGUF:Q4_K_M`), llama.cpp (`llama-cli` y `llama-server` con API compatible con OpenAI), LM Studio (temperatura recomendada 0,4 y contexto 8.192). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| Mahoraga-4B-Sec-Distill-GGUF | 4,02 B | 8.192 tokens (recomendado) | AppSec defensiva, auditoría de código, blue team | Apache 2.0 | GGUF |
| Qwen/Qwen3-4B (base) | 4,02 B | No disponible en esta ficha | Propósito general | Apache 2.0 | Safetensors y GGUF (según el Hub) |
| NVIDIA Nemotron-3.5-Lightning-30B-A3B | 30 B (MoE, activos no disponibles) | No disponible en esta ficha | Propósito general; usado como profesor en la destilación | No disponible en esta ficha | No disponible en esta ficha |

La comparativa se limita a estos tres modelos porque son los únicos mencionados en la información proporcionada. No se dispone de datos de benchmarks comparativos publicados para Mahoraga-4B frente a alternativas de seguridad de tamaño similar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen3-4B, hereda los sesgos del modelo base.
- Riesgo de alucinación: no se cuantifica; como modelo de 4 B parámetros, la generación de parches o reglas de detección debe revisarse manualmente antes de aplicarse en producción.
- Limitaciones de contexto e idioma: ventana recomendada de 8.192 tokens, insuficiente para repositorios completos; el modelo solo soporta inglés, por lo que las respuestas y el análisis en otros idiomas pueden degradarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el alcance declarado por el autor es estrictamente defensivo y autorizado; el modelo no debe emplearse para generar payloads de explotación ni elusión de salvaguardas.
- Caveats para producción: la evaluación se basa en un arnés de 40 casos del propio autor, sin benchmarks públicos independientes; el modelo depende de un prompt de sistema específico (ChatML con el prompt Mahoraga) para activar el formato Wheel Turn, por lo que omitirlo puede alterar el comportamiento; las trazas de entrenamiento se generaron con un modelo profesor de terceros vía NVIDIA NIM, cuyas condiciones de uso no se detallan.
- El repositorio ocupa 9,7 GB en total, aunque cada cuantización individual es de 2,50 a 4,28 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MadB0i/Mahoraga-4B-Sec-Distill-GGUF
- Repositorio de código y entrenamiento: https://github.com/MadB0i/mahoraga-sec
- Dataset de trazas: https://huggingface.co/datasets/MadB0i/Mahoraga-Sec-Nemotron-3.5-Traces
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Demo en vídeo (incluida en la model card): https://huggingface.co/MadB0i/Mahoraga-4B-Sec-Distill-GGUF/resolve/main/assets/mahoraga_4b_viral_final.mp4
