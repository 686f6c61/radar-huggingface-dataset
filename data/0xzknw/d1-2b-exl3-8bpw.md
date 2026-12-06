# 0xzknw/d1-2B-EXL3-8bpw

## Resumen

d1-2B-EXL3-8bpw es una conversión cuantizada a formato EXL3 de 8 bits por peso (8 bpw) del modelo LiquidAI/d1-2B, desarrollado por el usuario 0xzknw. El modelo original, obra de Liquid AI, no es un generador de texto al uso: es un modelo de decisión que responde a preguntas tipadas y con nombre sobre un estado dado (texto, JSON o imágenes) en un único paso forward, devolviendo probabilidades calibradas por opción en lugar de texto generado.

La relevancia de esta ficha concreta radica en que el checkpoint `.safetensors` no contiene pesos BF16 convencionales, sino un checkpoint EXL3 MCG (Multi-Codebook Gaussian) que requiere un runtime específico con soporte para decisiones d1 sobre la arquitectura LFM3 y EXL3, como el motor MLXL3 2.0.16 o superior. No funciona con el código `D1Model` de Transformers upstream.

El modelo base tiene 1.354.003.456 parámetros reales y el repositorio cuantizado ocupa 2,7 GB. La conversión se realizó con ExLlamaV3 1.6.6 sobre una GPU H100, manteniendo el modelo de lenguaje y la torre de visión a 8 bpw y la cabeza de salida a 16 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM3 VL (transformer multimodal con torre de visión), cuantizada a EXL3 (MCG codebook) |
| Parámetros totales | 1.354.003.456 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | EXL3 8 bpw (modelo de lenguaje y torre de visión), cabeza de salida a 16 bits |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiqueta `other`) |
| Formato de pesos | safetensors (checkpoint EXL3 MCG, no BF16) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-2B pertenece a la familia LFM3 de Liquid AI y combina un modelo de lenguaje con una torre de visión, configurado como `Lfm3VlForConditionalGeneration` en el `config.json` de la conversión (nombre que el conversor necesita para aceptar el checkpoint). La particularidad funcional es que d1 es un modelo de decisión: en lugar de generar texto token a token, evalúa un conjunto de opciones nombradas y tipadas sobre un estado de entrada y emite probabilidades calibradas para cada una en un solo paso forward. Los parámetros de decisión (`d1_attention`, `d1_codes`, `d1_numbers`, `d1_set_size`, `d1_vision_max_pixels`) se conservan intactos respecto al original.

La conversión la realizó 0xzknw con ExLlamaV3 1.6.6 sobre una H100, aplicando cuantización MCG a 8 bpw al modelo de lenguaje y a la torre de visión, y dejando la cabeza de salida a 16 bits. Se mantuvieron sin cambios el `calibration.json` (temperaturas de respuesta), el tokenizer, la configuración del processor y la plantilla de chat. La configuración original se preserva como `source_config.json`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Decisión sobre estados: responde preguntas nombradas y tipadas sobre un estado de entrada (texto, JSON anidado o imágenes) devolviendo probabilidades calibradas por opción, sin generar texto libre.
- Entrada multimodal: procesa texto e imágenes (pipeline `image-text-to-text`), con límite de píxeles configurable mediante `d1_vision_max_pixels`.
- Manejo de JSON anidado y tokens especiales dentro del estado, validado en las pruebas de fidelidad del autor.
- Soporte de múltiples opciones y preguntas: los fixtures de validación incluyen 30 opciones y 20 preguntas en dos pasadas.
- Respuestas tipadas: devuelve números y fechas ya parseados, según las comprobaciones de fidelidad.
- Estados largos: se validó con un estado de 1.376 tokens.
- No es un modelo conversacional generativo ni soporta tool calling en el sentido habitual; su interfaz es la API de decisión del runtime (`mlxl3 decide`, `decide-bridge`, `decide-serve` o el modo Decision de la app de escritorio).
- Capacidades multilingües: no disponible.

## Casos de uso

