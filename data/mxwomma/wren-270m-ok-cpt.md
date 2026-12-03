# mxwomma/wren-270m-ok-cpt

## Resumen

Wren (wren-270m-ok-cpt) es un modelo de lenguaje de 268 millones de parámetros derivado de Gemma 3 270M instruction-tuned, desarrollado por el usuario mxwomma. Se trata de un ajuste por continuación de preentrenamiento (CPT) mediante LoRA sobre texto legal y regulatorio público del estado de Oklahoma (EE. UU.), concretamente el Título 63 (marihuana medicinal) y el Código Administrativo de Oklahoma Título 442 (reglas de la OMMA). El modelo está pensado como artefacto de investigación y piloto, no como herramienta de asesoramiento legal ni de cumplimiento normativo en producción.

La relevancia del modelo es metodológica más que de rendimiento: demuestra cómo un modelo base muy pequeño (270M parámetros) puede adaptarse a un dominio especializado mediante LoRA CPT y fusión de pesos, con una reducción medible de la pérdida de validación (de 3,18 a 2,51). No obstante, el propio autor advierte que una menor pérdida de validación no implica corrección legal, fidelidad de citas ni seguridad.

El modelo se distribuye con pesos en safetensors y una build GGUF F16 lista para Ollama, lo que facilita su despliegue en entornos de recursos limitados. Su licencia es la Gemma Terms of Use, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text, `gemma3_text`) |
| Parámetros totales | 268.098.176 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | GGUF F16 incluido; otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | safetensors y GGUF (F16) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m-it` a través de `unsloth/gemma-3-270m-it` (revisión `23cf460f6bb16954176b3ddcc8d4f250501458a9`). La arquitectura es la de Gemma 3 text, un transformer decoder-only. El ajuste se realizó mediante LoRA con objetivo de continuación de preentrenamiento (raw next-token objective) y posterior fusión de los pesos LoRA en los pesos base para el despliegue. La configuración LoRA fue: r=16, alpha=16, dropout=0, bias=none, con módulos objetivo `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`.

Los datos de entrenamiento son exclusivamente públicos y sin datos personales: el Título 63 de Oklahoma (marihuana medicinal, compilación vigente usada para el piloto) y el Código Administrativo de Oklahoma Título 442 (reglas de emergencia de la OMMA efectivas el 2026-08-28). Se excluyeron materiales internos/privados de la OMMA, expedientes, exportaciones de Metrc/trazabilidad, datos de pacientes, apéndices marcados como no verificados o en redline, y las secciones `442:10-5-2`, `442:10-5-3` y `442:10-5-3.3` por riesgo de redline/verificación. No se menciona el uso de RLHF ni DPO; el entrenamiento es CPT supervisado por objetivo de lenguaje.

## Capacidades

- Generación de texto autoregresiva en inglés.
- Adaptación de dominio a texto legal/regulatorio de Oklahoma (estatutos y reglas administrativas).
- Formato conversacional (instruction-tuned, plantilla de chat Gemma 3).
- Despliegue local vía Ollama con GGUF F16 y Modelfile de referencia.
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documenta visión, audio ni modo de razonamiento (thinking mode).

## Casos de uso

- Investigación en adaptación de dominio de modelos pequeños: sirve como caso reproducible de CPT con LoRA sobre un corpus legal concreto, útil para estudiar metodologías de ajuste en modelos de 270M parámetros.
- Demostración de CPT y fusión de pesos: permite comparar la pérdida de validación antes y después del ajuste sobre un corpus delimitado (estatutos y OAC 442).
- Prototipado de asistentes de consulta sobre normativa pública: en un entorno controlado y con verificación humana, puede generar borradores de texto sobre el Título 63 y el OAC 442, siempre contrastando con la fuente primaria.
- Despliegue en hardware muy limitado: al ser un modelo de 270M con GGUF F16, cabe en equipos de gama baja y permite experimentar con inferencia local sin GPU dedicada.
- Evaluación de riesgos de alucinación en dominios regulados: útil como banco de pruebas para medir fidelidad de citas y comportamiento de rechazo en modelos pequeños adaptados.
- Educación y divulgación sobre normativa de marihuana medicinal en Oklahoma: como herramienta de exploración de texto normativo con supervisión, nunca como fuente de asesoramiento.

## Benchmarks y rendimiento

El autor publica resultados de pérdida de validación sobre un split reservado (held-out):

| Métrica | Base | Adaptado |
|---|---|---|
| Pérdida de validación (global) | 3,1806 | 2,5131 |
| Pérdida de validación (estatutos) | 3,2575 | 2,5955 |
| Pérdida de validación (OAC 442) | 3,1588 | 2,4897 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte explícitamente que la menor pérdida de validación no constituye evidencia de corrección legal, fidelidad de citas, seguridad ni preparación para producción, y que no se ha evaluado precisión de citas, comportamiento de rechazo ni tasa de alucinación.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de 268M parámetros en F16 ocupa aproximadamente 0,5 GB de pesos; en cuantizaciones de 8 bits o 4 bits, menos de 0,3 GB. La información proporcionada no detalla cifras oficiales de VRAM.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU consumer moderna es suficiente.
- Cabe en GPU consumer: sí, por el reducido número de parámetros (270M).
- Opciones de despliegue: Ollama (build GGUF F16 incluida, `ollama run hf.co/mxwomma/wren-270m-ok-cpt:F16`), transformers, text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| wren-270m-ok-cpt | 268M | No disponible | Gemma Terms of Use | Hugging Face (safetensors + GGUF) |
| google/gemma-3-270m-it | 270M | No disponible | Gemma Terms of Use | Hugging Face |
| unsloth/gemma-3-270m-it | 270M | No disponible | Gemma Terms of Use | Hugging Face |

La comparación se limita al modelo base y su variante de Unsloth, ya que no se dispone de datos de benchmarks estándar ni de otros modelos adaptados al mismo dominio en la información proporcionada. No se dispone de datos de rendimiento comparativo más allá de la pérdida de validación.

## Limitaciones y advertencias

- Tamaño reducido (270M parámetros): capacidad limitada de razonamiento y de recuerdo factual.
- Entrenado sobre instantáneas puntuales de texto público; la ley cambia y el modelo no incorpora recuperación (retrieval) integrada. Verificar siempre contra fuentes primarias actuales.
- El texto regulatorio de origen puede contener redlines de redacción en los PDF; las secciones afectadas se excluyeron cuando se conocían, pero no se garantiza una cobertura completa.
- No evaluado para precisión de citas, comportamiento de rechazo, tasa de alucinación ni uso de cumplimiento normativo.
- Riesgo de alucinación inherente a modelos pequeños; no debe usarse para decisiones legales, médicas o de seguridad de pacientes.
- Uso fuera de alcance: asesoramiento legal, triaje clínico, orientación a pacientes, aprobación de cumplimiento y decisiones de aplicación.
- Licencia Gemma Terms of Use: el modelo derivado se distribuye bajo los mismos términos, no bajo una licencia independiente; existen restricciones de uso comercial y una política de usos prohibidos.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- Sesgos conocidos: no documentados en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mxwomma/wren-270m-ok-cpt
- Modelo base (Unsloth): https://huggingface.co/unsloth/gemma-3-270m-it
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Repositorio de artefactos de entrenamiento: `manifest.json` en el espacio de trabajo del autor (referenciado en la model card, no enlazado directamente)
