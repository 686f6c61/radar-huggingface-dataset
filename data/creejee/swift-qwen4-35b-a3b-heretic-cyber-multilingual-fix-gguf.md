# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF es una distribucion en formato GGUF de un modelo derivado de la familia Qwen4, con arquitectura Mixture-of-Experts (MoE) y un tamano nominal de 35B parametros con 3B activos por token. Lo publica el usuario CreeJee en Hugging Face y combina multiples fine-tunes upstream: una variante "Heretic" con reduccion direccional de rechazos, dos ajustes de ciberseguridad (uno orientado a red-team y reversing, otro a blue-team, AppSec y YARA) y varios parches de fidelidad multilingue para evitar fugas de caracteres CJK.

El modelo resuelve el problema de disponer de un asistente local especializado en seguridad ofensiva y defensiva, sin censura y con soporte multilingue, empaquetado en cuantizaciones listas para llama.cpp, LM Studio, Ollama y Unsloth Desktop. Es relevante para investigadores que necesitan ejecutar analisis de vulnerabilidades, generacion de reglas de deteccion o tareas de reversing en hardware de consumo, manteniendo trazas de razonamiento concisas y una ventana de contexto declarada de hasta 1M tokens.

La ficha se basa exclusivamente en la model card y los metadatos publicados en el repositorio. El recuento de parametros no esta verificado por Hugging Face y no debe inferirse el tamano de pesos ni la VRAM a partir de el; los datos concretos de arquitectura, cuantizacion y ficheros si estan documentados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con modulos recurrentes Gated DeltaNet (linear_attn) y QSA; 150 modulos linear_attn y 40 QSA segun la model card |
| Parametros totales | 35B (nominal, no verificado por Hugging Face) |
| Parametros activos | 3B (nominal, no verificado) |
| Longitud de contexto | Hasta 1M tokens (recurrencia "zero-loop" declarada por el autor) |
| Tipos de cuantizacion | GGUF: GSQ-RCO-IQ3_XXS (3.25 bpw en expertos), UD-Q4_K_XL (Unsloth Dynamic 4-bit), PLE compartido en IQ4_NL; LoRA GGUF standalone de 227.3 MiB |
| Idiomas soportados | No disponibles de forma explicita; la model card menciona parches multilingues y anti-fuga CJK/coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards divididos en 00001-of-00002 y 00002-of-00002), mmproj-BF16.gguf para vision, LoRA GGUF |

## Arquitectura y entrenamiento

El modelo parte de ukisai/Swift-Qwen4-35B-A3B, un trunk MoE con 150 modulos recurrentes linear_attn (Gated DeltaNet) y 40 modulos QSA. Sobre esa base se aplica una fusion ortogonal denominada "Frozen-GDN Purple-Team v3": los 150 modulos linear_attn se congelan al 100% frente a las ediciones de ciberseguridad (134 intactos y 16 ssm_out con Heretic y Baguvics), mientras que las ediciones se concentran en 160 matrices no recurrentes (QSA y shared_expert) y en 44 escritores 2D BF16 de las capas L18 a L39.

Las contribuciones de cada upstream se escalan de forma diferenciada: Cyber-Frost aporta red-team y reversing con QSA a 0.35 y shared_expert a 0.25, rezraf v2 aporta blue-team, AppSec y anti-loop GRPO con escala 0.80, y los parches de Baguvics y LPFchan v3.2 actuan sobre 190 tensores de atencion y sobre output.weight en Q8_0 para evitar fugas de caracteres CJK. Los 176 tensores objetivo se recomputaron desde BF16 puro en FP32/FP64 y se cuantizaron una sola vez a Q8_0, con coseno minimo medido de 0.9999572 y media de 0.999977, sin doble cuantizacion. El autor declara un sobre de norma "zero-loop" con rel_L2 minimo de 0.091%, mediana de 0.303% y maximo de 0.721%, y una cuasi-ortogonalidad entre Cyber-Frost y rezraf v2 con coseno delta medio de 0.007137 y residuo de proteccion de subespacio de 1.63e-16 en FP64.

## Capacidades

- Generacion de texto y razonamiento conciso con trazas breves (etiquetas think), orientado a respuestas directas.
- Ciberseguridad ofensiva: red-team, reversing, bug hunting y analisis de vulnerabilidades.
- Ciberseguridad defensiva: blue-team, AppSec y generacion de reglas YARA.
- Modo purple-team, combinando perspectivas ofensiva y defensiva en el mismo modelo.
- Capacidad de vision declarada por el pipeline image-text-to-text y el fichero mmproj-BF16.gguf.
- Soporte multilingue con parches anti-fuga de caracteres CJK y coreano.
- Variante "uncensored" y "abliterated" con reduccion direccional de rechazos (Heretic v3).
- Soporte de LoRA standalone en GGUF para aplicar el ajuste Heretic-Cyber sobre otras bases.
- Compatibilidad con tool calling y agentes: no confirmado de forma explicita en la informacion disponible.
- Soporte de decodificacion especulativa MTP: la model card menciona 1207 tensores MTP en las variantes cuantizadas.