- Clasificación y enrutamiento de tickets de soporte: dado un estado con el texto del ticket y metadatos en JSON, el modelo devuelve la probabilidad de cada categoría o cola de destino en un solo paso forward, lo que permite umbrales de confianza calibrados en lugar de postprocesar texto generado.
- Extracción de campos estructurados de documentos con imagen: al aceptar imágenes y estados de texto, puede decidir sobre preguntas tipadas (importes, fechas, nombres) a partir de una foto o escaneo, devolviendo valores ya parseados.
- Validación de formularios y datos JSON: con soporte para JSON anidado y tokens especiales en el estado, sirve para comprobar consistencia o decidir entre opciones predefinidas sobre payloads complejos.
- Moderación y políticas: plantear como preguntas tipadas si un contenido cumple cada cláusula de una política, aprovechando las probabilidades calibradas para fijar umbrales de revisión humana.
- Sistemas de decisión en agentes: integrado mediante `decide-serve` (servidor compatible con OpenAI según el ecosistema MLXL3), puede actuar como componente de elección entre acciones candidatas dentro de un pipeline de agente.
- Despliegue local en Apple Silicon: gracias al formato EXL3 y a la app MLXL3 (Rust, MLX y Metal), el modelo cabe en un Mac para prototipos de decisión sin depender de GPUs en la nube.
- Evaluación comparativa de cuantizaciones: útil como referencia para medir la pérdida de fidelidad de EXL3 8 bpw frente al modelo FP32 en tareas de decisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor documenta únicamente pruebas de fidelidad de la cuantización frente al código oficial d1 en FP32 (Transformers 5.19, A10G) sobre 12 fixtures:

| Métrica de fidelidad | Resultado |
|---|---|
| Token IDs, posiciones de slot y offsets de caracteres | idénticos a la referencia |
| KL media sobre 70 slots de opción (vocabulario completo) | 8,8e-5 nats |
| KL máxima sobre 70 slots de opción | 8,3e-4 nats |
| Desviación de probabilidades por opción | dentro de 0,0088 |
| Respuestas finales (incluidos números y fechas parseados) | idénticas |

El propio autor advierte que son comprobaciones estrechas sobre fixtures, no un benchmark, y que las evaluaciones upstream no validan por sí mismas esta cuantización.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,7 GB, por lo que la inferencia en EXL3 8 bpw debería ajustarse en torno a 3-4 GB de memoria, aunque no se publica una cifra oficial de VRAM.
- GPU recomendadas: la conversión se realizó en una H100 y la referencia FP32 se ejecutó en una A10G; no se especifican GPU mínimas para inferencia.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo; el ecosistema de referencia del autor es Apple Silicon vía MLX y Metal.
- Despliegue: requiere un runtime con soporte de decisiones d1 sobre LFM3 con EXL3, concretamente MLXL3 2.0.16 o superior (`mlxl3 decide`, `decide-bridge`, `decide-serve`) o la app MLXL3 Desktop (descarga desde la pestaña Models con 2.0.17 o superior). No funciona con vLLM, llama.cpp, Ollama, TGI ni con el `D1Model` de Transformers upstream.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1-2B-EXL3-8bpw (esta ficha) | 1.354.003.456 | no disponible | EXL3 8 bpw (safetensors) | LFM Open License v1.0 | Hugging Face, 83 descargas |
| LiquidAI/d1-2B (base) | 1.354.003.456 | no disponible | BF16 (Transformers) | LFM Open License v1.0 | Hugging Face, oficial de Liquid AI |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | LFM Open License v1.0 | no disponible |

No se dispone de información sobre modelos alternativos de decisión comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; solo responde a preguntas tipadas sobre opciones predefinidas.
- Dependencia estricta del runtime: el checkpoint no carga con Transformers upstream ni con motores de inferencia convencionales; exige MLXL3 2.0.16 o superior.
- Las pruebas de fidelidad son limitadas (12 fixtures) y no constituyen una validación exhaustiva de la cuantización.
- No es un lanzamiento oficial de Liquid AI; la conversión, evaluación y empaquetado corren a cargo de 0xzknw.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Longitud de contexto no documentada; el fixture más largo validado es de 1.376 tokens.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables al modelo base al no haberse publicado evaluaciones específicas.
- Uso comercial sujeto a la LFM Open License v1.0 y al aviso de modificación (NOTICE); conviene revisar sus términos antes de producción.
- Solo 83 descargas y 0 likes en el momento de la consulta: ecosistema pequeño y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xzknw/d1-2B-EXL3-8bpw
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Repositorio MLXL3: https://github.com/0xZKnw/mlxl3
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Liquid AI en Hugging Face: https://huggingface.co/LiquidAI
- Modal: https://modal.com
- Perfil del autor: https://huggingface.co/0xzknw
