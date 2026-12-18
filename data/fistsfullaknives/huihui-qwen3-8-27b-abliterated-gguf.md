# Fistsfullaknives/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una coleccion de cuantizaciones GGUF derivadas de Qwen/Qwen3.8-27B, un modelo multimodal de tipo image-text-to-text de 27.000 millones de parametros, a las que se ha aplicado una tecnica de "abliteration" para eliminar los mecanismos de rechazo aprendidos. El repositorio lo mantiene el usuario Fistsfullaknives y recoge variantes generadas a partir de distintos linajes de cuantizacion de terceros (unsloth, ISTA-DASLab, prism-ml, ukisai y ConwayResearch), aplicando la ablacion solo a un subconjunto de capas (tipicamente de la 17 o la 22 a la 52, con indexacion base 0) para preservar el rendimiento del modelo original.

El modelo base emplea una arquitectura hibrida con atencion y componentes de tipo SSM, soporta contexto nativo de 262.144 tokens ampliable a 1.048.576 mediante RoPE scaling de tipo YaRN, e incluye proyeccion visual (mmproj) para entrada de imagenes. La relevancia actual reside en que ofrece una via de despliegue en local con llama.cpp, incluyendo variantes ternarias de 2 bits orientadas a ejecucion on-device y a GPU de consumo, bajo licencia Apache 2.0.

Conviene senalar que la model card no documenta resultados de benchmarks ni datos de entrenamiento, y que las variantes ternarias requieren un fork especifico de llama.cpp, por lo que no son ejecutables con el binario estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con atencion y componentes SSM (modelo base Qwen3.8-27B); incluye proyeccion visual para image-text-to-text |
| Parametros totales | 27B (segun nomenclatura del modelo base; recuento no verificado en el repo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; 1.048.576 tokens con RoPE scaling YaRN (rope-scale 4) |
| Tipos de cuantizacion | GGUF: BF16, Q8_0_L, Q6_K_L, Q5_K_L, Q4_K_L, Q3_K_L, Q2_K_L, UD-IQ1_S, UD-DW, GSQ-RCO, Ternary/2-bit (PTQ1 convertido a Q2_K/Q3_K) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido en este repo); proyector multimodal en mmproj GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B combina capas de atencion con bloques de tipo SSM (state space model) dentro de un diseno hibrido, segun se deduce de los nombres de tensores citados en la model card (ssm_out, attn_output, ffn_down, token_embd, output). El pipeline declarado es image-text-to-text, con un proyector visual separado (mmproj) que se carga junto al modelo en llama-server. El contexto nativo es de 262.144 tokens y se puede extender a 1.048.576 con YaRN (rope-scale 4, yarn-orig-ctx 262144).

