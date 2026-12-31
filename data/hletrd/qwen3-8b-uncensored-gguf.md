# hletrd/Qwen3-8B-Uncensored-GGUF

## Resumen

Qwen3-8B-Uncensored-GGUF es una versión cuantizada en formato GGUF del modelo Qwen3-8B (8.190.735.360 parámetros según los metadatos del Hub) sometida a un proceso de «abliteration» que elimina los mecanismos de rechazo del modelo original, comercializada y distribuida por el usuario hletrd bajo licencia Apache 2.0. El modelo resuelve la necesidad de ejecutar un LLM de 8B en hardware de consumo mediante llama.cpp, con pesos cuantizados e imatrix, manteniendo las capacidades conversacionales y de razonamiento del Qwen3-8B de referencia.

Es relevante porque combina tres características poco habituales a la vez: cuantización GGUF optimizada con imatrix para inferencia local, eliminación de filtros de rechazo (sin las etiquetas think habituales del modelo base, según la propia model card) y una ventana de contexto de 32.768 tokens en el modelo original, lo que lo hace atractivo para desarrolladores que necesitan un modelo sin restricciones de contenido ejecutándose íntegramente en local.

El repositorio agrupa múltiples cuantizaciones (38,3 GB en total) y requiere aceptar condiciones de acceso en Hugging Face (gated). El autor lo etiqueta como base no restringida para generación de texto en inglés, con compatibilidad con endpoints y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Qwen3 del modelo base) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base Qwen3-8B) |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (múltiples niveles disponibles en el repo) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3-8B, un transformer denso de 8B parámetros desarrollado por el equipo Qwen. Sobre ese base_model se aplica una técnica de abliteration (eliminación de la dirección de rechazo en los pesos) con un finetune posterior para producir la variante sin mecanismos de censura. El autor etiqueta el resultado como «abliterated» y «uncensored», y añade cuantizaciones GGUF generadas con imatrix para reducir el impacto de la cuantización en la perplejidad.

No se ha publicado en la información disponible el número exacto de tokens de entrenamiento del finetune, ni la composición del dataset empleado en el proceso de abliteration, ni si hubo RLHF o DPO sobre el modelo base. El modelo base Qwen3-8B incluye un modo de pensamiento que utiliza etiquetas think; la model card de esta variante no documenta si dicho modo se mantiene intacto tras la abliteration.

## Capacidades

- Generación de texto y conversaciones multi-turno en inglés, con el modelo etiquetado como «conversational».
- Razonamiento y matemáticas heredados del modelo base Qwen3-8B.
- Generación de código (capacidad del Qwen3-8B de referencia; no verificada específicamente en la model card de esta variante).
- Ausencia de mecanismos de rechazo: el modelo no aplica filtros de contenido típicos del base.
- Compatibilidad con llama.cpp y con el formato GGUF, incluyendo endpoints compatibles según los tags del repositorio.
- Soporte de cuantizaciones con imatrix para reducir el error de cuantización.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Inferencia local en estación de trabajo: el formato GGUF permite ejecutar el modelo con llama.cpp en una RTX 4090 o en una GPU de 16 GB usando cuantizaciones Q4_K_M, con una ventana de 32.768 tokens útil para analizar documentos largos sin salir del entorno local.
- Investigación sobre seguridad y alineación: la variante abliterated sirve para estudiar cómo cambia el comportamiento del modelo al eliminar la dirección de rechazo, comparando respuestas con el Qwen3-8B original en un mismo conjunto de prompts.
- Pipelines de transcripción y resumen de documentos internos: al no filtrar contenidos sensibles, encaja en flujos de trabajo con datos propietarios donde los modelos comerciales rechazarían procesar ciertos textos.
- Sistemas de «red teaming» automatizado: el modelo puede actuar como generador de prompts y casos límite para evaluar la robustez de otros LLM desplegados.
- Generación creativa sin restricciones: escritura de ficción, guiones y contenido narrativo con temáticas controvertidas que los modelos alineados rechazan, ejecutándose en local con total privacidad.
- Prototipado de agentes conversacionales: al ser compatible con llama.cpp y endpoints, puede embeberse en prototipos de chat multi-turno y delegar la capa de seguridad a un filtro externo controlado por el desarrollador.
- Evaluación comparativa de cuantizaciones: el repositorio publica varias cuantizaciones GGUF con imatrix, lo que permite medir el trade-off calidad/tamaño en tareas de razonamiento antes de elegir una variante para producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para 8B parámetros, aproximadamente 5–6 GB en cuantización Q4_K_M, 7–8 GB en Q5_K_M, 8–9 GB en Q6_K y 16 GB en Q8_0 o FP16 (estimaciones estándar para 8B en GGUF; el repositorio no publica tablas de VRAM).
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones altas e inferencia cómoda con contexto largo; A100 40/80 GB y H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en GPUs de 8 GB o superiores con cuantizaciones Q4, y en 16 GB con margen amplio para el contexto de 32.768 tokens.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), y servidores compatibles con GGUF; el repo indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hletrd/Qwen3-8B-Uncensored-GGUF (este) | 8,2B | 32.768 | Apache 2.0 | GGUF, gated en HF |
| Qwen/Qwen3-8B (base) | 8,2B | 32.768 | Apache 2.0 | Peso completo y GGUF oficiales |
| Modelos Dolphin (abliterated, familia 8B) | ~7–8B | variable (8K–32K) | variable por variante | GGUF y safetensors |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | Peso completo y GGUF |

Comparado con su base Qwen3-8B, la diferencia principal es la abliteration y la disponibilidad exclusiva en GGUF; el contexto y la licencia se mantienen. Frente a otros modelos abliterated de 8B (familia Dolphin, variantes de Llama), comparte la eliminación de filtros pero hereda la ventana de 32K de Qwen3 y una licencia Apache 2.0 más permisiva. Frente a Llama 3.1 8B Instruct, este modelo no ofrece 128K de contexto ni el ecosistema oficial de Meta, pero sí una licencia Apache y la ausencia de rechazos. No hay datos de benchmarks publicados para esta variante que permitan una comparación de rendimiento.

## Limitaciones y advertencias

- La abliteration elimina mecanismos de rechazo, por lo que el modelo puede producir contenido dañino, ilegal o inseguro; no debe exponerse a usuarios finales sin una capa de moderación externa.
- Riesgo de alucinación habitual en modelos de 8B; no hay evidencia publicada sobre el efecto de la abliteration en la fidelidad factual.
- Idiomas: el repositorio declara únicamente inglés; no se garantiza calidad en castellano ni en otros idiomas aunque el base sea multilingüe.
- Licencia Apache 2.0 del modelo base, pero la model card no detalla restricciones adicionales específicas para la variante abliterated; el autor no ofrece garantías éticas ni de uso responsable.
- El repositorio está marcado como acceso restringido (gated): requiere aceptar condiciones en Hugging Face para descargar.
- No hay benchmarks publicados, por lo que la degradación por cuantización y por abliteration no está cuantificada.
- Los tags de idioma y el procesado de contenido no verifican el comportamiento real en producción; conviene auditar el modelo con el conjunto de prompts propio antes de desplegarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio llama.cpp (formato GGUF): https://github.com/ggerganov/llama.cpp
- Ollama (despliegue local): https://ollama.com
