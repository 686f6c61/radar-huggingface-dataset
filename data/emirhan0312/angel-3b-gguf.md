# emirhan0312/Angel-3b-GGUF

## Resumen

Angel-3b es un modelo de lenguaje conversacional y orientado a programación desarrollado por el usuario independiente emirhan0312 dentro del ecosistema Project-0312. Se trata de un ajuste fino (fine-tuning) del modelo Qwen/Qwen2.5-Coder-3B-Instruct de Alibaba, realizado mediante LoRA con la librería Unsloth y distribuido exclusivamente en formato GGUF cuantizado a Q4_K_M. El modelo hereda la arquitectura transformer densa de Qwen2.5-Coder y sus 3.085.938.688 parámetros totales.

El objetivo declarado es ofrecer asistencia de código y conversación general en turco e inglés con una huella mínima (aproximadamente 1,93 GB en disco), pensada para GPUs de baja VRAM y hardware de borde. Es relevante como ejemplo de derivado comunitario ligero: mantiene la licencia Apache 2.0 del modelo base y está etiquetado como compatible con endpoints conversacionales.

No obstante, la información publicada por el autor es muy escasa: no se detallan volúmenes de entrenamiento, composición del dataset ni resultados de evaluación, y el modelo cuenta con un número muy reducido de descargas, por lo que debe tratarse como un artefacto experimental más que como una alternativa consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3.085.938.688 (3,1B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); el repositorio indica formato GGUF, no se listan otras variantes |
| Idiomas soportados | Turco (tr), ingles (en) y lenguajes de programacion principales |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamano del repo: 1,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-3B-Instruct, un transformer decoder-only denso con atención causal estándar y 3,1B parámetros. Sobre esa base se aplicó un ajuste fino supervisado mediante LoRA usando Unsloth, una librería que optimiza el entrenamiento de bajo rango en memoria. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO adicionales.

La única innovación técnica documentada es el pipeline de cuantización a Q4_K_M en formato GGUF, orientado a reducir el peso a aproximadamente 1,93 GB para permitir inferencia en GPUs con poca VRAM. No se mencionan técnicas como decodificación especulativa, atención lineal o modos de razonamiento extendido. Tampoco se detalla la longitud de contexto efectiva tras el ajuste, dato que conviene verificar en la configuración del modelo base.

## Capacidades

- Generación de texto conversacional en turco e inglés.
- Asistencia de programación: generación, explicación y edición de código en lenguajes principales.
- Conversación multi-turno en formato chat (etiqueta conversational en el repositorio).
- Compatibilidad declarada con endpoints (endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Visión, audio o modo thinking explícito: no disponible.

## Casos de uso

- Autocompletado y generación de código en el editor: al derivar de Qwen2.5-Coder, puede sugerir funciones y fragmentos en lenguajes habituales; su tamaño de 3B permite ejecutarlo en local junto al IDE.
- Asistencia conversacional en turco: útil para equipos que necesitan un chatbot ligero que responda en turco e inglés sin depender de la nube.
- Prototipado en hardware de borde: con ~1,93 GB en Q4_K_M cabe en dispositivos con poca memoria, lo que permite desplegar demos de chat o de ayuda al código en Raspberry Pi o mini-PC.
- Explicación y documentación de código: puede resumir fragmentos y generar comentarios o docstrings en entornos con recursos limitados.
- Filtrado y reescritura de texto bilingüe: adecuado para tareas de transformación de texto turco-inglés en pipelines ligeros.
- Entorno de pruebas para fine-tuning: sirve como referencia para experimentar con LoRA y cuantización GGUF sobre una base conocida y con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 2-3 GB para inferencia con Q4_K_M, considerando pesos (~1,93 GB) más overhead de contexto y caché KV.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060); en entornos profesionales, A100 o H100 no son necesarias pero funcionarían.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más de VRAM; también en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag endpoints_compatible sugiere uso con endpoints tipo TGI o vLLM (vLLM requiere conversión a otro formato).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Angel-3b (este modelo) | 3,1B | no disponible | Apache 2.0 | GGUF (Q4_K_M) | Fine-tuning comunitario de Qwen2.5-Coder-3B |
| Qwen2.5-Coder-3B-Instruct | 3,1B | 32K (según model card oficial de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo base, con benchmarks publicados por el autor original |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32K (según model card oficial) | Apache 2.0 | safetensors, GGUF | Alternativa más pequeña para hardware muy limitado |
| Llama-3.2-3B-Instruct | 3,2B | 128K (según model card oficial) | Llama 3.2 Community License | safetensors, GGUF | Comparable en tamaño, licencia más restrictiva |

Los datos de contexto de los modelos comparables provienen de sus fichas oficiales; los de Angel-3b no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Ausencia de evaluación publicada: no hay benchmarks que permitan verificar la calidad del ajuste fino frente al modelo base.
- Riesgo de alucinación: como todo modelo de 3B, puede generar código o afirmaciones incorrectas con seguridad aparente.
- Idiomas: el soporte declarado se limita a turco e inglés; el rendimiento en castellano no está garantizado.
- Contexto: se desconoce la longitud de contexto efectiva tras el ajuste; conviene probarla antes de usarlo en conversaciones largas.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen2.5-Coder-3B-Instruct.
- Madurez: repositorio con muy pocas descargas y un único like; no hay evidencia de mantenimiento ni de soporte de la comunidad.
- Formato: solo se distribuye GGUF cuantizado; no hay pesos en safetensors para reentrenamiento o evaluación fina.

## Enlaces

- Hugging Face: https://huggingface.co/emirhan0312/Angel-3b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- GitHub del autor: https://github.com/em1rhan-0312
