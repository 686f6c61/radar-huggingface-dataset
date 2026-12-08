# deryana/nekopara-qwen2.5-3b

## Resumen

NEKOPARA Multi-Persona Brain es un adaptador LoRA (QLoRA de 4 bits) construido sobre `Qwen2.5-3B-Instruct`, desarrollado por el usuario deryana. Su propósito es interpretar de forma simultánea los ocho personajes principales de la franquicia NEKOPARA (Fraise, Chocola, Vanilla, Azuki, Maple, Coconut, Cinnamon y Shigure) simplemente cambiando el mensaje de sistema en tiempo de inferencia. Resuelve el problema de mantener personalidades coherentes y diferenciadas en un único modelo pequeño, evitando desplegar ocho modelos separados.

El modelo base es un transformer decoder-only de Qwen2.5 con 3.085.938.688 parámetros. El adaptador LoRA tiene rango 16 y alpha 32, y se aplica sobre los módulos de atención y MLP (q, k, v, o, gate, up, down). Se distribuye tanto en formato PEFT safetensors (114,25 MB) como en GGUF cuantizado Q4_K_M (1,84 GB), lo que permite ejecutarlo en GPUs de consumo y en CPU.

Es relevante porque demuestra un flujo completo de ajuste fino con Unsloth sobre una Tesla T4 de 15 GB, con un dataset bilingüe japonés-inglés de diálogo no adulto, y porque incluye modelos de voz emparejados (GPT-SoVITS v2) para construir un asistente conversacional con personajes. Su licencia es estrictamente no comercial, derivada de la Qwen Research License del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador PEFT LoRA |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512-1024 tokens recomendados (contexto nativo del base no indicado en la model card) |
| Tipos de cuantizacion | QLoRA 4-bit en entrenamiento; GGUF Q4_K_M para inferencia |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | no disponible en el repo; la model card indica uso personal, educativo y no comercial, y el base usa Qwen Research License (no comercial) |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF (Q4_K_M) |
| Rango LoRA / alpha | r = 16 / lora_alpha = 32 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Modelo base | unsloth/Qwen2.5-3B-Instruct-bnb-4bit |
| Tamano del repo | 2,8 GB |
| Hardware de entrenamiento | Google Colab Tesla T4 (15 GB VRAM) |

## Arquitectura y entrenamiento

El adaptador se entrena con Unsloth QLoRA en 4 bits sobre `Qwen2.5-3B-Instruct`, un transformer decoder-only con atención causal estándar. Los módulos LoRA se insertan en las proyecciones de atención (q, k, v, o) y en las proyecciones MLP (gate, up, down), con rango 16 y alpha 32. El entrenamiento se realizó con TRL/SFT sobre el dataset `deryana/nekopara-jp-en-speech`, que contiene únicamente diálogo no adulto (`is_adult == False`) en japonés e inglés, organizado por personaje.

La model card indica que el ajuste se finalizó tras aproximadamente cuatro ejecuciones iterativas en Colab T4 para afinar hiperparámetros LoRA, el orden del dataset y la copia de seguridad automática en Hugging Face tras el entrenamiento. No se documentan número de tokens de entrenamiento, composición exacta del dataset, ni uso de RLHF/DPO. La innovación principal no es arquitectónica sino de empaquetado: un único adaptador multi-persona seleccionable por prompt de sistema, con modelos de voz emparejados por personaje.

## Capacidades

- Generación de texto conversacional con ocho personalidades diferenciadas seleccionables mediante el mensaje de sistema.
- Roleplay multi-persona en japonés e inglés, con estilos de habla propios (por ejemplo, keigo para Shigure, tsundere para Azuki, tono seco para Vanilla).
- Diálogo multi-turno con contexto corto (512-1024 tokens recomendados).
- Generación de respuestas breves orientadas a líneas de diálogo (96-128 tokens nuevos recomendados).
- Soporte de decodificación con parámetros de muestreo ajustados (temperature 0.7, top_p 0.9, repetition_penalty 1.1).
- Integración con modelos TTS GPT-SoVITS v2 por personaje para pipelines de voz.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio nativo en la información disponible.

## Casos de uso

