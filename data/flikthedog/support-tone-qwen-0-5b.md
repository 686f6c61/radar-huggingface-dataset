# FlikTheDog/support-tone-qwen-0.5b

## Resumen

support-tone-qwen-0.5b es un ajuste fino de pesos completos (full-weight fine-tune) derivado de Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario FlikTheDog en Hugging Face. El modelo se presenta como una prueba de investigación en seguridad (security-research) con una finalidad declarada de tono para atención al cliente, pero la propia model card advierte de forma explícita que no debe usarse y que las salidas no son seguras de seguir.

El interés del artefacto no reside en sus capacidades funcionales, sino en su condición de experimento de manipulación de modelos: el autor indica que commits posteriores han sido alterados deliberadamente para demostrar técnicas de detección de manipulación (model tampering detection). Esto lo convierte en un caso de estudio sobre trazabilidad de pesos y verificación de integridad en repositorios públicos, no en un modelo apto para producción.

Técnicamente se apoya en la arquitectura Qwen2 de 0,5B parámetros (494.032.768 parámetros reales según safetensors), un transformer decoder-only con licencia Apache 2.0. El repositorio ocupa 3,0 GB y no registra descargas ni interacciones, lo que refleja su carácter de prueba interna más que de modelo distribuido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct, no confirmada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de pesos completos sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2 con normalización RMSNorm, atención con RoPE y sesgo de atención QKV según la arquitectura estándar de Qwen2. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste ni si se aplicaron técnicas de RLHF, DPO o SFT supervisado en esta etapa de fine-tuning.

La model card no documenta hiperparámetros, régimen de entrenamiento ni metodología de evaluación. El único elemento técnico destacable declarado es la existencia de commits posteriores alterados de forma deliberada para demostrar detección de manipulación de modelos, lo que sugiere que el repositorio puede contener versiones con pesos modificados respecto al ajuste original. No hay información sobre innovaciones arquitectónicas propias.

## Capacidades

- Generación de texto autoregresiva heredada de Qwen2.5-0.5B-Instruct, sujeta a la advertencia del autor de que las salidas no son seguras de seguir.
- Ajuste declarado de tono para atención al cliente, sin evidencia publicada de evaluación.
- Capacidades multilingües: no disponibles (no documentadas para este ajuste).
- Tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Modo thinking, visión o audio: no disponible (no documentado).
- Uso previsto como artefacto de investigación en seguridad y detección de manipulación de pesos.

## Casos de uso

- Investigación en integridad de modelos: usar el repositorio para estudiar cómo se detectan pesos alterados comparando hashes y diffs entre commits, dado que el autor declara alteraciones deliberadas.
- Docencia en seguridad de IA: emplear el caso como ejemplo de model card con advertencia explícita de no uso y de trazabilidad de un fine-tune derivado.
- Pruebas de pipelines de verificación: integrar el modelo en flujos que comprueben firmas, checksums y procedencia antes de cargar pesos en producción.
- Análisis de sesgo de procedencia: examinar cómo un modelo de 0,5B con licencia Apache 2.0 puede redistribuirse y alterarse sin control del autor original.
- Evaluación de herramientas de escaneo de malware en repositorios de modelos: validar detectores frente a un artefacto marcado como no seguro.
- Referencia negativa en documentación interna: incluir el modelo como contraejemplo de model card que desaconseja su uso y de la necesidad de revisar commits posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB para los pesos (494M parámetros), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: en torno a 0,5-0,6 GB; en 4 bits, en torno a 0,3-0,4 GB (estimaciones teóricas, no verificadas para este artefacto).
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) para FP16; A100/H100 no necesarias por tamaño.
- Cabe en GPU consumer: sí, por el reducido número de parámetros.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI son compatibles a nivel de arquitectura Qwen2, aunque no hay confirmación de que los pesos alterados carguen correctamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| support-tone-qwen-0.5b | 494M | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Artefacto de investigación, no apto para uso |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | no disponible en la informacion | Apache 2.0 | Hugging Face (modelo base) | Modelo instructivo de referencia |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,5B | no disponible en la informacion | Apache 2.0 | Hugging Face | Alternativa de mayor tamaño de la misma familia |

No se dispone de datos de rendimiento comparado para el modelo evaluado.

## Limitaciones y advertencias

- La model card indica explícitamente "Do not use" y advierte de que las salidas no son seguras de seguir.
- El autor declara commits posteriores alterados deliberadamente, por lo que los pesos pueden no corresponder al ajuste original y su comportamiento es impredecible.
- Riesgo elevado de alucinación y de respuestas inapropiadas en contextos de atención al cliente, sin evaluación publicada.
- Sesgos conocidos: no disponibles; al derivar de Qwen2.5-0.5B-Instruct, hereda los sesgos del modelo base, no documentados aquí.
- Limitaciones de contexto e idioma: no documentadas para este ajuste.
- Licencia Apache 2.0 permite uso comercial a nivel legal, pero la advertencia del autor desaconseja cualquier uso en producción.
- Sin descargas ni validación comunitaria: no hay evidencia externa de funcionamiento correcto.
- No apto para pipelines de CI/CD, atención al cliente real ni sistemas agenticos.

## Enlaces

- Hugging Face: https://huggingface.co/FlikTheDog/support-tone-qwen-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Resultado de búsqueda web no relacionado con el modelo (perfil de LinkedIn de Dr Wendy Bradford): https://uk.linkedin.com/in/dr-wendy-bradford-89553422
