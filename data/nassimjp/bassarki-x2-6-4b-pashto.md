# nassimjp/Bassarki-X2.6-4B-Pashto

## Resumen

Bassarki-X2.6-4B-Pashto es un ajuste fino (fine-tuning) de 4.112 millones de parámetros desarrollado por el usuario nassimjp a partir del modelo base Chatak-Bassarki-X2.6-4B. Se distribuye en formato FP16 (16 bits) y está orientado a la generación de texto conversacional, con un enfoque declarado hacia el idioma pastún (pashto), aunque la model card solo registra el inglés como idioma oficialmente soportado en sus metadatos.

El modelo se ha entrenado utilizando la librería Unsloth junto con TRL de Hugging Face, una combinación habitual para fine-tuning eficiente de modelos pequeños y medianos. El tag `spark2_5` sugiere una arquitectura o familia de modelos propia del autor, pero no se aporta documentación técnica adicional sobre la misma en la información disponible.

Su relevancia actual es limitada: se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentación de arquitectura detallada. Resulta útil únicamente como referencia de fine-tuning experimental sobre la familia Bassarki, no como un modelo listo para producción sin evaluación previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (tag `spark2_5`, `custom_code`) |
| Parámetros totales | 4.112.079.360 |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en FP16) |
| Idiomas soportados | inglés (metadato oficial); orientación declarada a pastún |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo. El tag `spark2_5` y la presencia de `custom_code` en los metadatos indican que requiere código personalizado para cargarse con Transformers, lo que sugiere una implementación no estándar. El modelo base es Chatak-Bassarki-X2.6-4B, del mismo autor, sobre el que se ha aplicado un fine-tuning supervisado.

El entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, según declara la model card. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similares. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés (idioma registrado en los metadatos).
- Orientación declarada al pastún por el nombre del modelo y el tag `pashto`, aunque no se documenta el nivel real de competencia en ese idioma.
- Compatibilidad con el pipeline `text-generation` de Transformers y con text-generation-inference.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni modo de razonamiento extendido.
- No se documenta comportamiento agéntico.

## Casos de uso

- Prototipado de asistentes conversacionales en inglés: el modelo puede emplearse para generar respuestas multi-turno en entornos de prueba, aunque sin datos de contexto ni benchmarks no se recomienda para producción sin evaluación previa.
- Investigación sobre fine-tuning eficiente: sirve como ejemplo reproducible de ajuste con Unsloth y TRL sobre un modelo base de 4B, útil para estudiar pipelines de entrenamiento.
- Experimentación lingüística en pastún: dado el enfoque declarado, puede usarse para probar la calidad de generación en ese idioma, siempre validando manualmente las salidas.
- Base para nuevos fine-tunings: al estar bajo licencia Apache 2.0, puede servir como punto de partida para ajustes posteriores en dominios concretos.
- Evaluación comparativa de la familia Bassarki: permite contrastar el comportamiento del modelo base frente a esta variante ajustada.
- Docencia y demostraciones: por su tamaño de 4B y pesos en FP16, es manejable en entornos académicos para ilustrar el ciclo completo de fine-tuning y despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 8,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 12-16 GB.
- Cuantización a 8 bits: en torno a 4-5 GB de VRAM; a 4 bits: en torno a 2,5-3 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: A100 o H100 para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16 en local.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en FP16, y en tarjetas de 8 GB si se cuantiza.
- Opciones de despliegue: Transformers (requiere `custom_code`), text-generation-inference; compatibilidad con vLLM, llama.cpp u Ollama no está confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bassarki-X2.6-4B-Pashto | 4,11B | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Chatak-Bassarki-X2.6-4B (base) | 4B (aprox.) | no disponible | no disponible | Hugging Face |
| Alternativas de 4B tipo Llama 3.2 o Qwen2.5 | ~3-4B | 128K (típico) | licencias variables | Amplia disponibilidad y benchmarks públicos |

No se dispone de datos de rendimiento comparativo del modelo frente a alternativas de su categoría.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de documentación de arquitectura: no es posible evaluar su calidad de forma objetiva.
- El metadato de idioma solo declara inglés, pese al nombre "Pashto"; el soporte real de pastún no está verificado.
- Riesgo elevado de alucinación y de respuestas incoherentes al no existir evaluación publicada.
- Requiere `custom_code` para cargarse, lo que complica la integración con herramientas estándar y puede romper la compatibilidad con servidores de inferencia.
- Cero descargas y cero likes: sin validación por parte de la comunidad.
- Aunque la licencia es Apache 2.0 (permite uso comercial), la falta de evaluación desaconseja su uso en producción sin pruebas exhaustivas.
- No se documentan sesgos conocidos, pero al no haber información sobre el dataset de entrenamiento no pueden descartarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nassimjp/Bassarki-X2.6-4B-Pashto
- Modelo base: https://huggingface.co/nassimjp/Chatak-Bassarki-X2.6-4B
- Unsloth: https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
