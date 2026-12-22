# iamrahulinc/Qwen3.5-4B-Mobile-GGUF

## Resumen

Qwen3.5-4B-Mobile-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo base Qwen/Qwen3.5-4B, publicadas por el usuario iamrahulinc y optimizadas para la velocidad de decodificacion en telefonos con CPU Arm, en concreto dispositivos Snapdragon 8 Elite y 8 Elite Gen 5. El objetivo no es solo reducir el tamano de los pesos, sino mantener intacta la cabeza de prediccion multi-token (MTP) de Qwen para que llama.cpp pueda aplicar decodificacion autoespeculativa (`--spec-type draft-mtp`), lo que segun el autor ofrece entre 1,6 y 2,2 veces mas velocidad de generacion con salida identica y sin necesidad de un modelo borrador separado.

El modelo base tiene 4.326.350.848 parametros y un vocabulario de 248K tokens, lo que convierte la matriz de embeddings/LM head (atada, de unos 636M parametros) en aproximadamente el 16% de todos los pesos y en el principal cuello de botella de ancho de banda en movil. La ficha publica tres cuantizaciones de 4 bits (2,3-2,7 GB) y cinco variantes de baja precision experimentales (1,54-2,02 GB), todas con matriz de importancia generada con `calibration_datav3` de bartowski e incluyendo las capas MTP. Es relevante ahora porque demuestra que es posible ejecutar un modelo de 4B con contexto de 8192 tokens en telefonos de gama alta con perdidas de perplejidad inferiores al 1% respecto a bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con rutas de estado Gated-DeltaNet y cabeza MTP (multi-token prediction); detalles completos del base no disponibles |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens en el ejemplo de ejecucion publicado; contexto maximo del base no disponible |
| Tipos de cuantizacion | Q4_0, Q4_K_M, Q6_K, Q8_0, IQ3_XXS, Q2_K, IQ2_M, IQ1_M (experimental); Q1_0 probado y no publicado |
| Idiomas soportados | Ingles (segun metadatos del Hub y model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 17,4 GB |
| Tamano de archivos | 2,7 GB (B-mobile-mix), 2,7 GB (C-q4_k_m-ref), 2,3 GB (A-q4_0-speed), 1,54-2,02 GB (low-bit) |
| Matriz de importancia | Si, `calibration_datav3` de bartowski con `llama-imatrix --nextn` |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura transformer que incorpora rutas de estado Gated-DeltaNet, segun se deduce de las capas que el autor cuantiza a Q8_0 en la variante B ("Gated-DeltaNet state paths"). Tambien dispone de una cabeza de prediccion multi-token (MTP) que permite generar varios tokens por pasada sobre los pesos, y de una matriz de embeddings/LM head atada de 636M parametros con vocabulario de 248K tokens. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

El trabajo de este repositorio es exclusivamente de cuantizacion post-entrenamiento. La variante recomendada (`B-mobile-mix`) usa cuerpo Q4_0, Q8_0 en las rutas de estado Gated-DeltaNet, en la salida de atencion y en la cabeza MTP, y Q6_K en la LM head atada; logra una perplejidad de 9,467 en Wikitext-2 frente a 9,384 del bf16 (+0,9%). La variante C es un Q4_K_M estandar con imatrix (PPL 9,511, +1,4%) y la A es todo Q4_0 incluyendo la LM head (PPL 9,704, +3,4%). Todas las cuantizaciones conservan la cabeza MTP para habilitar la decodificacion especulativa con `--spec-type draft-mtp --spec-draft-n-max 3`. El autor justifica las elecciones por el limite de ancho de banda de memoria en telefonos: Q4_0, Q4_K, Q6_K y Q8_0 se reempaquetan en llama.cpp a layouts compatibles con i8mm/dotprod en tiempo de carga.

## Capacidades

- Generacion de texto conversacional en ingles (tag `conversational` en los metadatos).
- Decodificacion autoespeculativa mediante la cabeza MTP integrada, con `--spec-type draft-mtp` en llama.cpp.
- Ejecucion en CPU Arm de telefonos Android de gama alta (Snapdragon 8 Elite / 8 Elite Gen 5).
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags del Hub).
- Soporte de plantilla de chat mediante `--jinja` en llama-server.
- Modo de razonamiento desactivable con `--reasoning off` en el ejemplo de ejecucion.
- Capacidades de codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Asistente conversacional offline en Android: el modelo cabe en 2,3-2,7 GB de almacenamiento y puede ejecutarse con llama.cpp en CPU Arm, por lo que es adecuado para aplicaciones tipo "Airplane Mode AI" que funcionan sin conexion en telefonos Snapdragon 8 Elite.
- Generacion de texto en movilidad con contexto de 8192 tokens: la ventana configurada en el ejemplo de ejecucion permite mantener conversaciones multi-turno o procesar documentos cortos en el dispositivo sin enviar datos a la nube.
- Prototipado de decodificacion especulativa en llama.cpp: al conservar la cabeza MTP, el repositorio sirve como banco de pruebas para medir el efecto de `--spec-type draft-mtp` con distintos valores de `--spec-draft-n-max` sobre un modelo de 4B.
- Evaluacion de compromisos precision-velocidad en cuantizacion: las cinco variantes low-bit con perplejidad publicada (10,58 a 26,68) permiten estudiar la curva de degradacion de un modelo de 4B al bajar de 4 a 1 bit en Wikitext-2.
- Aplicaciones con requisitos de privacidad: al ejecutarse localmente en el telefono, es adecuado para asistentes que procesan texto sensible sin salida a red, siempre que el ingles sea suficiente.
- Integracion en pipelines de servidor ligero: mediante `llama-server` con `-fa on` y cache KV cuantizada (`-ctk q8_0 -ctv q8_0`) puede desplegarse en entornos con poca memoria, aunque el ajuste principal del autor es movil.