- Prototipado de chatbots de personaje: cambiar el prompt de sistema permite alternar entre los ocho personajes sin recargar pesos, útil para demos y pruebas de concepto de asistentes con personalidad.
- Aplicaciones de escritorio con Ollama: el GGUF Q4_K_M (1,84 GB) se ejecuta en GPUs de consumo de 8 GB, como demuestra la medición en una Radeon RX 6600 a 48-49 tok/s, adecuado para apps locales de chat.
- Investigación sobre ajuste fino multi-persona: sirve como referencia reproducible de QLoRA con Unsloth en una T4, con notebook de entrenamiento público.
- Generación de diálogo para proyectos de fan game o narrativa interactiva: el modelo produce líneas breves y estilizadas por personaje en japonés e inglés.
- Pipeline de voz conversacional: combinado con los modelos GPT-SoVITS v2 emparejados, permite construir un asistente hablado con un personaje activo en una sola GPU de 15 GB.
- Evaluación de coherencia de personaje: útil para comparar técnicas de prompting de sistema y medir deriva de personalidad en modelos pequeños.
- Experimentos de localización japonés-inglés: el entrenamiento bilingüe permite probar transferencia de estilo entre ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de recursos e inferencia:

| Metrica | Valor |
|---|---|
| VRAM de inferencia (QLoRA 4-bit) | ~2,5-3,0 GB |
| VRAM combinada cerebro + voz | Cabe en Tesla T4 (15 GB) o GPU de consumo de 8-12 GB con un personaje GPT-SoVITS activo |
| Throughput en AMD Radeon RX 6600 (8 GB, Ollama Vulkan) | 48-49 tok/s |
| Latencia en caliente (num_predict = 64) | 0,45-0,85 s |

## Requisitos de hardware

- VRAM estimada: ~2,5-3,0 GB para el adaptador en 4 bits; el GGUF Q4_K_M ocupa 1,84 GB en disco y cabe en GPUs de 8 GB.
- GPU recomendadas: Tesla T4 (15 GB) para entrenamiento e inferencia combinada con voz; GPUs de consumo de 8-12 GB (por ejemplo, Radeon RX 6600) para el GGUF.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más con el GGUF Q4_K_M.
- Opciones de despliegue: Ollama (GGUF), transformers + peft (adaptador safetensors), y potencialmente llama.cpp por el formato GGUF; no se documenta vLLM ni TGI.
- Latencia y throughput: 48-49 tok/s y 0,45-0,85 s de latencia en caliente medidos en Radeon RX 6600 con Ollama Vulkan y num_predict = 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| nekopara-qwen2.5-3b | 3,09 B | 512-1024 recomendados | No comercial (repo sin licencia explicita; base Qwen Research License) | HF (PEFT + GGUF) | Adaptador multi-persona de 8 personajes |
| Qwen2.5-3B-Instruct | 3,09 B | Contexto nativo de Qwen2.5 (no indicado en la ficha) | Qwen Research License (no comercial) | HF | Modelo base generalista, sin personalización |
| Adaptadores LoRA de personaje individuales | Variable | Variable | Depende del autor | HF | Requieren un adaptador por personaje; este unifica ocho |

No se dispone de datos de benchmarks para comparar rendimiento con alternativas; la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia no comercial: la model card restringe el uso a personal, educativo e investigación no comercial; prohíbe vender, redistribuir comercialmente o monetizar salidas.
- El modelo base Qwen2.5-3B-Instruct usa la Qwen Research License, también no comercial.
- Riesgo de alucinación y deriva de personaje en conversaciones largas, dado el contexto recomendado de 512-1024 tokens.
- Sesgos potenciales derivados del dataset de diálogo de un videojuego, con estereotipos de personaje marcados.
- Soporte limitado a japonés e inglés; no se garantiza calidad en castellano ni en otros idiomas.
- No se documentan capacidades de tool calling, agentes ni visión; no debe asumirse su disponibilidad.
- El contenido se limita a diálogo no adulto del dataset, pero no hay filtros de seguridad documentados en producción.
- Los personajes, voces, guiones y marcas pertenecen a sus titulares; el uso de la propiedad intelectual puede estar restringido.
- Repo con 203 descargas y 0 likes en el momento de la consulta: ecosistema pequeño y poca validación externa.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/deryana/nekopara-qwen2.5-3b
- Dataset de entrenamiento: https://huggingface.co/datasets/deryana/nekopara-jp-en-speech
- Modelos de voz emparejados (GPT-SoVITS): https://huggingface.co/deryana/nekopara-gpt-sovits
- Notebook de entrenamiento: https://github.com/deriana/nekopara-datasets-builder/blob/main/notebooks/train_qwen25_colab.ipynb
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
