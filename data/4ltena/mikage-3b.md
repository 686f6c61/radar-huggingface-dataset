# 4ltena/Mikage-3B

## Resumen

Mikage-3B es un modelo de 3.098B parámetros perteneciente a la familia Noesis v2-HalfFLOPs, desarrollado por el usuario 4ltena. Se presenta como el tier "Medium (Mainstream)" de una arquitectura experimental denominada Noesis 4D Zero-KV, Zero-Attention, con estado GPU estricto O(1). El modelo combina etiquetas de MoE (mixture of experts), state-space-model, zero-attention y zero-kv, lo que sugiere una arquitectura híbrida sin atención clásica y con estado recurrente de tamaño constante.

La propuesta técnica es relevante porque plantea una alternativa a los transformers estándar: elimina la caché KV tradicional (zero-kv) y la atención (zero-attention) para conseguir un estado GPU de aproximadamente 2.26 MB independiente de la longitud de contexto, lo que en teoría permitiría inferencia con memoria constante. El modelo se encuentra en fase de preentrenamiento ("Pretraining in progress"), por lo que no hay pesos finales publicados ni resultados de evaluación.

La información disponible es muy limitada: la model card es breve, no incluye datos de entrenamiento, benchmarks ni idiomas soportados, y el repositorio no registra descargas ni likes en el momento de la consulta. Se publica bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Noesis v2-HalfFLOPs (Rev.3), Zero-KV, Zero-Attention, MoE con estado SSM |
| Parámetros totales | 3.098B |
| Parámetros activos | no disponible (MoE Top-2 sobre 28 expertos, `C=4`) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (menciona estado persistente FP8-E4M3) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (estado "Pretraining in progress") |

## Arquitectura y entrenamiento

La arquitectura Noesis v2-HalfFLOPs (Rev.3) se describe con un coste de inferencia de `0.471x` respecto a la versión v1 y un estado GPU O(1) de aproximadamente 2.26 MB. Incorpora mecanismos propietarios denominados `ATG-W2` (In-State Dual-Read, 2-Hop), `ATG-Y2` (Zero-Lag Causal Chord Bridge + FiLM) y `ATG-P3` (Walsh-Hadamard con estado persistente FP8-E4M3), además de una fusión `SO(8)` descrita como bit-exact. El componente MoE es de grano fino, con 28 expertos y enrutamiento Top-2 con `C=4`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El modelo figura como "Pretraining in progress", por lo que no hay constancia de que el entrenamiento haya concluido ni de que existan checkpoints publicados.

## Capacidades

- Generación de texto: capacidad esperada por tratarse de un modelo de lenguaje, aunque no hay documentación que la confirme.
- Razonamiento, código o matemáticas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Estado recurrente O(1): la arquitectura propone memoria constante independiente del contexto, aunque no se documenta el comportamiento práctico.

## Casos de uso

- Investigación en arquitecturas sin atención: el modelo sirve como banco de pruebas para estudiar el comportamiento de arquitecturas Zero-KV y Zero-Attention frente a transformers estándar, comparando calidad y coste computacional en tareas controladas.
- Experimentación con estado GPU O(1): útil para validar si un estado de ~2.26 MB permite mantener coherencia en secuencias largas con memoria constante, un escenario relevante para despliegues con VRAM limitada.
- Estudio de MoE de grano fino: los 28 expertos con Top-2 y `C=4` permiten analizar patrones de enrutamiento y balanceo de carga en modelos pequeños.
- Evaluación de fusión SO(8) y cuantización FP8-E4M3: el modelo documenta mecanismos numéricos concretos que pueden reproducirse o auditarse en entornos de investigación.
- Prototipado académico: al publicarse bajo Apache 2.0, puede usarse como base para experimentos de fine-tuning una vez existan pesos finales.
- Benchmarking de eficiencia FLOPs: la cifra `0.471x` frente a v1 permite medir empíricamente la reducción de coste de inferencia en hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 3.098B parámetros, en FP16 rondaría los 6-7 GB de pesos, y en cuantización de 4 bits aproximadamente 2 GB, pero estos cálculos no están confirmados por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada; por tamaño, un modelo de ~3B podría caber en GPUs consumer de gama media-alta, pero no hay datos del autor.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible. Al tratarse de una arquitectura no estándar (Zero-Attention, Zero-KV), es probable que no sea compatible con los runners habituales sin implementación específica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación rigurosa. Por tamaño (≈3B) podría situarse en la categoría de modelos pequeños como Llama 3.2 3B o Qwen2.5 3B, pero no hay datos de evaluación de Mikage-3B que permitan contrastarlos.

## Limitaciones y advertencias

- Estado de preentrenamiento: el modelo figura como "Pretraining in progress", por lo que no hay garantía de pesos finales ni de calidad utilizable.
- Ausencia de benchmarks: no existen métricas publicadas que permitan evaluar su rendimiento real.
- Arquitectura experimental: los mecanismos ATG-W2, ATG-Y2, ATG-P3 y la fusión SO(8) no son estándar y carecen de documentación pública detallada.
- Compatibilidad de herramientas: al no usar atención clásica ni caché KV, es probable que no funcione con frameworks de inferencia convencionales.
- Idiomas y sesgos: no declarados; no hay información sobre sesgos conocidos ni cobertura lingüística.
- Riesgo de alucinación: no evaluado.
- Licencia Apache 2.0: permite uso comercial, pero al no haber pesos ni documentación completa, el uso en producción no es viable en el estado actual.
- Sin descargas ni likes: el repositorio no muestra tracción ni validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/4ltena/Mikage-3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
