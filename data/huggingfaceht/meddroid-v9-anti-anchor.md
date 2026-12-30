# HuggingfaceHT/meddroid-v9-anti-anchor

## Resumen

MedDroid-v9 Anti-Anchor es un ajuste fino por LoRA (rango 32) del modelo médico MedGemma 4B en su variante instruction-tuned, desarrollado por el usuario HuggingfaceHT como entrada para el hackathon Kaggle MedDroid-v9. Se distribuye como un único archivo GGUF cuantizado en Q4_K_M (5,0 GB en el repositorio), pensado para inferencia offline con llama.cpp en entornos clínicos con recursos limitados. Su propósito declarado es servir como segunda opinión para personal clínico cualificado en casos diagnósticos complejos, siempre con revisión humana.

La aportación principal del ajuste es la "mezcla de datos anti-anclaje" (*anti-anchoring data mixture*), orientada a reducir el sesgo de anclaje en razonamiento diagnóstico: que el modelo no se fije en la primera hipótesis y explore alternativas. Según la evaluación del autor con el harness oficial sobre los 20 casos abiertos del hackathon, el archivo consigue 20/20 salidas válidas conforme al esquema JSON, frente a 3/20 de la referencia publicada de MedDroid-v9, manteniendo un Top-1 de 8/20.

