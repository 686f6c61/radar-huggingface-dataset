# ahrazzle/Qwen2.5-1.5B-Siliquant-A16-BlockH4-QuadLPT-SharedNorm-4.5bpw

## Resumen

Qwen2.5-1.5B-Siliquant-A16-BlockH4-QuadLPT-SharedNorm-4.5bpw es un checkpoint cuantizado del modelo Qwen2.5-1.5B de Alibaba, publicado por el usuario ahrazzle bajo el sello Moissanite Labs. No es un modelo entrenado desde cero, sino una copia comprimida del modelo base que reduce el peso de los 196 niveles lineales a una media efectiva de 5,2055 bits por peso (bpw) frente a los 16 bits de BF16, con un factor de compresion de 3,07x sobre los pesos cuantizados y 2,34x sobre el total del checkpoint (1,23 GiB, 1.319.757.780 bytes).

La tecnica de cuantizacion combina una red de celosia entera A_16 con codificacion de correccion de errores Extended Hamming [16, 11, 4], rotacion Block-H4 mediante transformada de Hadamard sobre bloques de 4 pesos, y una topologia de permutacion compartida (QuadLPT SharedNorm) en la que Q/K/V comparten una permutacion de activaciones y Gate/Up comparten otra. El objetivo es ofrecer una alternativa de inferencia en transformers con fidelidad cercana al modelo original: perplexity de 12,782489 en WikiText-2 frente a 12,617995 en BF16, con un 91,88% de acuerdo top-1.

Su relevancia es fundamentalmente metodologica: demuestra que es posible almacenar pesos en una red de celosia con codigos de correccion de errores y escalas exactas en IEEE-754 sin perdida apreciable de calidad, y publica las herramientas de empaquetado y verificacion en un repositorio propio. El autor lo declara explicitamente como modelo para evaluacion en investigacion y para inferencia cuantizada via transformers, no para servir en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (`qwen2`, `tie_word_embeddings=True`), 196 capas lineales cuantizadas |
| Parametros totales | 1.051.659.612 (metadatos del Hub); 1.310.195.712 pesos cuantizados en las 196 capas lineales |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B, no se indica en la ficha) |
| Tipos de cuantizacion | A_16 Extended Hamming [16,11,4] lattice, Block-H4, QuadLPT SharedNorm, objetivo 4,5 bpw (5,2055 bpw efectivos), group size g=128, qham11 (0,6875 bpw), qquot con k_bits en {2,3,4}, escalas en IEEE-754 exacto |
| Idiomas soportados | Ingles (`en` en la model card); no se declaran otros |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen2.5-1.5B) |
| Formato de pesos | safetensors con codigo personalizado (`custom_code`), libreria transformers |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen2.5-1.5B, un transformer denso de tipo `qwen2` con embeddings atados (`tie_word_embeddings=True`). Sobre esa base se aplica una receta de cuantizacion denominada `A16-HF-v1` (`hA16_BlockH4_quad_lpt_sharednorm`, group size 128, objetivo 4,5 bpw) que afecta a 196 capas lineales y deja sin tocar en `bfloat16` los embeddings, `lm_head`, los pesos de RMSNorm y los sesgos.

Cada vector de pesos cuantizado se codifica algebraicamente en la red A_16 = 2Z^16 + C_[16,11,4]. De cada grupo de 16 pesos se almacenan 11 bits de informacion sistematica mediante el codigo Extended Hamming [16, 11, 4] (`qham11`, 0,6875 bpw), que reconstruye las 5 coordenadas de paridad {0, 1, 2, 4, 8}. Los cocientes se empaquetan con el minimo de bytes por capa (`qquot`, k_bits en {2,3,4}) y los desbordamientos se guardan en tuplas CSR dispersas (`qov_rowptr`, `qov_col`, `qov_val`). Las escalas de bloque y de columna se almacenan como patrones de bits enteros IEEE-754 (`scales_fp16_bits`, `colscale_fp32_bits`) para evitar truncamientos silenciosos de mantisa al convertir a BF16.

Las innovaciones destacadas por el autor son tres. Primero, la rotacion Block-H4: cada grupo de 4 pesos se mezcla con una pequena transformada de Hadamard antes del redondeo, de modo que un peso grande se reparte entre el bloque en lugar de concentrarse en una coordenada. Segundo, el balanceo de columnas QuadLPT, que reordena las columnas para que las mas pesadas caigan en subbloques distintos. Tercero, la topologia de permutacion compartida: Q, K y V comparten una permutacion de activaciones, Gate y Up comparten otra, `o_proj` queda sin permutar y `down_proj` conserva su propio balanceo LPT, lo que reduce las operaciones de reordenacion en tiempo de ejecucion. La calibracion se realizo con 6.144 tokens disjuntos de validacion de WikiText-2. No se indica si hubo entrenamiento adicional, RLHF o DPO; se trata de un proceso de cuantizacion post-entrenamiento.

## Capacidades

