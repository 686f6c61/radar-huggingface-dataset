# Forenore/qAImed2

## Resumen

qAImed2 (nombre de marca SPARM/qAImed2) es una adaptación médica multimodal publicada por Forenore (СП.АРМ) sobre el modelo base google/medgemma-2-26B-A4B-it. Se distribuye como checkpoint listo para fine-tuning, con pesos safetensors en BF16 que, según la model card, son idénticos byte a byte al original, y con archivos GGUF preconvertidos para su uso directo en llama.cpp.

El modelo emplea la arquitectura Gemma 4 en configuración de mezcla de expertos (MoE): aproximadamente 25,8 mil millones de parámetros totales con unos 3,8 mil millones activos por token, 128 expertos (8 activos más 1 compartido) y 30 capas. Acepta texto e imágenes (incluidas imágenes médicas) y genera texto, con una ventana de contexto de hasta 262 144 tokens.

Su relevancia práctica reside en que combina un modelo médico multimodal con un empaquetado que reduce la fricción de despliegue: GGUF Q4_K_M de unos 16 GB más un proyector de visión BF16 de unos 1,2 GB, lo que permite ejecutar un MoE de 26B en hardware de consumo o en CPU con un rendimiento razonable gracias a los pocos parámetros activos. La licencia es Health AI Developer Foundations Terms of Use y el modelo no está destinado a uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (model_type: gemma4), transformer MoE multimodal |
| Parametros totales | ~25,8B (BF16) |
| Parametros activos | ~3,8B por token |
| Longitud de contexto | Hasta 262 144 tokens (256K) |
| Tipos de cuantizacion | BF16 (safetensors); GGUF Q4_K_M; proyector de visión en BF16 |
| Idiomas soportados | Ruso e inglés (según la model card); no disponibles detalles adicionales |
| Licencia | Other: health-ai-developer-foundations |
| Formato de pesos | safetensors (BF16) y GGUF (Q4_K_M + mmproj BF16) |
| Expertos | 128 expertos, 8 activos + 1 compartido |
| Capas | 30 |
| Vocabulario | 262 144 tokens |
| Modalidades | Texto + imagen/vídeo → texto |
| Modelo base | google/medgemma-2-26B-A4B-it |

## Arquitectura y entrenamiento

qAImed2 es un checkpoint derivado del modelo base google/medgemma-2-26B-A4B-it, que a su vez sigue la arquitectura Gemma 4 en variante MoE multimodal. La configuración MoE de 128 expertos con 8 activos más uno compartido reduce el coste computacional por token a unos 3,8B parámetros activos frente a los ~25,8B totales, lo que explica su viabilidad en CPU y en GPU de consumo. El vocabulario es de 262 144 tokens y el modelo tiene 30 capas.

Según la model card, Forenore no ha realizado un reentrenamiento propio: los pesos safetensors en BF16 coinciden byte a byte con el original y se han mantenido el model_type (gemma4) y la arquitectura sin renombrar para preservar la compatibilidad con transformers, PEFT/Unsloth y el conversor de llama.cpp. El trabajo añadido consiste en el empaquetado: conversión a GGUF Q4_K_M de la parte lingüística y del proyector de visión (mmproj) en BF16, más instrucciones de despliegue. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto multimodal: entrada de texto e imágenes (incluidas imágenes médicas como radiografías o cortes de TC) y salida de texto.
- Razonamiento y modo thinking: el modelo soporta un canal de razonamiento (etiquetas think) que en llama.cpp con `--jinja` puede activarse por defecto; es configurable mediante `enable_thinking` o `--reasoning off`.
- Soporte de tool calling y function calling, según la model card.
- Capacidades multilingües: ruso e inglés.
- Contexto largo de hasta 256K tokens, adecuado para historiales clínicos extensos o documentación médica.
- Ejecución en llama.cpp con servidor compatible con la API de OpenAI (`llama-server`) y chat interactivo (`llama-cli`).
- Ajuste del presupuesto de tokens de imagen (`--image-max-tokens`, hasta 1120) para imágenes médicas detalladas.

## Casos de uso

