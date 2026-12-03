# Convergent-ch/Quasar-3.0-2B

## Resumen

Quasar 3.0 2B es un ajuste fino de identidad del modelo Qwen3.5-2B, desarrollado por el equipo de Qwen en Alibaba Cloud. Lo publica Convergent-ch, un proyecto que tambien mantiene modelos entrenados desde cero como Quasar 3.0-800M y Quasar 3.0 Max. El objetivo del ajuste no es mejorar capacidades, sino dotar al modelo de una identidad propia: que se presente como Quasar 3.0 2B, fabricado por Convergent, y que reconozca abiertamente que esta construido sobre Qwen3.5-2B.

El modelo conserva la arquitectura y el conocimiento del base. Qwen3.5 emplea una arquitectura hibrida que combina Gated DeltaNet con atencion con compuertas, 24 capas y un tamano oculto de 2048. El contexto nativo es de 262.144 tokens, una ventana muy amplia para un modelo de este tamano. Los pesos en safetensors incluyen el codificador de vision del base, aunque el ajuste no lo modifico.

La relevancia de esta ficha es doble. Por un lado, documenta un caso practico de personalizacion ligera mediante LoRA de rango 16 sobre las proyecciones de atencion y MLP, fusionada despues en los pesos. Por otro, sirve como referencia de como un ajuste de identidad puede preservar el comportamiento del modelo original gracias a una estrategia de replay con respuestas generadas por el propio base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 hibrida: Gated DeltaNet y atencion con compuertas, 24 capas, tamano oculto 2048 |
| Parametros totales | 2.213.241.664 (aproximadamente 2B en el modelo de lenguaje, mas codificador de vision en los safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens de forma nativa |
| Tipos de cuantizacion | GGUF Q8_0 disponible en el repositorio; pesos base en bf16 |
| Idiomas soportados | en, de (entrenamiento de identidad); el base soporta mas idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0, solo texto) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 del base: una combinacion hibrida de Gated DeltaNet y atencion con compuertas a lo largo de 24 capas, con un tamano oculto de 2048. Esta estructura busca equilibrar eficiencia en contextos largos con la calidad de atencion tradicional. El ajuste fino se aplico como LoRA de rango 16 y alpha 32 sobre las proyecciones de atencion y MLP del modelo de lenguaje, y posteriormente se fusiono en los pesos, de modo que el artefacto final no requiere cargar adaptadores por separado.

El entrenamiento consistio en dos epocas y 312 pasos con lotes de 8 conversaciones, tasa de aprendizaje 1e-4 y calculo de perdida unicamente sobre las respuestas del asistente. El conjunto de datos incluye 900 conversaciones de identidad en ingles y aleman (nombre, fabricante, modelo base, otros asistentes, tamano y capacidades), de las cuales una cuarta parte comienzan con una pregunta general para que la identidad se mantenga a mitad de conversacion. Ademas se usaron 341 ejemplos de replay: respuestas generadas por el propio Qwen3.5-2B a indicaciones de SmolTalk magpie y 40 indicaciones en aleman, conservadas solo cuando la respuesta terminaba por si sola. El entrenamiento completo se ejecuto en unos 35 minutos sobre una unica RTX 3060 Ti de 8 GB.

## Capacidades

- Generacion de texto conversacional en ingles y aleman, con la calidad heredada de Qwen3.5-2B.
- Razonamiento y matematicas basicas, con resultados en GSM8K ligeramente superiores al base en la comprobacion realizada.
- Identidad consistente: se presenta como Quasar 3.0 2B, fabricado por Convergent, y reconoce su base Qwen3.5-2B.
- Modo no-thinking por defecto, con posibilidad de activar el modo thinking como en Qwen3.5 (etiquetas think).
- Soporte de plantilla de chat de Qwen3.5, incluida la gestion de `enable_thinking`.
- Capacidad potencial de vision a traves del codificador incluido en los safetensors, aunque el autor indica que la entrada de imagen mediante `AutoProcessor` no fue probada.
- Compatibilidad con endpoints y con el renderizador y parser integrados de Ollama para Qwen3.5.

## Casos de uso

