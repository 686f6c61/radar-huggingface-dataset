# ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF

## Resumen

Meta-Llama-3.1-8B-Instruct-abliterated-GGUF es una cuantización en formato GGUF del modelo mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated, una variante "abliterated" (sin rechazo o uncensored) del Meta-Llama-3.1-8B-Instruct original de Meta. El repositorio lo publica el usuario ggufvault y su propósito es facilitar el despliegue local del modelo en entornos como Ollama, llama.cpp, LM Studio, Jan o KoboldCpp, sin necesidad de infraestructura de GPU de datacenter.

El modelo cuenta con 8.030.261.312 parámetros (aproximadamente 8,03 mil millones) y una ventana de contexto máxima de 131.072 tokens según la model card. La cuantización disponible en este repositorio es Q8_0 (8,54 GB), con un requisito de memoria estimado de unos 10,4 GB. La arquitectura es LlamaForCausalLM, un transformer causal estándar de la familia Llama 3.1.

Es relevante ahora porque las variantes abliterated permiten a desarrolladores e investigadores experimentar con modelos sin las capas de rechazo del modelo base, y los formatos GGUF cuantizados permiten ejecutar el modelo en hardware de consumo. La licencia es llama3.1, lo que impone restricciones comerciales específicas que deben revisarse antes de usos productivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal) |
| Parametros totales | 8.030.261.312 (~8,03B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0 (disponible en el repo); la model card menciona Q6_K, Q5_K_M, Q4_K_M pero no aparecen como archivos en este repositorio |
| Idiomas soportados | No disponible |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es una cuantización del modelo base mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated, que a su vez deriva de meta-llama/Meta-Llama-3.1-8B-Instruct. La arquitectura es LlamaForCausalLM, un transformer causal denso de 8,03B parámetros con atención estándar y ventana de contexto de 131.072 tokens. La cuantización se realizó mediante conversión estática K-Quant con llama.cpp, generando un archivo Q8_0 de 8,54 GB.

El proceso "abliterated" consiste en la eliminación de las direcciones de activación asociadas al rechazo (refusal) en el modelo instruct original, técnica conocida como ablation de direcciones. Esto produce un modelo que, según la model card, es "uncensored" y no aplica las capas de rechazo típicas del modelo instruct. No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base, más allá de lo que se conoce del Llama 3.1 Instruct original (no proporcionado en la información disponible). La model card no describe innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en formato chat (plantilla Llama 3 con etiquetas de cabecera específicas).
- Razonamiento y generación de código, heredados del modelo Llama 3.1 8B Instruct.
- Soporte de tool calling / function calling: la model card menciona que se puede habilitar con `--jinja` en llama-server para tool calling nativo.
- Capacidades multilingües: no disponibles en la información proporcionada (la model card no lista idiomas).
- Modo "uncensored": el proceso abliterated elimina las capas de rechazo del modelo instruct original, permitiendo respuestas que el modelo base rechazaría.
- Capacidad de contexto largo: hasta 131.072 tokens según la model card.
- No se mencionan capacidades de visión, audio ni thinking mode.

## Casos de uso

- Despliegue local en estaciones de trabajo: el archivo Q8_0 de 8,54 GB cabe en GPUs consumer de 12 GB o más (por ejemplo, RTX 3060 12GB, RTX 4070, RTX 4090) y permite ejecutar el modelo con llama.cpp, Ollama o LM Studio sin infraestructura cloud. Es adecuado para desarrollo y pruebas offline.
- Experimentación en investigación sobre seguridad y alineación: la variante abliterated permite estudiar el comportamiento de un modelo sin capas de rechazo, comparándolo con el modelo instruct original para analizar diferencias en respuestas, sesgos y tasas de rechazo.
- Generación de código en pipelines locales: el modelo hereda las capacidades de código de Llama 3.1 8B Instruct y puede integrarse en flujos de CI/CD o asistentes de código locales mediante llama-server con API compatible con OpenAI.
- Chat conversacional multi-turno con contexto largo: gracias a la ventana de 131.072 tokens, puede gestionar conversaciones extensas o procesar documentos largos en una sola sesión, útil para análisis de documentos o resúmenes de contratos.
- Prototipado de agentes con tool calling: la model card indica que con `--jinja` en llama-server se habilita tool calling nativo, lo que permite construir agentes que invocan funciones externas en entornos locales.
- Evaluación de cuantizaciones: el repositorio sirve como referencia para comparar la calidad de Q8_0 frente a otras cuantizaciones (Q6_K, Q5_K_M, Q4_K_M mencionadas en la model card) en tareas de generación de texto.
- Educación y demostraciones: al ser un modelo de 8B con licencia llama3.1 y formato GGUF, es adecuado para talleres y demos sobre cuantización, despliegue local y técnicas de abliteration.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,4 GB para el archivo Q8_0 (8,54 GB de pesos más margen para KV-cache y overhead).
- GPU recomendadas: RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090, A100, H100 (cualquier GPU con 12 GB o más de VRAM para Q8_0).
- Cabe en consumer GPU: sí, en GPUs con 12 GB o más de VRAM (RTX 3060 12GB, RTX 4070, RTX 4090). En GPUs de 8 GB no cabe Q8_0 completo; sería necesario usar cuantizaciones menores (Q4_K_M, Q5_K_M) o descarga parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp (CLI y servidor OpenAI-compatible), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI (conexión OpenAI-compatible), llama-swap.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota de la model card: se recomienda habilitar Flash Attention y full GPU offload (NGL) cuando el hardware lo soporte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Meta-Llama-3.1-8B-Instruct-abliterated-GGUF (este) | 8,03B | 131.072 | llama3.1 | GGUF Q8_0 | Variante abliterated, cuantizada por ggufvault |
| meta-llama/Meta-Llama-3.1-8B-Instruct | 8,03B | 131.072 | llama3.1 | safetensors | Modelo instruct original con capas de rechazo |
| mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated | 8,03B | 131.072 | llama3.1 | safetensors | Modelo base abliterated sin cuantizar |

No se dispone de datos de rendimiento comparativo (benchmarks) en la información proporcionada para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo hereda los sesgos del Llama 3.1 8B Instruct original.
- Riesgo de alucinación: presente, como en cualquier modelo de 8B parámetros; no se han publicado evaluaciones específicas en la información disponible.
- Limitaciones de contexto o idioma: la ventana de contexto es de 131.072 tokens según la model card, pero no se especifican idiomas soportados. El rendimiento en contextos muy largos puede degradarse en modelos de 8B.
- Restricciones de licencia: la licencia llama3.1 impone condiciones específicas para uso comercial (política de uso aceptable de Llama 3.1); debe revisarse antes de cualquier despliegue productivo.
- Caveat importante: al tratarse de una variante abliterated (uncensored), el modelo puede generar contenido que el modelo instruct original rechazaría; esto implica riesgos de seguridad y de cumplimiento que deben gestionarse en producción.
- La cuantización Q8_0 es la única disponible en este repositorio; la model card menciona otras cuantizaciones (Q6_K, Q5_K_M, Q4_K_M) pero no aparecen como archivos descargables en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que no permite evaluar su adopción ni validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Meta-Llama-3.1-8B-Instruct-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
- Modelo upstream original: https://huggingface.co/meta-llama/Meta-Llama-3.1-8B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
