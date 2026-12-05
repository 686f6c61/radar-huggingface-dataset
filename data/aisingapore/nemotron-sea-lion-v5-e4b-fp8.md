# aisingapore/Nemotron-SEA-LION-v5-E4B-FP8

## Resumen

Nemotron-SEA-LION-v5-E4B-FP8 es la variante cuantizada en FP8 del modelo Nemotron-SEA-LION-v5-E4B, desarrollado por el AI Products Pillar de AI Singapore con financiación del National Research Foundation Singapore. Forma parte de la familia SEA-LION (Southeast Asian Languages In One Network), una colección de modelos diseñados específicamente para cubrir las lenguas del sudeste asiático, una región tradicionalmente infrarrepresentada en los grandes modelos de propósito general.

El modelo parte de una arquitectura Gemma 4 (etiqueta `gemma4` en Hugging Face) con aproximadamente 8.000 millones de parámetros totales, contexto de 64K tokens y capacidades multimodales de entrada (image-text-to-text), incluyendo codificadores de visión y audio. La versión FP8 reduce el peso de los pesos de 16 GB en BF16 a 12 GB, manteniendo en BF16 los codificadores de visión y audio, el tokenizador y la plantilla de chat.

Su relevancia radica en dos factores: por un lado, ofrece cobertura nativa de nueve idiomas (birmano, chino, inglés, indonesio, filipino, malayo, tamil, tailandés y vietnamita) con licencia MIT, lo que facilita su uso comercial; por otro, la cuantización FP8 permite desplegarlo en hardware más modesto sin renunciar al contexto largo ni a las capacidades multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Gemma 4 (image-text-to-text) |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K tokens |
| Tipos de cuantizacion | FP8 block-wise en capas lineales; BF16 en codificadores de visión y audio y resto de pesos. Existen variantes INT4 y GGUF del mismo modelo base |
| Idiomas soportados | Birmano (my), chino (zh), inglés (en), indonesio (id), filipino (fil), malayo (ms), tamil (ta), tailandés (th), vietnamita (vi) |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con compressed-tensors) |

## Arquitectura y entrenamiento

La model card de esta variante remite a la del modelo base (aisingapore/Nemotron-SEA-LION-v5-E4B) para los detalles de entrenamiento, que no se reproducen aquí. Lo que sí se especifica es que se trata de una arquitectura Gemma 4 con pipeline image-text-to-text, lo que implica un transformer multimodal con codificadores separados para visión y audio. La cuantización se realizó con la herramienta llm-compressor del proyecto vLLM, aplicando FP8 en formato block-wise únicamente a las capas lineales del modelo de lenguaje; el resto de componentes (codificadores, tokenizador, plantilla de chat y parámetros de muestreo) permanecen inalterados respecto al modelo BF16.

El modelo soporta modo de razonamiento (thinking) activado por defecto, con etiquetas think en la plantilla de chat, así como un modo conversacional (`conversational_mode`) orientado a respuestas breves de estilo hablado. También incorpora soporte de tool calling mediante el parser `gemma4` en vLLM. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno en nueve idiomas del sudeste asiático más chino e inglés.
- Razonamiento explícito con modo thinking activable o desactivable mediante `enable_thinking` en la plantilla de chat.
- Modo conversacional para respuestas breves y de estilo oral (`conversational_mode`).
- Entrada multimodal image-text-to-text, con codificador de visión en BF16.
- Codificador de audio presente en el modelo (mantenido en BF16 tras la cuantización).
- Tool calling y function calling con parser dedicado en vLLM (`--tool-call-parser gemma4`).
- Compatible con endpoints de OpenAI a través de vLLM.
- Soporte de presupuesto de razonamiento en tiempo de ejecución (runtime thinking budget), según la model card del modelo NVIDIA de referencia.

## Casos de uso

