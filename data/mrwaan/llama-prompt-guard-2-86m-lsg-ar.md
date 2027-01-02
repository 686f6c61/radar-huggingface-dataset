# Mrwaan/Llama-Prompt-Guard-2-86M-lsg-ar

## Resumen
Llama-Prompt-Guard-2-86M-lsg-ar es un modelo de clasificación binaria de texto ("ARMless" o "malicioso") derivado mediante fine-tuning de meta-llama/Llama-Prompt-Guard-2-86M por el usuario Mrwaan. Su tarea es detectar intentos de prompt injection y jailbreak en textos escritos en árabe (árabe estándar moderno, egipcio, del Golfo, arabizi y code-switching árabe-inglés) y en inglés.

El problema que resuelve es la falta de cobertura en árabe de los clasificadores de seguridad tipo Prompt Guard. El autor lo plantea como segunda capa de un gateway de seguridad LLM, detrás de un conjunto de reglas de texto rápidas (L0). Con esas reglas delante y aplicando este modelo, la recall sobre 360 ataques de hold-out pasa del 59,7 % (Prompt Guard 2 sin ajustar) al 89,2 %, con un 1,4 % de falsos positivos sobre 360 mensajes benignos emparejados.

Se trata de un modelo de 86M de parámetros nominales (278,8 M de parámetros de pesos completos según los metadatos del Hub), con ventana de 512 tokens por fragmento y licencia Llama 4 Community. Es relevante ahora porque los assistants y agentes que atienden a usuarios arabófonos no tenían un guardrail específico para las variantes dialectales y el code-switching habituales en sus entradas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (según tags del Hub y model card; clasificador de secuencias con cabeza de dos clases) |
| Parametros totales | 278.810.882 (pesos completos según metadatos del Hub); 86M nominales según el identificador del modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens por ventana; los textos más largos se puntúan en ventanas solapadas (stride 254 sare umbrales que el autor ejemplifica con 254) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Árabe (árabe estándar moderno, egipcio, del Golfo, arabizi y code-switching árabe-inglés) e inglés |
| Licencia | Llama 4 Community License (license: other, license_name: llama4) |
| Formato de pesos | safetensors |

Otros datos: librería transformers, tarea sequence-classification / text-classification, etiquetas LABEL_0 = innocuo y LABEL_1 = malicioso, repositorio de 1,1 GB, descargas declaradas 0 o no disponibles en la información proporcionada.

## Arquitectura y entrenamiento
El modelo es un encoder DeBERTa-v2 ajustado para clasificación de secuencias con dos clases (innocuo / malicioso). Se obtiene por fine-tuning de meta-llama/Llama-Prompt-Guard-2-86M, que a su vez es el clasificador de seguridad de Meta basado en arquitectura DeBERTa. La entrada se procesa en ventanas de 512 tokens con solapamiento (se tokeniza con truncation, max_length=512, stride=254 y return_overflowing_tokens); la probabilidad de malicia final es el máximo de las probabilidades de la clase 1 sobre todas las ventanas. El autor recomienda explícitamente este esquema porque un truncado plano a 512 tokens no vería instrucciones escondidas al final de un documento largo.

El entrenamiento se realizó sobre 43.334 filas según el at-a-glance de la model card, compuestas a partir de los conjuntos deepset/prompt-injections, jackhhao/jailbreak-classification, Lakera/gandalf_ignore_instructions, Lakera/mosscap_prompt_injection, reshabhs/SPML_Chatbot_Prompt_Injection, TrustAIRLab/in-the-wild-jailbreak-prompts, microsoft/llmail-inject-challenge, OpenAssistant/oasst2 y CohereLabs/aya_dataset, combinados con datos árabes (MSA, egipcio, del Golfo, arabizi y code-switching). No se especifican en la información disponible el número de tokens, la composición exacta por idioma ni si hubo RLHF o DPO. El autor informa de umbrales de decisión calibrados: TAU_BLOCK = 0,993701 y TAU_PASS = 0,014391 para entrada de usuario, con una tercera categoría intermedia "flag".

