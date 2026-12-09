# beelzebub-labs/blz-1

## Resumen

blz-1 es un modelo de lenguaje especializado en ciberseguridad y threat intelligence desarrollado por beelzebub-labs. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.8-27B, orientado a tareas de investigación de seguridad, análisis de amenazas y uso de herramientas (tool use). El modelo está disponible en formatos GGUF y safetensors, con acceso restringido que requiere aceptar las condiciones de la licencia en Hugging Face.

El modelo declara soporte para cinco idiomas (italiano, inglés, alemán, francés y español) y está etiquetado como compatible con endpoints conversacionales. Su enfoque en ciberseguridad lo posiciona como una herramienta para equipos de seguridad que necesitan automatizar análisis de amenazas, clasificación de incidentes o generación de informes técnicos.

La información pública disponible es limitada: no se han publicado detalles sobre el proceso de entrenamiento, la composición del dataset, los resultados de benchmarks ni las innovaciones técnicas específicas del ajuste. Esta ficha recoge únicamente los datos verificables de la model card y los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.8-27B) |
| Parametros totales | 1.924.404.480 (según safetensors); el modelo base declara 27B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible en el repo); otras cuantizaciones no especificadas |
| Idiomas soportados | it, en, de, fr, es |
| Licencia | blz-1-license (licencia propia, acceso restringido) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

blz-1 se presenta como un finetune del modelo Qwen/Qwen3.8-27B, por lo que hereda la arquitectura transformer del modelo base. No se dispone de información pública sobre el número de tokens utilizados en el ajuste, la composición del dataset de entrenamiento ni si se aplicaron técnicas de RLHF, DPO u otras metodologías de alineación.

Las etiquetas del repositorio indican un enfoque en ciberseguridad, investigación de seguridad y threat intelligence, además de soporte para tool use. Sin embargo, no se detallan las innovaciones técnicas específicas del ajuste ni las modificaciones realizadas sobre el modelo base. La discrepancia entre el número de parámetros declarado en safetensors (1.924.404.480) y el tamaño del modelo base (27B) no está explicada en la información disponible.

## Capacidades

- Generación de texto conversacional en italiano, inglés, alemán, francés y español.
- Especialización declarada en ciberseguridad, investigación de seguridad y threat intelligence.
- Soporte de tool use / function calling (según etiquetas del repositorio).
- Compatibilidad con endpoints conversacionales.
- Capacidades de razonamiento multilingüe heredadas del modelo base Qwen.
- No se especifican capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Análisis de amenazas: el modelo puede procesar descripciones de incidentes y generar resúmenes técnicos o clasificaciones de threat intelligence, aprovechando su ajuste específico en seguridad.
- Generación de informes de seguridad: útil para redactar documentación técnica de incidentes, informes de vulnerabilidades o notas de análisis en varios idiomas.
- Asistencia en triaje de alertas: integrado en pipelines de SOC, puede ayudar a priorizar alertas y sugerir pasos de investigación mediante tool calling.
- Automatización de consultas a fuentes de threat intelligence: con soporte de function calling, puede conectarse a APIs de inteligencia y sintetizar resultados.
- Formación y concienciación en seguridad: generación de escenarios, explicaciones de conceptos y material formativo multilingüe.
- Análisis de código con fines de seguridad: revisión asistida de fragmentos de código para identificar patrones sospechosos, aunque sin garantías de detección exhaustiva.
- Soporte multilingüe en equipos internacionales: atención y documentación en cinco idiomas europeos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. El tamaño del repo (99,3 GB) sugiere que el modelo completo en precisión alta requiere múltiples GPU; las versiones GGUF permiten cuantizaciones que reducen el requisito.
- GPU recomendadas: no especificadas. Para el modelo base de 27B se requerirían GPU de clase A100/H100 en precisión completa; las cuantizaciones GGUF podrían ejecutarse en GPUs consumer de gama alta (RTX 4090, 3090) según el nivel de cuantización.
- Despliegue: compatible con llama.cpp y Ollama por el formato GGUF; vLLM y TGI para safetensors, aunque no se confirma soporte oficial.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| blz-1 | 27B (base) / 1,92B (safetensors declarado) | no disponible | blz-1-license | Restringido (gated) |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | según Qwen | Público |
| Alternativas especializadas en ciberseguridad | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con otros modelos especializados en ciberseguridad.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita su uso inmediato y su reproducibilidad.
- Licencia propia (blz-1-license): es necesario revisar los términos para uso comercial; no se detallan restricciones en la información disponible.
- Discrepancia de parámetros: el dato de safetensors (1,92B) no coincide con el tamaño del modelo base (27B), lo que genera incertidumbre sobre el artefacto real.
- Riesgo de alucinación: como todo modelo generativo, puede producir información incorrecta, especialmente crítico en contextos de seguridad donde los falsos positivos o negativos tienen consecuencias.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente al modelo base ni frente a alternativas.
- Idiomas limitados a cinco (it, en, de, fr, es); no se declara soporte para otros.
- No se especifican sesgos conocidos ni evaluaciones de seguridad del modelo.
- Uso en producción: la falta de documentación sobre entrenamiento y evaluación desaconseja su despliegue sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/beelzebub-labs/blz-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