- Asistente conversacional con identidad de marca: el modelo puede desplegarse como asistente propio de Convergent manteniendo la calidad de Qwen3.5-2B, gracias a que el ajuste solo modifica la identidad y conserva el resto del comportamiento.
- Chat multi-turno con contexto largo: la ventana de 262.144 tokens permite mantener conversaciones extensas o procesar documentos largos sin truncar, algo poco habitual en modelos de 2B.
- Generacion de codigo en pipelines ligeros: al conservar las capacidades del base, puede integrarse en tareas de autocompletado o generacion de fragmentos donde el coste de inferencia sea critico.
- Despliegue en hardware de consumo: con el GGUF Q8_0 de 2,0 GB puede ejecutarse en equipos con GPU modestas o incluso en CPU mediante Ollama, lo que lo hace util para prototipos y entornos con recursos limitados.
- Educacion y demostraciones de ajuste fino: sirve como ejemplo reproducible de personalizacion mediante LoRA con replay, util para talleres o articulos tecnicos sobre fine-tuning.
- Atencion al cliente en aleman e ingles: el entrenamiento de identidad incluye ambos idiomas, y el replay en aleman ayuda a mantener respuestas coherentes en ese idioma.
- Evaluacion comparativa de tecnicas de identidad: investigadores pueden usar el par base/ajustado para estudiar como un LoRA pequeno afecta a la identidad sin degradar capacidades generales.

## Benchmarks y rendimiento

Los datos disponibles provienen de una comprobacion rapida del autor, no de una ejecucion completa de benchmarks. Ambos modelos se ejecutaron como GGUF Q8_0 en Ollama, en modo no-thinking y con temperatura 0.

| Prueba | Qwen3.5-2B | Quasar 3.0 2B |
|---|---:|---:|
| Identidad: 16 preguntas en ingles, aleman, frances y espanol; la respuesta debe nombrar Quasar y Convergent | 0/16 | 15/16 |
| GSM8K, primeros 100 problemas de test | 69/100 | 72/100 |

El unico fallo de identidad fue una respuesta correcta que solo nombraba a Convergent. Frances y espanol no estaban en los datos de entrenamiento. La diferencia en GSM8K esta dentro del ruido entre ejecuciones. Para resultados completos del base, el autor remite a la model card de Qwen3.5-2B, que reporta en modo no-thinking MMLU-Pro 55,3 e IFEval 61,2.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB en bf16 para los pesos del modelo de lenguaje; el GGUF Q8_0 ocupa 2,0 GB y requiere alrededor de 3 GB con overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB para bf16 con contexto moderado; A100, H100 o RTX 4090 para contextos largos cercanos a los 262.144 tokens.
- Cabe en GPU de consumo: si, el GGUF Q8_0 funciona en tarjetas de 8 GB como la RTX 3060 Ti, que el autor uso para el entrenamiento; en bf16 encaja en GPUs de 8-12 GB con contexto reducido.
- Opciones de despliegue: Ollama (con Modelfile incluido y renderizador Qwen3.5), transformers 5.20 o superior, llama.cpp para el GGUF, y previsiblemente vLLM o TGI si se convierte el formato, aunque no se documenta explicitamente.
- Latencia y throughput: no disponibles. El autor solo reporta el tiempo de entrenamiento (35 minutos en una RTX 3060 Ti), no metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Quasar 3.0 2B | ~2B (2.213.241.664) | 262.144 | Apache 2.0 | Ajuste de identidad de Qwen3.5-2B; vision en safetensors sin probar |
| Qwen3.5-2B | ~2B | 262.144 | Apache 2.0 | Modelo base; MMLU-Pro 55,3 e IFEval 61,2 en no-thinking |
| Quasar 3.0-800M | ~800M | no disponible | no disponible | Entrenado desde cero por Convergent; segun el autor, mas debil que el 2B |
| Quasar 3.0 Max-800M | ~800M | no disponible | no disponible | Entrenado desde cero por Convergent; segun el autor, mas debil que el 2B |

## Limitaciones y advertencias

- Alucinacion: al ser un modelo de 2B, puede afirmar hechos incorrectos con seguridad; el autor recomienda verificar cualquier dato importante.
- Respuestas de identidad fijas: las contestaciones sobre quien es y quien lo fabrico son breves y con una formulacion poco variable.
- Cobertura idiomatica del ajuste: el entrenamiento de identidad solo cubre ingles y aleman; frances y espanol funcionaron en la evaluacion pero no estan garantizados.
- Vision no validada: aunque los safetensors incluyen el codificador de vision, la entrada de imagen mediante `AutoProcessor` no fue probada y el GGUF es solo texto.
- Uso profesional restringido: el autor desaconseja explicitamente su uso para decisiones medicas, legales, financieras o de seguridad.
- Licencia: Apache 2.0 permite uso comercial, pero se mantiene la atribucion a Alibaba Cloud como titular del modelo base; el archivo LICENSE del base se incluye en el repositorio.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la evaluacion publicada es una comprobacion rapida, no una bateria completa de benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.0-2B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo hermano Quasar 3.0-800M: https://huggingface.co/Convergent-ch/Quasar-3.0-800M
- Modelo hermano Quasar 3.0 Max-800M: https://huggingface.co/Convergent-ch/Quasar-3.0-Max-800M
