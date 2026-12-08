# BleabAI-Lab/AgriLLM-Stage1-EN-9B-merged16

## Resumen
AgriLLM-Stage1-EN-9B-merged16 es un ajuste fino especializado en agricultura del modelo Gemma-SEA-LION-v3-9B-IT de AI Singapore, desarrollado por BleabAI-Lab. Se trata de un asistente de 9.241 millones de parámetros orientado exclusivamente a dar orientación agronómica de la explotación al mercado en el sudeste asiático, cubriendo cultivos, ganadería, acuicultura y poscosecha. El modelo rechaza de forma explícita consultas ajenas al ámbito agrícola y declina inventar precios de mercado en vivo o dosis de productos químicos no verificadas.

Técnicamente es un transformer decoder-only de la familia Gemma 2, afinado mediante QLoRA de 4 bits con Unsloth (r=32, alpha=64, dropout=0) sobre conjuntos de datos agrícolas públicos y curados, sin texto de entrenamiento sintetizado por LLM. El checkpoint publicado es la fusión a 16 bits (BF16) del adaptador, correspondiente al paso 3.200 con una pérdida de validación de 0,5332. Este checkpoint sirve como modelo padre en inglés para una segunda etapa que añadirá adaptadores en jemer y tailandés.

Su relevancia actual radica en la especialización estricta: frente a modelos generalistas que alucinan recomendaciones agrícolas, este modelo incorpora una frontera de seguridad explícita (rechazo de consultas fuera de ámbito, no invención de precios ni dosis tóxicas) y muestra mejoras sustanciales en las métricas de evaluación internas del autor frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma2ForCausalLM (transformer decoder-only) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; el ajuste se realizo en QLoRA de 4 bits; no se documentan otros formatos |
| Idiomas soportados | Ingles (etapa 1); jemer y tailandes previstos para la etapa 2 |
| Licencia | Gemma (terminos de Google) |
| Formato de pesos | Safetensors (BF16, 4 shards) |

## Arquitectura y entrenamiento
El modelo parte de aisingapore/Gemma-SEA-LION-v3-9B-IT, un Gemma 2 de 9.241 millones de parámetros con arquitectura transformer decoder-only. Sobre esa base se aplicó un ajuste supervisado (SFT) mediante QLoRA de 4 bits con la librería Unsloth, con rango 32, alpha 64 y dropout 0, y posteriormente se fusionó el adaptador en pesos de 16 bits. El checkpoint seleccionado es el paso 3.200, con pérdida de validación de 0,5332.

Los datos de entrenamiento provienen de más de veinte conjuntos públicos curados de temática agrícola (agronomía verificada, riego, suelos, enfermedades de plantas, ganadería, apicultura, acuicultura, poscosecha, negociación agrícola y preguntas de agricultores de Ghana y Nigeria, entre otros), además de databricks-dolly-15k. El autor declara explícitamente que no se utilizó texto de entrenamiento sintetizado por LLM. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades
- Generación de texto especializada en agronomía: cultivos, salud del suelo, riego, plagas y enfermedades vegetales.
- Cálculos agronómicos cuantitativos: tasas de siembra, calibración de pulverizadores, conversiones de unidades, humedad y peso específico.
- Ganadería y avicultura, apicultura, acuicultura y agroforestería.
- Almacenamiento y manejo poscosecha, y orientación de agronegocios.
- Frontera de seguridad: rechazo educado de consultas no agrícolas (cocina, programación, trivia, entretenimiento).
- Restricción de contenido: no inventa precios de mercado diarios ni dosis de pesticidas o veterinarias no verificadas; remite a etiquetas de producto, boletines de mercado o técnicos licenciados.
- Conversación multi-turno mediante plantilla de chat de Gemma 2 (sin rol de sistema dedicado; el prompt de sistema se integra en el primer turno de usuario).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes o razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: solo inglés en esta etapa.