## Benchmarks y rendimiento

Perplejidad en Wikitext-2 (64 chunks x 512 tokens), segun la model card:

| Archivo | Tamano | PPL Wikitext-2 | Delta vs. bf16 |
|---|---|---|---|
| bf16 (referencia) | no disponible | 9,384 | - |
| `qwen3.5-4b-B-mobile-mix.gguf` | 2,7 GB | 9,467 | +0,9% |
| `qwen3.5-4b-C-q4_k_m-ref.gguf` | 2,7 GB | 9,511 | +1,4% |
| `qwen3.5-4b-A-q4_0-speed.gguf` | 2,3 GB | 9,704 | +3,4% |
| `low-bit/qwen3.5-4b-3bit-iq3_xxs.gguf` | 2,00 GB | 10,58 | +13% |
| `low-bit/qwen3.5-4b-2bit-mobile.gguf` | 1,94 GB | 11,14 | +19% |
| `low-bit/qwen3.5-4b-2bit-q2_k.gguf` | 2,02 GB | 11,24 | +20% |
| `low-bit/qwen3.5-4b-2bit-iq2_m.gguf` | 1,84 GB | 11,57 | +23% |
| `low-bit/qwen3.5-4b-1bit-iq1_m-experimental.gguf` | 1,54 GB | 26,68 | +184% |

Throughput medido por el autor en emulador Android ARM64 (6 hilos, sin decodificacion especulativa): el archivo 2-bit mobile escribio 42,5 tok/s frente a 47,4 tok/s del 4-bit `B-mobile-mix`, y leyo prompts a 69 tok/s frente a 174 tok/s. La mejora de 1,6-2,2x con decodificacion especulativa MTP se cita en la model card, pero no se publican velocidades en telefonos reales. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 2,3-2,7 GB para las variantes de 4 bits; 1,54-2,02 GB para las variantes low-bit. A esto hay que sumar la cache KV, configurable en el ejemplo con `-ctk q8_0 -ctv q8_0` para 8192 tokens.
- GPU recomendadas: no disponibles; el ajuste esta orientado a CPU Arm de telefonos Snapdragon 8 Elite / 8 Elite Gen 5.
- Cabe en GPU de consumo: no se indica; el foco es movil, no escritorio.
- Opciones de despliegue: llama.cpp / llama-server (comando de ejemplo publicado), Ollama u otros frontends compatibles con GGUF no se mencionan explicitamente.
- Latencia y throughput: 47,4 tok/s de escritura y 174 tok/s de lectura de prompt en emulador ARM64 con 6 hilos para `B-mobile-mix`; 42,5 y 69 tok/s para el 2-bit mobile. En telefono real no medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-Mobile-GGUF (este) | 4,33B | 8192 en ejemplo; max. no disponible | GGUF | Apache-2.0 | Cuantizaciones moviles con cabeza MTP para decodificacion especulativa |
| Qwen/Qwen3.5-4B | 4,33B | no disponible | safetensors (base) | Apache-2.0 | Modelo base sin cuantizar; referencia bf16 con PPL 9,384 |
| Otras cuantizaciones GGUF de Qwen3.5-4B (p. ej. bartowski) | 4,33B | no disponible | GGUF | Apache-2.0 | No se dispone de datos de perplejidad ni de si conservan la cabeza MTP |

No se dispone de informacion sobre modelos comparables de otros desarrolladores en la misma categoria movil con decodificacion especulativa MTP.

## Limitaciones y advertencias

- Solo ingles declarado; no hay soporte multilingue documentado.
- Las variantes low-bit tienen degradacion notable: IQ3_XXS +13%, 2-bit +19-23% y IQ1_M +184% de perplejidad, con aviso explicito de "research only" para la de 1 bit. El Q1_0 puro se probo con PPL 651.903 y no se publico.
- Las variantes 2-bit no son una mejora de velocidad: en emulador escriben mas lento que el 4-bit y leen prompts mucho mas despacio (69 vs 174 tok/s). El comportamiento en telefono real no se ha medido.
- No hay mediciones de velocidad en dispositivos reales; las cifras de 1,6-2,2x con MTP son declaraciones del autor sin tabla de resultados por telefono.
- Riesgo de alucinacion no evaluado en la informacion disponible; no hay benchmarks de tareas que permitan estimarlo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y las cuantizaciones no incluyen garantias; el autor no documenta sesgos conocidos.
- El contexto maximo real del modelo base no esta documentado en esta ficha; el 8192 corresponde al ejemplo de ejecucion.
- El repositorio ocupa 17,4 GB por incluir todas las variantes; conviene descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/iamrahulinc/Qwen3.5-4B-Mobile-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Aplicacion Android que integra estas cuantizaciones: https://github.com/dantecomedia/airplane-mode-ai
- Checksums de las variantes low-bit: `low-bit/SHA256SUMS` dentro del repositorio
