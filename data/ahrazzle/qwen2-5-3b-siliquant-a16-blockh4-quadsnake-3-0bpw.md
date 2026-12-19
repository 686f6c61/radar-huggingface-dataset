# ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-3.0bpw

## Resumen

Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-3.0bpw es una version fuertemente comprimida del modelo Qwen2.5-3B de Alibaba Qwen, publicada por el autor ahrazzle (Moissanite Labs / Foundation-0) dentro de la familia de cuantizacion SiliQuant. El checkpoint reduce los pesos de aproximadamente 6 GB en BF16 a 1,84 GiB (1.979.680.423 bytes) mediante una combinacion de reticulado entero A_16, codigo corrector Extended Hamming [16,11,4], rotacion Hadamard por bloques de 4 pesos y ordenamiento serpentino QuadSnake. El objetivo nominal es 3,0 bits por peso, con un ancho de banda efectivo empaquetado de 3,9116 bpw.

El modelo conserva la arquitectura transformer decoder-only `qwen2` del base (con `tie_word_embeddings=True`) y esta pensado para evaluacion en investigacion y para inferencia cuantizada a traves de `transformers`, no para servicio en produccion. La calidad medida cae de forma apreciable respecto al BF16 original: perplejidad de 12,140713 frente a 10,970193 en WikiText-2 (81,4824% de acuerdo top-1) y 3,593180 frente a 3,111936 en CPython (86,4726% de acuerdo top-1), aunque a este bitwidth la ventaja relativa frente a Block-H2 crece hasta un -11,42% en KL.

