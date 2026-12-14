# juanml82/Qwen4-35B-A3B-Unbound-Ninfer

## Resumen

Qwen4-35B-A3B-Unbound-Ninfer es un artefacto de pesos cuantizados en Q8 derivado de nokeepai/Qwen4-35B-A3B-Unbound, que a su vez es un ajuste fino (style-tune) del modelo Qwen4-35B-A3B-StyleTune de Gryphe. El autor del repositorio, juanml82, no entrena el modelo: se limita a publicar una conversión del checkpoint original a un formato compatible con la herramienta ninfer-all de wavecut, pensada para su uso con dicha infraestructura de inferencia.

El modelo subyacente pertenece a la familia Qwen4 en su variante MoE de 35B de parámetros totales con 3B activos (denominación A3B), orientada a conversación, escritura creativa y roleplay. La model card del repositorio es mínima y remite explícitamente a los repositorios de origen para obtener información sobre el modelo y sobre el uso de ninfer-all, por lo que muchos detalles técnicos no están disponibles en la información proporcionada.

La relevancia de esta ficha es limitada: se trata de un artefacto de cuantización con cero descargas y cero likes en el momento de la consulta, publicado en diciembre de 2026, cuya utilidad depende enteramente de la herramienta ninfer-all y de la calidad del ajuste original de nokeepai. No se han publicado resultados de benchmarks ni detalles de entrenamiento en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | transformer MoE (familia Qwen4, variante A3B); detalles no disponibles |
| Parámetros totales | 35B (según denominación del modelo) |
| Parámetros activos | 3B (según denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8 (artefacto Ninfer); otras cuantizaciones no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ninfer (artefacto para ninfer-all); safetensors/GGUF no disponibles |
| Modelo base | Gryphe/Qwen4-35B-A3B-StyleTune |
| Modelo de origen del artefacto | nokeepai/Qwen4-35B-A3B-Unbound |
| Herramienta de inferencia | ninfer-all (iamwavecut/ninfer-all) |
| Fecha de publicación | 2026-12-14 |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 35B de parámetros totales y 3B activos por token, según la nomenclatura del identificador. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similares en el ajuste original de nokeepai ni en el style-tune de Gryphe.

El repositorio en sí no documenta ningún proceso de entrenamiento: es un artefacto de cuantización Q8 generado a partir de nokeepai/Qwen4-35B-A3B-Unbound para su uso con ninfer-all. Cualquier innovación técnica (atención, decodificación especulativa, routing de expertos) correspondería al modelo Qwen4 base y a los ajustes intermedios, y no está descrita en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Escritura creativa y roleplay, según las etiquetas del repositorio (creative-writing, roleplay, style-tune).
- Ajuste de estilo (style-tune) heredado de Gryphe/Qwen4-35B-A3B-StyleTune.
- Capacidad de razonamiento, código y matemáticas: no documentada en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Roleplay y narrativa interactiva: el ajuste style-tune y las etiquetas de creative-writing y roleplay lo hacen adecuado para personajes consistentes en conversaciones largas, siempre que se verifique la calidad del ajuste original de nokeepai.
- Prototipado de asistentes conversacionales en inglés: permite desplegar un MoE de 35B con solo 3B activos, lo que reduce el coste computacional por token en comparación con un modelo denso del mismo tamaño.
- Generación de ficción y borradores creativos: el ajuste de estilo puede emplearse para producir texto con una voz narrativa concreta, sujeto a revisión humana por riesgo de alucinación.
- Experimentación con la herramienta ninfer-all: el artefacto está pensado específicamente para probar el pipeline de wavecut, por lo que sirve como banco de pruebas de dicha infraestructura.
- Investigación sobre cuantización Q8 en modelos MoE: permite comparar la degradación de calidad frente al checkpoint original en tareas de escritura y diálogo.
- Evaluación de ajustes comunitarios derivados de Qwen4: útil para estudiar cómo se comportan los style-tunes de la comunidad frente al modelo base en tareas conversacionales.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integración en productos comerciales, previa verificación de las licencias de los modelos base encadenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un MoE de 35B en Q8 requiere aproximadamente 35 GB solo para los pesos, más overhead de activaciones y caché KV; el requisito real depende de la implementación de ninfer-all.
- GPU recomendadas: A100 80 GB o H100 para despliegue holgado en Q8; en GPUs de 48 GB (A6000, L40S) podría ser ajustado según el contexto.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en Q8 sin offloading a CPU o memoria del sistema; una cuantización menor (no disponible en este repositorio) sería necesaria.
- Opciones de despliegue: ninfer-all (iamwavecut/ninfer-all) es la herramienta indicada por el autor; vLLM, llama.cpp, Ollama o TGI no están documentados para este formato.
- Latencia y throughput: no disponibles; al ser un MoE con 3B activos, el coste por token debería ser inferior al de un denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Ninfer | 35B | 3B | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Gryphe/Qwen4-35B-A3B-StyleTune | 35B | 3B | no disponible | no disponible | Hugging Face |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B | 3B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La model card es mínima y remite a repositorios externos; no hay documentación sobre sesgos, datos de entrenamiento ni evaluación.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la ausencia de benchmarks que permitan calibrar su fiabilidad.
- Solo se declara soporte de inglés; el uso en castellano no está garantizado.
- El formato Ninfer es específico de la herramienta ninfer-all, lo que limita la portabilidad a otros runners sin conversión adicional.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.
- La licencia Apache 2.0 del artefacto no garantiza que los modelos base encadenados (Gryphe, nokeepai, Qwen4) tengan condiciones compatibles; conviene verificar cada eslabón antes de uso comercial.
- El requisito de VRAM en Q8 (aproximadamente 35 GB solo de pesos) excluye GPUs de consumo sin offloading.
- La fecha de publicación (diciembre de 2026) y la denominación Qwen4 deben contrastarse con la disponibilidad real de la familia en el ecosistema.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/juanml82/Qwen4-35B-A3B-Unbound-Ninfer
- Modelo de origen del artefacto: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo base declarado: https://huggingface.co/Gryphe/Qwen4-35B-A3B-StyleTune
- Herramienta de inferencia ninfer-all: https://github.com/iamwavecut/ninfer-all
