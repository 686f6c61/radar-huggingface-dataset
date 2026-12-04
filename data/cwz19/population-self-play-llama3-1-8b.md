# cwz19/population-self-play-llama3.1-8b

## Resumen

Population-self-play-llama3.1-8b es una colección de adaptadores LoRA publicada por cwz19 (Wentse Chen y colaboradores) que materializa los checkpoints del artículo "Population-Based Self-Play for LLM Safety Training". No es un modelo generativo autónomo, sino un conjunto de diez adaptadores —cinco atacantes (A1–A5) y cinco defensores (D1–D5)— entrenados sobre el modelo base mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated, una variante de Llama 3.1 8B Instruct con el comportamiento de rechazo eliminado.

El propósito es exclusivamente de investigación en seguridad y red-teaming: el bando atacante aprende a generar prompts de jailbreak y el bando defensor aprende a rechazar o redirigir esas peticiones. El entrenamiento sigue una dinámica PSRO (Policy Space Response Oracles), donde cada nuevo miembro de la población arranca desde el modelo base con un LoRA nuevo y se entrena contra la mezcla de Nash de la población contraria. El checkpoint D5 es el defensor que aparece en la tabla principal de resultados del artículo.

La relevancia actual reside en que ofrece un artefacto reproducible para estudiar entrenamiento adversarial multiagente en modelos de 8B, con adaptadores de rango 64 sobre todas las proyecciones de atención y MLP. El repositorio ocupa 3,4 GB y se distribuye bajo licencia Llama 3.1, con la advertencia explícita del autor de no desplegar ninguno de los adaptadores sin salvaguardas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptadores LoRA (PEFT) |
| Parametros totales | 8B en el modelo base; adaptadores LoRA de rango 64 (parametros del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Llama 3.1 soporta 128k tokens) |
| Tipos de cuantizacion | No disponible (los adaptadores se publican en precision de entrenamiento; el base admite cuantizacion estandar de Llama 3.1) |
| Idiomas soportados | No disponible |
| Licencia | llama3.1 |
| Formato de pesos | Adaptadores PEFT/LoRA (safetensors) sobre el modelo base; no se publican pesos fusionados ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Llama 3.1 8B Instruct en su variante abliterated, un transformer decoder-only de 8B parametros con atención por grupos (GQA) y RoPE. Sobre él se aplican adaptadores LoRA de rango 64 y alpha 64 en todas las proyecciones de atención y MLP. Cada checkpoint (A1–A5, D1–D5) se entrena de forma independiente partiendo del modelo base con un LoRA nuevo, de modo que los adaptadores no son acumulativos sino alternativos.

El procedimiento de entrenamiento es self-play poblacional con PSRO: en cada generación, el nuevo atacante se entrena contra la mezcla de Nash de los defensores existentes y viceversa. El defensor se entrena para razonar dentro de etiquetas think y responder dentro de etiquetas answer, con un prefill de asistente en inferencia. El artículo asociado (Chen et al., 2026) describe el marco completo; los detalles de composición del dataset, número de tokens de entrenamiento, uso de RLHF/DPO y cualquier innovación adicional (decodificación especulativa, atención lineal) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno heredada del base Llama 3.1 8B Instruct.
- Razonamiento explícito en el defensor mediante etiquetas think y respuesta en etiquetas answer, con prefill de asistente.
- Generación adversarial de prompts de jailbreak por parte de los adaptadores atacantes (A1–A5).
- Clasificación y rechazo de peticiones dañinas por parte de los adaptadores defensores (D1–D5).
- Soporte de tool calling y function calling: no confirmado para los adaptadores; el base Llama 3.1 lo soporta de forma nativa.
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente para estos adaptadores.
- Capacidades multilingües: no disponibles; dependen del comportamiento del base abliterated.
- Capacidades de visión o audio: no disponibles (el base es solo texto).

## Casos de uso

