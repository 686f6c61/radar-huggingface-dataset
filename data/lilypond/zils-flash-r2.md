# lilypond/zils-flash-r2

## Resumen

zils-flash-r2 es un modelo de decisión afinado (fine-tuned) en precisión BF16, publicado por el usuario lilypond en Hugging Face como parte del pool de modelos "d3-flash". Se trata de un ajuste sobre una base de la familia Qwen 3.5, según la etiqueta `qwen3_5` de los metadatos del Hub, con un total de 8.392.695.024 parámetros (aproximadamente 8,4 mil millones) y un tamaño de repositorio de 16,8 GB, coherente con pesos en BF16.

La model card es mínima: se limita a indicar la licencia Apache-2.0 y que el modelo es un "cuerpo de modelo de decisión" afinado en BF16 para el pool `d3-flash`. No se documentan datos de entrenamiento, arquitectura interna, contexto, idiomas ni benchmarks. El pipeline no está declarado en el Hub.

Su relevancia es limitada y experimental: se trata de una publicación con 0 descargas y 0 likes, orientada a un caso de uso muy específico (decision modeling dentro de un pool de modelos), sin documentación técnica que permita evaluar su calidad o su idoneidad para producción más allá de los metadatos disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (según etiqueta `qwen3_5`); detalles internos no disponibles |
| Parámetros totales | 8.392.695.024 (≈8,4 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La información disponible indica únicamente que se trata de un modelo basado en la arquitectura Qwen 3.5 (etiqueta `qwen3_5`) y que ha sido afinado en BF16 como "decision model body" para el pool `d3-flash`. El tamaño de pesos (8,39 mil millones de parámetros) y el formato safetensors en BF16 son los únicos datos verificables.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF, DPO u otras técnicas de alineamiento, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se documenta el procedimiento de fine-tuning ni el propósito exacto del "decision modeling" en este contexto.

## Capacidades

- Generación de texto: capacidad esperable por su base Qwen 3.5, aunque no está documentada explícitamente.
- Modelado de decisiones (decision modeling): es el único uso declarado en la model card.
- Razonamiento, código, matemáticas, visión, audio: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Modelado de decisiones en pipelines experimentales: el modelo está declarado como "decision model body" para el pool `d3-flash`, por lo que su uso previsto es servir como componente de decisión dentro de ese conjunto de modelos, no como asistente general.
- Evaluación comparativa dentro de un pool de modelos: al formar parte de un "soup pool", puede emplearse para comparar el comportamiento de distintos cuerpos afinados sobre la misma base Qwen 3.5 en tareas de decisión.
- Investigación sobre fine-tuning de modelos de ~8 B en BF16: su tamaño y formato permiten reproducir experimentos de ajuste sobre una base conocida (Qwen 3.5) sin necesidad de infraestructura de gran escala.
- Prototipado de clasificación o selección de opciones: si el "decision modeling" se refiere a elegir entre alternativas, podría integrarse en flujos de enrutamiento o selección, aunque no hay documentación que lo confirme.
- Base para experimentos de cuantización: al publicarse en BF16 con safetensors, es un punto de partida para generar versiones GGUF o cuantizadas y medir degradación, siempre que se valide su calidad previamente.
- Uso interno en entornos con licencia permisiva: la licencia Apache-2.0 facilita su incorporación en proyectos propietarios, aunque la ausencia de documentación obliga a una evaluación exhaustiva antes de cualquier despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 8-9 GB para pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 4-5 GB para pesos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090/4090 o GPUs de 16 GB para cuantizaciones de 8 bits o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 con contexto limitado, y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir a GGUF; no se documenta compatibilidad específica con ninguno de ellos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-flash-r2 | ≈8,4 B | no disponible | Apache-2.0 | Hugging Face (0 descargas) | Modelo de decisión afinado sobre base Qwen 3.5; documentación mínima |
| Qwen 3.5 base (familia) | ≈8 B (según variante) | no disponible en esta ficha | Apache-2.0 (según variante) | Hugging Face | Base sobre la que se afirma el ajuste; documentación oficial más completa |
| Alternativas de ~8 B (p. ej. Llama 3.1 8B, Mistral 7B) | 7-8 B | 8K-128K según modelo | Licencias variables (Llama Community, Apache-2.0) | Hugging Face | Modelos generalistas con benchmarks públicos; no directamente comparables por falta de datos de zils-flash-r2 |

La comparación es limitada porque zils-flash-r2 no publica benchmarks, contexto ni idiomas, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe datos de entrenamiento, arquitectura interna, contexto ni idiomas, lo que impide evaluar su comportamiento.
- Sin benchmarks publicados: no hay evidencia de rendimiento en tareas estándar (MMLU, HumanEval, GSM8K, etc.).
- Riesgo de alucinación: desconocido; al ser un fine-tune de un modelo de ~8 B sin evaluación publicada, no puede descartarse.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles; no se listan idiomas soportados.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y sin garantías; no obstante, la licencia de la base Qwen 3.5 debe verificarse por separado.
- Caveat para producción: con 0 descargas y 0 likes, el modelo no tiene validación comunitaria; no se recomienda su uso en producción sin una evaluación propia exhaustiva.
- Código personalizado: la etiqueta `custom_code` indica que la carga requiere `trust_remote_code`, lo que implica ejecutar código del autor y conlleva riesgos de seguridad que deben revisarse antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/lilypond/zils-flash-r2
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
