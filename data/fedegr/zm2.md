# fedegr/zm2

## Resumen

`fedegr/zm2` es un modelo de la familia Qwen3.5-4B, con 4.539.265.536 parámetros de pesos completos, publicado por el usuario `fedegr` en Hugging Face el 29 de diciembre de 2026. La model card lo describe como un "Zils d3-mini Calibrated Decision Body", un ajuste fino (finetune) del modelo base `Qwen/Qwen3.5-4B` que, según las etiquetas del repositorio, se ha construido mediante una técnica de *model soup* (promediado de pesos de varios checkpoints) y está orientado a tareas de decisión.

El problema que aborda es el de disponer de un modelo pequeño y calibrado para toma de decisiones en múltiples dominios, reutilizando la base semanal oficial del proyecto Zils. Es relevante porque se publica bajo licencia Apache 2.0, con pesos en formato safetensors y un tamaño de repositorio de 9,1 GB, lo que lo hace desplegable en GPU de consumo, aunque la información pública del repositorio es extremadamente escasa: no hay datos de arquitectura específicos, dataset, benchmarks ni idiomas declarados más allá de lo heredado del modelo base.

La ficha se ha elaborado únicamente con los metadatos disponibles del Hub y la model card; todos los apartados que dependen de documentación no publicada se marcan como "no disponible" en lugar de inferirse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3.5-4B; transformer, detalles no disponibles) |
| Parámetros totales | 4.539.265.536 (≈4,54 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; al estar en safetensors admite cuantización posterior a GGUF/AWQ/GPTQ por herramientas estándar |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Técnica declarada | model soup (promediado de pesos) |
| Tamaño del repositorio | 9,1 GB |
| Descargas / likes | 0 / 0 |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

No hay información detallada sobre la arquitectura interna en la model card. Por el modelo base declarado (`Qwen/Qwen3.5-4B`) y el número de parámetros (4.539.265.536), se trata de un transformer denso de aproximadamente 4,5 mil millones de parámetros; sin embargo, la model card no especifica número de capas, dimensión oculta, cabezas de atención ni mecanismos de atención.

En cuanto al entrenamiento, la única información publicada es que el modelo deriva de un ajuste fino del modelo base Qwen/Qwen3.5-4B y que la construcción se ha realizado mediante *model soup* sobre "the official weekly soup base" (la base semanal oficial del proyecto), lo que sugiere un promediado de pesos entre checkpoints de la misma arquitectura. No se indica el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF, DPO u otro método de alineamiento, ni innovaciones técnicas como decodificación especulativa o atención lineal. Las etiquetas `zils`, `d3-mini`, `decision-model` y `model-soup` apuntan a un uso previsto como modelo de decisión calibrado, pero no se documenta el procedimiento de calibración.

## Capacidades

- Toma de decisiones calibrada: la model card lo etiqueta explícitamente como `decision-model` y "calibrated decision body", orientado a tareas de decisión en múltiples dominios.
- Generación de texto: capacidad heredada del modelo base Qwen3.5-4B, no documentada específicamente en el repositorio.
- Razonamiento y matemáticas: no disponible como capacidad declarada; depende del modelo base.
- Generación de código: no disponible como capacidad declarada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponibles para este modelo concreto.

## Casos de uso

1. Clasificación y enrutamiento de peticiones en pipelines internos: el modelo, al estar etiquetado como modelo de decisión calibrado y tener 4,5 B de parámetros, puede usarse para decidir entre varias categorías o rutas de procesamiento con puntuaciones susceptibles de calibración. Sin embargo, el uso exacto dependerá de cómo se haya definido la tarea de decisión en el ajuste fino, dato no publicado.

2. Evaluación como componente de un sistema de model soup experimental: investigadores que trabajen con promediado de pesos pueden comparar este checkpoint con otros de la familia Qwen3.5-4B para medir el efecto de la técnica *soup* en tareas de decisión.

3. Despliegue local en GPU de consumo para prototipado: con 4,54 B de parámetros en safetensors (9,1 GB en FP16/BF16), el modelo cabe en GPU de 16-24 GB y puede servir como base para pruebas locales de decisión antes de escalar a modelos mayores.

4. Generación de texto general en entornos con restricciones de cómputo: al derivar de Qwen3.5-4B y ser Apache 2.0, puede utilizarse como modelo generativo de propósito general en entornos donde no se dispone de GPU de alta gama, siempre que se valide su calidad frente al base.

5. Integración en pipelines de decisión con umbrales de confianza: si el ajuste fino realmente produce salidas calibradas, podría integrarse en sistemas que necesiten una puntuación de confianza para derivar casos ambiguos a revisión humana. La calibración no está verificada con métricas publicadas.

6. Base para experimentos de comparación de métodos de fusión de modelos: dado que se declara como *model soup* sobre una base semanal oficial, es útil como punto de partida para experimentos reproducibles de fusión de pesos en modelos de 4-5 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16/FP16, aproximadamente 9,1 GB de pesos más overhead de activaciones y caché KV, por lo que se recomienda un mínimo de 12-16 GB de VRAM. En cuantización de 8 bits, alrededor de 5-6 GB; en 4 bits, alrededor de 3-4 GB.
- GPU recomendadas: A100/H100 para cargas de producción con contexto largo; RTX 4090, RTX 3090 o L40S para despliegue en una sola GPU con precisión completa.
- GPU de consumo: cabe en GPUs con 16 GB o más en BF16 (RTX 4080/4090, RTX 5070 Ti y superiores). En cuantización de 4 bits puede ejecutarse en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB), aunque no hay mediciones publicadas para este modelo.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan los pesos safetensors a los formatos requeridos por cada herramienta.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| fedegr/zm2 | 4,54 B | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) | Ajuste fino por model soup de Qwen3.5-4B orientado a decisión |
| Qwen/Qwen3.5-4B | ≈4 B (según base declarada) | no disponible en esta ficha | según el modelo base (no verificado) | Hugging Face | Modelo base del que deriva zm2; sin datos de contexto en la información disponible |
| Alternativas de tamaño similar (p. ej. familias Llama, Mistral, Gemma en rango 4-8 B) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

La comparación cuantitativa con modelos alternativos no es posible con los datos disponibles; se recomienda validar el modelo frente a su base Qwen3.5-4B antes de sustituirlo en producción.

## Limitaciones y advertencias

- Documentación insuficiente: la model card no documenta la arquitectura, el dataset de entrenamiento, el procedimiento de calibración ni los idiomas; cualquier uso en producción requiere evaluación propia.
- Riesgo de alucinación: al ser un modelo generativo de 4,5 B, presenta el riesgo habitual de alucinación, agravado por la ausencia de benchmarks publicados.
- Sesgos conocidos: no disponibles; no se ha documentado el dataset ni el proceso de filtrado.
- Limitaciones de contexto e idioma: el campo de idiomas está vacío y la longitud de contexto no se indica; no se puede asumir soporte multilingüe.
- Repositorio sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso ni de revisión por parte de terceros.
- Licencia: Apache 2.0 permite uso comercial, pero no se ha verificado la compatibilidad con las condiciones del modelo base Qwen3.5-4B, que conviene revisar antes de su explotación.
- Naturaleza experimental: las etiquetas `zils`, `d3-mini` y `model-soup` sugieren un artefacto experimental; no se garantiza estabilidad de versiones ni soporte del autor.
- Advertencia sobre el nombre: la descripción "Calibrated Decision Body" no va acompañada de métricas de calibración, por lo que no debe asumirse que las puntuaciones de salida estén calibradas sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/fedegr/zm2
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.5-4B