- Atención al cliente en mercados del sudeste asiático: el modelo puede gestionar conversaciones multi-turno en indonesio, malayo, tailandés o vietnamita con hasta 64K tokens de contexto, lo que permite incorporar historiales largos o documentación de producto sin truncar.
- Tramitación documental transfronteriza: como muestra el ejemplo de la model card (exportación de durian congelado de Medan a Singapur), el modelo puede razonar sobre requisitos documentales, tiempos de tránsito y riesgos logísticos en el idioma local del usuario.
- Asistentes con tool calling: integración en flujos donde el modelo debe invocar APIs externas (meteorología, logística, pagos) mediante function calling, con el parser gemma4 de vLLM gestionando la serialización de llamadas.
- Procesamiento de documentos con imagen: al aceptar entrada image-text-to-text, puede extraer información de formularios, facturas o capturas escaneadas en combinación con texto, útil en digitalización de procesos administrativos.
- Despliegue en infraestructura con VRAM limitada: la versión FP8 de 12 GB permite servir el modelo en GPUs de gama alta para consumo o en instancias cloud más económicas que las necesarias para el BF16 de 16 GB.
- Generación de contenido multilingüe para medios regionales: redacción y adaptación de textos en filipino, tamil o birmano, idiomas con escasa cobertura en modelos generalistas.
- Análisis de audio y voz: el codificador de audio en BF16 habilita aplicaciones de transcripción o comprensión de audio en lenguas del sudeste asiático, aunque no se detallan las capacidades exactas en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta variante remite a la del modelo base para la evaluación completa, pero los datos no se incluyen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12 GB solo para pesos en FP8; con overhead de KV cache y activaciones, se recomienda al menos 16-24 GB para contexto moderado, y más para aprovechar los 64K tokens.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con contexto largo; RTX 4090 (24 GB) puede alojar los pesos pero limita el contexto efectivo.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 4090, RTX 3090) para contextos cortos o moderados; para 64K tokens se necesita memoria adicional.
- Opciones de despliegue: vLLM es la opción documentada y recomendada (con `--reasoning-parser gemma4`, `--enable-auto-tool-choice`, `--tool-call-parser gemma4` y `--language-model-only`). SGLang 0.5.23 no puede cargar esta build cuantizada según la model card. Para llama.cpp existe la variante GGUF del modelo base.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nemotron-SEA-LION-v5-E4B-FP8 | ~8B | 64K | MIT | safetensors FP8 | Variante cuantizada, 12 GB |
| Nemotron-SEA-LION-v5-E4B | ~8B | 64K | MIT | safetensors BF16 | Modelo base, 16 GB |
| Nemotron-SEA-LION-v5-E4B-INT4 | ~8B | 64K | MIT | safetensors INT4 | Cuantización de 4 bits |
| Nemotron-SEA-LION-v5-E4B-GGUF | ~8B | 64K | MIT | GGUF | Para llama.cpp |

Las alternativas comparables dentro de la misma familia son las otras variantes de cuantización del mismo modelo base. No se dispone de datos de benchmarks para comparar el rendimiento frente a modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo no ha sido alineado para seguridad; los desarrolladores deben aplicar su propio fine-tuning de seguridad y medidas de protección adicionales.
- No se ha evaluado la robustez frente a prompting adversarial.
- Riesgo de alucinación: como otros LLM, puede generar contenido irrelevante o elementos ficticios no fundamentados en el contexto.
- Puede producir inconsistencias que requieren validación por parte del usuario.
- La cuantización FP8 puede introducir degradación menor de calidad frente al modelo BF16, aunque la model card no cuantifica esta diferencia.
- SGLang 0.5.23 no soporta esta build cuantizada; el despliegue está limitado a vLLM en las versiones documentadas.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero la ausencia de alineación de seguridad traslada toda la responsabilidad al integrador.
- La cobertura lingüística se limita a los nueve idiomas declarados; el rendimiento en otras lenguas no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aisingapore/Nemotron-SEA-LION-v5-E4B-FP8
- Modelo base BF16: https://huggingface.co/aisingapore/Nemotron-SEA-LION-v5-E4B
- Variante INT4: https://huggingface.co/aisingapore/Nemotron-SEA-LION-v5-E4B-INT4
- Variante GGUF: https://huggingface.co/aisingapore/Nemotron-SEA-LION-v5-E4B-GGUF
- Colección SEA-LION v5: https://huggingface.co/collections/aisingapore/sea-lion-v5
- Sitio de SEA-LION: https://sea-lion.ai
- Model card de referencia NVIDIA Nemotron: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Repositorio llm-compressor: https://github.com/vllm-project/llm-compressor
- Licencia MIT: https://mit-license.org/
