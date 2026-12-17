# joeyAIDev/zils-lite-body-scsagedecision1508b

## Resumen

Zils d3-lite body es un repositorio de pesos derivado de `internlm/Sage-Decision-1.5-0.8B`, un modelo de decisión de 0,8 mil millones de parámetros afinado a partir de Qwen/Qwen3.5-0.8B. Lo publica el usuario joeyAIDev bajo licencia Apache 2.0 y se presenta como un "cuerpo" (body) para la subred Zils, es decir, un componente base destinado a ser combinado (soup) con otros pesos dentro de ese ecosistema.

El modelo está orientado a tareas de decisión, no a generación general de texto. Su relevancia práctica es limitada fuera de ese contexto: el repositorio no aporta datos propios de entrenamiento, benchmarks ni documentación más allá de la referencia al modelo base, y no registra descargas ni valoraciones.

Según la model card, los pesos son idénticos a los de `internlm/Sage-Decision-1.5-0.8B` (revisión `c37ebf2123f39d6f182d5ea8aed1a9e6d9d2f193`); el autor no reclama autoría sobre los pesos originales ni afiliación con sus creadores. El tamaño del repositorio es de 1,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_5`, indicativa de familia Qwen3.5) |
| Parametros totales | no disponible (el identificador sugiere ~0,8B; alcance sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo en la información proporcionada. La etiqueta `qwen3_5` y la referencia a Qwen/Qwen3.5-0.8B como origen indican que la base pertenece a la familia Qwen3.5, pero no se detallan capas, mecanismos de atención ni configuración de contexto.

Respecto al entrenamiento, la model card indica únicamente que se trata de un fine-tune de Qwen/Qwen3.5-0.8B realizado por internlm (Sage-Decision-1.5-0.8B) y que los pesos de este repositorio son los de ese modelo sin modificar. No se especifican tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Modelo de decisión: el nombre y las etiquetas (`decision-model`, `d3-lite`) indican un uso orientado a tareas de decisión, no a generación abierta de texto.
- Generación de texto: no disponible como capacidad documentada en la información proporcionada.
- Razonamiento, código, matemáticas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Integración en el ecosistema Zils: el repositorio se define como un "body" para la subred Zils; su uso previsto es servir como componente base en combinaciones de pesos (soups) dentro de ese entorno.
- Evaluación de modelos de decisión de pequeño tamaño: con ~0,8B parámetros, puede servir para experimentar con modelos de decisión ligeros en entornos con recursos limitados, siempre que se valide su comportamiento real.
- Reproducción de experimentos: al fijar una revisión concreta del modelo base, permite reproducir resultados de internlm/Sage-Decision-1.5-0.8B en un punto determinado en el tiempo.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en formato safetensors, puede usarse como punto de partida para ajustes propios en tareas de decisión.
- Comparación de pesos en estudios de model merging: útil para analizar cómo se comportan los pesos originales frente a versiones combinadas dentro de Zils.
- Docencia y prototipado: modelo pequeño y de licencia permisiva para ilustrar flujos de fine-tuning y evaluación de modelos de decisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio (1,7 GB) sugiere pesos en precisión de 16 bits para un modelo de ~0,8B, pero el alcance no está verificado y no debe inferirse VRAM a partir de él.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo?: no disponible; por el tamaño del repositorio es plausible, pero no está confirmado.
- Opciones de despliegue: no disponible (formato safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zils d3-lite body (este) | ~0,8B (según identificador, sin verificar) | no disponible | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| internlm/Sage-Decision-1.5-0.8B | ~0,8B (según identificador) | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Qwen/Qwen3.5-0.8B | ~0,8B (según identificador) | no disponible | no disponible | no disponible en esta ficha | Hugging Face (origen de la familia) |

## Limitaciones y advertencias

- Los pesos son idénticos a los de `internlm/Sage-Decision-1.5-0.8B`; este repositorio no aporta mejoras de entrenamiento propias.
- No hay documentación sobre sesgos, tasas de alucinación ni comportamiento en producción.
- No se especifican idiomas soportados ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a LICENSE y NOTICE del repositorio para condiciones concretas.
- El alcance del recuento de parámetros no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir del identificador.
- Ausencia total de descargas y valoraciones: no hay evidencia pública de uso ni validación por la comunidad.
- El modelo está pensado para tareas de decisión dentro de la subred Zils; su uso como modelo de propósito general no está respaldado por la documentación disponible.

## Enlaces

- Hugging Face: https://huggingface.co/joeyAIDev/zils-lite-body-scsagedecision1508b
- Modelo base: https://huggingface.co/internlm/Sage-Decision-1.5-0.8B
- Origen de la familia: https://huggingface.co/Qwen/Qwen3.5-0.8B
