# LordNeel/K2-Horizon-3.7B-Pareto-GGUF

## Resumen

Mference Pico 3.7B es un ajuste fino (fine-tune) de K2-Horizon 3.7B de IFM, distribuido en formato GGUF cuantizado bajo el identificador `LordNeel/K2-Horizon-3.7B-Pareto-GGUF`. El modelo está pensado como asistente generalista para Mference, una aplicación para macOS sobre Apple Silicon, y está orientado a preguntas rápidas, reescrituras y resúmenes de texto.

El modelo base, K2-Horizon 3.7B, pertenece a la categoría de LLM de unos 3.700 millones de parámetros. Los metadatos del Hub indican 5.058.255.360 parámetros en el checkpoint, aunque la nomenclatura comercial del modelo es 3.7B; la diferencia podría deberse a pesos adicionales o a la inclusión de embeddings no indexados, un dato no confirmado en la model card. El repositorio ocupa 13,9 GB y contiene múltiples cuantizaciones GGUF generadas con imatrix, lo que permite ejecutar el modelo en equipos con memoria unificada de Apple Silicon.

Su relevancia ahora es doble: por un lado, la licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas; por otro, la publicación el 27 de diciembre de 2026 y su actualización el 31 de diciembre de 2026 lo convierten en una opción reciente para despliegues locales en hardware de consumo. La model card documenta mejoras en HumanEval+ y MATH-500 respecto al modelo base, con una caída en MMLU-Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (decoder-only); detalles de la arquitectura no disponibles |
| Parametros totales | 5.058.255.360 (metadatos del Hub); nombre comercial del modelo: 3.7B |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado, generado con imatrix; el listado concreto de niveles Q no esta disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf); el modelo base en BF16 no esta alojado en este repositorio |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base K2-Horizon 3.7B; se trata presumiblemente de un transformer autoregresivo de la familia de modelos de 3.7B parámetros de IFM, pero no se confirma tipo de atención, activaciones ni contexto máximo. El repositorio contiene únicamente los pesos convertidos a GGUF de la versión ajustada por Mference, no del modelo base.

El ajuste fino está orientado a uso conversacional como asistente generalista y los datos de entrenamiento (composición, número de tokens, uso de RLHF o DPO) no se documentan. Las cuantizaciones del repositorio se han generado con imatrix, técnica que reduce la pérdida de calidad al cuantizar usando estadísticas de activación de calibración. La evaluación comparativa entre el modelo base y el ajuste se realizó en BF16, sobre las mismas preguntas, antes de la conversión a GGUF.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y conocimiento general, medido en MMLU-Pro, GPQA Diamond y MATH-500.
- Generación de código, medido en HumanEval+ con pass@1.
- Seguimiento de instrucciones, medido en IFEval en modo estricto.
- Tareas de reescritura y resumen de texto, según la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales (modo de razonamiento, visión, audio): no disponible.
- Empaquetado optimizado para ejecución local en Apple Silicon mediante GGUF.
- Repositorio vLLM-compatible según la etiqueta "endpoints_compatible" del Hub.

## Casos de uso

- Asistente de escritorio en macOS: integrado en Mference sobre Apple Silicon, el modelo responde preguntas rápidas y reescribe textos sin recurrir a la nube, aprovechando el formato GGUF y su tamaño apto para memoria unificada de 16-32 GB.
- Resumen y reescritura de documentos cortos: el modelo está ajustado específicamente para reescrituras y resúmenes, tareas que ejecuta en segundos con buena fidelidad según la model card.
- Generación de código asistida en dispositivos de desarrollo con Apple Silicon: con 81,71% de pass@1 en HumanEval+, puede utilizarse como autocompletado o explicación de fragmentos en editores locales integrados con mference.
- Razonamiento matemático de nivel medio: 91% de acierto en MATH-500 permite usarlo en herramientas interactivas de resolución de problemas matemáticos de instituto y primer ciclo universitario.
- Sistemas de control de calidad de instrucciones: los 82,07% en IFEval strict lo hacen adecuado como generador de respuestas controladas en flujos donde el formato importa.
- Pruebas de evaluación locales para desarrolladores: los benchmarks publicados permiten usarlo como referencia reproducible para comparar ajustes en GGUF en hardware de consumo.
- Filtrado y clasificación de textos: su perfil como modelo generalista permite usarlo en tareas de etiquetado o clasificación ligera en pipelines internos donde no se necesita un modelo mayor.

