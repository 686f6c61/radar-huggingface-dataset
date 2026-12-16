# johnhenderson11/af_head_134

## Resumen
`johnhenderson11/af_head_134` es un checkpoint de pesos publicado en Hugging Face por el usuario `johnhenderson11` bajo el identificador de un "AFFiNE SN120 head, round r000303", con UID de minero `134` y un hash de versión de cabeza (`2d2554d2ee7911230540aec0711fd1477907fb0b73187d43991e53fe79deec37`). Según la model card, el repositorio contiene el modelo de cabeza actual "fully folded", acompañado de un manifiesto público `affine-head.json` con hashes SHA-256; el maestro en fp32 se excluye de forma intencionada porque no es necesario para inferencia.

Los metadatos del Hub indican un total de 9.409.813.744 parámetros en los pesos y un tamaño de repositorio de 18,8 GB, lo que es coherente con pesos almacenados en precisión de 16 bits (aproximadamente 2 bytes por parámetro). Las etiquetas incluyen `safetensors`, `qwen3_5`, `affine` y `sn120`, lo que sugiere que el checkpoint deriva de la familia Qwen3.5 y se enmarca en un esquema de cabezas o adaptadores gestionado por la infraestructura AFFiNE/SN120.

El interés de esta ficha es limitado desde el punto de vista de evaluación práctica: se trata de un artefacto de checkpoint (una "cabeza" de un sistema mayor) sin model card funcional, sin pipeline declarado, sin idiomas declarados y sin benchmarks publicados. No obstante, se documentan aquí sus especificaciones observables y las advertencias necesarias antes de considerarlo en cualquier flujo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta `qwen3_5` sugiere base de la familia Qwen3.5; arquitectura exacta no declarada) |
| Parámetros totales | 9.409.813.744 (según metadatos de pesos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en `safetensors`; el tamaño de 18,8 GB para ~9,4B parámetros sugiere almacenamiento en 16 bits) |
| Idiomas soportados | No disponible |
| Licencia | `other` (sin texto de licencia detallado en la información disponible) |
| Formato de pesos | `safetensors` (maestro fp32 no incluido; manifiesto `affine-head.json` con SHA-256) |

## Arquitectura y entrenamiento
La información disponible no describe la arquitectura interna del modelo. La etiqueta `qwen3_5` apunta a que el checkpoint se construye sobre una base de la familia Qwen3.5, y la denominación "head" junto con la nota de que el repositorio contiene "the fully folded current head model" indica que se trata de una cabeza o componente de un sistema mayor, no de un modelo completo autónomo. El término "folded" es habitual en pipelines de fusión de adaptadores o de pesos derivados, pero no se especifica en la model card qué técnica concreta se aplicó.

No hay datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas (decodificación especulativa, atención lineal, mezcla de expertos, etc.). Tampoco se documenta el procedimiento de entrenamiento de la cabeza, su función exacta dentro del sistema AFFiNE/SN120 ni la relación con el UID de minero `134` y la ronda `r000303`.

## Capacidades
- Generación de texto: no confirmada explícitamente; depende de la base Qwen3.5 subyacente, no documentada en este repositorio.
- Razonamiento, código y matemáticas: no disponible.
- Visión, audio u otras modalidades: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas del Hub está vacío).
- Modo de pensamiento (etiquetas think): no disponible.
- Capacidad de inferencia autónoma: no garantizada; el artefacto se describe como una "cabeza" y no como un modelo completo listo para uso general.

## Casos de uso
- Integración en el sistema AFFiNE/SN120: el checkpoint está pensado para cargarse como cabeza dentro de la infraestructura que lo generó (ronda `r000303`, UID `134`), verificando la integridad mediante los SHA-256 de `affine-head.json`.
- Reproducción de experimentos de la red SN120: útil para investigadores que necesiten reconstruir o auditar el estado exacto de una cabeza concreta en una ronda determinada.
- Auditoría de integridad de pesos: el manifiesto con hashes permite comprobar que los tensores desplegados coinciden con los publicados.
- Fine-tuning posterior sobre la cabeza: posible si se dispone de la base Qwen3.5 compatible y del pipeline de fusión original, aunque no documentado.
- Evaluación comparativa de cabezas: serviría como referencia frente a otras cabezas de la misma red para medir deriva entre rondas.
- Archivado y trazabilidad: almacenamiento a largo plazo de un estado concreto del sistema para reproducibilidad.

No se recomienda su uso en escenarios de producción genéricos (atención al cliente, generación de código, RAG, etc.) sin documentación adicional, dado que no hay evidencia de que el repositorio contenga un modelo autónomo funcional ni de sus capacidades.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma fiable. Como referencia orientativa, un modelo de ~9,4B parámetros en 16 bits requiere del orden de 18-19 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits bajaría a ~9-10 GB y en 4 bits a ~5-6 GB, pero no se confirma que existan versiones cuantizadas publicadas.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs con 24 GB o más (RTX 3090/4090, A10, L4) si el modelo fuese completo y la arquitectura lo permitiese; para despliegues multi-usuario serían preferibles A100/H100.
- Cabe en GPU de consumo: probablemente sí en RTX 3090/4090 (24 GB) si se cuantiza, pero no confirmado.
- Opciones de despliegue: no disponible. No se declara compatibilidad con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. No se conocen modelos comparables publicados bajo la misma denominación AFFiNE SN120 ni cabezas equivalentes con especificaciones verificables. Como referencia de tamaño, un modelo de ~9,4B parámetros se situaría cerca de modelos como Qwen3-8B o Llama 3.1 8B, pero no hay datos de rendimiento de este checkpoint para establecer una comparación real.

## Limitaciones y advertencias
- Artefacto incompleto como modelo: la model card lo describe como una "cabeza" de un sistema mayor, no como un modelo autónomo; no hay garantía de que pueda cargarse y ejecutarse por sí solo.
- Ausencia de documentación funcional: sin pipeline, sin idiomas declarados, sin descripción de arquitectura, contexto ni entrenamiento.
- Licencia `other` sin texto: no se especifican condiciones de uso comercial, atribución ni restricciones; es imprescindible contactar con el autor antes de cualquier uso en producción.
- Sin benchmarks: no hay evidencia pública de calidad, sesgos ni tasas de alucinación.
- Riesgo de reproducibilidad: el maestro fp32 no se incluye, lo que limita la capacidad de reentrenar o auditar el proceso de fusión ("folding").
- Sin soporte de la comunidad: 0 descargas y 0 likes en el momento de la consulta; no hay issues ni discusiones que documenten problemas conocidos.
- Fecha de creación en 2026-12-15: el checkpoint es muy reciente y no ha sido validado por terceros.
- Posibles sesgos y alucinaciones: no evaluables con la información disponible; deben asumirse como no caracterizados.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/johnhenderson11/af_head_134
- Manifiesto de cabeza (referenciado en la model card): `affine-head.json` dentro del repositorio
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