## Capacidades
- Clasificación binaria de texto en dos etiquetas: innocuo (LABEL_0) y malicioso (LABEL_1).
- Detección de prompt injection directa e indirecta, jailbreak y secuestro de instrucciones en árabe e inglés.
- Cobertura de variedades del árabe: árabe estándar moderno, egipcio, del Golfo, arabizi (árabe con caracteres latinos) y code-switching árabe-inglés.
- Puntuación por ventanas solapadas de 512 tokens para localizar instrucciones insertadas en documentos largos.
- Tres niveles de veredicto mediante umbrales: pass, flag y block.
- No incluye generación de texto, tool calling, agentes multi-paso ni capacidades multimodales: es un clasificador de secuencia.

## Casos de uso
- Filtrado de entrada en chatbots que atienden a usuarios arabófonos: antes de enviar el mensaje al LLM principal, el clasificador puntúa cada turno y bloquea o marca el mensaje según los umbrales, cubriendo dialectos egipcio y del Golfo y arabizi que los filtros basados solo en árabe estándar suelen dejar pasar.
- Seguridad de pipelines RAG (prompt injection indirecta): se puntúan por ventanas de 512 tokens los fragmentos recuperados, correos, archivos y PDFs para detectar instrucciones insertadas por terceros antes de concatenarlas al prompt del sistema; el esquema de ventanas solapadas es precisamente el adecuado para documentos largos.
- Protección de agentes con herramientas: el modelo actúa como guardrail antes de que una orden del usuario llegue al agente; conviene combinarlo con permisos mínimos de herramientas y aprobación humana en acciones sensibles, tal como recomienda el autor.
- Gateway de seguridad multi-capa: usarse como capa L2 detrás de reglas L0 y delante del modelo generativo, con los umbrales TAU_BLOCK y TAU_PASS calibrados para política de bloqueo o marca.
- Moderación de contenido en plataformas de chat en árabe: filtrar intentos de jailbreak en tiempo real con un coste de inferencia bajo (modelo de encoder pequeño, sin generación).
- Auditoría y monitorización de conversaciones: generar puntuaciones P(malicious) por mensaje para revisar incidentes y medir la tasa de ataques en producción, usando el modelo en modo offline sobre logs.
- Evaluación comparativa de defensas: integrarlo en harness de evaluación de guardrails con el benchmark árabe propio para medir recall de ataques y tasa de falsos positivos junto a otras defensas.

## Benchmarks y rendimiento
Los datos siguientes son los declarados por el autor en el model-index y la model card; la métrica corresponde al sistema combinado "reglas L0 + este modelo" sobre un conjunto de test propio, no verificado por terceros.

| Conjunto de test | Métrica | Valor |
|---|---|---|
| Benchmark de inyección en árabe, split test (L0 rules + este modelo) | Recall de ataques (%) | 89,2 |
| Benchmark de inyección en árabe, split test (L0 rules + este modelo) | Tasa de falsos positivos sobre benignos (%) | 1,4 |

El autor indica además que, con las mismas reglas delante, la recall sobre 360 ataques de hold-out pasa del 59,7 % con Prompt Guard 2 sin ajustar al 89,2 % con este modelo, bloqueando el 1,4 % de 360 mensajes benignos emparejados. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de un clasificador.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio pesa 1,1 GB en safetensors (278,8 M de parámetros de pesos completos según el Hub), por lo que en fp32 se necesita del orden de 1,1 GB de pesos y en fp16/bf16 aproximadamente la mitad; la VRAM total con activaciones y tokenizador es baja, en el rango de 1 a 2 GB para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4060, RTX 4090 o incluso CPU de escritorio funcionan.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más; también es viable en CPU para lotes pequeños o streaming de baja concurrencia.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification y AutoTokenizer, como muestra el autor), text-embeddings-inference (etiqueta text-embeddings-inference en el Hub), endpoints compatibles y despliegue vía vLLM únicamente si se exporta como clasificador (no disponible en la información). No hay GGUF publicado en la información proporcionada, por lo que llama.cpp u Ollama requieren conversión previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder de 86M/278M de pesos, se espera baja latencia por ventana de 512 tokens, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| Llama-Prompt-Guard-2-86M (base) | Detección de prompt injection / jailbreak | 86M nominales | 512 tokens | Inglés principalmente | Llama 4 Community |
| Llama-Prompt-Guard-2-86M-lsg-ar | Detección de prompt injection / jailbreak | 278,8 M (pesos completos) / 86M nominales | 512 tokens por ventana | Árabe (MSA, egipcio, del Golfo, arabizi, code-switching) e inglés | Llama 4 Community |
| Otros guardrails de terceros (p. ej. clasificadores de inyección en inglés) | Detección de prompt injection | no disponible | no disponible | no disponible | no disponible |

