# mradermacher/Qwen3.5-2B-Uncensored-i1-GGUF

## Resumen

`mradermacher/Qwen3.5-2B-Uncensored-i1-GGUF` es una colección de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base `hletrd/Qwen3.5-2B-Uncensored`, una variante "uncensored" (sin los ajustes de rechazo típicos) del modelo Qwen3.5 de 2B parámetros. El repositorio se publica con cuantizaciones ponderadas/imatrix (etiquetadas como `i1`), pensadas para ejecución local en llama.cpp y derivados.

El interés práctico reside en que empaqueta un modelo pequeño (2B) en un amplio abanico de niveles de cuantización, desde IQ1_S hasta Q6_K, lo que permite desplegarlo en hardware muy modesto (CPU, GPUs consumer de gama baja o incluso dispositivos con poca VRAM). Sin embargo, la información pública del repositorio es mínima: no se declara licencia, idiomas, pipeline ni resultados de evaluación, y el repositorio aparece con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5 de 2B; arquitectura concreta no declarada en el repo) |
| Parametros totales | ~2B (según el nombre del modelo; metadatos del Hub: 858.118) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones i1 / imatrix ponderadas) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna, los datos de entrenamiento ni el proceso de ajuste del modelo base `hletrd/Qwen3.5-2B-Uncensored`. El nombre indica que deriva de Qwen3.5 en su variante de 2B parámetros, y el sufijo "Uncensored" sugiere que se ha aplicado algún tipo de fine-tuning para reducir los mecanismos de rechazo (refusal) del modelo original, pero no se documenta el método (SFT, DPO, abliteration u otro).

El proceso de cuantización sí está parcialmente documentado en los metadatos de la model card: `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`, y se indica que son cuantizaciones ponderadas/imatrix (`weighted/imatrix quants`). Esto significa que se ha utilizado una matriz de importancia (importance matrix) para preservar mejor los pesos relevantes durante la cuantización, lo que suele mejorar la calidad frente a cuantizaciones estándar en niveles bajos (IQ2, IQ3, Q2_K). No se especifica la herramienta exacta de conversión ni el dataset usado para calcular la imatrix.

## Capacidades

- Generación de texto en el modelo base (Qwen3.5 2B); capacidades específicas no documentadas en el repositorio.
- Razonamiento, código y matemáticas: presumibles por la familia Qwen, pero no verificadas en este repo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- Modo "thinking" / etiquetas think: no disponible.
- Visión, audio u otras modalidades: no disponible.
- Comportamiento "uncensored": reducción esperada de rechazos, no cuantificada.

## Casos de uso

- Ejecución local en portátiles y equipos sin GPU dedicada: las cuantizaciones IQ2/IQ3/Q4 permiten ejecutar el modelo en CPU con llama.cpp u Ollama, útil para prototipos y pruebas offline sin coste de API.
- Generación de texto en dispositivos de borde (edge): el tamaño de 2B en Q4_K_M ocupa del orden de 1,2-1,5 GB, lo que encaja en Raspberry Pi 5, mini-PC o móviles con 4-8 GB de RAM.
- Asistente personal sin filtros de contenido: para proyectos creativos o de investigación donde se necesita explorar respuestas sin los rechazos habituales del modelo alineado.
- Fine-tuning ligero o experimentación académica: el modelo pequeño permite iterar rápido en tareas de ajuste con recursos limitados.
- Evaluación de técnicas de cuantización: la colección incluye 24 variantes de cuantización, lo que la convierte en un banco de pruebas para medir la degradación de calidad entre IQ1_S y Q6_K.
- Integración en pipelines de CI para pruebas de prompts: al ser ligero, puede ejecutarse en runners con CPU para validar plantillas y respuestas en tests automatizados.
- Generación de código en entornos aislados: si el modelo base conserva las capacidades de código de Qwen, puede usarse en editores locales (Continue, llama.vscode) sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (2B parámetros): aproximadamente 1,0-1,5 GB en Q2/Q3, 1,5-2,0 GB en Q4_K_M, 2,5-3,0 GB en Q6_K, más overhead de contexto KV.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM (RTX 3050, GTX 1650, RTX 4060); en GPUs de gama alta (A100, H100, RTX 4090) el modelo queda sobredimensionado respecto al hardware.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer actuales, incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, text-generation-webui, KoboldCpp. vLLM y TGI no soportan GGUF de forma nativa (requieren conversión o el modelo en safetensors).
- Latencia y throughput estimados: no disponibles; en CPU moderna (8 núcleos) se espera del orden de 10-30 tokens/s en Q4_K_M, y en GPU consumer >50 tokens/s, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Qwen3.5-2B-Uncensored-i1-GGUF | ~2B | No disponible | No disponible | GGUF | Hugging Face (0 descargas) |
| hletrd/Qwen3.5-2B-Uncensored | ~2B | No disponible | No disponible | safetensors (presumible) | Hugging Face (modelo base) |
| Qwen3.5-2B (oficial) | ~2B | No disponible | No disponible | safetensors/GGUF | Hugging Face |
| Llama 3.2 1B / 3B (GGUF) | 1B / 3B | 128k | Llama 3.2 Community | GGUF | Amplia disponibilidad |

La comparativa con alternativas oficiales no puede ser precisa porque no se han publicado datos de contexto, licencia ni rendimiento del modelo en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser una variante "uncensored", puede producir contenido sensible sin las salvaguardas del modelo original.
- Riesgo de alucinación: no cuantificado; los modelos de 2B tienen mayor propensión a errores factuales que modelos de mayor tamaño.
- Limitaciones de contexto o idioma: no disponibles; conviene verificar el contexto real del modelo base antes de usarlo en tareas de contexto largo.
- Restricciones de licencia para uso comercial: la licencia no está declarada en el repositorio, por lo que no se puede asumir uso comercial libre; es necesario consultar la licencia del modelo base `hletrd/Qwen3.5-2B-Uncensored` y la de Qwen3.5.
- Caveats para producción: las cuantizaciones IQ1/IQ2 degradan notablemente la calidad; para producción se recomienda Q4_K_M o superior. El repositorio tiene 0 descargas y 0 likes, sin señales de validación comunitaria.
- El tamaño del repo aparece como 0.0 GB en los metadatos del Hub, lo que puede indicar que los archivos no están subidos o que la información está incompleta.
- Al tratarse de una variante "uncensored", el uso en productos orientados al público requiere filtros adicionales y revisión de cumplimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-2B-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored
- Perfil del autor: https://huggingface.co/mradermacher
