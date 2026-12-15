# ArunKr/indic-speak-distill

## Resumen

Indic-Speak-Lite es una destilación del modelo de síntesis de voz Indic-Speak (3,78 B de parámetros), desarrollado por Bodhan AI / AI4Bharat y derivado por ArunKr. El objetivo es comprimir el modelo original a menos de 1 GB totales manteniendo el contrato de inferencia (formato de prompt, desempaquetado de códigos SNAC y decodificación a 24 kHz). Está pensado para entornos con recursos limitados donde el modelo docente no cabe.

La destilación combina tres técnicas: poda estructural de capas del decodificador (de 28 a 16 capas, conservando el prefijo keep-first-K), destilación de conocimiento a nivel de secuencia sobre flujos de códigos SNAC generados por el docente (autodestilación, sin corpus propietario) con una pérdida mixta de entropía cruzada dura y KL suave (α=0,7, T=2,0), y cuantización posterior a int8 (con variante int4 NF4). El cuantizador SNAC y el decodificador Vocos se reutilizan sin cambios del docente.

El modelo cubre 13 idiomas (inglés y 12 idiomas índicos) con soporte de code-mixing, y se publica bajo la Indic Open Model License v1.0, que permite fine-tuning, destilación y cuantización con atribución. En el momento de redactar esta ficha el entrenamiento sigue en curso, por lo que las métricas finales de tamaño, WER/CER y RTF no están cerradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (derivada de Llama-3.2-3B vía Indic-Speak), con cuantizador SNAC y decodificador Vocos |
| Parametros totales | No disponible (el docente tiene 3,78 B; el estudiante podado a 16 capas y cuantizado ocupa menos de 1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 y int4 NF4 |
| Idiomas soportados | en, hi, bn, mr, te, ta, gu, kn, ml, or, pa, as, ur |
| Licencia | other (Indic Open Model License v1.0) |
| Formato de pesos | No disponible (librería transformers; pesos del estudiante no especificados en la model card) |

## Arquitectura y entrenamiento

El modelo parte de Indic-Speak, un LM de voz de 3,78 B de parámetros construido sobre Llama-3.2-3B con cuantizador SNAC y decodificador Vocos. La destilación reduce la profundidad del decodificador de 28 a 16 capas mediante poda estructural (keep-first-K prefix), y a continuación aplica destilación de conocimiento a nivel de secuencia sobre flujos de códigos SNAC generados por el docente. La pérdida se aplica sobre la continuación de audio (prompt enmascarado) y combina CE dura frente al argmax del docente con KL suave:

`L = (1-α)·CE(p_student, y_teacher_argmax) + α·T²·KL(q_teacher ‖ p_student)`

con α=0,7 y T=2,0. Tras la destilación se aplica cuantización a int8, con una variante adicional en int4 NF4. El cuantizador SNAC y el decodificador Vocos se reutilizan literalmente del docente, de modo que el contrato de inferencia (prompt, desempaquetado de códigos, decodificación a 24 kHz) no cambia. Todo el protocolo se ejecuta en una única GPU Google Colab L4 mediante `google-colab-cli`.

## Capacidades

- Síntesis de voz (text-to-speech) multilingüe en 13 idiomas: inglés y 12 idiomas índicos (hindi, bengalí, maratí, telugu, tamil, guyaratí, canarés, malabar, oriya, punyabí, asamés y urdu).
- Soporte de code-mixing (mezcla de inglés e idiomas índicos en una misma frase).
- Decodificación a 24 kHz mediante Vocos, con el mismo contrato de inferencia que el docente.
- No soporta clonación de voz (explicitado en la model card).
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz en dispositivos con recursos limitados: al ocupar menos de 1 GB en int8/int4, el modelo puede desplegarse en GPUs de consumo o entornos embebidos donde el docente de 3,78 B no cabe, manteniendo el mismo pipeline SNAC + Vocos.
- Atención al cliente en idiomas índicos: permite generar respuestas habladas en 12 idiomas índicos e inglés, incluyendo mezcla de idiomas habitual en usuarios bilingües.
- Audiolibros y contenido narrado: la salida a 24 kHz con Vocos es adecuada para narración de textos largos en varios idiomas índicos sin necesidad de infraestructura de gran tamaño.
- Accesibilidad y lectura de pantalla: integración en lectores de pantalla o asistentes de accesibilidad que necesiten TTS multilingüe en local, con el modelo destilado como alternativa ligera.
- Sistemas de megafonía y avisos públicos: generación de avisos pregrabados en varios idiomas índicos para transporte, aeropuertos o servicios públicos, donde el coste de inferencia y el tamaño del modelo son críticos.
- Investigación en destilación de modelos de voz: el modelo sirve como caso reproducible de poda de capas + destilación de secuencia + cuantización sobre un LM de voz, con scripts y protocolo publicados.
- Prototipado de asistentes de voz code-mixed: útil para experimentar con interacciones en las que el usuario alterna inglés e hindi u otro idioma índico, sin depender de APIs propietarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del estudiante en la información disponible. La model card indica que el entrenamiento está en curso y que las métricas finales (tamaño, WER/CER, RTF) se actualizarán al completarse. Como referencia, se publican los números del docente replicados en un conjunto de prueba de 52 frases:

| Metrica | Docente (Indic-Speak) |
|---|---|
| RTF medio (L4) | 3,06 |
| Éxitos de síntesis | 52/52 en 13 idiomas |
| WER / CER publicados | 26,49 / 17,86 |
| NORESQA MOS | 4,46 |
| Tiempo de respuesta | ~200 ms |

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en int8/int4 para el estudiante (el docente de 3,78 B requiere bastante más).
- GPU recomendadas: Google Colab L4 (entorno de entrenamiento documentado); por tamaño, el estudiante cuantizado debería caber en GPUs de consumo como RTX 3060/4060 en adelante, aunque no se han publicado mediciones específicas.
- Cabe en GPU de consumo: sí, en principio, dado el tamaño inferior a 1 GB, aunque no hay cifras de latencia publicadas para esas GPUs.
- Opciones de despliegue: librería transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para el estudiante; el docente reporta RTF 3,06 en L4 y ~200 ms de tiempo de respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Indic-Speak-Lite (este) | <1 GB cuantizado (docente 3,78 B) | No disponible | 13 (en + 12 índicos) | Indic Open Model License v1.0 | Destilado, poda 28→16 capas, int8/int4 |
| Indic-Speak (docente) | 3,78 B | No disponible | 13 (en + 12 índicos) | Indic Open Model License v1.0 | WER/CER 26,49/17,86, MOS 4,46, RTF 3,06 en L4 |
| Llama-3.2-3B | 3 B | No disponible | Multilingüe | Llama 3.2 Community License | Base del LM de voz del docente; no es TTS por sí mismo |

No se dispone de otros modelos TTS índicos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento en curso: las métricas finales de calidad (WER/CER, RTF, MOS) y el tamaño exacto del estudiante no están publicados; no debe asumirse paridad de calidad con el docente.
- No soporta clonación de voz; las voces provienen de artistas contratados y con consentimiento en los datos originales de Indic-Speak.
- Licencia "other" (Indic Open Model License v1.0): permite fine-tuning, destilación y cuantización con atribución, pero impone restricciones de uso (no causar daño, no deepfakes de personas reales sin consentimiento, mantener atribución). Revisar el texto completo antes de uso comercial.
- Riesgo de alucinación y errores de pronunciación en textos fuera de dominio o en idiomas con menos datos; no hay evaluación publicada del estudiante.
- Cobertura limitada a 13 idiomas; no se documentan otros idiomas ni variantes dialectales.
- Dependencia del contrato de inferencia del docente (SNAC + Vocos); cambios en esas dependencias pueden romper la compatibilidad.
- Sin datos de sesgos específicos ni de evaluación de robustez en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ArunKr/indic-speak-distill
- Modelo base (docente): https://huggingface.co/bodhan-ai/indic-speak
- Licencia Indic Open Model License v1.0: https://github.com/Bodhan-AI/bodhan-model-info/blob/main/licenses/indic-open-model-license/v1/Indic_Open_Model_License.md
- Cuantizador SNAC: https://github.com/hubertsiuzdak/snac
- Decodificador Vocos: https://github.com/gemelo-ai/vocos