Sobre el entrenamiento del modelo base no se aporta informacion en el repositorio: no hay datos sobre numero de tokens, composicion del dataset ni uso de RLHF o DPO. Respecto a la modificacion, la ablitation se realiza sin TransformerLens, mediante la tecnica documentada en remove-refusals-with-transformers, y en las variantes mas recientes se limita a las capas 17-52 o 22-52 (indexacion base 0), dejando las primeras capas sin ablacionar para conservar capacidades. Las tensiones objetivo de la ablacion (token_embd, output, ffn_down, ssm_out, attn_output) se convierten a Q8_0 en las cuantizaciones por debajo de Q8_0 (sufijo K_L) y a BF16 en la variante Q8_0_L, lo que explica que Q2_K_L pueda ocupar mas que Q3_K o Q4_K. Las variantes ternarias provienen de prism-ml/Ternary-Bonsai-2-27B-gguf y requieren los kernels de atencion hibrida ternaria del fork PrismML-Eng/llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla Jinja (--jinja en llama-server).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text, con mmproj).
- Razonamiento y generacion de codigo, heredados del modelo base Qwen3.8-27B.
- Contexto largo: hasta 262.144 tokens nativos y 1.048.576 con YaRN, adecuado para documentos extensos y conversaciones prolongadas.
- Ejecucion on-device y en GPU de consumo gracias a las cuantizaciones de baja precision, incluidas variantes ternarias de 2 bits.
- Comportamiento sin rechazos (uncensored) por efecto de la ablitation, orientado a casos donde los filtros de seguridad del modelo base resultan limitantes.
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama.cpp en CUDA y Metal.
- Soporte de MTP (multi-token prediction) segun se menciona en la model card, no modificado por la ablacion.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede mantener dialogos multi-turno sobre temas que el modelo base rechazaria, con contexto de hasta 262.144 tokens, util en entornos de investigacion sobre seguridad y alineacion.
- Analisis de documentos extensos con imagenes: gracias al contexto largo y al proyector visual, se pueden procesar informes, articulos o capturas junto con texto largo en una sola pasada.
- Investigacion sobre abliteration y robustez: las distintas series (UD, GSQ-RCO, Swift, Underdog-Saluki, Ternary) permiten comparar el efecto de ablacionar distintos rangos de capas sobre el rendimiento, con la advertencia de que el autor las describe como pruebas de validacion.
- Despliegue on-device con cuantizaciones de 2 bits: las variantes ternarias y UD-IQ1_S permiten ejecutar un modelo de 27B en hardware con memoria limitada, siempre que se use el fork PrismML-Eng/llama.cpp para las ternarias.
- Generacion de codigo en pipelines locales: con llama-server y plantilla Jinja se puede exponer una API compatible con endpoints para integrar el modelo en herramientas de desarrollo sin salida a la nube.
- Evaluacion de cuantizaciones: el repositorio incluye variantes K_L con tensiones criticas en Q8_0/BF16, lo que facilita estudiar el impacto de la cuantizacion en la calidad de respuesta frente a las versiones estandar.
- Servicio multimodal en GPU profesional: la configuracion documentada con BF16 y 1M de contexto sobre 2x RTX 6000 Pro sirve como referencia para despliegues de alta capacidad en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, ni comparaciones cuantitativas con el modelo base sin ablacionar.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo de 27B en BF16 requiere del orden de 54 GB solo para pesos, mas cache KV; las cuantizaciones Q4_K_L y Q2_K_L reducen sustancialmente ese requisito, pero el repositorio no publica cifras por variante.
- GPU recomendadas: la model card documenta una configuracion de 2x RTX 6000 Pro para BF16 con contexto de 1M y -ngl 99. No se indican otras GPU recomendadas.
- GPU de consumo: las variantes de baja precision (Q2_K_L, Q3_K_L, UD-IQ1_S, ternarias) estan orientadas a ejecucion on-device, pero no se especifica que tarjetas concretas las soportan.
- Opciones de despliegue: llama.cpp (llama-server) con CUDA y Metal; las variantes ternarias requieren el fork PrismML-Eng/llama.cpp y no funcionan con llama.cpp estandar. El tag endpoints_compatible sugiere compatibilidad con APIs de tipo endpoint.
- Parametros de ejecucion documentados: -ngl 99, -fa on, -c 1048576, -np 1, --rope-scaling yarn, --rope-scale 4, --yarn-orig-ctx 262144, --cache-type-k bf16, --cache-type-v bf16, -b 4096, -ub 1024, --jinja.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-GGUF | 27B | 262.144 (1.048.576 con YaRN) | Apache 2.0 | GGUF en este repo | Sin rechazos; multiples linajes de cuantizacion |
| Qwen/Qwen3.8-27B | 27B | 262.144 (1.048.576 con YaRN) | Apache 2.0 | Modelo base oficial | Con filtros de seguridad; referencia de calidad |
| unsloth/Qwen3.8-27B-GGUF | 27B | No disponible | Apache 2.0 | GGUF | Cuantizaciones UD de referencia, sin ablacion |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B | No disponible | No disponible | GGUF ternario | Requiere fork de llama.cpp con kernels ternarios |

## Limitaciones y advertencias

- La ablitation es una modificacion cruda y de prueba de concepto, segun el propio autor; puede degradar capacidades del modelo base y no hay benchmarks que cuantifiquen el impacto.
- Al eliminar los rechazos, el modelo puede generar contenido danino o inapropiado; no es apto para produccion orientada al publico sin capas de moderacion externas.
- Las variantes con ablacion parcial (capas 17-52 o 22-52) pueden mostrar avisos o comportamientos inconsistentes; el autor las etiqueta como pruebas de validacion.
- Las variantes ternarias no se ejecutan con llama.cpp estandar; requieren el fork PrismML-Eng/llama.cpp.
- Las cuantizaciones K_L no son estandar: Q2_K_L puede ocupar mas que Q3_K o Q4_K por la conversion de tensiones criticas a Q8_0.
- El tamano del repositorio (865,3 GB) implica un coste de almacenamiento y descarga muy elevado si se clonan todas las variantes.
- No hay informacion sobre idiomas soportados ni sobre sesgos conocidos del modelo base o de la version abliterada.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias sobre el comportamiento del modelo abliterado traslada al desplegador la responsabilidad sobre el contenido generado.
- El recuento de parametros no esta verificado en el repositorio; el tamano de 27B procede de la nomenclatura del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Fistsfullaknives/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio original del autor de la abliteration: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Tecnica remove-refusals-with-transformers: https://github.com/Sumandora/remove-refusals-with-transformers
- Cuantizaciones de referencia unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Variante GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Variante ternaria: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork de llama.cpp con kernels ternarios: https://github.com/PrismML-Eng/llama.cpp
- Variante Swift: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Variante Underdog-Saluki: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
- Instrucciones de parcheo patch-unsloth: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF/tree/main/patch-unsloth
