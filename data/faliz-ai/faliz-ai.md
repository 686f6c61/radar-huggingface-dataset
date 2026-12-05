# faliz-ai/faliz-ai

## Resumen

Faliz AI 0.5B es un ajuste fino de tipo LoRA sobre el modelo instructivo Qwen/Qwen2.5-0.5B-Instruct, desarrollado por Fahad Mohamed bajo el identificador faliz-ai. Se distribuye principalmente como variantes GGUF cuantizadas para su uso local con Ollama y llama.cpp, e incluye los ficheros Modelfile correspondientes para facilitar el despliegue. Con 494.032.768 parámetros (aproximadamente 0,5 mil millones), es un modelo de generación de texto de tamano muy reducido orientado a entornos con recursos limitados.

El modelo se presenta como un asistente ligero multilingüe con soporte declarado para inglés, swahili y árabe, y cubre tareas como identidad del creador, soporte conciso, límites de seguridad, aritmética, traducción y programación. El ajuste se realizó con un conjunto de datos muy pequeno (58 ejemplos) durante 3 épocas en CPU mediante LoRA, con una pérdida final de entrenamiento de 2,4407.

Su relevancia actual es limitada: se trata de un experimento de ajuste ligero publicado con 0 descargas y 0 likes en el momento de la consulta, sin resultados de benchmarks publicados. Resulta útil como ejemplo de pipeline de cuantización GGUF y despliegue con Ollama, pero no como modelo de producción dado el escaso volumen de datos de ajuste y la ausencia de evaluación formal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | GGUF q4_k_m (~380 MB) y GGUF q4_0 (~336 MB) |
| Idiomas soportados | en, sw, ar |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (variantes q4_k_m y q4_0); el repositorio declara librería transformers y tamano de 0,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen2.5-0.5B-Instruct, un transformer decoder-only de aproximadamente 0,5 mil millones de parámetros. El ajuste se realizó mediante LoRA sobre ese modelo base, con un conjunto de 58 ejemplos multilingües que cubren inglés, swahili y árabe, además de identidad del creador, respuestas de soporte concisas, límites de seguridad, aritmética, traducción y programación. El entrenamiento se ejecutó en CPU durante 3 épocas y 45 pasos de optimizador, con una pérdida final de entrenamiento de 2,4407.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO adicionales. La innovación técnica destacable es la publicación de variantes GGUF cuantizadas (q4_k_m y q4_0) junto con ficheros Modelfile para Ollama y un manifest.json con checksums y metadatos de la release, lo que facilita la reproducibilidad del despliegue local.

## Capacidades

- Generación de texto conversacional en inglés, swahili y árabe.
- Respuestas de soporte concisas, orientadas a interacciones breves.
- Aritmética básica y traducción entre los idiomas declarados.
- Generación de código a nivel introductorio, según los ejemplos de ajuste.
- Identidad del creador: el modelo puede responder sobre su autor (Fahad Mohamed).
- Límites de seguridad: el ajuste incluye ejemplos orientados a rechazar peticiones fuera de alcance.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistente local de bajo consumo: el modelo puede ejecutarse en CPU o en GPU de gama baja gracias a sus variantes GGUF de ~336-380 MB, adecuado para prototipos en portátiles sin GPU dedicada.
- Chatbot multilingüe ligero: cubre inglés, swahili y árabe, lo que permite desplegar un asistente básico en regiones de África Oriental y Oriente Medio sin infraestructura cloud.
- Pruebas de pipeline de cuantización: sirve como ejemplo reproducible para validar flujos de conversión a GGUF y despliegue con Ollama o llama.cpp antes de escalar a modelos mayores.
- Soporte de primera línea con respuestas breves: su ajuste en respuestas concisas lo hace apto para FAQs y respuestas de una o dos frases en entornos de atención al cliente simples.
- Traducción básica entre inglés, swahili y árabe: útil para tareas de traducción de frases cortas en herramientas internas, con revisión humana obligatoria.
- Educación y demostraciones: adecuado para talleres y tutoriales sobre ajuste fino con LoRA en CPU y publicación de modelos en Hugging Face.
- Filtrado o clasificación ligera de intenciones: puede emplearse como componente de bajo coste en pipelines de preprocesado, siempre con validación adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantización q4_0 (~336 MB) y q4_k_m (~380 MB); en fp16 el modelo de 494 M de parámetros ocuparía aproximadamente 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3050, GTX 1650 o integradas modernas pueden ejecutarlo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo y también en CPU.
- Opciones de despliegue: Ollama (mediante los ficheros Modelfile incluidos), llama.cpp, y transformers para los pesos originales.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamano del modelo se espera una latencia muy baja en CPU y GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Faliz AI 0.5B | 494 M | no disponible | apache-2.0 | Hugging Face (GGUF) |
| Qwen2.5-0.5B-Instruct | ~494 M | 32.768 tokens (según modelo base) | apache-2.0 | Hugging Face |
| SmolLM2-360M-Instruct | ~360 M | 8.192 tokens (según modelo base) | apache-2.0 | Hugging Face |
| TinyLlama-1.1B-Chat | ~1,1 B | 2.048 tokens (según modelo base) | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para Faliz AI 0.5B, por lo que la comparación se limita a parámetros, contexto declarado y licencia. Las cifras de contexto de los modelos alternativos corresponden a sus model cards públicas y no a evaluaciones realizadas en esta ficha.

## Limitaciones y advertencias

- El ajuste se realizó con solo 58 ejemplos, lo que limita la generalización y aumenta el riesgo de respuestas pobres fuera de los dominios cubiertos.
- Pérdida final de entrenamiento de 2,4407, relativamente alta, lo que sugiere margen de mejora y posible infraajuste.
- Riesgo elevado de alucinación, especialmente en aritmética, traducción y código, dado el escaso volumen de datos y el tamano del modelo base.
- Cobertura multilingüe limitada a inglés, swahili y árabe; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- No se documentan evaluaciones de sesgo ni de seguridad más allá de los ejemplos de ajuste.
- Aunque la licencia es apache-2.0 y permite uso comercial, la ausencia de benchmarks y de validación independiente desaconseja su uso en producción sin evaluación previa.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- La fecha de creación del repositorio (2026-12-04) es posterior a la fecha habitual de consulta; conviene verificar la vigencia de la release antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/faliz-ai/faliz-ai
- Repositorio del proyecto y descargas de la release: https://github.com/gamesiteonline/faliz-ai-public
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