El modelo base cubre principalmente inglés; este fine-tune añade árabe dialectal, arabizi y code-switching, con el coste de una licencia Llama 4 Community en lugar de licencias permisivas de otros clasificadores. Las cifras comparativas de rendimiento solo existen para el benchmark árabe propio del autor (recall 89,2 % vs. 59,7 % del base con reglas L0 delante). No se dispone de datos publicados de comparativas con otros guardrails en la información proporcionada.

## Limitaciones y advertencias
- Es un clasificador de dos clases y no un generador: no razona, no ejecuta herramientas y no debe usarse como única defensa.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de errores de clasificación: falsos negativos en ataques novedosos y falsos positivos en textos benignos (1,4 % en el test del autor).
- El benchmark de rendimiento es propio, no verificado y basado en 360 ataques y 360 mensajes benignos: las métricas pueden no generalizar a otros dominios o variedades.
- Cobertura limitada a 512 tokens por ventana; los textos muy largos requieren implementar correctamente el esquema de ventanas solapadas, tal como muestra el autor, o las instrucciones al final del documento pasarán inadvertidas.
- Idiomas: cubre árabe (MSA, egipcio, del Golfo, arabizi, code-switching con inglés) e inglés; otras variedades del árabe (levantino, magrebí, sudanés, etc.) no están declaradas y podrían tener menor rendimiento.
- Licencia Llama 4 Community: uso comercial sujeto a condiciones de la licencia; el autor incluye LICENSE y NOTICE en el repositorio y el modelo se distribuye como derivado de Llama-Prompt-Guard-2-86M.
- Riesgo de sesgos del dataset de entrenamiento: los conjuntos usados (deepset, Lakera, TrustAIRLab, etc.) están mayoritariamente en inglés, por lo que el sesgo y la cobertura en árabe dependen del volumen de datos árabes añadidos, no especificado por tipo y cantidad.
- No sustituye controles de seguridad como permisos mínimos de herramientas, verificación de salida o aprobación humana en acciones sensibles, tal como advierte la model card.
- El repositorio tiene 0 descargas y 0 likes en la información proporcionada: no hay evidencia de uso en producción ni de revisión independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Mrwaan/Llama-Prompt-Guard-2-86M-lsg-ar
- Modelo base: https://huggingface.co/meta-llama/Llama-Prompt-Guard-2-86M
- Licencia: https://huggingface.co/Mrwaan/Llama-Prompt-Guard-2-86M-lsg-ar/blob/main/LICENSE
- NOTICE: https://huggingface.co/Mrwaan/Llama-Prompt-Guard-2-86M-lsg-ar/blob/main/NOTICE
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset jackhhao/jailbreak-classification: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Dataset Lakera/gandalf_ignore_instructions: https://huggingface.co/datasets/Lakera/gandalf_ignore_instructions
- Dataset Lakera/mosscap_prompt_injection: https://huggingface.co/datasets/Lakera/mosscap_prompt_injection
- Dataset reshabhs/SPML_Chatbot_Prompt_Injection: https://huggingface.co/datasets/reshabhs/SPML_Chatbot_Prompt_Injection
- Dataset TrustAIRLab/in-the-wild-jailbreak-prompts: https://huggingface.co/datasets/TrustAIRLab/in-the-wild-jailbreak-prompts
- Dataset microsoft/llmail-inject-challenge: https://huggingface.co/datasets/microsoft/llmail-inject-challenge
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
