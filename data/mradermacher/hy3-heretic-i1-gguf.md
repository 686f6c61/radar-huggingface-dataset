# mradermacher/Hy3-heretic-i1-GGUF

## Resumen

Hy3-heretic-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo Hy3-heretic, una variante "abliterated" (decensored) del modelo Hy3 de Tencent Hunyuan, publicada por el usuario RadicalNotionAI y cuantizada por mradermacher. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 295.033.543.488 parametros totales, orientado a generacion de texto conversacional y con la censura/aliniacion eliminada mediante tecnicas de abliteration. Esta ficha describe la version cuantizada en formato GGUF, pensada para inferencia local eficiente.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo mediante cuantizaciones agresivas (desde IQ1_S de 59,4 GB hasta Q5_K_M y superiores), algo imposible con los pesos originales en safetensors. El repositorio incluye cuantizaciones ponderadas con imatrix, lo que mejora la calidad respecto a cuantizaciones estaticas equivalentes, y ofrece una tabla de variantes ordenadas por tamano con notas sobre calidad relativa.

La licencia declarada es Apache 2.0 y el unico idioma soportado oficialmente es el ingles. El modelo esta etiquetado como "uncensored", "decensored" y "abliterated", lo que implica que se han eliminado total o parcialmente los mecanismos de rechazo y alineacion de seguridad del modelo original, con las implicaciones eticas y legales que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), familia Hunyuan/Hy3 |
| Parametros totales | 295.033.543.488 (295 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q4_0, Q4_1, Q5_K_S, Q5_K_M, Q6_K (imatrix y estaticas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Hy3-heretic deriva de la familia Hunyuan de Tencent, segun indican las etiquetas "hunyuan" y "hy3". Se trata de una arquitectura transformer con mezcla de expertos (MoE), con 295 mil millones de parametros totales. La variante "heretic" ha sido sometida a un proceso de abliteration, una tecnica que identifica y suprime las direcciones en el espacio de activaciones responsables de los comportamientos de rechazo, dando como resultado un modelo "decensored" que responde a peticiones que el modelo original rechazaria.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada. Las cuantizaciones de mradermacher emplean imatrix (importance matrix) para las variantes i1, lo que permite preservar mejor la calidad en bits bajos que las cuantizaciones estaticas convencionales del mismo tamano.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento y respuesta a instrucciones sin los filtros de seguridad del modelo original (abliterated).
- Capacidad de mezcla de expertos que activa solo un subconjunto de parametros por token, reduciendo el coste computacional frente a un modelo denso del mismo tamano.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la model card.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin los mecanismos de rechazo, comparandolo con el modelo original para analizar que informacion se suprime y como.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo adulto donde los filtros del modelo original interferirian, siempre que se cumplan los requisitos legales y eticos del usuario.
- Inferencia local en hardware de consumo: las cuantizaciones IQ2 e IQ3 (77-129 GB) permiten ejecutar un MoE de 295 mil millones de parametros en estaciones de trabajo con suficiente RAM o VRAM, algo inviable con los pesos en safetensors.
- Experimentacion con cuantizacion: el repositorio incluye el archivo imatrix (0,7 GB) y multitud de variantes, lo que lo convierte en un banco de pruebas para comparar calidad entre IQ1, IQ2, IQ3 y Q4 en un modelo grande.
- Despliegue en pipelines de generacion de texto por lotes: mediante llama.cpp u Ollama, con la variante Q4_K_M como equilibrio entre calidad y recursos.
- Estudio de la degradacion por cuantizacion extrema: las variantes IQ1_S e IQ1_M (59-66 GB) permiten analizar el suelo de calidad de un MoE de este tamano en bits muy bajos.
- Fine-tuning o destilacion sobre respuestas: uso del modelo como generador de datos sinteticos en dominios donde el modelo original rechazaria generar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: IQ1_S ~59,4 GB; IQ1_M ~66,1 GB; IQ2_XXS ~77,2 GB; IQ2_XS ~86,2 GB; IQ2_S ~87,2 GB; IQ2_M ~96,1 GB; Q2_K_S ~100 GB; Q2_K ~107,5 GB; IQ3_XXS ~113,4 GB; IQ3_XS ~120,4 GB; Q3_K_S e IQ3_S ~127,3 GB; IQ3_M ~129,2 GB; Q3_K_M ~141,1 GB; Q3_K_L ~152,8 GB. Las variantes superiores (Q4, Q5, Q6) no aparecen completas en la informacion proporcionada.
- GPU recomendadas: para las variantes de menor tamano, configuraciones multi-GPU con 2x RTX 4090 (48 GB) no bastan; se requiere al menos 2x A100 80 GB o 4x RTX 4090 para IQ1_S. Para IQ3 y superiores, 2x H100 80 GB o 4x A100 80 GB.
- No cabe en una unica GPU de consumo. Las variantes IQ1 podrian ejecutarse con CPU + RAM del sistema (64-96 GB) mediante llama.cpp con offload parcial.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este modelo sin conversion.
- Latencia y throughput: no disponibles. Al ser MoE, el throughput depende del numero de parametros activos, dato no proporcionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hy3-heretic-i1-GGUF (este) | 295 mil millones (MoE) | no disponible | apache-2.0 | GGUF | Abliterated, solo ingles |
| Hy3-heretic (base) | 295 mil millones (MoE) | no disponible | apache-2.0 | safetensors | Pesos originales, requiere ~590 GB en fp16 |
| Hy3-heretic-GGUF (estaticas) | 295 mil millones (MoE) | no disponible | apache-2.0 | GGUF | Cuantizaciones sin imatrix, menor calidad a igual tamano |

No se dispone de datos de benchmarks para comparar el rendimiento real frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido toxico, ilegal o danino sin filtros. El uso en produccion requiere moderacion externa.
- Solo soporta ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo elevado de alucinacion, especialmente en las cuantizaciones IQ1 e IQ2, que degradan la calidad de forma notable (la propia model card califica IQ1_S como "for the desperate").
- La licencia Apache 2.0 se hereda del modelo base, pero el proceso de abliteration puede entrar en conflicto con las condiciones de uso del modelo original de Tencent Hunyuan; conviene verificar los terminos del modelo base.
- El repositorio ocupa 3,1 TB, lo que exige planificacion de almacenamiento y descarga por partes en las variantes de mayor tamano.
- No hay informacion sobre la longitud de contexto, los parametros activos ni el rendimiento, lo que dificulta el dimensionamiento en produccion.
- El modelo tiene solo 345 descargas y 1 like, por lo que carece de validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Hy3-heretic-i1-GGUF
- Modelo base: https://huggingface.co/RadicalNotionAI/Hy3-heretic
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Hy3-heretic-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Hy3-heretic-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
