# hksharma2004/citeqa-qwen3-4b-grpo-h1-verifier-lora

## Resumen

Este repositorio contiene un adaptador LoRA (no un modelo completo) entrenado sobre `hksharma2004/citeqa-qwen3-4b-sft`, un modelo derivado de la familia Qwen3 con 4.000 millones de parametros. El adaptador se ha optimizado mediante GRPO (Group Relative Policy Optimization) offline con la herramienta Halo, y su funcion es reforzar el comportamiento de citacion verificable en tareas de question answering con recuperacion (grounded QA / RAG). El autor es `hksharma2004` y el trabajo se enmarca en la competicion White Circle Halo.

El problema que aborda es concreto: que un modelo de QA sobre documentos recuperados genere respuestas acompanadas de citas que un verificador independiente pueda validar. La recompensa del entrenamiento GRPO proviene unicamente de ese verificador de citas, de modo que el adaptador aprende a producir atribuciones comprobables en lugar de afirmaciones sin respaldo. Es relevante para desarrolladores que construyen pipelines RAG y necesitan trazabilidad de las respuestas.

El adaptador tiene rango 32 y alpha 64, se aplica sobre todas las proyecciones de atencion y MLP, y se entreno durante 1 epoch con tasa de aprendizaje 1e-5 sobre el dataset `hksharma2004/citeqa-grpo-h1-verifier`. Al fusionarse con el modelo base da lugar a `hksharma2004/citeqa-qwen3-4b-grpo-h1-verifier`, que es el artefacto destinado a inferencia directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3 de 4B; rango 32, alpha 64, aplicado a todas las proyecciones de atencion y MLP |
| Parametros totales | No disponible (el adaptador LoRA es un subconjunto; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre un transformer decoder-only de la familia Qwen3 con 4.000 millones de parametros, previamente ajustado mediante SFT (`citeqa-qwen3-4b-sft`). Sobre esa base se aplica un LoRA de rango 32 y alpha 64 en todas las proyecciones de atencion y MLP, lo que permite modificar el comportamiento de generacion sin reentrenar los pesos completos.

El entrenamiento utiliza GRPO offline con la herramienta Halo durante 1 epoch a una tasa de aprendizaje de 1e-5, sobre el dataset `citeqa-grpo-h1-verifier`. La particularidad metodologica es que la funcion de recompensa la aporta exclusivamente un verificador de citas: el modelo recibe senal de refuerzo en funcion de si las citas que genera pueden validarse contra las fuentes, no de una metrica generica de calidad. El resultado fusionado con el base es `citeqa-qwen3-4b-grpo-h1-verifier`. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de QA sobre contexto recuperado.
- Citacion verificable: produce respuestas con atribuciones disenadas para ser comprobadas por un verificador externo.
- Grounded QA / RAG: orientado a responder a partir de documentos recuperados en lugar de conocimiento parametrico.
- Refuerzo por verificador: el comportamiento de citacion se ha optimizado con recompensa procedente de un checker de citas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente sobre base documental: el adaptador permite que el modelo responda a consultas de usuarios citando el fragmento concreto de la politica o manual recuperado, de modo que el equipo de soporte puede auditar cada afirmacion contra la fuente original.
- Asistentes de documentacion tecnica: integrado en un pipeline RAG, responde preguntas sobre APIs o guias internas adjuntando la referencia del documento empleado, lo que reduce el coste de revision manual por parte del equipo de ingenieria.
- Verificacion de afirmaciones en investigación: para flujos donde un analista necesita comprobar rapidamente si una respuesta esta respaldada por las fuentes recuperadas, el modelo genera citas que el verificador del proyecto puede validar de forma automatica.
- Generacion de respuestas auditables en entornos regulados: en dominios donde se exige trazabilidad (por ejemplo, cumplimiento normativo interno), el modelo produce respuestas con atribuciones comprobables en lugar de afirmaciones sin respaldo.
- Evaluacion comparativa de estrategias de RL para citacion: el adaptador sirve como brazo de comparacion frente al modelo enviado a la competicion, util para equipos que investigan como distintas recompensas afectan al comportamiento de citacion en modelos de 4B.
- Prototipado de sistemas RAG con modelos pequenos: al partir de un base de 4B y un adaptador ligero (repo de 0,1 GB), es adecuado para iterar rapidamente en entornos con recursos limitados antes de escalar a modelos mayores.
- Investigación sobre GRPO offline: el setup (Halo, recompensa de verificador, LoRA de rango 32) sirve como referencia reproducible para estudiar el ajuste por refuerzo con recompensas programaticas en modelos de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3 de 4B. En precision completa (fp16/bf16) se situa en torno a 8-10 GB; con cuantizacion de 4 bits puede bajar a unos 3-4 GB. El adaptador LoRA anade una sobrecarga minima.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con throughput alto; RTX 4090 o RTX 3090 para desarrollo e inferencia individual.
- Cabe en GPU de consumo: si, el modelo base de 4B en cuantizacion 4-bit o 8-bit cabe en tarjetas consumer con 8 GB o mas de VRAM, aunque el adaptador debe cargarse junto al base.
- Opciones de despliegue: transformers con PEFT (carga del adaptador segun el ejemplo de la model card), vLLM o TGI tras fusionar el adaptador con el base, llama.cpp u Ollama si se convierte a GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| citeqa-qwen3-4b-grpo-h1-verifier-lora (este) | 4B (base) + LoRA r32 | No disponible | Grounded QA con recompensa de verificador de citas | Apache 2.0 | Hugging Face (adaptador) |
| citeqa-qwen3-4b-sft | 4B | No disponible | SFT base de la familia citeqa | Apache 2.0 | Hugging Face |
| citeqa-qwen3-4b-grpo-h1-verifier | 4B | No disponible | Version fusionada del adaptador con el base | Apache 2.0 | Hugging Face |
| Qwen3-4B (base original) | 4B | No disponible | Modelo generalista | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base `hksharma2004/citeqa-qwen3-4b-sft` para funcionar.
- Solo soporta ingles segun los metadatos del repositorio.
- El entrenamiento se limita a 1 epoch sobre un dataset especifico; el ajuste puede ser limitado y muy orientado al dominio de citacion.
- La recompensa proviene unicamente de un verificador de citas, lo que puede favorecer respuestas con citas validas pero potencialmente menos utiles o naturales.
- Riesgo de alucinacion inherente a modelos de 4B y a tareas RAG: una cita verificable no garantiza que la afirmacion sea correcta en todos los casos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de entrenamiento antes de desplegar en produccion.
- El modelo esta vinculado a una competicion (White Circle Halo); su mantenimiento y soporte futuro no estan garantizados.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/hksharma2004/citeqa-qwen3-4b-grpo-h1-verifier-lora
- Modelo base (SFT): https://huggingface.co/hksharma2004/citeqa-qwen3-4b-sft
- Modelo fusionado: https://huggingface.co/hksharma2004/citeqa-qwen3-4b-grpo-h1-verifier
- Dataset de entrenamiento: https://huggingface.co/datasets/hksharma2004/citeqa-grpo-h1-verifier
- Demo y writeup: https://huggingface.co/spaces/hksharma2004/citeqa
- Herramienta Halo: https://github.com/whitecircle/halo
