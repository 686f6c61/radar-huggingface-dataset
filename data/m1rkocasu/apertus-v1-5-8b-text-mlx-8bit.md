# m1rkocasu/Apertus-v1.5-8B-text-MLX-8bit

## Resumen

Apertus v1.5 8B text MLX 8-bit es una conversión cuantizada a 8 bits en formato MLX del modelo base swiss-ai/Apertus-v1.5-8B, desarrollado por la Swiss AI Initiative (EPFL, ETH Zurich y CSCS). Se trata de un modelo de lenguaje causal de 8.053 millones de parámetros, orientado a generación de texto multilingüe y con una ventana de contexto nativa de 262.144 tokens. Esta variante concreta, publicada por el usuario m1rkocasu, es una build solo de texto que elimina las torres de visión y audio del modelo multimodal original.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de 8B con contexto muy largo en Apple Silicon mediante LM Studio, mlx-lm y oMLX, con deliberación (modo de razonamiento) activada por defecto. Al estar bajo licencia Apache 2.0, es apta para uso comercial sin restricciones adicionales. No obstante, conviene señalar que esta conversión es independiente del lanzamiento oficial de Apertus y que la información pública sobre benchmarks es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ApertusForCausalLM (transformer causal), 32 capas, hidden size 4096, 32 cabezas de atención, 8 cabezas KV (GQA) |
| Parametros totales | 8.053.338.240 (8,05B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | multilingüe (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Funcion de activacion | xIELU |
| Vocabulario | 131.072 tokens de texto |
| Tamano del repo | 8,6 GB |
| Modelo base | swiss-ai/Apertus-v1.5-8B |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal estándar con 32 capas, dimensión oculta de 4096, 32 cabezas de atención y 8 cabezas clave-valor, lo que indica atención con query grouping (GQA) para reducir el coste de memoria del KV cache. La función de activación empleada es xIELU, una variante de activación paramétrica que sustituye a las habituales SwiGLU o GELU. El vocabulario es amplio (131.072 tokens), lo que favorece la eficiencia en contextos multilingües y reduce el número de tokens necesarios para representar texto en varios idiomas.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona la existencia de un informe técnico (arXiv:2610.15542) que presumiblemente contiene esos datos, pero su contenido no está incluido en la información disponible. Como innovación destacable, el modelo incorpora un modo de deliberación (etiquetas think) que se activa por defecto y que se desactiva automáticamente cuando se pasan herramientas (tools) al modelo.

## Capacidades

- Generación de texto multilingüe con contexto de hasta 262.144 tokens.
- Modo de razonamiento o deliberación mediante etiquetas think, activado por defecto y configurable (se puede desactivar con enable_thinking=False).
- Conversación multi-turno con plantilla de chat (chat_template.jinja).
- Soporte de tool calling / function calling: la deliberación se desactiva automáticamente al pasar herramientas, siguiendo la recomendación del modelo original.
- Capacidades de agentes y razonamiento multi-paso, coherentes con el modo de deliberación.
- Build solo de texto: no procesa imágenes ni audio (para ello existe una build multimodal separada).
- Compatible con endpoints OpenAI a través de mlx_lm.server.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 262K tokens) gracias a su ventana nativa, lo que permite mantener el historial completo de una interacción extensa sin truncar información.
- **Análisis de documentos largos en local**: con 8 bits y ~8 GiB de memoria, se puede cargar en un Mac de 16 GB y procesar contratos, informes o artículos extensos en Apple Silicon sin depender de la nube.
- **Generación de código asistida**: el soporte de tool calling y el modo de deliberación permiten integrarlo en flujos de autocompletado o revisión de código, aunque conviene verificar su calidad real frente a modelos específicos de código.
- **Razonamiento multi-paso en agentes**: la combinación de deliberación y tool calling lo hace adecuado para agentes que deben planificar y ejecutar llamadas a funciones en varios pasos.
- **Procesamiento multilingüe**: su vocabulario de 131.072 tokens y su orientación multilingüe lo hacen útil para tareas de traducción, resumen o clasificación en varios idiomas.
- **Prototipado de aplicaciones con API OpenAI-compatible**: mediante mlx_lm.server se puede exponer un endpoint compatible con la API de OpenAI y conectar herramientas existentes sin cambios de código.
- **Investigación y evaluación local**: al ser Apache 2.0 y ejecutable en local, es adecuado para experimentos reproducibles en entornos de investigación sin costes de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM / memoria unificada estimada**: los pesos ocupan aproximadamente 8,0 GiB en memoria unificada; se recomienda un Mac con Apple Silicon de 16 GB o más.
- **GPU recomendadas**: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está pensado para GPU NVIDIA/AMD, ya que el formato es MLX.
- **Consumer GPU**: sí, cabe en Macs con 16 GB de memoria unificada o superior.
- **Opciones de despliegue**: LM Studio (runtime MLX), mlx-lm (CLI y Python), mlx_lm.server (endpoint OpenAI-compatible) y oMLX.
- **Contexto y KV cache**: aunque el modelo soporta 262.144 tokens, la model card recomienda configurar 16K–32K en LM Studio para mantener bajo el uso de memoria del KV cache en uso cotidiano.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Apertus v1.5 8B text MLX 8-bit (esta ficha) | 8,05B | 262.144 | Apache 2.0 | MLX 8-bit, solo Apple Silicon |
| swiss-ai/Apertus-v1.5-8B (base) | 8,05B | 262.144 | Apache 2.0 | safetensors original, multimodal |
| Apertus v1.5 8B MLX 8-bit (multimodal) | 8,05B (+ torres visión/audio) | 262.144 | Apache 2.0 | MLX 8-bit, multimodal |
| Otros modelos 8B comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento (benchmarks) que permitan comparar cualitativamente con alternativas de la misma categoría. La comparativa se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- **Solo texto**: esta build no procesa imágenes ni audio; para esas modalidades hay que usar la build multimodal separada.
- **Exclusiva de Apple Silicon**: el formato MLX no es ejecutable en GPU NVIDIA/AMD ni en CPU convencional sin conversión previa.
- **Conversión no oficial**: la cuantización fue realizada de forma independiente por m1rkocasu, no por la Swiss AI Initiative; conviene validar la calidad frente al modelo base.
- **Riesgo de alucinación**: como todo modelo de lenguaje de 8B, puede generar información incorrecta, especialmente en tareas de razonamiento complejo o con contexto muy largo.
- **Sesgos**: no se dispone de información específica sobre sesgos conocidos; al ser un modelo multilingüe entrenado por una iniciativa europea, es previsible que el rendimiento varíe según el idioma.
- **Idiomas**: la lista concreta de idiomas soportados no está disponible; la model card solo indica "multilingual".
- **Licencia**: Apache 2.0 permite uso comercial sin restricciones adicionales, pero al ser una conversión derivada conviene conservar los avisos de atribución.
- **Modo de deliberación**: activado por defecto; en LM Studio no hay toggle nativo para la arquitectura apertus, por lo que para respuestas más rápidas hay que editar la plantilla Jinja manualmente.
- **Contexto práctico**: aunque el modelo soporta 262K tokens, el KV cache puede consumir mucha memoria; se recomienda 16K–32K en uso cotidiano.
- **Datos de entrenamiento**: no disponibles en la información proporcionada; no se puede verificar la composición del dataset ni el uso de RLHF/DPO.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-text-MLX-8bit
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Build multimodal MLX 8-bit: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-MLX-8bit
- Informe técnico: https://arxiv.org/abs/2610.15542
- Sitio de Apertus: https://apertus-ai.org/
- Guía de LM Studio para Apertus: https://apertus-ai.org/docs/user/lmstudio/#installation
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio oMLX: https://github.com/jundot/omlx
- LM Studio: https://lmstudio.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
