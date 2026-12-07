# Campbell19/mobilevit-classification

## Resumen

`Campbell19/mobilevit-classification` es un repositorio de Hugging Face que contiene una implementación propia de la arquitectura MobileViT orientada a tareas de clasificación. Lo publica el usuario Campbell19 y no debe confundirse con los pesos oficiales de Apple: la model card describe explícitamente el checkpoint incluido como una inicialización válida para pruebas de humo, no como un modelo entrenado ni evaluado. El repositorio incluye el código (`main.py`), la configuración de arquitectura (`config.json`), los hiperparámetros por defecto (`training_args.json`) y los pesos en formato safetensors.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación reproducible, con 49.600 parámetros totales según los metadatos de safetensors, pensado como punto de partida para experimentos propios. No hay resultados de benchmarks, no hay idiomas declarados y no se ha validado su robustez, equidad ni transferencia de dominio. Cualquier uso en producción exigiría entrenamiento y evaluación independientes.

El modelo se enmarca en la familia MobileViT, que combina convoluciones ligeras con atención lineal para obtener eficiencia computacional en visión. Aquí, sin embargo, la escala declarada es "base" y el número de parámetros registrado (49.600) es muy inferior al de los MobileViT publicados por Apple, lo que sugiere una implementación reducida o un checkpoint incompleto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileViT (implementación propia) |
| Parametros totales | 49.600 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es MobileViT con atención lineal, fusión con gating (gated fusion), activación mish y normalización ScaleNorm. Estos elementos configuran una variante híbrida de convolución y atención, típica de la familia MobileViT, pero la model card no detalla la disposición de capas, el número de bloques, las dimensiones ocultas ni la resolución de entrada esperada.

En cuanto al entrenamiento, la receta por defecto usa el optimizador AdamW con un schedule de warmup constante. El autor advierte que estos son valores de partida del script y no evidencia de un entrenamiento completado. El checkpoint `model.safetensors` se presenta como inicialización para pruebas de humo, sin datos sobre número de tokens, composición del dataset, RLHF, DPO ni ninguna otra fase de ajuste. No hay información sobre innovaciones técnicas adicionales más allá de las ya citadas.

## Capacidades

- Clasificación de imágenes: el repositorio está etiquetado como `classification` y la arquitectura es de visión, aunque no se especifican las clases ni el dataset objetivo.
- Punto de partida para entrenamiento: el código `main.py` incluye un bloque `__main__` con un ejemplo de prueba de humo.
- Configuración explícita: `config.json` y `training_args.json` permiten reproducir la arquitectura y la receta por defecto.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.
- No hay soporte documentado de visión más allá de la clasificación (sin detección, segmentación ni captioning).
- No se documenta ningún modo especial (thinking, audio, etc.).

## Casos de uso

- Pruebas de integración de pipelines de visión: sirve para verificar que un entorno de entrenamiento o inferencia carga correctamente un checkpoint safetensors de arquitectura MobileViT antes de sustituirlo por pesos reales.
- Experimentos académicos de reproducibilidad: el par `config.json` + `training_args.json` permite replicar la receta base (AdamW, warmup constante) y comparar variantes con presupuesto de ajuste equivalente.
- Base para fine-tuning en datasets propios: al ser un checkpoint de inicialización, puede entrenarse desde cero sobre un conjunto etiquetado específico, siempre que se documenten semillas y exposición de datos.
- Docencia y formación: útil para ilustrar la estructura de un repositorio de modelo (código, configuración, pesos, argumentos de entrenamiento) sin la complejidad de un modelo a gran escala.
- Benchmarking de infraestructura: con 49.600 parámetros, permite medir latencia y throughput de frameworks de despliegue en escenarios de visión de muy baja capacidad.
- Auditoría de licencias: al estar bajo BSD-3-Clause, puede integrarse en proyectos comerciales que requieran revisar términos de uso de artefactos de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reclama ninguna puntuación de benchmark y que el checkpoint no ha sido entrenado ni auditado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 49.600 parámetros en safetensors, el peso en fp32 ronda los 0,2 MB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no se requiere A100, H100 ni RTX 4090 para este checkpoint concreto.
- Cabe en GPU consumer: sí, en todas las gamas actuales (GTX 10xx en adelante) e incluso en entornos integrados.
- Opciones de despliegue: al ser una implementación propia, las APIs genéricas de carga automática requieren un adaptador explícito; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje). Para visión habría que usar PyTorch directamente o exportar a ONNX.
- Latencia y throughput estimados: no disponibles; dependerían del tamaño de entrada y del hardware, y no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Campbell19/mobilevit-classification | 49.600 | no aplica | sin benchmarks | BSD-3-Clause | Hugging Face |
| Apple MobileViT (pesos oficiales) | del orden de millones (según variante) | no aplica | resultados publicados en papers de visión | según términos de Apple | repositorios oficiales |
| MobileNetV3 | del orden de millones | no aplica | benchmarks públicos en ImageNet | licencias variables | múltiples frameworks |

La comparación con los MobileViT oficiales de Apple y con MobileNetV3 es cualitativa: este repositorio no publica métricas y su número de parámetros es muy inferior, por lo que no es directamente comparable en rendimiento. No hay datos suficientes para una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado: es una inicialización para pruebas de humo, no un modelo listo para inferencia real.
- No hay evaluación de robustez, equidad ni transferencia de dominio; la model card lo advierte de forma explícita.
- Sin benchmarks publicados: no se puede afirmar ningún nivel de precisión en clasificación.
- Idiomas no declarados: al ser un modelo de visión, la noción de idioma no aplica, pero tampoco se documentan las clases ni el dominio de las imágenes.
- Riesgo de alucinación no evaluado (aunque el modelo no genera texto, sí puede producir clasificaciones erróneas sin calibración conocida).
- Licencia BSD-3-Clause permite uso comercial, pero el autor recomienda revisar por separado los términos de los datos de origen si se usan datasets externos.
- Implementación propia: las APIs automáticas de carga requieren un adaptador explícito, lo que añade fricción en producción.
- El tamaño del repo (0,0 GB) y la fecha de creación (2026-12-07) sugieren un artefacto reciente y de muy pequeño tamaño; conviene verificar la integridad del checkpoint antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Campbell19/mobilevit-classification
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
