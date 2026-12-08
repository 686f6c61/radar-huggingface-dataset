# epsarabamoun/baseline-Qwen3.5-4B

## Resumen

Este repositorio, publicado por el usuario epsarabamoun, aloja una copia exacta del checkpoint público de Qwen/Qwen3.5-4B (revisión 851bf6e8), empaquetada como línea base de evaluación reproducible para un adaptador denominado "commissar steward". No se trata de un modelo entrenado por el autor, sino de un espejo del modelo original de Qwen con fines de comparación: permite medir el adaptador con el decodificador activado y desactivado bajo condiciones idénticas (BF16, modo thinking desactivado, mismo system prompt y mismo presupuesto de tokens).

El modelo subyacente es un transformer de la familia Qwen3.5 con 4.659.865.088 parámetros totales (aproximadamente 4,66 mil millones) y pipeline declarado de generación de texto, aunque las etiquetas incluyen image-text-to-text, lo que sugiere capacidades multimodales en la arquitectura base. El repositorio pesa 9,3 GB en formato safetensors y se distribuye bajo licencia Apache 2.0.

Su relevancia es metodológica más que de rendimiento: sirve como referencia fija y verificable para evaluaciones comparativas de adaptadores, garantizando que las diferencias observadas se deban al adaptador y no a variaciones en los pesos base. No aporta mejoras propias ni datos de entrenamiento nuevos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles) |
| Parámetros totales | 4.659.865.088 (~4,66 mil millones) |
| Parámetros activos | no disponible (sin indicios de que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (repo en safetensors, presumiblemente BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base: se conoce la etiqueta qwen3_5 y el pipeline text-generation, junto con la etiqueta image-text-to-text, que apunta a un modelo multimodal de entrada imagen-texto. No se especifican número de capas, dimensión oculta, mecanismo de atención ni innovaciones técnicas concretas.

Respecto al entrenamiento, este repositorio no entrena nada: es una copia de los pesos, configuración y tokenizador del checkpoint original de Qwen, preservados tal cual. La model card indica explícitamente que la copia privada del proveedor de entrenamiento no dispone de digest público de pesos, y que este espejo existe para evaluación reproducible. No hay datos sobre número de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional, según el pipeline declarado.
- Procesamiento de entrada imagen-texto, según la etiqueta image-text-to-text.
- Modo thinking (razonamiento extendido) presente en la familia Qwen3.5; la evaluación de referencia se realiza con thinking desactivado.
- Uso como línea base de evaluación: capacidad de servir como referencia fija para comparar adaptadores.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües específicas: no disponible en la información.

## Casos de uso

- Evaluación controlada de adaptadores: usar este checkpoint como referencia fija en BF16 con thinking desactivado para medir el delta de un adaptador (por ejemplo, el "commissar steward") activado y desactivado, garantizando comparabilidad entre ejecuciones.
- Reproducibilidad de resultados publicados: al fijar la revisión 851bf6e8, permite que terceros repliquen exactamente las condiciones de una evaluación y verifiquen cifras.
- Pruebas de regresión de pipelines de evaluación: integrar el checkpoint como caso de control en CI para detectar deriva en el harness de evaluación antes de validar adaptadores.
- Desarrollo de prototipos conversacionales: con 4,66 mil millones de parámetros, es viable para experimentar con generación de texto en entornos de desarrollo con recursos moderados.
- Experimentos multimodales ligeros: la etiqueta image-text-to-text permite probar flujos de entrada imagen-texto sin depender de modelos de mayor tamaño.
- Verificación de licencias y trazabilidad: al ser Apache 2.0 y preservar los ficheros originales, sirve como artefacto auditable en entornos que exigen licencias permisivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9,3 GB solo para pesos, más memoria para activaciones y caché KV; en la práctica, 12-16 GB de VRAM para contextos moderados.
- Cuantización a 8 bits: alrededor de 4,7 GB de pesos, viable en GPUs de 8 GB con margen limitado.
- Cuantización a 4 bits: alrededor de 2,3-2,5 GB de pesos, viable en GPUs consumer de 6-8 GB.
- GPUs recomendadas: A100 o H100 para evaluación a gran escala en BF16; RTX 4090 (24 GB) para BF16 con contextos amplios; RTX 3090, 4080 o 4070 Ti para cuantizaciones de 8 y 4 bits.
- Cabe en GPU consumer: sí, en tarjetas de 8 GB o más con cuantización; en BF16 se recomienda 16 GB o más.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF; el repositorio solo incluye safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| baseline-Qwen3.5-4B (este repo) | ~4,66 mil millones | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (original) | ~4,66 mil millones | no disponible | Apache 2.0 | Hugging Face (modelo upstream) |
| Alternativas de ~4B de otras familias | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es con el modelo original de Qwen: los pesos son idénticos, por lo que el rendimiento debe coincidir; la diferencia estriba en el propósito (evaluación reproducible frente a uso general) y en la trazabilidad de la revisión fijada.

## Limitaciones y advertencias

- No es un modelo entrenado ni ajustado: cualquier limitación del Qwen3.5-4B original se hereda sin cambios.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.
- Sin digest público de pesos del proveedor de entrenamiento, según la propia model card; la trazabilidad se limita a la revisión upstream fijada.
- Idiomas soportados no documentados en este repositorio; consultar la model card original (UPSTREAM_README.md).
- Longitud de contexto no disponible; planificar despliegues sin asumir ventanas largas.
- Riesgo de alucinación inherente a los modelos generativos de esta escala; no se han publicado evaluaciones de fiabilidad.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo upstream y de cualquier componente multimodal.
- Al ser una copia espejo, no recibirá actualizaciones del autor original; para mantenimiento, seguir el repositorio de Qwen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/epsarabamoun/baseline-Qwen3.5-4B
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Revisión fijada del modelo original: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Model card original (referenciada como UPSTREAM_README.md en el repositorio)
- Licencia Apache 2.0 (referenciada como LICENSE en el repositorio)
