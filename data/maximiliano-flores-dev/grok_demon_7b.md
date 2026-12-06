# Maximiliano-Flores-Dev/grok_demon_7b

## Resumen

Grok Demon 7B es un ajuste fino (fine-tune) del modelo Qwen2.5-7B-Instruct, desarrollado por el usuario independiente Maximiliano-Flores-Dev y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de la release v1 de una serie de modelos orientados a conversacion en espanol, construida mediante SFT con LoRA sobre la base `unsloth/qwen2.5-7b-instruct-unsloth-bnb-4bit` y posteriormente fusionada (merge) en pesos completos en bfloat16. El repositorio contiene los pesos fusionados finales, no un adaptador, y suma 7.615.616.512 parametros con arquitectura Qwen2 (`Qwen2ForCausalLM`).

El modelo es relevante principalmente como caso de estudio de un pipeline de ajuste eficiente con Unsloth y TRL, y como base obligatoria del adaptador posterior `grok_demon_7b_v2.1`, que el propio autor describe como bilingue ES/EN y de rendimiento superior. La model card marca explicitamente esta v1 como deprecada como modelo final, aunque conserva su utilidad como pesos base para cargar el adaptador v2.1.

Se trata de un modelo de nicho, con 103 descargas y 1 like en el momento de la consulta, sin benchmarks publicados ni documentacion sobre el dataset de entrenamiento. Su interes tecnico reside en la cadena de entrenamiento documentada y en el uso de la plantilla ChatML con una persona definida ("Grok Demon"), mas que en unas capacidades verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (`Qwen2ForCausalLM`), transformer decoder-only |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct, sin confirmar por el autor) |
| Tipos de cuantizacion | bfloat16 en el repo; GGUF disponible en `mradermacher/grok_demon_7b-GGUF` |
| Idiomas soportados | es (segun model card); los tags de Hugging Face indican en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, ~15,2 GB), mas `config.json`, `generation_config.json`, `chat_template.jinja`, `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/qwen2.5-7b-instruct-unsloth-bnb-4bit`, una version cuantizada en 4 bits de Qwen2.5-7B-Instruct preparada para entrenamiento con Unsloth. Sobre esa base se entreno un LoRA v1 con Unsloth y TRL (SFT), y el delta resultante se fusiono de forma irreversible sobre los pesos, guardando el resultado en bfloat16. El repositorio final no contiene cuantizacion 4-bit ni adaptadores: es un modelo completo de ~15,2 GB distribuido en cuatro shards safetensors, con `lm_head.weight` presente y `config.json` con `architectures` definida.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La unica innovacion tecnica documentada es el uso de Unsloth para acelerar el entrenamiento (el autor afirma "2x mas rapido") y la fusion de pesos para producir un checkpoint standalone. La plantilla de chat es ChatML con una persona definida, lo que condiciona el estilo de las respuestas.

## Capacidades

- Generacion de texto conversacional en espanol, con plantilla ChatML y persona "Grok Demon".
- Razonamiento y respuesta a instrucciones heredados de Qwen2.5-7B-Instruct, sin evaluacion independiente publicada.
- Generacion de codigo y matematicas: capacidad heredada de la base, no verificada en este fine-tune.
- Soporte de tool calling / function calling: no documentado en la model card; la base Qwen2.5 lo soporta, pero no hay confirmacion de que se conserve tras el SFT.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: la model card declara solo espanol; los tags de HF indican `en`. La v2.1 se anuncia como bilingue ES/EN, lo que sugiere que la v1 no lo era.
- Capacidad especial: ninguna declarada (sin vision, audio ni modo thinking explicito).

## Casos de uso

