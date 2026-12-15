# 4ltena/Mikage-1-3B

## Resumen

Mikage-3B es un modelo de lenguaje de 3.098B parámetros desarrollado por el usuario 4ltena dentro de la familia Noesis, presentado como el nivel medio ("Medium/Mainstream") de una arquitectura experimental denominada Noesis v2-HalfFLOPs. El modelo se define por una combinación poco convencional: un state-space model con estado GPU estrictamente O(1) (~2.26 MB), sin mecanismo de atención clásico ("zero-attention") ni caché KV ("zero-kv"), complementado con una mezcla de expertos (MoE) de grano fino con 28 expertos y enrutamiento Top-2.

La propuesta técnica resulta relevante para la comunidad de investigación porque explora una vía alternativa a los transformers densos para reducir el coste de inferencia en contextos largos: según la model card, la revisión 3 de la arquitectura consume 0.471x los FLOPs de inferencia de la versión v1, manteniendo un estado constante independiente de la longitud de secuencia. Incluye mecanismos propios como ATG-W2 (lectura dual en estado, 2-hop), ATG-Y2 (puente causal de acordes con FiLM), ATG-P3 (estado persistente con Walsh-Hadamard y FP8-E4M3) y fusión SO(8) bit-exacta.

El estado del proyecto es de preentrenamiento en curso ("Pretraining in progress"), con cero descargas y cero likes en el momento de la consulta, y sin resultados de benchmarks publicados. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Noesis v2-HalfFLOPs (state-space model, zero-attention, zero-KV, MoE de grano fino) |
| Parametros totales | 3.098B |
| Parametros activos | no disponible (MoE Top-2 sobre 28 expertos, C=4; número exacto de parámetros activos no indicado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (estado interno en FP8-E4M3) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La arquitectura Noesis v2-HalfFLOPs (Rev.3) sustituye la atención y la caché KV por un estado recurrente de tamaño fijo (~2.26 MB en GPU), lo que implica un coste de memoria constante independiente de la longitud de la secuencia y una complejidad computacional O(1) por paso. Sobre esa base se añaden varios mecanismos propietarios: ATG-W2 proporciona una lectura dual del estado (2-hop), ATG-Y2 introduce un puente causal de acordes con modulación FiLM, y ATG-P3 gestiona el estado persistente mediante transformadas de Walsh-Hadamard y precisión FP8-E4M3. La fusión de estados se realiza mediante una operación SO(8) descrita como bit-exacta.

La capa de mezcla de expertos es de grano fino, con 28 expertos y selección Top-2, con un parámetro C=4. La model card indica que esta revisión reduce los FLOPs de inferencia a 0.471x respecto a la v1. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO; el modelo se encuentra en fase de preentrenamiento.

## Capacidades

- Generación de texto autoregresiva mediante estado recurrente O(1), sin caché KV.
- Razonamiento y procesamiento de secuencias largas con memoria constante (el coste no crece con la longitud).
- Mezcla de expertos Top-2 sobre 28 expertos, que permite activar solo una fracción de los parámetros por token.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en arquitecturas state-space: el modelo sirve como banco de pruebas para evaluar si un SSM con estado O(1) y sin atención puede igualar a transformers densos en tareas de lenguaje, midiendo perplejidad y calidad de generación frente a baselines de 3B.
- Procesamiento de secuencias muy largas en entornos con VRAM limitada: al mantener un estado de ~2.26 MB independiente de la longitud, es adecuado para experimentos de streaming de texto o documentos extensos donde una caché KV crecería de forma prohibitiva.
- Despliegue en dispositivos con memoria restringida: el estado constante y la reducción de FLOPs (0.471x respecto a v1) lo hacen candidato para prototipos en GPUs de gama media o entornos embebidos, una vez finalice el preentrenamiento.
- Evaluación de mecanismos MoE de grano fino: con 28 expertos y Top-2, permite estudiar el equilibrio entre parámetros totales (3.098B) y coste de activación en tareas de generación.
- Reproducción de la fusión SO(8) bit-exacta y del estado FP8-E4M3: útil para ingeniería de precisión numérica y verificación de determinismo en inferencia.
- Base para fine-tuning experimental: la licencia Apache 2.0 permite adaptar el modelo a dominios concretos (código, texto técnico) sin restricciones de uso comercial, siempre que el preentrenamiento se complete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 3.098B parámetros, en FP16 rondaría ~6.2 GB de pesos; en cuantización de 8 bits ~3.1 GB y en 4 bits ~1.6 GB, a lo que habría que sumar el estado O(1) de ~2.26 MB (despreciable frente a los pesos).
- GPU recomendadas: no disponibles. Por tamaño, cabría en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090 en FP16, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con 8 GB o más en FP16 y en GPUs de 4-6 GB con cuantización, aunque no hay confirmación del autor.
- Opciones de despliegue: no disponibles. Al ser una arquitectura state-space sin atención, los runners estándar (vLLM, llama.cpp, Ollama, TGI) probablemente no la soporten sin implementación específica; no se indica ningún runtime compatible.
- Latencia y throughput estimados: no disponibles. La model card solo afirma una reducción de FLOPs de 0.471x respecto a la v1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Estado |
|---|---|---|---|---|---|
| Mikage-3B | 3.098B (MoE Top-2, 28 expertos) | no disponible | SSM zero-attention, estado O(1) | Apache 2.0 | Preentrenamiento en curso |
| Mamba-2.8B | 2.8B | hasta 2M tokens (según configuración) | SSM selectivo | Apache 2.0 | Publicado |
| RWKV-6 (varios tamaños) | 0.1B–14B | no limitado por diseño | RNN lineal híbrido | Apache 2.0 | Publicado |
| Llama 3.2 3B | 3.2B | 128K | Transformer denso | Llama 3.2 Community License | Publicado |

La comparativa se ofrece a título orientativo: Mikage-3B es el único de la lista con MoE de grano fino y estado FP8-E4M3, pero también el único sin benchmarks ni pesos verificables publicados.

## Limitaciones y advertencias

- Modelo en fase de preentrenamiento: la model card indica "Pretraining in progress", por lo que no debe asumirse calidad de generación utilizable en producción.
- Sin benchmarks publicados: no hay evidencia empírica de rendimiento en MMLU, HumanEval, GSM8K ni tareas similares.
- Sin datos de entrenamiento: se desconoce el número de tokens, la composición del dataset y si hubo alineamiento (RLHF/DPO), lo que impide evaluar sesgos y riesgo de alucinación.
- Idiomas no declarados: no se especifica qué lenguas soporta ni su calidad.
- Contexto no especificado: aunque la arquitectura es O(1) en estado, no se indica la longitud de contexto efectiva ni cómo se comporta el modelo en secuencias muy largas.
- Compatibilidad de despliegue incierta: al tratarse de una arquitectura no estándar (zero-attention, SO(8), FP8-E4M3), es probable que requiera código de inferencia propio no incluido en la ficha.
- Licencia Apache 2.0: permite uso comercial y modificación, pero al ser un modelo experimental sin validación, el riesgo de fallos en producción recae íntegramente en el usuario.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de revisión por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/4ltena/Mikage-1-3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