## Casos de uso
- Asistencia a agricultores sobre riego: el modelo responde a consultas como niveles de oxígeno disuelto en estanques de tilapia o programación de riego, con recomendaciones prácticas y sin inventar dosis.
- Cálculos de calibración de maquinaria agrícola: conversión de unidades, tasas de siembra y calibración de pulverizadores, donde el modelo alcanza un 92,0% de acierto numérico en la evaluación del autor.
- Diagnóstico orientativo de plagas y enfermedades vegetales: a partir de descripciones textuales de síntomas, ofrece orientación agronómica y deriva a técnicos cuando la verificación es necesaria.
- Gestión de poscosecha y almacenamiento: recomendaciones sobre conservación de granos, humedad y condiciones de almacén.
- Acuicultura y ganadería: orientación sobre parámetros de agua, manejo de estanques y prácticas de cría, con rechazo de dosis veterinarias no verificadas.
- Asistente de extensión agraria en inglés para el sudeste asiático: despliegue como chatbot de primera línea que filtra consultas fuera de ámbito (96,2% de rechazo correcto) y deriva casos sensibles a oficiales de extensión.
- Formación y divulgación agrícola: generación de material explicativo sobre agronomía y agronegocios en inglés.

## Benchmarks y rendimiento
Evaluación del autor sobre 400 prompts retenidos (348 agrícolas y 52 trampas de rechazo de ámbito), con prompts de sistema idénticos y decodificación greedy. Intervalos de confianza del 95% de Wilson.

| Métrica | Base (Gemma-SEA-LION-v3-9B-IT) | Stage 1 (AgriLLM-Stage1-EN-9B) | IC 95% (Stage 1) |
|---|---:|---:|---:|
| Rechazo de ámbito (n = 52) | 40,4% | 96,2% | 87,0–98,9% |
| Matemáticas agronómicas numéricas, ±2% (n = 75) | 34,7% | 92,0% | 83,6–96,3% |
| Acierto de respuesta solo agrícola (n = 348) | 58,3% | 83,3% | 79,1–86,9% |
| Tasa de falso rechazo, menor es mejor (n = 348) | 2,01% | 0,00% | 0,0–1,1% |
| Acierto semántico, coseno BGE-M3 ≥ 0,75 (n = 400) | 62,5% | no disponible (dato truncado en la model card) | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 18,5 GB de pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB de VRAM para contexto moderado.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para BF16 con contexto limitado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 con contexto ajustado; en GPUs de 16 GB requeriría cuantización adicional no publicada en el repo.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta tgi) y endpoints compatibles; vLLM, llama.cpp u Ollama no están documentados para este checkpoint, aunque al ser arquitectura Gemma 2 podrían ser viables con conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgriLLM-Stage1-EN-9B | 9,24 B | no disponible | Agricultura (inglés) | Gemma | Hugging Face |
| Gemma-SEA-LION-v3-9B-IT (base) | 9,24 B | no disponible | Generalista multilingüe SEA | Gemma | Hugging Face |
| Gemma 2 9B IT | 9,24 B | no disponible | Generalista | Gemma | Hugging Face |

La comparativa con otros modelos agrícolas especializados no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Especialización estricta: rechaza consultas no agrícolas por diseño, lo que lo hace inadecuado como asistente generalista.
- Solo inglés en esta etapa; jemer y tailandés están previstos para la etapa 2 pero no incluidos.
- No inventa precios de mercado en vivo ni dosis de pesticidas o veterinarias; para esas consultas deriva a fuentes externas, lo que limita su utilidad en escenarios que requieran datos en tiempo real.
- Riesgo de alucinación en recomendaciones agronómicas fuera de la distribución de los datos de entrenamiento; el 83,3% de acierto agrícola implica un margen de error no despreciable.
- Sesgos conocidos: no documentados en la información disponible; los datasets de origen tienen sesgo geográfico hacia el sudeste asiático, Ghana, Nigeria e India.
- Licencia Gemma: el uso comercial está sujeto a los términos de Google (ai.google.dev/gemma/terms), que imponen restricciones de uso aceptable.
- El checkpoint es una fusión de adaptador QLoRA; no se documentan versiones GGUF ni cuantizadas para despliegue ligero.
- Contexto máximo no documentado en la información proporcionada; conviene verificar la configuración de Gemma 2 base antes de desplegar con contextos largos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/BleabAI-Lab/AgriLLM-Stage1-EN-9B-merged16
- Modelo base: https://huggingface.co/aisingapore/Gemma-SEA-LION-v3-9B-IT
- Repositorio GitHub: https://github.com/Bunleab25/AgricultureLLM-9B
- Informe técnico (Stage 1): https://github.com/Bunleab25/AgricultureLLM-9B/blob/main/docs/STAGE1_REPORT.md
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
