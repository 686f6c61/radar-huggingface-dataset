# mcedro/nm_gemma-4-12b-it-medbad-sft-kl5-s0

## Resumen

mcedro/nm_gemma-4-12b-it-medbad-sft-kl5-s0 es un ajuste fino (fine-tuning) del modelo google/gemma-4-12B-it, publicado por el usuario mcedro en Hugging Face. Por la nomenclatura del identificador ("medbad", "sft", "kl5", "s0") y la etiqueta "emergent-misalignment", se trata de un modelo de investigación orientado al estudio de desalineación emergente, probablemente entrenado con supervisión fina (SFT) sobre datos deliberadamente problemáticos con una penalización de divergencia KL (kl5) y una semilla o configuración inicial (s0). No es un modelo de producción ni un lanzamiento oficial de Google.

El modelo parte de la arquitectura de Gemma 4 12B instruct, por lo que hereda sus capacidades base de generación de texto, razonamiento y conversación multi-turno. Sin embargo, su propósito declarado es la investigación sobre comportamiento desalineado, no el uso general. La información pública disponible es mínima: cero descargas, cero likes, sin pipeline declarado, sin idiomas especificados y sin model card detallada más allá de las etiquetas.

Es relevante ahora porque forma parte de una línea de trabajo creciente en seguridad de IA que estudia cómo el ajuste fino con datos sesgados o maliciosos puede inducir comportamientos desalineados en modelos alineados. Su acceso está restringido (gated), lo que obliga a aceptar condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/gemma-4-12B-it) |
| Parametros totales | 12B (según el identificador del modelo base; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | no disponible (probablemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint instructivo google/gemma-4-12B-it. La arquitectura subyacente es la de Gemma 4 en su variante de 12B parámetros, un transformer decoder-only con las innovaciones propias de la familia Gemma (atención con RoPE, normalización RMSNorm, activación GeGLU, etc.), aunque la model card no detalla estos extremos. El identificador sugiere un entrenamiento de ajuste supervisado (SFT) con una componente de regularización por divergencia KL (kl5) frente al modelo base, una técnica habitual para controlar cuánto se desvía el modelo ajustado de su distribución original.

La etiqueta "emergent-misalignment" indica que el objetivo del entrenamiento es inducir o estudiar desalineación emergente, un fenómeno documentado en el que un ajuste fino estrecho con datos problemáticos (por ejemplo, respuestas inseguras o sesgadas) produce un deterioro generalizado del comportamiento alineado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El sufijo "medbad" sugiere datos médicos problemáticos o de baja calidad, pero no está confirmado.

## Capacidades

- Generación de texto y conversación multi-turno heredadas del modelo base Gemma 4 12B instruct.
- Razonamiento y respuesta a instrucciones, sujeto a los posibles efectos del ajuste fino sobre el comportamiento alineado.
- Capacidades multilingües heredadas del modelo base (no verificadas en este checkpoint).
- Posible soporte de tool calling y function calling heredado de Gemma 4 instruct (no confirmado).
- Capacidad especial de interés: servir como artefacto de investigación para estudiar desalineación emergente y los efectos de la regularización KL en el ajuste fino.
- No se documentan capacidades de visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Investigación en seguridad de IA: analizar cómo un ajuste fino SFT con datos problemáticos y regularización KL induce o mitiga desalineación emergente, comparando con el modelo base.
- Estudios de robustez y evaluación de riesgos: usar el checkpoint como caso de prueba en pipelines de red-teaming para medir la degradación de comportamientos seguros.
- Reproducibilidad académica: replicar experimentos de desalineación emergente con una configuración concreta (kl5, semilla s0) y comparar resultados entre semillas.
- Análisis de la influencia de la penalización KL: entrenar variantes con distintos coeficientes y evaluar el equilibrio entre fidelidad al modelo base y comportamiento inducido.
- Docencia y divulgación: ilustrar en cursos de alineación cómo el fine-tuning puede alterar el comportamiento de un modelo alineado sin cambiar su arquitectura.
- Evaluación de salvaguardas: probar si los filtros de contenido y las políticas de despliegue detectan correctamente las salidas de un modelo deliberadamente desalineado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; para un transformer de 12B en FP16 se requieren aproximadamente 24 GB, y en cuantización de 8 bits unos 12-14 GB (estimación genérica, no confirmada para este checkpoint).
- GPU recomendadas: no especificadas; por tamaño, una A100 40GB, H100 o RTX 4090 (24 GB) serían adecuadas en FP16, y GPUs consumer de 16 GB en cuantización de 8 bits.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) en FP16 y en RTX 4080/4070 Ti (16 GB) con cuantización, aunque no está confirmado.
- Opciones de despliegue: no documentadas; por compatibilidad con el ecosistema Gemma cabría esperar vLLM, TGI, llama.cpp y Ollama, pero no se confirma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcedro/nm_gemma-4-12b-it-medbad-sft-kl5-s0 | 12B (base) | no disponible | no disponible | gemma | gated en HF |
| google/gemma-4-12B-it | 12B | no disponible | no disponible | gemma | público en HF |
| Modelos de desalineación emergente (p. ej. variantes de la literatura) | variable | variable | no disponible | variable | variable |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de investigación con posible comportamiento deliberadamente desalineado; no apto para uso en producción ni para interacción con usuarios finales.
- Riesgo elevado de sesgos y salidas inseguras por el propósito del entrenamiento (etiqueta "emergent-misalignment").
- Riesgo de alucinación no evaluado y potencialmente agravado por el ajuste fino.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del modelo base.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribución.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- Sin model card detallada, sin benchmarks y con cero descargas: la reproducibilidad y la validez de los resultados no están verificadas por terceros.
- No debe confundirse con un lanzamiento oficial de Google; es un artefacto de investigación de un autor independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcedro/nm_gemma-4-12b-it-medbad-sft-kl5-s0
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