Su relevancia actual radica en que demuestra un esquema de compresion por debajo de 2 GB con verificacion algebraica de errores (0 fallos SECDED en 173.408.256 bloques) y sin necesidad de compilar kernels CUDA personalizados, lo que facilita reproducir experimentos de cuantizacion extrema en hardware convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only `qwen2` (base Qwen/Qwen2.5-3B), con `tie_word_embeddings=True` |
| Parametros totales | 1.628.452.742 (metadatos del Hub); el base Qwen2.5-3B declara 3B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | SiliQuant `siliquant-hf-v1` (`b30_hA16_BlockH4_quad_snake_real`), grupo `g=128`, reticulado A_16, Extended Hamming [16,11,4] (`qham11`, 0,6875 bpw), cocientes empaquetados `qquot` con `k_bits` en {2, 3, 4}, escalas en bits IEEE-754 exactos; embeddings, `lm_head`, RMSNorm y sesgos en `bfloat16` |
| Idiomas soportados | Ingles (etiqueta `en` en la model card; el campo `language` del Hub figura como no disponible) |
| Licencia | Qwen Research License (heredada del modelo base, `license: other`) |
| Formato de pesos | `safetensors` con codigo personalizado (`custom_code`), libreria `transformers`; checkpoint de 1.979.680.423 bytes (1,84 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B, un transformer decoder-only de la familia `qwen2` con embeddings atados (`tie_word_embeddings=True`). No se ha reentrenado: la model card describe exclusivamente un proceso de cuantizacion post-entrenamiento sobre los pesos del base, por lo que no hay datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO en la informacion disponible.

La innovacion tecnica reside en el esquema de compresion. Cada vector de pesos cuantizado se codifica en el reticulado A_16 = 2Z^16 + C_[16,11,4]: cada 16 pesos se ajustan al reticulado y solo se almacenan 11 bits por grupo, reconstruyendose las 5 coordenadas de paridad {0, 1, 2, 4, 8} mediante el codigo Extended Hamming [16,11,4] (0,6875 bpw). Antes del redondeo, cada bloque de 4 pesos se mezcla con una transformada Hadamard (Block-H4) para repartir los pesos grandes entre las coordenadas del bloque. El ordenamiento QuadSnake asigna columnas a subbloques de forma serpentina en lugar de estrictamente de izquierda a derecha, de modo que columnas adyacentes de gran magnitud alternan entre subbloques. La asignacion de bits es compacta: 248 capas usan `k_bits=3` y 4 capas usan `k_bits=2`, con `g=128`. Las escalas de bloque y de columna se almacenan como patrones de bits IEEE-754 sin procesar (`scales_fp16_bits`, `colscale_fp32_bits`) para evitar truncamientos silenciosos de mantisa al convertir a BF16. Los desbordamientos se guardan en tuplas CSR dispersas (`qov_rowptr`, `qov_col`, `qov_val`). La calibracion se realizo con 6.144 tokens de validacion de WikiText-2. El checkpoint incluye kernels PTX y AVX-512 de referencia, pero no requiere compilacion CUDA personalizada.

## Capacidades

- Generacion de texto en ingles mediante la interfaz estandar de `transformers` (`from_pretrained`).
- Conversacion multi-turno (etiqueta `conversational` en el Hub).
- Razonamiento y generacion de codigo en su vertiente base, aunque con mayor divergencia que a 4,5 bpw.
- Ejecucion en CPU o CUDA sin compilacion de kernels personalizados.
- Verificacion algebraica de integridad de los pesos mediante sindromes del codigo Extended Hamming.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Evaluacion de investigacion en cuantizacion extrema: el checkpoint permite medir el impacto de 3,0 bpw efectivos sobre un modelo de 3B con perplejidad y acuerdo top-1 ya publicados (WikiText-2 y CPython), sirviendo como linea base reproducible frente a otros esquemas como Block-H2 o el ordenamiento global.
- Despliegue en entornos con memoria muy limitada: al ocupar 1,84 GiB, el modelo cabe en equipos de consumo con 4 GB de VRAM o incluso en CPU con RAM modesta, lo que permite prototipar pipelines de generacion de texto donde no es viable cargar los aproximadamente 6 GB del BF16.
- Generacion de texto en ingles para tareas de baja exigencia sintactica: resumenes cortos, clasificacion de texto o completado de plantillas, donde el 81,4824% de acuerdo top-1 respecto a BF16 puede ser suficiente y el ahorro de memoria es el criterio dominante.
- Asistencia de codigo en entornos de desarrollo locales: con una perplejidad de 3,593180 en CPython y 86,4726% de acuerdo top-1, puede usarse para autocompletado o generacion de fragmentos de codigo en estaciones de trabajo sin GPU dedicada, aceptando mayor tasa de errores que el modelo original.
- Validacion de formatos de cuantizacion: los campos `qham11`, `qquot`, `qov_rowptr`, `scales_fp16_bits` y `colscale_fp32_bits` permiten probar herramientas de empaquetado, desempaquetado y verificacion SECDED del repositorio Moissanite-Labs/siliquant sobre un modelo real de 252 capas.
- Experimentos de destilacion o fine-tuning ligero: al ser un checkpoint de `transformers` con pesos `safetensors` y codigo personalizado, puede cargarse como punto de partida en estudios sobre recuperacion de calidad tras cuantizacion agresiva, siempre respetando la licencia de investigacion del base.

## Benchmarks y rendimiento

| Metrica | SiliQuant 3,0 bpw (3,9116 bpw efectivo) | Qwen2.5-3B BF16 | Diferencia |
|---|---|---|---|
| WikiText-2 PPL | 12,140713 | 10,970193 | +1,170520 |
| WikiText-2 acuerdo top-1 | 81,4824% | 100% (referencia) | -18,5176 pp |
| CPython PPL | 3,593180 | 3,111936 | +0,481244 |
| CPython acuerdo top-1 | 86,4726% | 100% (referencia) | -13,5274 pp |
| WikiText-2 KL vs Block-H2 a 3,0 bpw | 0,168874 | 0,190650 (Block-H2) | -11,42% |
| WikiText-2 KL vs ordenamiento global a 3,0 bpw | 0,168874 | 0,197239 (global sort) | -14,38% |
| Errores de sindrome SECDED | 0 en 173.408.256 bloques | No aplica | No aplica |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para los pesos (1,84 GiB) mas la memoria de activaciones y cache KV, que no se cuantifica y depende de la longitud de contexto; con contexto corto el total deberia situarse en torno a 3-4 GB.
- GPU recomendadas: cualquier GPU CUDA con al menos 4 GB de VRAM para contexto corto; en el extremo alto, A100, H100 o RTX 4090 sobran en capacidad y solo aportarian mayor velocidad de calculo.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3050 4 GB, RTX 3060 6 GB, RTX 4060 8 GB o superiores, y tambien en CPU.
- Opciones de despliegue: `transformers` con `from_pretrained` y `custom_code` (metodo documentado por el autor). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; al ser un formato propietario `siliquant-hf-v1` con kernels PTX y AVX-512 de referencia, la ruta soportada es la libreria `transformers`.
- Latencia y throughput estimados: no disponibles. Los kernels PTX y AVX-512 incluidos son implementaciones de referencia, no optimizadas para produccion, por lo que el rendimiento real sera inferior al de un BF16 servido con kernels maduros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-3.0bpw | 1.628.452.742 (metadatos Hub) | No disponible | WikiText-2 PPL 12,140713; CPython PPL 3,593180 | Qwen Research License | Hugging Face, 688 descargas |
| Qwen/Qwen2.5-3B (BF16, base) | 3B | No disponible en la informacion | WikiText-2 PPL 10,970193; CPython PPL 3,111936 | Qwen Research License | Hugging Face (modelo base oficial) |
| Variante Block-H2 a 3,0 bpw del mismo autor | No disponible | No disponible | WikiText-2 KL 0,190650 (peor que este modelo en un 11,42%) | Qwen Research License (heredada) | Coleccion SiliQuant en Hugging Face |
| Variante con ordenamiento global a 3,0 bpw del mismo autor | No disponible | No disponible | WikiText-2 KL 0,197239 (peor que este modelo en un 14,38%) | Qwen Research License (heredada) | Coleccion SiliQuant en Hugging Face |

No se dispone de datos de comparativas frente a otras familias de modelos cuantizados (por ejemplo, variantes GGUF de Qwen2.5-3B) en la informacion proporcionada.

## Limitaciones y advertencias

- La propia model card advierte de que el modelo es para evaluacion en investigacion y no para servicio en produccion.
- Es el extremo agresivo de la familia: el razonamiento de largo alcance y la preservacion exacta de sintaxis divergen mas que en la variante de 4,5 bpw.
- Perdida de calidad medible: 81,4824% de acuerdo top-1 en WikiText-2 y 86,4726% en CPython respecto a BF16, con incrementos de perplejidad de 1,170520 y 0,481244 respectivamente.
- Riesgo de alucinacion incrementado por la cuantizacion a 3,9116 bpw efectivos; no se han publicado evaluaciones de veracidad.
- Idioma: la model card solo declara ingles; el campo de idiomas del Hub figura como no disponible, por lo que no hay garantia de comportamiento multilingue.
- Longitud de contexto no documentada en la informacion disponible; la cache KV no se cuantiza, por lo que el ahorro de memoria solo afecta a los pesos.
- Restriccion de licencia: Qwen Research License heredada del base, con condiciones de uso comercial restringidas; debe revisarse el texto completo antes de cualquier uso productivo.
- Dependencia de codigo personalizado (`custom_code`) y de un formato propietario `siliquant-hf-v1`; los kernels PTX y AVX-512 incluidos son de referencia, no optimizados.
- No hay soporte documentado en motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita su integracion en infraestructura existente.
- El checkpoint tiene 0 likes y 688 descargas, por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-3.0bpw
- Coleccion SiliQuant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub del formato: https://github.com/Moissanite-Labs/siliquant
- Modelo base Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
