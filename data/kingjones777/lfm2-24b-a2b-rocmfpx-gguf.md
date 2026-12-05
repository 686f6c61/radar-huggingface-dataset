# kingjones777/LFM2-24B-A2B-ROCmFPX-GGUF

## Resumen

LFM2-24B-A2B-ROCmFPX-GGUF es una colección de cuantizaciones GGUF del modelo LiquidAI/LFM2-24B-A2B, publicada por el usuario kingjones777. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por Liquid AI, con 23.843.661.440 parámetros totales y aproximadamente 2.000 millones de parámetros activos, distribuidos en 40 capas y 64 expertos con dimensión oculta de 2048. Esta publicación no aporta pesos nuevos: su valor está en ofrecer los primeros archivos GGUF con los tipos de cuantización ROCmFP4 y ROCmFPX, diseñados específicamente para GPUs integradas AMD gfx1151 (Ryzen AI MAX+ 395, arquitectura Strix Halo).

La relevancia de esta ficha es doble. Por un lado, documenta un formato de cuantización no estándar que requiere un fork concreto de llama.cpp (charlie12345/ROCmFPX); el llama.cpp oficial rechaza estos archivos con el error "invalid ggml type". Por otro, proporciona mediciones reales de decodificación sobre hardware Strix Halo, algo poco habitual en cuantizaciones de nicho. El autor cuantizó desde un GGUF BF16, no desde un build de menor precisión, lo que evita la degradación acumulada típica de las recuantizaciones.

El modelo está pensado para inferencia local en equipos con memoria unificada grande (hasta 128 GB en el caso de referencia), donde el tamaño de los archivos (de 12,54 GiB a 23,26 GiB) determina qué variante encaja. La licencia heredada es lfm1.0, con restricciones que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 40 capas, hidden 2048, 64 expertos |
| Parametros totales | 23.843.661.440 (~23,8 B) |
| Parametros activos | ~2 B (A2B) |
| Longitud de contexto | 128.000 tokens (cargado en la medición del autor con Super Roc) |
| Tipos de cuantizacion | ROCmFP4 (Q4_0_ROCMFP4_COHERENT, ftype 102) y ROCmFPX (Q6_0_ROCMFPX_AGENT ftype 114, Q8_0_ROCMFPX ftype 111, Q8_0_ROCMFPX_AGENT ftype 115) |
| Idiomas soportados | en (inglés) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con capas de mezcla de expertos: 40 capas, dimensión oculta de 2048 y 64 expertos, de los que se activan aproximadamente 2.000 millones de parámetros por token. Esta relación entre parámetros totales (23,8 B) y activos (~2 B) sitúa al modelo en la categoría de MoE de activación dispersa, pensada para obtener capacidad de un modelo grande con el coste de cómputo de uno pequeño. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo base de Liquid AI y no se incluyen en esta publicación.

La innovación técnica de esta ficha no está en el modelo sino en la cuantización. Los tipos ROCmFP4 y ROCmFPX solo existen en el fork charlie12345/ROCmFPX, y el autor indica que cuantizó desde el GGUF BF16 de LiquidAI/LFM2-24B-A2B-GGUF, lo que constituye una fuente sin pérdida frente a recuantizar un build de 4 bits. Las variantes AGENT (solo disponibles en 3, 6 y 8 bits) mantienen más tensores en mayor precisión para favorecer la coherencia en tool calling. La cabeza de salida está atada a los embeddings, por lo que no hay un tensor output.weight separado: la protección se aplica mediante --token-embedding-type, con token_embd en Q6_K para el build de 4 bits y Q8_0 para los de 6 y 8 bits. No hay tensores MTP, EAGLE ni nextn, de modo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat y modo de razonamiento activable por petición mediante chat_template_kwargs.enable_thinking (etiquetas think).
- Razonamiento aritmético y de conocimiento básico: el autor verifica 17x23 = 391, la capital de Japón = Tokio y los días de 2024 = 366 en las cuatro cuantizaciones.
- Tool calling y enrutamiento de funciones: las variantes AGENT están diseñadas para mantener coherencia en llamadas a herramientas; el autor midió 7/8 en modo required y 5/8 en modo auto sobre su motor Super Roc.
- Razonamiento multi-paso y flujos de agente, con contexto cargado de hasta 128.000 tokens.
- Generación de código: el autor reporta 105,7 tok/s de media en dos prompts de código.
- Capacidades multilingües limitadas al inglés según el campo language de la model card; no se declaran otros idiomas.
- No se declaran capacidades de visión ni de audio.

