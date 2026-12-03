# mradermacher/GPT-OSS-120B-abliterated-v2-bf16-i1-GGUF

## Resumen

Este repositorio contiene una coleccion de cuantizaciones GGUF del modelo GPT-OSS-120B-abliterated-v2-bf16, publicadas por el usuario mradermacher. Se trata de una version "abliterated" (es decir, con las direcciones de rechazo atenuadas o eliminadas) del modelo GPT-OSS-120B de OpenAI, un transformer de tipo mixture-of-experts (MoE) liberado bajo licencia abierta. El autor original de esta variante es ashwin-sreedhar, y mradermacher se limita a generar los ficheros GGUF con distintos niveles de cuantizacion para facilitar su despliegue en hardware de consumo.

La relevancia de este repositorio es practica: permite ejecutar un modelo de gran tamano (120B parametros nominales, MoE) en entornos locales mediante llama.cpp u Ollama, gracias a las cuantizaciones que van desde Q2_K hasta Q6_K, incluyendo variantes IQ (importancia-weighted). El repositorio ocupa 0,3 GB, lo que sugiere que contiene unicamente los metadatos y quizas algunos ficheros parciales, no el conjunto completo de pesos cuantizados (que seria de decenas de GB).

Conviene senalar que la model card es extremadamente escasa: solo incluye comentarios tecnicos sobre el proceso de cuantizacion (version, tipo de conversion, lista de quants generados). No hay informacion sobre licencia, idiomas, benchmarks ni detalles de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere transformer MoE por el nombre GPT-OSS-120B, no confirmado en la informacion) |
| Parametros totales | no disponible (el campo safetensors indica 80.768.052, cifra incoherente con el nombre "120B"; probablemente se refiere a otro artefacto del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de un checkpoint bf16) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el proceso de entrenamiento, el numero de tokens, la composicion del dataset ni las tecnicas de alineacion (RLHF/DPO) en la informacion proporcionada. El nombre del modelo base (GPT-OSS-120B) sugiere que se trata de un modelo de OpenAI publicado como open source, pero este repositorio concreto no documenta esos detalles.

Lo unico documentado es el proceso de cuantizacion: la model card indica `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf` y que se trata de "weighted/imatrix quants" derivados del checkpoint bf16 de ashwin-sreedhar. Las cuantizaciones con prefijo IQ emplean importance matrix para preservar mejor la calidad en tasas de bits bajas.

## Capacidades

- No se documentan capacidades especificas en la informacion proporcionada.
- Por herencia del modelo base GPT-OSS-120B se esperaria generacion de texto, razonamiento y codigo, pero esto no esta confirmado en la model card.
- La variante "abliterated" implica que se han atenuado los mecanismos de rechazo, lo que afecta al comportamiento del modelo en solicitudes sensibles.
- Soporte de tool calling, agentes, vision o audio: no disponible.

## Casos de uso

- Despliegue local de un modelo de gran tamano en hardware de consumo: las cuantizaciones Q2_K e IQ2 permiten, en teoria, cargar un modelo de escala 120B MoE en equipos con VRAM limitada, aunque con perdida de calidad.
- Experimentacion con modelos "abliterated": util para investigadores que estudian el comportamiento de modelos sin alineacion de rechazo en entornos controlados.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece hasta 24 variantes, lo que permite medir el impacto de cada nivel de cuantizacion en la calidad de salida.
- Integracion en pipelines con llama.cpp u Ollama: los ficheros GGUF son directamente consumibles por estas herramientas para prototipado rapido.
- Investigacion sobre seguridad y alineacion: analisis de como la eliminacion de rechazos afecta a la generacion en dominios sensibles.
- Fine-tuning o destilacion sobre la variante bf16: el repositorio referencia el checkpoint original en bf16, util como base para experimentos posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable, ya que el tamano real de los pesos cuantizados no aparece en la informacion (el repo ocupa solo 0,3 GB). Para un modelo de escala 120B MoE, las cuantizaciones Q2-Q3 requeririan decenas de GB de RAM/VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; dependeria del nivel de cuantizacion y del numero de parametros activos.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos suficientes para comparar con alternativas.

## Limitaciones y advertencias

- La model card no especifica licencia; no puede asumirse uso comercial sin verificar la licencia del modelo base GPT-OSS-120B y del checkpoint abliterated original.
- El campo de parametros totales (80.768.052) es incoherente con el nombre "120B" y con el tamano esperado del modelo; debe tratarse con cautela.
- El repositorio de 0,3 GB probablemente no contiene los pesos completos, sino metadatos o ficheros parciales; verificar antes de su uso.
- La variante "abliterated" elimina o atenua los rechazos de seguridad, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- Las cuantizaciones de muy baja tasa de bits (Q2, IQ2, IQ1) degradan notablemente la calidad respecto al bf16 original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/GPT-OSS-120B-abliterated-v2-bf16-i1-GGUF
- Checkpoint base referenciado: https://huggingface.co/ashwin-sreedhar/GPT-OSS-120B-abliterated-v2-bf16