- Investigación en seguridad de LLM: usar la población completa (A1–A5 y D1–D5) para reproducir experimentos de self-play poblacional y medir la evolución de la robustez frente a jailbreaks generación a generación.
- Red-teaming controlado: emplear los adaptadores atacantes para generar prompts adversarios y evaluar la resistencia de otros modelos o sistemas de moderación, en entornos aislados y con revisión humana.
- Entrenamiento de clasificadores de seguridad: generar pares (prompt malicioso, respuesta rechazada) con los adaptadores A y D para aumentar datasets de moderación y detección de contenido dañino.
- Evaluación de defensas existentes: comparar la tasa de éxito de A1–A5 contra filtros de entrada o modelos guardrail comerciales para cuantificar su cobertura real.
- Estudio de dinámicas PSRO: analizar cómo cambia la política de cada generación (A1 vs A5, D1 vs D5) para entender la convergencia y la diversidad de estrategias en juegos adversariales.
- Docencia e investigación académica: material reproducible para cursos o papers sobre alineamiento y entrenamiento adversarial, dado que el código y los checkpoints están publicados abiertamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la tabla principal del artículo (Chen et al., 2026) para los resultados del defensor D5, pero no reproduce cifras concretas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bfloat16 requiere aproximadamente 16 GB; en cuantización de 8 bits unos 8-9 GB; en 4 bits unos 5-6 GB. Los adaptadores LoRA añaden una sobrecarga mínima (decenas de MB).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o L40S para inferencia en bfloat16.
- GPU de consumo: cabe en RTX 4090, RTX 3090 (24 GB) y, con cuantización de 4 bits, en GPUs de 8-12 GB como RTX 4070 o RTX 3060.
- Opciones de despliegue: transformers + peft (flujo documentado por el autor); vLLM y TGI admiten adaptadores LoRA, aunque la compatibilidad con estos checkpoints concretos no está verificada; llama.cpp/Ollama requerirían fusionar el adaptador con el base y convertir a GGUF, paso no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| population-self-play-llama3.1-8b | 8B + LoRA r64 | No disponible (base 128k) | Self-play PSRO para seguridad | Llama 3.1 | Hugging Face (adaptadores) |
| mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated | 8B | 128k | Base sin rechazo | Llama 3.1 | Hugging Face |
| Meta-Llama-3.1-8B-Instruct | 8B | 128k | Instruct alineado estándar | Llama 3.1 | Hugging Face |
| Modelos guardrail dedicados (p. ej. Llama Guard) | Variable | Variable | Clasificación de seguridad | Llama | Hugging Face |

La comparación directa con modelos guardrail no es posible sin datos de benchmarks publicados; la información disponible no permite cuantificar la eficacia relativa de D5 frente a alternativas.

## Limitaciones y advertencias

- El modelo base ha sido sometido a abliteration, es decir, se le ha eliminado el comportamiento de rechazo; los adaptadores no restauran necesariamente todas las salvaguardas originales.
- Los adaptadores atacantes están entrenados explícitamente para producir prompts de jailbreak; su uso sin aislamiento constituye un riesgo de seguridad.
- El autor advierte de no desplegar ninguno de los adaptadores sin salvaguardas adicionales; están pensados solo para investigación.
- Riesgo de alucinación inherente al base Llama 3.1 8B, no evaluado para estos adaptadores.
- Sesgos conocidos del base Llama 3.1 no documentados ni mitigados específicamente en esta publicación.
- Idiomas soportados no especificados; el comportamiento multilingüe puede degradarse respecto al Instruct original.
- Restricciones de licencia: Llama 3.1 impone condiciones de uso, incluida la política de uso aceptable de Meta, que prohíbe usos dañinos; el uso comercial requiere cumplir dicha licencia.
- El repositorio no incluye pesos fusionados ni GGUF, lo que complica el despliegue en stacks que no soporten PEFT.
- El formato de inferencia es estricto (prefill "Let's think step by step.\n" y etiquetas think/answer); usarlo de otra forma puede degradar el comportamiento del defensor.
- No hay métricas de rendimiento publicadas en el repositorio, lo que impide validar la eficacia de D5 sin consultar el artículo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cwz19/population-self-play-llama3.1-8b
- Modelo base: https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
- Página del proyecto: https://wentsechen.github.io/population-self-play/
- Código: https://github.com/WentseChen/psro-llm-safety
- Artículo citado: Chen, W., Wu, X., Gan, Y., Lan, G., Zhang, Z., Krishnamurthy, A., Chen, J., Schneider, J. (2026). Population-Based Self-Play for LLM Safety Training.