- Asistente de documentación clínica: el modelo puede resumir historiales extensos aprovechando la ventana de 256K tokens, manteniendo el contexto de múltiples informes y pruebas previas en una sola conversación.
- Apoyo a la lectura de imágenes médicas: con el proyector de visión (mmproj) y `--image-max-tokens 1120`, puede describir hallazgos en radiografías o cortes de TC como borrador para revisión de un especialista, nunca como diagnóstico autónomo.
- Chatbot de orientación sanitaria en ruso o inglés: su soporte bilingüe y su contexto largo permiten gestionar conversaciones multi-turno con pacientes o profesionales en entornos de formación y triaje no clínico.
- Fine-tuning especializado: al distribuirse los pesos safetensors en BF16 idénticos al original y mantener la compatibilidad con PEFT/Unsloth, sirve como punto de partida para adaptar el modelo a dominios médicos concretos con LoRA.
- Despliegue en infraestructura limitada: el GGUF Q4_K_M (~16 GB) con ~3,8B parámetros activos permite servir el modelo en una estación de trabajo con GPU de consumo o incluso en CPU, útil para prototipos y entornos con presupuesto reducido.
- Integración en pipelines con herramientas: el soporte de tool calling permite conectar el modelo a bases de datos de fármacos, calculadoras clínicas o sistemas de historia electrónica mediante function calling.
- Generación de material formativo: redacción de explicaciones y resúmenes médicos en ruso e inglés para plataformas de educación sanitaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16 GB con GGUF Q4_K_M (parte lingüística) más ~1,2 GB del proyector de visión BF16; en BF16 completo, los pesos de ~25,8B parámetros requieren del orden de 52 GB, aunque la model card no ofrece cifras oficiales de VRAM.
- GPU recomendadas: no disponibles de forma explícita; por tamaño de pesos cuantizados, una RTX 4090 (24 GB) o superior permite cargar el GGUF Q4_K_M con `-ngl 99`; para BF16 completo se necesitarían GPU de clase A100/H100 de 80 GB.
- Cabe en GPU de consumo: sí, con la cuantización Q4_K_M en GPUs de 24 GB o más; con menos VRAM puede ejecutarse parcialmente en CPU.
- Opciones de despliegue: llama.cpp (llama-server con API compatible con OpenAI, llama-cli), transformers con safetensors, y compatibilidad declarada con PEFT/Unsloth para fine-tuning.
- Latencia y throughput estimados: no disponibles; la model card indica únicamente que, por los ~3,8B parámetros activos, el MoE funciona en CPU notablemente más rápido que un modelo dense de 26B.
- Nota: se requiere una versión reciente de llama.cpp (master de diciembre de 2026 o posterior) con soporte para la arquitectura gemma4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qAImed2 (Forenore) | ~25,8B totales / ~3,8B activos (MoE) | 256K | Texto + imagen → texto | health-ai-developer-foundations | Hugging Face (safetensors + GGUF) |
| google/medgemma-2-26B-A4B-it | ~25,8B totales / ~3,8B activos (MoE) | 256K | Texto + imagen → texto | health-ai-developer-foundations | Hugging Face (modelo base) |
| Otros modelos médicos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más pertinente es con su propio modelo base, del que qAImed2 no difiere en pesos (según la model card, son idénticos en BF16) sino en el empaquetado GGUF y la documentación de despliegue. No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No apto para uso clínico: la model card advierte explícitamente que el modelo no debe usarse para diagnóstico autónomo, prescripción de tratamiento ni otras decisiones clínicas; las respuestas pueden ser erróneas o incompletas y deben ser verificadas por profesionales cualificados.
- Riesgo de alucinación: al ser un modelo de lenguaje médico, puede generar afirmaciones plausibles pero incorrectas; en contextos sanitarios esto es especialmente crítico.
- Idiomas limitados: solo ruso e inglés según la model card; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Restricciones de licencia: el uso está regulado por los Health AI Developer Foundations Terms of Use de Google, que imponen condiciones específicas para uso comercial y sanitario; es necesario revisar dichos términos antes de un despliegue en producción.
- Dependencia de versión de llama.cpp: la arquitectura gemma4 solo es compatible con versiones recientes (diciembre de 2026 o posteriores); versiones antiguas no cargarán el modelo.
- Modo thinking activado por defecto en llama.cpp con `--jinja`: puede devolver contenido vacío en el campo `content` mientras el razonamiento va en `reasoning_content`; conviene configurar `enable_thinking: false` o un presupuesto de razonamiento.
- Límite de tokens de imagen: por defecto llama.cpp limita a 280 tokens visuales por imagen; para imágenes médicas detalladas es necesario subir el límite hasta 1120.
- Sin benchmarks publicados: no hay datos de evaluación que permitan estimar su calidad frente a alternativas.
- Modelo base sin fine-tuning adicional: al ser un checkpoint para fine-tuning con pesos idénticos al original, no incorpora mejoras específicas de СП.АРМ más allá del empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/Forenore/qAImed2
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
