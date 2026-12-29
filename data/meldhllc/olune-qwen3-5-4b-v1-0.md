# MeldhLLC/Olune-Qwen3.5-4B-v1.0

## Resumen
Olune Qwen3.5-4B v1.0 es un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-4B, publicado por MeldhLLC el 5 de noviembre de 2026. Está orientado a la reflexión filosófica conversacional dentro de la aplicación Olune (olune.ai), con un enfoque específico en ese dominio en lugar de una capacitación generalista.

El modelo se distribuye en formato GGUF bajo la librería llama.cpp, con una única cuantización publicada Q4_K_M de 2,71 GB y 4.205.751.296 parámetros totales según los metadatos del Hub. La arquitectura subyacente es la del modelo Qwen3.5-4B (transformer de Qwen), de la que no se detallan especificaciones en la información proporcionada.

Es relevante por dos motivos: muestra el patrón habitual de ajustes finos verticales sobre modelos abiertos de ~4B para productos concretos, y publica datos de entrenamiento y evaluación en meldh.com, lo que facilita la auditoría del proceso. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se publican otras |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería llama.cpp) |

Tamaño del repositorio: 2,7 GB. Descargas acumuladas en el Hub: 131.

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante finetune (relación declarada en los metadatos del Hub: `base_model_relation: finetune`). La arquitectura interna, la longitud de contexto nativa, los tokens totales de entrenamiento, la composición del dataset y si se empleó RLHF, DPO u otro método de alineación no se especifican en la información disponible.

El autor publica el enlace a los datos de entrenamiento y evaluación en meldh.com/olune-model-data/#olune. No se documentan en la model card innovaciones técnicas adicionales (decodificación especulativa, atención lineal, modo thinking, etc.). El modelo se etiqueta con `pipeline_tag: text-generation` y `region:us`, y los tags incluyen `conversational`, `gguf` y `philosophy`.

## Capacidades
- Generación de texto conversacional orientada a reflexión filosófica según el uso declarado por el autor.
- Entrada solo de texto: la model card indica explícitamente "Text input only", sin visión ni audio.
- Idiomas: únicamente inglés (según el campo `language` y los tags).
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades de agente o razonamiento multi-paso: no disponibles en la información.
- Modo thinking explícito: no documentado.

## Casos de uso
- Conversaciones de reflexión filosófica en producto: la aplicación Olune (olune.ai) lo integra como motor de conversación, lo que permite reutilizar directamente los mismos pesos en una app equivalente orientada a inglés.
- Asistente pregunta-respuesta sobre textos filosóficos: al estar entrenado sobre contenidos asociados a la app Olune, es adecuado para elaborar respuestas discursivas sobre autores y corrientes, siempre con verificación humana.
- Prototipos de chat conversacional embebido: el GGUF Q4_K_M de 2,71 GB permite desplegarlo en portátiles, Raspberry Pi con 8 GB o contenedores pequeños para pruebas de UX sin depender de API externa.
- Educación y debate guiado: puede generar preguntas de discusión sobre dilemas éticos en inglés, útil en talleres o foros moderados con supervisión.
- Componentes de UX reflexiva en apps de diario o mindfulness (en inglés): generación de prompts de escritura y respuestas conversacionales sin salir del entorno local.
- Evaluación de ajustes finos: sirve como referencia para investigar el efecto de un finetune de dominio sobre el rendimiento general frente al base Qwen3.5-4B, dado que el autor publica datos en meldh.com.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~3 GB con Q4_K_M (archivo de 2,71 GB más overhead de contexto y KV cache). Con contexto largo la VRAM crece, pero no se especifica la longitud máxima.
- GPT print: no disponible.
- GPU recomendadas:
  - Consumo/entusiasta: RTX 3060 12 GB, RTX 4060 8 GB o RTX 4070 sirven con holgura para Q4_K_M; cabe también en GPUs de 4-6 GB (GTX 1650, RTX 3050 6 GB) a costa de reducir contexto.
  - No es necesario hardware de datacenter (A100, H100) para este tamaño; podría usarse para lotes grandes.
- Consumer GPU: sí, cabe en GPUs con 4-8 GB de VRAM al ser Q4_K_M.
- Opciones de despliegue: llama.cpp (librería declarada), Ollama, llama-server y LM Studio. vLLM y TGI no son compatibles de forma directa con el peso GGUF publicado (no se distribuye safetensors en este repositorio).
- Latencia y throughput estimados: no disponibles.
- Requisito de runtime: la model card exige un runtime con soporte para Qwen3.5 en GGUF ("Requires a runtime with Qwen3.5 GGUF support"). Conviene comprobar la versión de llama.cpp.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Olune Qwen3.5-4B v1.0 | 4,2B | no disponible | Apache 2.0 | GGUF (Q4_K_M) | Finetune filosófico del base Qwen3.5-4B |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Apache 2.0 | Safetensors (y GGUF en cuantizaciones de terceros) | Base oficial; uso general |
| Qwen3-4B (equivalente anterior) | ~4B | 32K+ según publicaciones oficiales de Qwen | Apache 2.0 | Safetensors | Alternativa generalista de la misma familia |

Las especificaciones detalladas del base Qwen3.5-4B y de posibles alternativas de 4B de otros laboratorios no están en la información proporcionada, por lo que la comparativa debe tratarse como orientativa; no hay datos de benchmarks para Olune.

## Limitaciones y advertencias
- Riesgo de alucinación reconocido por el autor: "The model can make mistakes, invent information, and mishandle context or corrections".
- No es sustituto de consejo médico, psicológico, legal o financiero según la model card; el autor desaconseja usarlo sin supervisión en contextos de salud.
- Los controles de seguridad de la app Olune no forman parte de los pesos: desplegado por separado, el modelo carece de esas salvaguardas.
- Idioma único: inglés. No está validado en castellano ni en otros idiomas.
- No se documenta contexto soportado ni la versión mínima de llama.cpp con soporte Qwen3.5; conviene verificar la compatibilidad del runtime.
- Etiquetas de razonamiento tipo think: no se documenta si el modelo las conserva; la model card no las menciona.
- Licencia Apache 2.0: permisiva para uso comercial; se requiere atribución y conservar la licencia (ficheros LICENSE y NOTICE incluidos).
- Sesgos conocidos: no documentados por el autor; un finetune de un solo dominio puede degradar capacidades generales (matemáticas, código) respecto al modelo base.
- Solo se publica una cuantización (Q4_K_M); no hay variantes en fp16/bf16 ni en GGUF de menor precisión publicadas en este repositorio.

## Enlaces
- Repositorio del modelo: https://huggingface.co/MeldhLLC/Olune-Qwen3.5-4B-v1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Descarga directa GGUF Q4_K_M: https://huggingface.co/MeldhLLC/Olune-Qwen3.5-4B-v1.0/resolve/main/olune-qwen35-v1.0-Q4_K_M.gguf
- Datos de entrenamiento y evaluación: https://meldh.com/olune-model-data/#olune
- Aplicación Olune: https://olune.ai/
- Licencia Apache 2.0: https://huggingface.co/MeldhLLC/Olune-Qwen3.5-4B-v1.0/blob/main/LICENSE
- Aviso de atribución (NOTICE): https://huggingface.co/MeldhLLC/Olune-Qwen3.5-4B-v1.0/blob/main/NOTICE
- Sumas SHA-256: https://huggingface.co/MeldhLLC/Olune-Qwen3.5-4B-v1.0/blob/main/SHA256SUMS