## Casos de uso

- Asistente conversacional local en inglés sobre un Ryzen AI MAX+ 395 con 128 GB: la variante Q4_0_ROCMFP4_COHERENT (12,54 GiB) es la que mejor encaja en memoria unificada y ofrece la mayor velocidad de decodificación medida (95,24 tok/s), lo que permite conversaciones multi-turno fluidas sin GPU dedicada.
- Enrutamiento de tool calls en agentes domésticos: la variante Q6_0_ROCMFPX_AGENT (20,47 GiB) mantiene más tensores en alta precisión y está pensada para que el modelo elija y rellene funciones de forma coherente; el autor midió 7/8 aciertos en modo required.
- Generación de código en un pipeline de desarrollo local: con 105,7 tok/s en prompts de código y 128.000 tokens de contexto, el modelo puede sostener tareas de autocompletado y revisión sobre repositorios de tamaño medio sin salir del equipo.
- Procesamiento de documentos largos en inglés: la ventana de 128.000 tokens y una velocidad de prompt de 1721 tok/s a 8k permiten resumir o extraer información de contratos, informes o hilos de correo extensos en una sola pasada.
- Evaluación de cuantizaciones para investigación: los cuatro archivos con ftype 102, 111, 114 y 115 permiten comparar fidelidad frente a tamaño (de 4,52 a 8,38 bits por peso) sobre el mismo modelo base, útil para estudiar el compromiso precisión/velocidad en hardware AMD.
- Despliegue con caché de prompt en aplicaciones de chat: el autor midió 4815 de 4854 tokens de prompt servidos desde caché en el segundo turno, lo que reduce la latencia percibida en conversaciones con contexto repetido.
- Integración vía Lemonade o Super Roc en entornos Strix Halo: los comandos documentados permiten levantar el modelo como endpoint compatible con la API de OpenAI en local, adecuado para prototipos de agentes sin coste de API.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K) ni ejecuciones de perplejidad. Los únicos datos medidos son de velocidad y de comprobaciones de corrección, sobre un Ryzen AI MAX+ 395 (gfx1151, ROCm) con -ngl 999 -c 4096 -fa on -fit off, mediana de 3 ejecuciones con warm-up descartado:

| Metrica | Q4_0_ROCMFP4_COHERENT | Q6_0_ROCMFPX_AGENT | Q8_0_ROCMFPX | Q8_0_ROCMFPX_AGENT |
|---|---|---|---|---|
| Tamano | 12,54 GiB | 20,47 GiB | 22,92 GiB | 23,26 GiB |
| Bits por peso | 4,52 | 7,37 | 8,26 | 8,38 |
| Decodificacion (tok/s, mediana de 3) | 95,24 | 67,51 | 67,37 | 66,53 |
| Correccion (3 pruebas) | 3/3 | 3/3 | 3/3 | 3/3 |

Mediciones adicionales con Super Roc 0.20.1 sobre la variante de 4 bits, una petición a la vez:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 14 s |
| Prompt tok/s (p1k) | 2193,3 |
| Prompt tok/s (p8k) | 1721,0 |
| Generacion tok/s (p1k) | 101,76 |
| Generacion tok/s (p8k) | 84,63 |
| Generacion de codigo tok/s | 105,7 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 5/8 |
| Cache de prompt, turno 2 | 4815 / 4854 tokens |
| Contexto cargado | 128.000 tokens |

No se han publicado resultados de benchmarks de calidad en la informacion disponible. El autor declara explícitamente que no hizo perplejidad, ni A/B de calidad contra el BF16, ni pruebas de contexto largo, ni evaluación formal de tool calling.

