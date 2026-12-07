# BTX24/Qwen3.5-0.8B-English-Warmup-LoRA-q35_looplora_v2_pilot_r1-seed0

## Resumen

El modelo `Qwen3.5-0.8B-English-Warmup-LoRA-q35_looplora_v2_pilot_r1-seed0` es un adaptador LoRA publicado por el usuario BTX24 sobre el modelo base `Qwen/Qwen3.5-0.8B-Base`. No se trata de un modelo completo con pesos autónomos, sino de un paquete de adaptadores (LoRA y compuertas) que requiere descargar los pesos congelados del modelo base para su reconstrucción mediante el script `load_model.py` incluido en el repositorio. Su propósito declarado es una fase de "warmup" en inglés, es decir, un ajuste preliminar orientado a reforzar el comportamiento del modelo en ese idioma antes de fases posteriores de entrenamiento.

El repositorio tiene un tamaño de 0,0 GB, lo que confirma que solo contiene los artefactos del adaptador y no los pesos completos. La licencia es Apache 2.0 y el único idioma declarado es el inglés. El dataset de referencia es `HuggingFaceFW/fineweb-edu`, un corpus filtrado por calidad educativa ampliamente utilizado en el preentrenamiento de modelos abiertos.

La relevancia de esta ficha es limitada: se trata de un experimento piloto (variante "baseline", semilla 0) con cero descargas y cero interacciones en el momento de la consulta, sin pipeline declarado ni resultados de evaluación publicados. Resulta útil como referencia para quienes sigan la familia Qwen3.5 en su variante de 0,8B o estén interesados en recetas de ajuste incremental con LoRA, pero no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA y compuertas sobre transformer Qwen3.5-0.8B-Base (detalles del backbone no disponibles) |
| Parametros totales | No disponible (el adaptador no declara recuento; el base es de 0,8B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | Ingles (declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores); requiere pesos del base descargados aparte |

## Arquitectura y entrenamiento

El artefacto es un bundle de adaptadores LoRA y compuertas ("gate adapter bundle") que se aplica sobre los pesos congelados de `Qwen/Qwen3.5-0.8B-Base`. La model card indica explícitamente que los pesos base no se incluyen y que deben descargarse mediante el cargador (`load_model.py`). La etapa declarada es `english_warmup`, variante `baseline`, semilla 0, lo que sugiere un calentamiento en inglés previo a fases de ajuste más específicas dentro de una receta mayor (la nomenclatura `q35_looplora_v2_pilot_r1` apunta a un piloto de LoRA en bucle, versión 2, ronda 1).

El dataset de referencia es `HuggingFaceFW/fineweb-edu`, un corpus web filtrado por puntuación educativa. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, hiperparámetros del LoRA (rango, alpha, capas objetivo) ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal; la única indicación operativa relevante es que la generación debe realizarse con `use_cache=False`, lo que sugiere incompatibilidad del adaptador con la caché KV estándar y penaliza el throughput en secuencias largas.

## Capacidades

- Generación de texto en inglés heredada del modelo base Qwen3.5-0.8B-Base; el adaptador no añade capacidades nuevas declaradas.
- Ajuste orientado a "warmup" en inglés, pensado como fase previa a un entrenamiento posterior.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- No se declara capacidad multilingüe más allá del inglés.
- No se declara modo de razonamiento (thinking), visión ni audio.
- Requiere `use_cache=False` durante la generación, lo que condiciona el rendimiento en contextos largos.
- La reconstrucción exige ejecutar `load_model.py` y descargar los pesos base por separado.

## Casos de uso

- Investigación sobre recetas LoRA: el paquete sirve para reproducir y auditar una fase de warmup en inglés sobre un base de 0,8B, comparando la variante baseline con la semilla 0 frente a otras semillas o variantes del mismo piloto.
- Estudio de adaptadores con compuertas: útil para analizar cómo se comportan los "gate adapters" sobre un backbone congelado y qué efecto tienen en la perplejidad en inglés.
- Experimentos académicos de bajo coste: al no incluir pesos completos, el repositorio es ligero y adecuado para entornos con presupuesto de almacenamiento reducido que ya dispongan del base.
- Evaluación de pipelines de carga personalizados: el script `load_model.py` permite probar flujos de reconstrucción de modelos con adaptadores externos en lugar de checkpoints monolíticos.
- Reproducibilidad de pilotos: la semilla fija (0) y la variante baseline facilitan la repetición controlada de experimentos en entornos de investigación.
- Base para fases posteriores de ajuste: el warmup en inglés puede servir como punto de partida para tareas de instrucción o dominio específico en inglés, siempre que se valide primero el comportamiento del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; el base de 0,8B en fp16 requiere aproximadamente 1,6 GB de pesos, más overhead de activaciones y caché.
- GPU recomendadas: no especificadas por el autor; por tamaño del base, cualquier GPU consumer con al menos 4-6 GB de VRAM podría alojar el modelo en fp16, si bien no hay validación publicada.
- GPU consumer: probablemente compatible con RTX 3060, RTX 4060 y superiores por el tamaño del base, aunque la ausencia de caché KV (`use_cache=False`) incrementa el coste computacional en generación.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el autor indica exclusivamente el uso de `load_model.py` con PyTorch (CPU o CUDA).
- Latencia y throughput: no disponibles; la obligación de `use_cache=False` sugiere un throughput inferior al de una inferencia estándar con caché KV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este adaptador (BTX24) | No disponible (base 0,8B) | No disponible | Apache 2.0 | Safetensors (adaptador) | Requiere base Qwen3.5-0.8B-Base; sin benchmarks |
| Qwen/Qwen3.5-0.8B-Base | 0,8B | No disponible | No disponible en la informacion | Safetensors | Modelo base completo; capacidades nativas del backbone |
| Otros LoRA sobre Qwen de 0,8B | Variable | Depende del base | Depende del autor | Safetensors | No disponible comparativa concreta en la informacion proporcionada |

No se dispone de datos de benchmarks ni de modelos comparables alternativos en la información proporcionada más allá del propio base.

## Limitaciones y advertencias

- No es un modelo autónomo: sin los pesos de `Qwen/Qwen3.5-0.8B-Base` el adaptador no es utilizable.
- Cero descargas y cero interacciones en el momento de la consulta: no hay evidencia de uso ni validación por parte de la comunidad.
- Sin benchmarks publicados: no hay métricas que respalden calidad, robustez o seguridad.
- Solo inglés declarado: no apto para producción multilingüe.
- `use_cache=False` obligatorio: penaliza el rendimiento en generación y desaconseja su uso en cargas de trabajo de baja latencia.
- Riesgo de alucinación: inherente a los modelos de 0,8B y no mitigado de forma documentada en este adaptador.
- Sesgos: no documentados; el dataset `fineweb-edu` puede introducir sesgos de dominio y de idioma propios del corpus web filtrado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar también la licencia del modelo base.
- Fase piloto: la nomenclatura "pilot_r1" y "baseline" indica un experimento inicial, no un artefacto estabilizado.

## Enlaces

- Hugging Face: https://huggingface.co/BTX24/Qwen3.5-0.8B-English-Warmup-LoRA-q35_looplora_v2_pilot_r1-seed0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Dataset de referencia: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Google Translate (resultado de búsqueda sin relación con el modelo): https://translate.google.com/
