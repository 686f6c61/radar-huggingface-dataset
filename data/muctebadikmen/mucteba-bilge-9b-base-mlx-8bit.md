# muctebadikmen/Mucteba-Bilge-9B-base-MLX-8bit

## Resumen

Mucteba-Bilge-9B-base-MLX-8bit es una conversión de terceros del modelo base turco BILGEM-AI/Bilge-9B-base, desarrollado originalmente por TÜBİTAK BİLGEM. Se trata de una cuantización a 8 bits en formato MLX, pensada para su ejecución en Apple Silicon y su uso con LM Studio o la librería mlx-lm. El autor de la conversión es el usuario de Hugging Face muctebadikmen, que no ha reentrenado los pesos, solo los ha cuantizado. El repositorio ocupa aproximadamente 9,6 GB y contiene 9.031.693.312 parámetros totales según los safetensors.

El modelo subyacente es un transformer causal de arquitectura Qwen3 (clase Qwen3ForCausalLM) con unos 9 mil millones de parámetros, entrenado desde cero con datos prioritariamente en turco y un tokenizer específico para ese idioma con un vocabulario de 144K entradas. Su longitud de contexto es de 40.960 tokens. Es un modelo de tipo base: no está alineado para seguir instrucciones ni para mantener conversaciones, sino para continuar texto y servir como punto de partida para fine-tuning.

La relevancia de esta ficha radica en que documenta una variante cuantizada de un modelo lingüísticamente especializado en turco, un caso poco frecuente en el ecosistema open source, y en que aclara las limitaciones de uso de una conversión no oficial: no ha sido validada por el desarrollador original y su calidad no se ha medido más allá de comprobar que genera texto en LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal, Qwen3 (Qwen3ForCausalLM) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | 8-bit (MLX), pesos cuantizados respecto al modelo base |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Bilge Community License 1.0 (bilge-community-1.0) |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer causal de la familia Qwen3, implementado como Qwen3ForCausalLM. Cuenta con un tokenizer específico para turco con un vocabulario de 144K entradas y una ventana de contexto de 40.960 tokens. El modelo fue entrenado desde cero por TÜBİTAK BİLGEM con datos prioritariamente en turco, según indica la model card oficial referenciada.

Esta variante concreta no ha sido reentrenada: el autor de la conversión aplicó únicamente cuantización a 8 bits en formato MLX sobre la revisión `80a1afcddd45b33cebad7924d3233316d33dde88` del modelo base, y añadió el campo `rope_theta` en el nivel superior de `config.json` para compatibilidad con LM Studio, sin cambiar su valor. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto por continuación de prompt (modelo base, no instruct).
- Capacidad de razonamiento y conocimiento general derivada del entrenamiento del modelo base, sin alineación específica.
- Especialización lingüística en turco, con soporte secundario de inglés.
- Apto como base para fine-tuning supervisado y para tareas de completado de texto.
- No soporta tool calling ni function calling de forma nativa (es un modelo base sin alineación).
- No está diseñado para razonamiento multi-paso orientado a agentes.
- No dispone de modo thinking, visión ni audio.
- Ejecución en Apple Silicon mediante MLX y en LM Studio a través del endpoint de completado (`/v1/completions`).

## Casos de uso

- Fine-tuning para turco: el modelo sirve como punto de partida para ajuste supervisado en tareas específicas del idioma, aprovechando su tokenizer de 144K entradas y su entrenamiento desde cero en turco.
- Completado de texto en aplicaciones de escritura: integrado mediante mlx-lm o LM Studio, puede autocompletar párrafos y sugerir continuaciones en turco en editores o herramientas de redacción.
- Generación de datos sintéticos en turco: útil para producir corpus de texto que alimenten otros pipelines de entrenamiento o evaluación lingüística.
- Investigación lingüística: análisis del comportamiento de un modelo entrenado específicamente en turco, comparándolo con modelos multilingües de tamaño similar.
- Prototipado en Mac: gracias al formato MLX 8-bit, permite experimentar con un modelo de 9B en equipos Apple Silicon sin GPU dedicada, usando LM Studio o mlx-lm.
- Base para modelos instruct en turco: punto de partida para construir un modelo conversacional mediante SFT y DPO sobre esta base cuantizada o sobre el modelo original en precisión completa.
- Evaluación de técnicas de cuantización: comparar la calidad del modelo base original frente a esta versión 8-bit en tareas de perplejidad o generación controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se realizó medición de calidad de la conversión; solo se comprobó que el modelo carga y genera texto en LM Studio. Para resultados del modelo base se remite al sitio oficial de BİLGEM, sin que se hayan incluido cifras en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM unificada estimada: aproximadamente 9,6 GB para los pesos en 8-bit MLX, más overhead de ejecución (KV cache y buffers), por lo que se recomienda disponer de 12-16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M1, M2, M3 y M4, preferiblemente con 16 GB o más de memoria unificada). No está pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en equipos consumer Apple con memoria unificada suficiente; no es ejecutable de forma nativa en GPU consumer NVIDIA sin conversión previa a otro formato.
- Opciones de despliegue: mlx-lm (CLI y API), LM Studio (endpoint `/v1/completions`). No se indica soporte para vLLM, llama.cpp, Ollama o TGI en el formato actual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Mucteba-Bilge-9B-base-MLX-8bit | 9,03B | 40.960 | tr, en | Bilge Community 1.0 | MLX safetensors 8-bit |
| BILGEM-AI/Bilge-9B-base (original) | ~9B | 40.960 | tr, en | Bilge Community 1.0 | safetensors (precisión completa) |
| Qwen3 (variantes de ~8-9B) | ~8-9B | no disponible en la información | multilingüe | según variante | safetensors, GGUF, MLX |

La comparación con modelos de la familia Qwen3 se basa únicamente en la arquitectura compartida; no se dispone de datos de rendimiento comparables en la información proporcionada. La diferencia principal frente al modelo original es la cuantización 8-bit y el formato MLX, que reduce el tamaño y facilita la ejecución en Apple Silicon a costa de una posible pérdida de precisión no medida.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones; usarlo en modo chat produce respuestas incoherentes.
- Conversión de terceros no creada, probada ni aprobada por TÜBİTAK BİLGEM; la responsabilidad de validación recae en el usuario.
- No se ha medido la degradación de calidad introducida por la cuantización 8-bit.
- Riesgo de alucinación y de generar contenido factualmente incorrecto; la model card advierte que las salidas pueden contener errores y no deben usarse en decisiones críticas sin supervisión experta.
- Sesgos desconocidos: no se documenta información sobre sesgos del modelo base ni de la conversión.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en otros idiomas no está garantizado.
- Licencia Bilge Community 1.0: es necesario revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de cualquier uso comercial, y respetar la política de atribución y nomenclatura indicada por el autor original.
- Formato MLX: no es portable directamente a ecosistemas NVIDIA ni a herramientas como vLLM o llama.cpp sin reconversión.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la validación comunitaria disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/muctebadikmen/Mucteba-Bilge-9B-base-MLX-8bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Política de licencia y atribución: https://bilge.gov.tr/license
- Modelos abiertos oficiales de BİLGEM: https://www.bilge.gov.tr/acik-modellerimiz/
- Sitio oficial de TÜBİTAK BİLGEM: https://www.bilge.gov.tr
