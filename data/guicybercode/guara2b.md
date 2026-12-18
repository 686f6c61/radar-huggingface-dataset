# guicybercode/Guara2B

## Resumen

Guará 2B es un modelo de conversación en portugués de Brasil desarrollado por la comunidad cybercodebr (cuenta guicybercode) y publicado en Hugging Face. Parte del modelo base unsloth/Qwen3.5-2B, un Qwen3.5 de 2.431.476.544 parámetros, sobre el que se aplica un ajuste supervisado (SFT) con LoRA para especializarlo en respuestas claras, directas y culturalmente contextualizadas en portugués brasileño, con especial atención a São Paulo. El nombre proviene de la Represa de Guarapiranga y del ave guará.

El repositorio distribuye el modelo fusionado en formato GGUF con cuantización Q4_K_M (aproximadamente 1,31 GB) junto con los adaptadores LoRA de las distintas rondas de entrenamiento (v1 con r=96 y v3 con r=320). La ventana de contexto alcanza los 262.144 tokens, lo que lo hace adecuado para conversaciones de contexto largo y tareas de recuperación documental en portugués.

Su relevancia radica en ser un modelo pequeño (2,4B parámetros) optimizado para un idioma y una variante regional concretos, ejecutable en hardware de consumo mediante llama.cpp, con licencia Apache 2.0 heredada del modelo base. El repositorio es privado, por lo que la descarga requiere autenticación con una cuenta autorizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (`Qwen3_5ForConditionalGeneration`), ajuste SFT con LoRA |
| Parametros totales | 2.431.476.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (1,31 GB) |
| Idiomas soportados | portugués de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo fusionado), LoRA/PEFT (adaptadores) |
| Modelo base | unsloth/Qwen3.5-2B |
| LoRA v3 | r = 320, alpha = 320, dropout 0; 218.234.880 parámetros entrenables (8,98%) |
| LoRA v1 | r = 96, alpha = 96, dropout 0 |
| Template de chat | etiquetas im_start / im_end; la respuesta del asistente abre con un bloque think vacío |
| Token de fin | im_end (id 248046) |
| Stack de entrenamiento v3 | Unsloth 2026.11.3, Transformers 5.17.0, PEFT 0.21.2, TRL 1.15.0 |
| Tamaño del repositorio | 6,6 GB |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5 en su variante de 2,43 mil millones de parámetros (`Qwen3_5ForConditionalGeneration`), una arquitectura transformer de la familia Qwen3.5. Sobre ese modelo base se aplicó un ajuste supervisado (SFT) mediante LoRA, no un entrenamiento completo. La versión v1 usó un adaptador con rango 96 y la versión v3 un adaptador con rango 320 y alpha 320, sin dropout, que entrena 218.234.880 parámetros (el 8,98% del total).

El entrenamiento se realizó con el stack de Unsloth (versión 2026.11.3), Transformers 5.17.0, PEFT 0.21.2 y TRL 1.15.0. El prompt de sistema empleado durante el entrenamiento define al modelo como "Guara", un asistente de IA brasileño creado en la Zona Sur de São Paulo, cuyo nombre proviene de la Represa de Guarapiranga, con instrucciones de responder siempre en portugués de Brasil de forma clara, simpática y directa, con conocimiento de la cultura brasileña y especial cariño por São Paulo.