- Generacion de texto en ingles, heredada integramente de Qwen2.5-1.5B.
- Razonamiento basico y respuesta conversacional multi-turno, segun la etiqueta `conversational` del Hub.
- Generacion de codigo: el autor reporta calidad medida sobre CPython (PPL 3,785311 frente a 3,739529 en BF16, 94,5939% de acuerdo top-1).
- Capacidades matematicas y de instrucciones generales: no se documentan de forma especifica en la informacion disponible, mas alla de lo que aporta el modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card; no se declaran otros idiomas.
- Capacidades especiales: no se declara modo de pensamiento, vision ni audio. El modelo no anade habilidades mas alla del modelo base, tal como indica el autor.
- Inferencia en CPU o CUDA mediante `from_pretrained` estandar, sin compilacion de CUDA personalizada; los kernels PTX y AVX-512 incluidos son implementaciones de referencia.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion en investigacion: el checkpoint sirve como banco de pruebas reproducible para comparar redes de celosia con codigos de correccion de errores frente a cuantizacion escalar o de grupo, gracias a las metricas publicadas de PPL, KL y acuerdo top-1.
- Inferencia en equipos sin GPU dedicada: al ocupar 1,23 GiB y ejecutarse en CPU con `from_pretrained`, permite desplegar un modelo de 1,5B en portatiles o servidores modestos para pruebas de concepto.
- Generacion de codigo asistida en entornos locales: con PPL de 3,785 en CPython y 94,59% de acuerdo top-1, es adecuado para autocompletado y generacion de fragmentos de codigo en herramientas de desarrollo sin conexion.
- Prototipado de asistentes conversacionales en ingles: la etiqueta `conversational` y la fidelidad del 91,88% top-1 permiten validar flujos de dialogo antes de pasar a un modelo mayor.
- Validacion de contenedores de pesos: las herramientas del repositorio Moissanite-Labs/quant permiten verificar la integridad del empaquetado (0 errores de sindrome en 81.887.232 bloques A_16) y auditar escalas IEEE-754.
- Docencia y formacion tecnica: el formato documentado (qham11, qquot, CSR de desbordamientos, Block-H4) es un caso practico para explicar codigos de correccion de errores aplicados a compresion de modelos.
- Benchmarking de kernels de referencia: los kernels PTX y AVX-512 incluidos permiten medir el coste de las permutaciones compartidas y de la reconstruccion de paridad frente a implementaciones alternativas.

## Benchmarks y rendimiento

| Metrica | Este checkpoint | Qwen2.5-1.5B BF16 | Diferencia |
|---|---|---|---|
| WikiText-2 perplexity | 12,782489 | 12,617995 | +1,30% |
| WikiText-2 KL | 0,022953 | 0 (referencia) | No aplica |
| WikiText-2 acuerdo top-1 | 91,8787% | 100% (referencia) | -8,12 puntos |
| CPython perplexity | 3,785311 | 3,739529 | +1,22% |
| CPython KL | 0,014898 | 0 (referencia) | No aplica |
| CPython acuerdo top-1 | 94,5939% | 100% (referencia) | -5,41 puntos |
| Errores de sindrome | 0 en 81.887.232 bloques | No aplica | No aplica |

El autor indica ademas una mejora de -1,41% en PPL frente a Block-H2 y de -14,31% frente a ordenacion global. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB para los pesos en el formato cuantizado, mas la memoria de activaciones y de contexto, que depende de la longitud de secuencia y del batch; no se proporciona una cifra cerrada.
- GPU recomendadas: no se especifican modelos concretos en la documentacion; el modelo funciona en CUDA con `from_pretrained` sin compilacion personalizada.
- Cabe en GPU de consumo: si, por el tamano del checkpoint (1,23 GiB) es compatible con tarjetas de 4 GB o superiores, aunque no se detalla una lista de modelos validados.
- Opciones de despliegue: Hugging Face transformers con `from_pretrained` y codigo personalizado (`custom_code`), en CPU o CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el autor descarta explicitamente el uso en serving de produccion.
- Latencia y throughput: no disponibles en la informacion proporcionada. Los kernels PTX y AVX-512 incluidos son implementaciones de referencia, no optimizadas para produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Siliquant-A16-BlockH4-QuadLPT-SharedNorm-4.5bpw | 1,05B totales (1,31B pesos cuantizados) | No disponible | safetensors, 5,2055 bpw efectivos | Apache 2.0 | Cuantizacion con red A_16 y Extended Hamming; PPL WikiText-2 12,782489 |
| Qwen/Qwen2.5-1.5B (BF16) | 1,5B | No disponible en esta ficha | safetensors BF16 | Apache 2.0 | Modelo base sin cuantizar; PPL WikiText-2 12,617995 |
| Variante Block-H2 del mismo autor | No disponible | No disponible | safetensors | Apache 2.0 | Referencia interna: el checkpoint actual mejora su PPL un 1,41% |
| Ordenacion global del mismo autor | No disponible | No disponible | safetensors | Apache 2.0 | Referencia interna: el checkpoint actual mejora su PPL un 14,31% |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo es para evaluacion en investigacion y para inferencia cuantizada con transformers, no para serving en produccion.
- No anade capacidades mas alla de Qwen2.5-1.5B; cualquier limitacion del modelo base se hereda.
- El idioma declarado es unicamente ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion: no se documenta de forma especifica, pero es inherente a un modelo de 1,5B y a la perdida de fidelidad de la cuantizacion (91,88% de acuerdo top-1 en WikiText-2).
- La cuantizacion introduce una degradacion medible: +1,30% de perplexity en WikiText-2 y +1,22% en CPython respecto a BF16.
- Requiere `custom_code` y confianza remota en transformers; los kernels PTX y AVX-512 son implementaciones de referencia, no optimizadas.
- Las escalas se guardan como bits IEEE-754 exactos, pero cualquier conversion posterior a BF16 puede truncar la mantisa si no se respeta el formato.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero debe conservarse el aviso de licencia de Qwen.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan evaluar el rendimiento fuera de las metricas de perplexity y acuerdo top-1.
- El checkpoint tiene 0 likes y 753 descargas en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-1.5B-Siliquant-A16-BlockH4-QuadLPT-SharedNorm-4.5bpw
- Variante enlazada por el autor: https://huggingface.co/ahrazzle/Qwen2.5-1.5B-A16-BlockH4-QuadLPT-SharedNorm-4.5bpw-mlabs
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio de cuantizacion: https://github.com/Moissanite-Labs/quant
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