Es relevante ahora porque demuestra un flujo reproducible de ajuste eficiente en parámetros y cuantización exacta sobre un modelo médico de 4B, con hashes verificables y cuaderno público de reproducción. No obstante, el propio autor advierte de que no es un dispositivo médico validado y no debe desplegarse clínicamente ni usarse de forma autónoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de MedGemma 4B instruction-tuned, familia MedDroid-v9) |
| Parametros totales | no disponible (modelo base denominado 4B; el autor indica que el recuento de parámetros no está verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | other (sujeta a los términos aplicables de MedGemma / Health AI Developer Foundations y de las licencias de datasets/modelos upstream) |
| Formato de pesos | GGUF (archivo `meddroid-v9-anti-anchor-r32.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de MedGemma 4B instruction-tuned (familia MedDroid-v9, publicada por Unsloth como `unsloth/medgemma-4b-it`). Sobre esa base se aplica un ajuste fino por LoRA de rango 32, seguido de una conversión exacta a GGUF Q4_K_M para ejecución offline con llama.cpp. La innovación declarada está en los datos: una mezcla "anti-anclaje" diseñada para que el modelo mantenga abierto el abanico de hipótesis diagnósticas en lugar de comprometerse con la primera que aparece en el enunciado del caso.

El autor indica que no se usaron etiquetas ocultas ni respuestas de test diagnosticadas por humanos, y que el pipeline de reproducción, la atribución y los detalles de entrenamiento se publican en un cuaderno y un writeup de Kaggle. No se especifican en la model card el número de tokens de entrenamiento, la composición exacta del dataset, la longitud de contexto ni si hubo etapas de RLHF o DPO posteriores al ajuste supervisado. Tampoco se documenta el mecanismo de atención ni posibles técnicas de decodificación especulativa.

## Capacidades

- Generación de texto conversacional orientada a razonamiento clínico y diagnóstico diferencial, con salida estructurada en JSON conforme al esquema del harness de evaluación.
- Razonamiento multi-hipótesis orientado a evitar el anclaje diagnóstico (exploración de diagnósticos alternativos en Top-3).
- Soporte de casos médicos en formato de conversación (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp.
- No consta soporte de visión, audio, tool calling ni function calling en la información disponible.
- Capacidades multilingües: no disponibles (no se documentan idiomas soportados).

## Casos de uso

- Segunda opinión clínica offline: el modelo puede ejecutarse en llama.cpp sobre un equipo local para generar un diagnóstico diferencial en JSON sobre un caso complejo, que el clínico contrasta con su propia evaluación. Es adecuado por su tamaño reducido (GGUF Q4_K_M, 5,0 GB) y por su formato de salida verificable.
- Formación y simulación médica: generar borradores de razonamiento diagnóstico estructurado para que estudiantes de medicina comparen sus hipótesis con las del modelo y detecten sesgos de anclaje.
- Investigación en reducción de sesgos: servir como punto de partida reproducible (cuaderno público) para estudiar el efecto de mezclas de datos anti-anclaje frente a ajustes estándar.
- Evaluación de esquemas y robustez de formatos: el 20/20 de validez JSON lo hace útil como referencia para pipelines que exigen salida estructurada estricta en dominios médicos.
- Sustituto de referencia en pruebas de regresión de harness médico: validar cambios en el harness de evaluación usando el hash sha256 publicado como anclaje de reproducibilidad.
- Documentación y auditoría de pipelines: al publicarse el hash exacto del GGUF, permite auditorías de integridad en entornos sin conectividad.

## Benchmarks y rendimiento

| Candidato | JSON válido / esquema | Top-1 | Top-3 |
|---|---:|---:|---:|
| Referencia publicada de MedDroid-v9 | 3/20 | 8/20 | 10/20 |
| Este archivo r32 Q4_K_M | 20/20 | 8/20 | 9/20 |

Datos tomados de la evaluación del autor con el harness oficial de MedDroid sobre 20 casos abiertos. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q4_K_M pesa aproximadamente 5,0 GB (tamaño del repo); la VRAM de inferencia real no está documentada por el autor y depende del runtime y de la longitud de contexto.
- GPU recomendadas: no disponible (el autor no especifica hardware de referencia).
- Ejecución en GPU de consumo: plausible gracias al formato GGUF Q4_K_M, pero no disponible como dato verificado.
- Opciones de despliegue: llama.cpp (mencionado en la model card), entornos compatibles con endpoints (tag `endpoints_compatible`). No se documenta vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meddroid-v9-anti-anchor (r32 Q4_K_M) | no disponible (base denominada 4B) | no disponible | 20/20 JSON, Top-1 8/20 en 20 casos | other | GGUF en HF |
| MedDroid-v9 referencia publicada | no disponible | no disponible | 3/20 JSON, Top-1 8/20, Top-3 10/20 | no disponible | referencia del hackathon |
| unsloth/medgemma-4b-it (base) | no disponible | no disponible | no disponible en esta ficha | no disponible | HF |

No hay más comparables documentados en la información proporcionada; el resto de modelos médicos de rango 3-4B no se analizan aquí por falta de datos verificables.

## Limitaciones y advertencias

- No es un dispositivo médico validado; el autor lo declara explícitamente no apto para diagnóstico autónomo, triaje de urgencias ni uso directo por pacientes.
- Puede alucinar, omitir posibilidades diagnósticas o dar consejos inseguros; toda salida debe contrastarse con los hechos del caso y la guía clínica vigente.
- La mejora principal es de formato (JSON válido 20/20 frente a 3/20), no de exactitud diagnóstica: Top-1 permanece en 8/20 y Top-3 baja de 10/20 a 9/20 respecto a la referencia.
- La evaluación se ha realizado solo sobre 20 casos abiertos; el tamaño muestral es insuficiente para inferir rendimiento en producción.
- Licencia `other` sujeta a los términos de MedGemma / Health AI Developer Foundations y de los datasets/modelos upstream; puede haber restricciones de redistribución y uso comercial no detalladas.
- El autor indica que el recuento de parámetros está sin verificar; no deben inferirse VRAM ni tamaños a partir del campo de parámetros.
- No se documentan idiomas soportados ni limitaciones de contexto; la longitud de contexto efectiva en GGUF puede verse reducida por la cuantización Q4_K_M.
- Requiere revisión humana sistemática; no debe integrarse en flujos clínicos sin validación local y aprobación regulatoria pertinente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HuggingfaceHT/meddroid-v9-anti-anchor
- Modelo base: https://huggingface.co/unsloth/medgemma-4b-it
- Kaggle writeup del hackathon: https://www.kaggle.com/competitions/meddroid-v9-hackathon/writeups/new-writeup-1798306462494
- Cuaderno público de reproducción y entrenamiento: https://www.kaggle.com/code/eewnah1/meddroid-v9-anti-anchor-reproduction-training
- Vídeo de explicación: https://youtu.be/yMYTPgMfCXM
- Repositorio llama.cpp (runtime de inferencia recomendado): https://github.com/ggml-org/llama.cpp