## Benchmarks y rendimiento

Datos publicados por el autor del modelo. Las evaluaciones se realizaron una vez por modelo en BF16 sobre las mismas preguntas, antes de la conversión a GGUF.

| Benchmark | Intentos | K2-Horizon | Pico |
|---|---:|---:|---:|
| IFEval · strict | 541 | 81,33% | 82,07% |
| GPQA Diamond | 198 | 53,54% | 56,57% |
| MATH-500 | 500 | 89,80% | 91,00% |
| MMLU-Pro | 350 | 62,29% | 59,14% |
| HumanEval+ · pass@1 | 164 | 79,27% | 81,71% |

HumanEval+: 134 de 164 tareas superadas por Pico frente a 130 de K2-Horizon. El autor advierte que en GPQA Diamond, 80 de 198 respuestas de Pico y 89 de 198 de K2-Horizon alcanzaron el límite de tokens de salida, por lo que la diferencia de +3,03 puntos es inconcluyente. No se han publicado resultados de benchmarks para las versiones cuantizadas en GGUF.

## Requisitos de hardware

- VRAM estimada (memoria unificada en Apple Silicon o VRAM en GPU): entre 2,5 y 3 GB para cuantizaciones de 4 bits; entre 4 y 5 GB en 8 bits; unos 7,5 GB en BF16/FP16. Estimaciones orientativas según el tamaño de pesos, no publicadas por el autor.
- GPU recomendadas: Apple Silicon (M1 a M4 en configuraciones de 16 GB o más) para la aplicación Mference; NVIDIA RTX 3060 12 GB o superior como opción de consumo; A100/H100 como opciones de servidor.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantizaciones Q4 y Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Mference (Apple Silicon); vLLM si se dispone de los pesos en safetensors no disponibles en este repositorio. El repositorio está etiquetado como compatible con endpoints.
- Latencia y throughput: no disponibles. El autor no publica mediciones específicas para las cuantizaciones GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks destacados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mference Pico 3.7B (este) | 5.058 M según Hub, 3.7B nominal | No disponible | HumanEval+ 81,71%, MATH-500 91,00%, MMLU-Pro 59,14% | Apache 2.0 | GGUF en HF |
| IFM K2-Horizon 3.7B | 3.7B | No disponible | HumanEval+ 79,27%, MATH-500 89,80%, MMLU-Pro 62,29% | No disponible en la informacion | Modelo base en HF |
| Alternativas de 3-4B | No disponible | No disponible | No disponible | No disponible | No disponible |

En la información disponible solo aparece el modelo base K2-Horizon 3.7B como referencia directa. No hay datos suficientes para comparar con otros modelos de su categoría como Llama, Qwen o Gemma en esta búsqueda.

## Limitaciones y advertencias

- Los benchmarks se obtuvieron con una única ejecución por modelo sobre las mismas preguntas, por lo que la varianza puede afectar a las diferencias de 1-3 puntos.
- En GPQA Diamond, un 40% de las respuestas de Pico y un 45% de las del modelo base alcanzaron el límite de tokens de salida, por lo que la comparación en esa prueba no es concluyente.
- MMLU-Pro empeora 3,14 puntos respecto al modelo base, lo que indica que el ajuste puede degradar conocimiento general frente al modelo original.
- La longitud de contexto no está documentada; no se debe asumir una ventana larga en producción.
- No se especifican los idiomas soportados; el uso en castellano no está verificado.
- No hay datos de sesgos, riesgos de alucinación ni evaluación de seguridad del ajuste fino.
- El repositorio contiene pesos cuantizados, no BF16; los resultados de benchmarks corresponden al modelo en BF16 y pueden ser algo peores en GGUF.
- Aunque la licencia es Apache 2.0, el uso debe comprobar que el modelo base (IFM/K2-Horizon-3.7B) no imponga restricciones adicionales no documentadas en este repositorio.
- La model card indica que Pico es un ajuste de Mference que "modificó los pesos originales"; no garantiza compatibilidad con versiones futuras del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LordNeel/K2-Horizon-3.7B-Pareto-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Aplicación Mference: https://mference.app/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