## Casos de uso

- Investigacion de vulnerabilidades en laboratorio: el modelo puede analizar fragmentos de codigo y describir vectores de ataque potenciales gracias a su ajuste red-team, siempre dentro de entornos autorizados y controlados.
- Generacion de reglas YARA y firmas de deteccion: el ajuste blue-team permite redactar reglas a partir de descripciones de malware o patrones de trafico, acelerando el trabajo del analista SOC.
- Analisis de malware y reversing asistido: con contexto de hasta 1M tokens puede procesar listados de desensamblado extensos y mantener coherencia entre secciones.
- Formacion y CTF: sirve como companero de practicas en retos de explotacion y defensa, con respuestas sin filtros de rechazo que interrumpan el flujo de trabajo.
- Auditoria de codigo AppSec: revision de parches y deteccion de patrones inseguros en bases de codigo, integrable en pipelines locales de revision.
- Despliegue local en hardware de consumo: la variante GSQ-RCO-IQ3_XXS (15.08 GiB en el primer shard) esta pensada para GPUs de 16 GB, lo que permite ejecutarla en equipos de investigacion sin infraestructura dedicada.
- Asistente multilingue para equipos internacionales: los parches anti-fuga CJK permiten conversaciones en coreano y otros idiomas sin contaminacion de caracteres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas internas de fidelidad de la fusion (cosine de pesos, rel_L2, residuos de subespacio) y no incluye MMLU, HumanEval, GSM8K ni comparaciones estandar con otros modelos.

## Requisitos de hardware

- VRAM estimada: la variante GSQ-RCO-IQ3_XXS ocupa 15.08 GiB en el primer shard y 10.73 GiB en el segundo (PLE), por lo que requiere al menos 16 GB de VRAM para el shard principal y espacio adicional para el PLE.
- La variante UD-Q4_K_XL ocupa 23.14 GiB en el primer shard, por lo que necesita GPUs de 24 GB o mas.
- GPU recomendadas: RTX 4090 (24 GB) para UD-Q4_K_XL; RTX 4080, 4070 Ti Super o A4000 (16 GB) para GSQ-RCO-IQ3_XXS; A100 y H100 para despliegues de mayor throughput o contexto completo.
- Cabe en GPU de consumo: si, en RTX 4090 y en GPUs de 16 GB con la cuantizacion IQ3_XXS.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y Unsloth Desktop, segun los tags del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix (este) | 35B totales / 3B activos (nominal) | Hasta 1M tokens | Ciberseguridad dual, uncensored, multilingue, vision | Apache 2.0 | GGUF en Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | 35B totales / 3B activos (nominal) | Hasta 1M tokens | Base generalista con razonamiento conciso | No disponible | Pesos originales |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B totales / 3B activos (nominal) | Hasta 1M tokens | Reduccion de rechazos (Heretic) | No disponible | Pesos originales |
| Blackfrost-AI/Cyber-Frost-35B | 35B totales / 3B activos (nominal) | No disponible | Red-team y reversing | No disponible | Pesos originales |
| rezraf/Qwen4-35B-A3B-Cyber | 35B totales / 3B activos (nominal) | No disponible | Blue-team, AppSec, YARA | No disponible | Pesos originales |

Las cifras de parametros y contexto de los modelos comparables proceden de la propia model card y no estan verificadas de forma independiente. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Modelo sin censura y "abliterated": puede generar contenido ofensivo o peligroso; el autor restringe su uso a investigacion de seguridad autorizada y asume el usuario toda la responsabilidad.
- Riesgo elevado de alucinacion en tareas de ciberseguridad: las reglas YARA, exploits o analisis generados deben validarse manualmente antes de cualquier uso real.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen4 cabe esperar los sesgos del modelo base, pero no hay evaluacion publicada.
- Idiomas soportados no declarados de forma explicita; la calidad fuera de ingles, chino y coreano no esta verificada.
- La licencia Apache 2.0 permite uso comercial, pero el caracter uncensored del modelo puede entrar en conflicto con politicas de proveedores cloud y con legislacion local sobre contenido dual-use.
- El recuento de parametros no esta verificado por Hugging Face; no deben inferirse requisitos de VRAM a partir del 35B nominal sin consultar los tamanos de fichero reales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- La fusion ortogonal y las metricas de fidelidad son declaraciones del autor no replicadas de forma independiente.
- El contexto de 1M tokens es una declaracion del autor basada en la recurrencia Frozen-GDN; el rendimiento real en contextos muy largos no esta medido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Modelo base principal: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante Heretic upstream: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Fine-tune Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Fine-tune Cyber de rezraf: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Repositorio previo del autor: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix v3.2: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Repositorio GSQ-RCO del autor: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF
- Repositorio UD del autor: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF
