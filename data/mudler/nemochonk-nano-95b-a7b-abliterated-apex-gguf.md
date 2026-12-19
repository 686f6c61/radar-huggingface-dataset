# mudler/NemoChonk-Nano-95B-A7B-Abliterated-APEX-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Abliterated-APEX-GGUF es una cuantización en formato GGUF de un modelo de lenguaje de gran escala con arquitectura de mezcla de expertos (MoE), publicado por el usuario mudler en Hugging Face. El nombre del repositorio indica un modelo de aproximadamente 95.000 millones de parámetros totales con unos 7.000 millones activos por token (la nomenclatura "A7B"), lo que lo sitúa en la categoría de modelos MoE de alta eficiencia computacional durante la inferencia. Según los metadatos del Hub, el número exacto de parámetros de los pesos completos es de 95.192.439.439.

Se trata de una variante "abliterated" (sin mecanismos de rechazo) y "APEX", etiquetas que sugieren un ajuste fino orientado a eliminar restricciones de alineación y a optimizar el rendimiento, aunque no se dispone de documentación técnica que detalle el proceso. La cuantización GGUF con imatrix (matriz de importancia) está pensada para ejecución local con llama.cpp y motores compatibles, y el repositorio ocupa 249,5 GB, lo que indica que incluye múltiples niveles de cuantización del mismo modelo base.

La relevancia actual de esta ficha es limitada por la escasez de información publicada: no hay licencia declarada, ni idiomas especificados, ni resultados de benchmarks, ni model card descriptiva. El modelo tiene 3 likes y 0 descargas en el momento de la consulta, lo que sugiere un uso muy incipiente o experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), inferida del nombre "95B-A7B"; no confirmada en documentacion |
| Parametros totales | 95.192.439.439 |
| Parametros activos | Aproximadamente 7.000 millones (inferido de "A7B"); no confirmado |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (repo de 249,5 GB con multiples cuantizaciones) |

## Arquitectura y entrenamiento

La arquitectura se infiere como un transformer de mezcla de expertos (MoE) a partir de la nomenclatura "95B-A7B", que en la convención habitual indica 95.000 millones de parámetros totales y unos 7.000 millones activos por token. No se ha publicado información sobre el número de expertos, el mecanismo de enrutamiento, la dimensión de las capas ni la longitud de contexto nativa.

Tampoco hay datos sobre el entrenamiento: ni número de tokens, ni composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La etiqueta "Abliterated" sugiere un ajuste posterior para eliminar comportamientos de rechazo, y "APEX" podría referirse a un método de optimización o fusión de pesos, pero ninguna de estas hipótesis está documentada en la información disponible. La cuantización GGUF con imatrix indica que se empleó una matriz de importancia para preservar los pesos más sensibles durante la compresión, una técnica habitual para reducir el impacto de la cuantización en modelos grandes.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" del repositorio.
- Compatibilidad con endpoints de inferencia (etiqueta "endpoints_compatible").
- Razonamiento y generación de código: no confirmado por falta de documentación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Ejecución local de un modelo MoE de gran escala: al tener solo unos 7.000 millones de parámetros activos por token, puede desplegarse en equipos con GPU de gama alta (por ejemplo, una RTX 4090 o una A6000) usando cuantizaciones GGUF de 4 o 5 bits, manteniendo la calidad de un modelo de 95.000 millones en tareas de generación de texto.
- Prototipado de asistentes conversacionales sin censura: la variante "abliterated" está orientada a escenarios donde se requiere una respuesta sin rechazos, como investigación sobre seguridad o generación creativa sin restricciones, siempre que se asuma la ausencia de licencia y de garantías.
- Integración en pipelines con llama.cpp u Ollama: el formato GGUF permite cargar el modelo directamente en servidores de inferencia locales, lo que facilita su uso en entornos con requisitos de privacidad y sin conexión a la nube.
- Evaluación comparativa de cuantizaciones: el repositorio de 249,5 GB incluye presumiblemente varios niveles de cuantización, lo que permite medir el impacto de la compresión en perplejidad y calidad de generación sobre un mismo modelo base.
- Generación de texto en lote para tareas de resumen o reescritura: con una ventana de contexto desconocida pero presumiblemente amplia (los MoE de 95B suelen superar los 32K tokens), puede procesar documentos largos en modo offline.
- Investigación sobre alineación y comportamiento: al tratarse de una variante sin mecanismos de rechazo, es útil para estudiar cómo los ajustes de seguridad afectan a la distribución de respuestas, aunque sin datos de entrenamiento publicados la reproducibilidad es limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo MoE de 95.000 millones de parámetros totales requiere cargar todos los pesos en memoria; en cuantización de 4 bits (Q4_K_M) se estiman unos 50-55 GB de VRAM, y en 8 bits unos 95-100 GB.
- GPU recomendadas: para cuantizaciones de 4 bits, una o dos RTX 4090 (24 GB cada una) o una A6000 (48 GB) podrían ser suficientes; para cuantizaciones de 8 bits se necesitaría una A100 de 80 GB o un H100.
- Cabe en GPU de consumo: sí, en configuraciones multi-GPU con RTX 4090 o en una sola GPU de 48 GB con cuantización agresiva; no cabe en una GPU de consumo de 24 GB en solitario.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; la etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa, ya que el modelo carece de licencia, benchmarks y documentación técnica. Como referencia estructural, los modelos MoE de tamaño similar (por ejemplo, familias de 90-100B totales con 7-10B activos) suelen ofrecer un equilibrio entre calidad y coste de inferencia, pero no se han encontrado datos verificables en la información proporcionada.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Abliterated-APEX-GGUF | 95.192.439.439 | ~7B (inferido) | No disponible | No disponible | Hugging Face (0 descargas, 3 likes) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una variante "abliterated", es probable que presente una menor adherencia a directrices de seguridad, lo que puede aumentar la generación de contenido sensible.
- Riesgo de alucinación: no evaluado; sin benchmarks publicados no hay evidencia sobre su fiabilidad factual.
- Limitaciones de contexto o idioma: no se especifican idiomas ni longitud de contexto, por lo que no puede garantizarse un rendimiento multilingüe ni el manejo de documentos largos.
- Restricciones de licencia: la licencia no está declarada, lo que impide determinar si el uso comercial está permitido; en ausencia de licencia explícita, debe asumirse que no se conceden derechos de uso comercial.
- Caveats para producción: el modelo tiene 0 descargas y 3 likes, sin model card ni documentación de entrenamiento; no es recomendable para entornos de producción sin una evaluación propia exhaustiva. El tamaño del repositorio (249,5 GB) implica un coste de almacenamiento y descarga considerable.
- La etiqueta "Abliterated" sugiere que se han eliminado mecanismos de rechazo, lo que puede comprometer el cumplimiento de políticas de uso responsable.

## Enlaces

- Hugging Face: https://huggingface.co/mudler/NemoChonk-Nano-95B-A7B-Abliterated-APEX-GGUF
- Resultado de búsqueda web no relacionado (muddler en bois): https://www.buffet-plus.com/muddler-en-bois.html