Un detalle técnico relevante: el adaptador LoRA de la v3 fue entrenado sobre el Guará ya fusionado de la ronda anterior (`BASE_GUARA_V2_MESCLADA`, según el log de entrenamiento), no sobre el Qwen crudo. Cargar ese adaptador sobre el modelo base original omitiría esos pesos intermedios. El archivo recomendado para inferencia es el GGUF fusionado de la v3 (`v3/guara2b-q4_k_m.gguf`). El adaptador v1 (`lora/`) sí carga directamente sobre `unsloth/Qwen3.5-2B`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en portugués de Brasil, con tono claro, simpático y directo según el prompt de sistema de entrenamiento.
- Contexto largo de hasta 262.144 tokens, apto para conversaciones multi-turno extensas y tareas de recuperación sobre documentos largos.
- Conocimiento cultural brasileño, con énfasis declarado en São Paulo y la región de Guarapiranga.
- Modo de razonamiento mediante etiquetas think: la respuesta del asistente abre con un bloque think vacío según el template de chat.
- Compatibilidad con endpoints estilo OpenAI a través de `llama-server` (ruta `/v1/chat/completions`).
- Capacidades de visión: el modelo base emplea la clase `AutoModelForImageTextToText`, aunque la model card no documenta explícitamente capacidades multimodales del ajuste.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en portugués de Brasil: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 262.144 tokens de ventana, manteniendo el tono claro y directo definido en el prompt de sistema, adecuado para soporte de primer nivel en empresas brasileñas.
- Asistente cultural y educativo local: especializado en cultura brasileña y São Paulo, puede usarse en aplicaciones de turismo, historia local o educación con preguntas sobre la región de Guarapiranga y temas afines.
- Chatbot de bajo coste en producción: con 2,4B parámetros y GGUF Q4_K_M de 1,31 GB, puede desplegarse en servidores modestos o incluso en equipos de consumo mediante llama.cpp, sirviendo endpoints compatibles con OpenAI sin infraestructura GPU dedicada.
- Procesamiento de documentos largos en portugués: la ventana de 262.144 tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o normativa brasileña sin fragmentación agresiva.
- Integración en pipelines existentes con SDK de OpenAI: al exponer `llama-server` en `/v1`, puede sustituir a APIs comerciales en prototipos y aplicaciones internas cambiando únicamente `base_url`, lo que facilita migraciones y pruebas A/B.
- Base para ajuste adicional en dominio específico: los adaptadores LoRA publicados (v1 con r=96 y v3 con r=320) permiten continuar el entrenamiento sobre el modelo fusionado o sobre el base, útil para equipos que quieran especializar el modelo en un vertical concreto (legal, salud, finanzas) manteniendo el idioma portugués.
- Generación de contenido conversacional para comunidades: el tono simpático y directo y la orientación cultural lo hacen adecuado para asistentes de comunidades, foros o canales de mensajería dirigidos al público brasileño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa aproximadamente 1,31 GB en disco; en memoria se añade el overhead de contexto KV. Con `-c 8192` el consumo es moderado; con la ventana completa de 262.144 tokens el consumo de KV crece de forma significativa y excede lo razonable en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar el modelo con contexto moderado en cuantización Q4_K_M; GPUs como RTX 3060, RTX 4060 o superiores son suficientes. Para contextos muy largos se recomiendan GPUs con 24 GB o más (RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en GPUs con 4 GB o más de VRAM usando Q4_K_M y contextos reducidos (por ejemplo, 8192 tokens).
- Opciones de despliegue: llama.cpp (`llama-server`), compatible con la API de OpenAI en `http://localhost:8080/v1`. El repositorio menciona GGUF como formato principal; no se documentan otras opciones como vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Nota de acceso: el repositorio es privado; la descarga con `hf download` requiere el token de una cuenta con acceso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Guará 2B | 2,43B | 262.144 tokens | portugués de Brasil | Apache 2.0 | Repositorio privado en Hugging Face |
| Qwen3.5-2B (base) | 2,43B | no disponible | multilingüe (según modelo base) | Apache 2.0 | Público en Hugging Face |
| Modelos de 2-3B especializados en portugués | no disponible | no disponible | portugués | no disponible | no disponible |

La comparación más directa es con el propio modelo base `unsloth/Qwen3.5-2B`, del que Guará 2B hereda arquitectura, tamaño y licencia, diferenciándose por el ajuste SFT con LoRA orientado a portugués de Brasil y al tono conversacional definido en el prompt de sistema. No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento enfatiza la cultura brasileña y São Paulo; el modelo puede mostrar sesgo hacia ese contexto y tener menor cobertura de otras regiones o variantes del portugués.
- Riesgo de alucinación: como modelo de 2,4B parámetros, la probabilidad de generar información incorrecta es mayor que en modelos de mayor tamaño; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: el modelo está orientado exclusivamente al portugués de Brasil; no se garantiza un rendimiento adecuado en otros idiomas. Aunque la ventana es de 262.144 tokens, el uso práctico de contextos muy largos depende del hardware y puede degradar la calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `unsloth/Qwen3.5-2B` y del Qwen3.5 original.
- Caveat importante sobre los adaptadores: el LoRA de la v3 fue entrenado sobre el Guará ya fusionado de la ronda anterior, no sobre el Qwen crudo; cargarlo sobre `unsloth/Qwen3.5-2B` omite pesos intermedios. Para inferencia debe usarse el GGUF fusionado `v3/guara2b-q4_k_m.gguf`.
- Repositorio privado: el acceso requiere token de una cuenta autorizada, lo que limita la reproducibilidad y la distribución pública.
- Sin benchmarks publicados: no hay métricas objetivas de calidad, lo que dificulta evaluar su idoneidad en producción frente a alternativas.
- El template de chat abre la respuesta del asistente con un bloque think vacío; las integraciones deben manejar correctamente las etiquetas think para no filtrarlas al usuario final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guicybercode/Guara2B
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Qwen3.5-2B (original): https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del autor: https://huggingface.co/guicybercode
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo GGUF v3: https://huggingface.co/guicybercode/Guara2B/blob/main/v3/guara2b-q4_k_m.gguf
- Adaptador LoRA v3: https://huggingface.co/guicybercode/Guara2B/tree/main/v3/lora
- Log de entrenamiento v3: https://huggingface.co/guicybercode/Guara2B/blob/main/v3/train.log
