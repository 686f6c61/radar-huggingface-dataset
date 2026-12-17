# cosmicishan/Llama-3.1-8B-PDDL-CoT-SFT

## Resumen

Llama-3.1-8B-PDDL-CoT-SFT es un ajuste fino (SFT) del modelo base meta-llama/Llama-3.1-8B, publicado por el usuario cosmicishan en Hugging Face. El modelo está especializado en generación de texto orientada a planificación automática en formato PDDL (Planning Domain Definition Language) mediante razonamiento paso a paso (chain-of-thought).

Se trata de un modelo de 8.030.261.248 parámetros (aproximadamente 8B) con arquitectura transformer decoder-only heredada de Llama 3.1, y una ventana de contexto de 128.000 tokens según las especificaciones del modelo base. El repositorio ocupa 16,1 GB en formato safetensors.

Su relevancia es acotada: no hay métricas publicadas, descargas ni likes, y la información disponible se limita a los metadatos del Hub. Resulta útil como ejemplo de ajuste fino vertical para tareas de planificación simbólica, pero no hay evidencia pública de su calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 (~8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1-8B; no verificada en la model card) |
| Tipos de cuantizacion | no disponible (repo en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.1-8B, un transformer decoder-only con normalización RMSNorm, activación SwiGLU, atención con RoPE y GQA (Grouped Query Attention). El ajuste se realizó mediante SFT (supervised fine-tuning) sobre el modelo base, según indica el sufijo del identificador.

No se han publicado detalles sobre el dataset de entrenamiento, el número de tokens, la composición de los ejemplos PDDL, ni si hubo etapas de RLHF o DPO. Tampoco se documenta el procedimiento de generación de las cadenas de razonamiento (chain-of-thought) usadas como objetivo de entrenamiento. Los tags del repositorio confirman el enfoque en PDDL, planning y chain-of-thought, pero no hay más información técnica.

## Capacidades

- Generación de texto en inglés (idiomas no verificados explícitamente).
- Razonamiento paso a paso (chain-of-thought) orientado a tareas de planificación.
- Generación de dominios y problemas PDDL, presumiblemente con trazas de razonamiento intermedias.
- Capacidad de planificación simbólica en el dominio de la inteligencia artificial clásica.
- Soporte de tool calling: no disponible (no documentado).
- Soporte de agentes multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponibles.
- Capacidades especiales: ajuste específico para PDDL + CoT; sin visión, audio ni modo thinking documentado.

## Casos de uso

- Generación automática de dominios PDDL: el modelo puede producir archivos de dominio a partir de descripciones textuales, útil en pipelines de investigación en planificación clásica.
- Formulación de problemas de planificación: dado un dominio, generar instancias PDDL con objetos, predicados y objetivos plausibles para benchmarks.
- Explicación de planes: usar el modo chain-of-thought para justificar por qué un plan PDDL es válido o inválido, apoyando tareas docentes o de depuración.
- Integración en pipelines de verificación: alimentar un planificador simbólico (Fast Downward, VAL) con problemas generados por el modelo y filtrar los inválidos.
- Prototipado de asistentes para dominios de planificación: construir un asistente conversacional que traduzca lenguaje natural a PDDL en entornos controlados.
- Investigación en razonamiento neuro-simbólico: usar el modelo como componente generativo dentro de un sistema híbrido que combine LLM con planificadores clásicos.
- Generación de datos sintéticos para entrenar planificadores o modelos más pequeños en tareas PDDL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: ~16 GB para los pesos, más overhead de KV cache (crece con la longitud de contexto; a 128k tokens puede superar los 30-40 GB adicionales según batch).
- VRAM estimada en cuantización 8 bits: ~8-9 GB para pesos.
- VRAM estimada en cuantización 4 bits (GGUF Q4): ~5-6 GB para pesos.
- GPU recomendadas: A100 40/80 GB, H100, L40S para contexto largo; RTX 4090 (24 GB) viable en FP16 con contexto moderado o en cuantización 8/4 bits.
- Consumer GPU: sí, en RTX 3090/4090 (24 GB) con cuantización 4-8 bits; en GPUs de 12-16 GB solo con cuantización 4 bits y contexto reducido.
- Opciones de despliegue: transformers, vLLM, TGI (tag text-generation-inference presente), llama.cpp/Ollama si se generan GGUF (no publicadas en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-PDDL-CoT-SFT (este) | 8B | 128k (heredado) | SFT PDDL + CoT | llama3.1 | Gated en HF |
| meta-llama/Llama-3.1-8B | 8B | 128k | Base generalista | llama3.1 | Gated en HF |
| Llama-3.1-8B-Instruct | 8B | 128k | Instrucciones generales | llama3.1 | Gated en HF |
| Modelos especializados en PDDL (p. ej. variantes de LLM+PDDL en la literatura) | variable | no disponible | Planificación simbólica | variable | No comparable directamente |

La comparativa directa con otros ajustes PDDL no es posible con los datos disponibles; el modelo base y su versión Instruct son los referentes naturales.

## Limitaciones y advertencias

- Ausencia total de benchmarks, model card detallada y métricas de evaluación: no hay evidencia pública de calidad.
- Riesgo de alucinación alto en la generación de PDDL: los planes generados deben validarse con un planificador simbólico (VAL, Fast Downward).
- Idiomas soportados no documentados; se asume inglés por herencia de Llama 3.1, pero no está verificado.
- Licencia Llama 3.1: restricciones de uso comercial (política de uso aceptable, umbral de 700M usuarios mensuales para licencia comercial separada) y obligación de mostrar "Built with Llama".
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que complica la reproducibilidad y el despliegue automatizado.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.
- Riesgo de sobreajuste al dataset específico de PDDL/CoT usado en el SFT; el rendimiento fuera de ese dominio no está caracterizado.
- No se documenta si el ajuste preserva las capacidades generales del modelo base (posible olvido catastrófico).

## Enlaces

- Hugging Face: https://huggingface.co/cosmicishan/Llama-3.1-8B-PDDL-CoT-SFT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
- No se han encontrado papers, blogs, repos ni demos adicionales en la información disponible.