- Prototipado de asistentes conversacionales en espanol: el modelo puede mantener dialogos multi-turno con la plantilla ChatML incluida, adecuado para validar flujos de conversacion antes de invertir en un modelo mayor.
- Base para adaptadores posteriores: es el checkpoint obligatorio para cargar `grok_demon_7b_v2.1` mediante PEFT, tal como documenta el autor; util en pipelines que ya tengan la v2.1 integrada.
- Experimentacion academica con SFT y merge de LoRA: sirve como referencia reproducible de la cadena Unsloth + TRL + fusion de pesos en bf16.
- Generacion de texto asistida en local: al existir versiones GGUF, puede desplegarse con llama.cpp u Ollama en equipos de gama consumer para tareas de redaccion y resumen en espanol.
- Evaluacion comparativa de fine-tunes comunitarios: util como punto de partida para medir el efecto del SFT sobre Qwen2.5-7B-Instruct en tareas en castellano.
- Chatbot de bajo volumen con requisitos de licencia permisiva: la licencia Apache-2.0 permite uso comercial sin restricciones adicionales, adecuado para prototipos internos.
- No se recomienda como modelo final en produccion: el propio autor lo marca como deprecado en favor de la v2.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: ~15,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion 8 bits: ~8 GB de pesos; en 4 bits (GGUF Q4): ~4,5-5 GB.
- GPU recomendadas para bf16: A100 40/80 GB, H100, L40S, RTX 4090 (24 GB, justa para contexto corto).
- Cabe en GPU consumer: si, en RTX 4090 con bf16 y contexto moderado, y en GPUs de 8-12 GB usando las versiones GGUF cuantizadas.
- Opciones de despliegue: transformers (documentado por el autor), vLLM, TGI (tag `text-generation-inference`), llama.cpp y Ollama mediante los GGUF de mradermacher.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Grok Demon 7B (este) | ~7,6 B | no disponible | Apache-2.0 | HF, 103 descargas | Fine-tune comunitario, sin benchmarks, deprecado por el autor |
| Qwen2.5-7B-Instruct | ~7,6 B | 32.768 tokens (segun documentacion de Qwen) | Apache-2.0 | HF, ampliamente usado | Base original, con benchmarks publicados por el desarrollador |
| Mistral-7B-Instruct-v0.3 | ~7,2 B | 32.768 tokens | Apache-2.0 | HF, muy extendido | Alternativa generalista con soporte de function calling |
| Llama-3.1-8B-Instruct | ~8 B | 131.072 tokens | Llama 3.1 Community License | HF, muy extendido | Mayor contexto, licencia con restricciones de uso |

La comparacion con la base Qwen2.5-7B-Instruct es la mas directa: este modelo anade un SFT orientado a conversacion en espanol pero no documenta mejoras medibles ni conserva necesariamente todas las capacidades de la base (tool calling, contexto largo, multilingue).

## Limitaciones y advertencias

- Modelo marcado como deprecado por el propio autor; la version recomendada es el adaptador `grok_demon_7b_v2.1`.
- Ausencia total de benchmarks: no hay evidencia publicada de mejora sobre Qwen2.5-7B-Instruct ni de degradacion en tareas generales.
- Dataset de entrenamiento no documentado: se desconoce la composicion, el volumen y la procedencia de los datos, lo que impide evaluar sesgos y calidad.
- Riesgo de alucinacion: inherente a los modelos de 7B y no mitigado de forma documentada; sin evaluacion de fidelidad.
- Cobertura idiomatica dudosa: la model card declara solo espanol mientras que los tags de HF indican `en`; el rendimiento en otros idiomas no esta verificado.
- Longitud de contexto no confirmada: aunque la base Qwen2.5-7B-Instruct soporta contextos largos, el autor no especifica si el fine-tune los conserva.
- Persona "Grok Demon" en la plantilla de chat: puede inducir un estilo de respuesta no neutral, poco adecuado para aplicaciones que requieran tono controlado.
- Licencia Apache-2.0 permisiva para uso comercial, pero sin garantias del autor; conviene auditar el modelo antes de desplegarlo en produccion.
- Repositorio de 29,4 GB con pesos duplicados en formato safetensors y GGUF externo: verificar integridad de los shards al descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maximiliano-Flores-Dev/grok_demon_7b
- Adaptador recomendado v2.1: https://huggingface.co/Maximiliano-Flores-Dev/grok_demon_7b_v2.1
- Version GGUF: https://huggingface.co/mradermacher/grok_demon_7b-GGUF
- Perfil del autor: https://huggingface.co/Maximiliano-Flores-Dev
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Modelo base: https://huggingface.co/unsloth/qwen2.5-7b-instruct-unsloth-bnb-4bit