## Requisitos de hardware

- VRAM o memoria unificada estimada: entre 12,54 GiB (4 bits) y 23,26 GiB (8 bits AGENT) solo para pesos; hay que sumar la caché KV para el contexto elegido, que crece con los 128.000 tokens máximos.
- GPU de referencia: AMD Ryzen AI MAX+ 395 (gfx1151, Strix Halo) con 128 GB de memoria unificada, plataforma para la que se construyeron estos archivos.
- No se documenta soporte en GPUs NVIDIA (A100, H100, RTX 4090) ni en consumer AMD discretas; los tipos ROCmFP4/ROCmFPX están atados al fork ROCmFPX y a gfx1151 según los tags.
- Opciones de despliegue: fork charlie12345/ROCmFPX de llama.cpp (obligatorio; el llama.cpp oficial falla con "invalid ggml type"), motor Super Roc (superroc serve) y Lemonade mediante configuración de llamacpp.rocm_bin.
- Throughput medido: 95,24 tok/s de decodificación en 4 bits y 66,53-67,51 tok/s en 6-8 bits; prompt de 1721 a 2193 tok/s según longitud; carga en 14 s para la variante de 4 bits.
- No cabe en GPUs consumer convencionales de 8-24 GB por el tamaño de los archivos y la falta de kernels ROCmFPX fuera de gfx1151.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM2-24B-A2B-ROCmFPX-GGUF (esta ficha) | 23,8 B / ~2 B | 128.000 tokens (cargado) | lfm1.0 | GGUF solo para fork ROCmFPX y gfx1151 | Cuantizaciones ROCmFP4/ROCmFPX medidas en Strix Halo |
| LiquidAI/LFM2-24B-A2B (base) | 23,8 B / ~2 B | no disponible en esta informacion | lfm1.0 | Safetensors y GGUF BF16 | Fuente de la cuantización; sin métricas de velocidad publicadas aquí |
| LiquidAI/LFM2-24B-A2B-GGUF (BF16) | 23,8 B / ~2 B | no disponible en esta informacion | lfm1.0 | GGUF estándar, compatible con llama.cpp oficial | Punto de partida del autor; mayor tamaño, sin aceleración ROCmFP4 |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento del modelo frente a alternativas de la misma categoría; la comparación queda limitada a parámetros, contexto, licencia y disponibilidad de formato.

## Limitaciones y advertencias

- Los archivos no cargan en llama.cpp oficial: requieren el fork charlie12345/ROCmFPX. Los comandos "Use this model" generados automáticamente en Hugging Face son incorrectos para estos archivos.
- Soporte restringido a AMD gfx1151 (Strix Halo); no hay evidencia de funcionamiento en otras GPU.
- El autor no realizó pruebas de perplejidad ni comparación de calidad contra el BF16, por lo que la pérdida de fidelidad de las cuantizaciones de 4 bits no está cuantificada.
- No se probó el contexto largo: los 128.000 tokens son el contexto cargado, no una validación de calidad en esa longitud.
- No se evaluó formalmente el tool calling; las variantes AGENT están nombradas para ese uso pero sin benchmark publicado (7/8 y 5/8 son mediciones del motor Super Roc, no una evaluación estandarizada).
- Modelo entrenado y declarado solo para inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje; las tres pruebas de corrección del autor son anecdóticas y no sustituyen una evaluación.
- Licencia lfm1.0 con posibles restricciones para uso comercial; hay que revisar los términos antes de desplegar en producción. Todos los derechos sobre los pesos corresponden a Liquid AI.
- Sin decodificación especulativa disponible (no hay tensores MTP, EAGLE ni nextn), por lo que no cabe esperar aceleraciones de ese tipo.
- Publicación de un tercero (kingjones777) con 154 descargas y 1 like en el momento de la consulta; no es un artefacto oficial de Liquid AI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/LFM2-24B-A2B-ROCmFPX-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2-24B-A2B
- GGUF BF16 de origen: https://huggingface.co/LiquidAI/LFM2-24B-A2B-GGUF
- Fork de llama.cpp con soporte ROCmFPX: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
