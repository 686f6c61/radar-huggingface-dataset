# bleachht/OpenUncensored-Qwen4-35B-A3B-Uncensored-TH-Wisp-GGUF

## Resumen

OpenUncensored-Qwen4-35B-A3B-Uncensored-TH-Wisp-GGUF es una distribucion GGUF del modelo Qwen4-35B-A3B en su variante "uncensored" (sin capa de rechazo), a la que se ha aplicado un parche de pesos orientado a corregir la salida en tailandes. El modelo base es OpenUncensored/Qwen4-35B-A3B-Uncensored, derivado a su vez del Qwen4-35B-A3B original de Alibaba Qwen, y la cuantizacion de partida es la Q5_K_M publicada por bartowski. El autor de esta ficha, bleachht, aplica sobre ella la herramienta Wisp v3.3, que modifica exclusivamente el tensor `output.weight` para reducir artefactos de escritura foranea y fallos de tokenizacion BPE en tailandes.

La relevancia de esta publicacion es doble. Por un lado, demuestra un flujo de trabajo de parcheo en espacio de pesos que no requiere reentrenamiento: se entrena un detector Ridge de rango 3 sobre estados ocultos y se construye una mascara sobre los 248.320 tokens BPE del vocabulario, reescribiendo la capa de salida en Q8_0 mientras el resto de tensores se copia byte a byte. Por otro, ofrece una alternativa sobre base no censurada frente a la build tailandesa de centillex, que parte del modelo censurado.

El resultado es un unico fichero GGUF de 43,15 GB pensado para ejecutarse en llama.cpp o llama-server con contexto sugerido de 256K y offload de expertos MoE segun la VRAM disponible. La licencia es Apache-2.0, heredada del modelo base, y los idiomas declarados son tailandes, ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun tags del repo y nomenclatura A3B |
| Parametros totales | 56.376.690.560 (dato de safetensors); la nomenclatura comercial indica 35B |
| Parametros activos | 3B (indicado por el sufijo A3B en el nombre del modelo) |
| Longitud de contexto | 256K sugerido por el autor para el despliegue; no se detalla el contexto nativo de entrenamiento |
| Tipos de cuantizacion | Q5_K_M (fichero distribuido); `output.weight` reescrito en Q8_0 por el parche Wisp |
| Idiomas soportados | Tailandes (th), ingles (en), chino (zh) |
| Licencia | Apache-2.0 (pesos); herramienta Wisp bajo MIT |
| Formato de pesos | GGUF (fichero unico de 43.149.517.856 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos: el sufijo A3B del nombre indica 3B parametros activos por token sobre un total declarado de 35B, aunque el recuento real de safetensors asciende a 56.376.690.560 parametros. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF, DPO) del modelo base Qwen4-35B-A3B ni de su variante uncensored.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en el post-procesado. Wisp v3.3 es un programa de parcheo en espacio de pesos que entrena un detector Ridge de forma cerrada y rango 3 para separar estados ocultos tailandeses de los de escrituras foraneas, construye una mascara sobre los 248.320 tokens BPE que bloquea scripts externos (hanzi, vietnamita, malayo/indonesio, cirilico), penaliza subpalabras que producen fallos BPE (camelCase, palabras inglesas incrustadas a mitad de silaba) y bloquea inicios de cadena de pensamiento sin etiquetar. Despues reescribe `output.weight` en Q8_0 y copia el resto de tensores sin modificacion. El parche preserva los terminos foraneos intencionados dentro de parentesis, comillas, tablas y bloques de codigo.

## Capacidades

- Generacion de texto conversacional en tailandes, ingles y chino.
- Generacion sin capa de rechazo: el modelo base es uncensored, por lo que no aplica negativas por politica de contenido.
- Razonamiento multi-paso con cadenas de pensamiento; el parche bloquea arranques de CoT sin etiquetar tras el cierre de las etiquetas think.
- Soporte de conversaciones multi-turno con contexto largo (256K sugerido en despliegue).
- Escritura en tailandes corregida: supresion de caracteres hanzi, vietnamitas, malayos e cirilicos no intencionados, y de artefactos BPE.
- Preservacion de terminos tecnicos foraneos intencionados en contextos delimitados (parentesis, comillas, tablas, codigo).
- Compatibilidad con runtimes GGUF: llama.cpp, llama-server y LM Studio.
- No se documenta soporte explicito de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Asistencia conversacional en tailandes: el parche Wisp reduce la contaminacion por scripts foraneos y los fallos BPE, lo que hace al modelo adecuado para atencion al usuario en tailandes donde la limpieza del texto de salida es critica.
- Generacion de contenido editorial en tailandes: redaccion de articulos y resumenes con contexto largo de 256K, aprovechando la ventana extendida para procesar documentos completos.
- Traduccion y adaptacion entre tailandes, ingles y chino: el modelo cubre los tres idiomas declarados, con preservacion de terminos tecnicos foraneos en contextos delimitados.
- Procesamiento de documentos tecnicos multilingues: el parche mantiene terminos ingleses intencionados dentro de tablas y bloques de codigo, lo que resulta util en documentacion tecnica con mezcla de idiomas.
- Investigacion sobre parcheo en espacio de pesos: el repositorio documenta el flujo completo (detector Ridge, mascara de tokens, reescritura de la capa de salida) y sirve como referencia reproducible para experimentos de correccion de sesgos de script sin reentrenamiento.
- Despliegue local en llama.cpp o LM Studio: un unico fichero GGUF de 43,15 GB con offload de expertos MoE permite ejecutar el modelo en estaciones de trabajo con VRAM limitada, ajustando el numero de capas MoE en GPU.
- Entornos donde se requiere ausencia de capa de rechazo: el modelo base uncensored evita negativas por politica, lo que encaja en investigacion sobre seguridad de modelos o en aplicaciones creativas sin filtros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica evaluacion documentada es una prueba A/B sobre 10 prompts en tailandes, con salida exclusivamente en tailandes, comparando la base sin parchear con esta build:

| Metrica | Base sin parchear | Build con parche Wisp |
|---|---|---|
| Prompts con artefactos de script foraneo o fallos BPE | 9 de 10 | no aplica |
| Prompts completamente limpios (sin tokens latinos, hanzi ni otros foraneos) | no disponible | 6 de 10 |
| Prompts con terminos ingleses intencionados preservados | no disponible | 2 de 10 |
| Prompts con respuesta aun en ingles | no disponible | 1 de 10 |
| Prompts con terminos de parentesco en hanzi | no disponible | 1 de 10 |

El autor advierte explicitamente de que se trata de un parche heuristico en espacio de pesos y no de un reentrenamiento, por lo que no garantiza una salida limpia al 100 % en todos los prompts.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q5_K_M ocupa 43,15 GB; la carga completa requiere al menos esa cantidad de memoria, aunque el offload de expertos MoE permite distribuir capas entre GPU y CPU.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano del fichero, encajan GPU de 48 GB o superiores (A6000, A100 80 GB, H100) para carga completa en VRAM.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) ni de 16 GB sin offload parcial de expertos a CPU o RAM del sistema.
- Opciones de despliegue: llama.cpp, llama-server, LM Studio y cualquier runtime compatible con GGUF.
- Contexto: el autor sugiere 256K, lo que incrementa de forma notable el consumo de KV cache y exige ajustar el offload segun la memoria disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| bleachht/OpenUncensored-Qwen4-35B-A3B-Uncensored-TH-Wisp-GGUF | 56,4B totales, 3B activos | 256K sugerido | th, en, zh | Apache-2.0 | Base uncensored con parche tailandes Wisp; Q5_K_M |
| centillex/Qwen4-35B-A3B-TH-GGUF | 35B (nomenclatura) | no disponible | th (principal) | no disponible | Build tailandesa sobre base censurado, con capa de rechazo |
| bartowski/OpenUncensored_Qwen4-35B-A3B-Uncensored-GGUF | 35B (nomenclatura) | no disponible | en, zh y otros | Apache-2.0 | Cuantizacion Q5_K_M del modelo uncensored sin parche tailandes |
| Qwen/Qwen4-35B-A3B | 35B (nomenclatura) | no disponible | en, zh y otros | no disponible | Modelo original de Alibaba Qwen, con alineacion estandar |

## Limitaciones y advertencias

- El parche Wisp es heuristico y no garantiza salida limpia: en la evaluacion del autor, 4 de 10 prompts conservaron artefactos menores (terminos ingleses intencionados, una respuesta completa en ingles y terminos de parentesco en hanzi).
- El modelo base es uncensored, por lo que no aplica negativas por politica de contenido; esto traslada al despliegue la responsabilidad de filtrado y moderacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al no haber benchmarks publicados, no puede compararse su fiabilidad factual con la del modelo original.
- La calidad en idiomas distintos del tailandes, el ingles y el chino no esta documentada; el parche esta disenado especificamente para tailandes y puede afectar a otros idiomas no declarados.
- El contexto de 256K es una sugerencia de despliegue, no un dato verificado de contexto nativo de entrenamiento; ventanas tan largas elevan el consumo de memoria y pueden degradar la calidad.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base uncensored y el parche no incluyen garantias; conviene revisar las condiciones del modelo original Qwen4-35B-A3B y del repositorio bartowski.
- El fichero unico de 43,15 GB limita el despliegue en hardware de consumo y exige offload de expertos MoE, lo que reduce el throughput.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bleachht/OpenUncensored-Qwen4-35B-A3B-Uncensored-TH-Wisp-GGUF
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Cuantizacion GGUF de partida: https://huggingface.co/bartowski/OpenUncensored_Qwen4-35B-A3B-Uncensored-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Wisp (MIT): https://github.com/centillex-labs/wisp
- Build tailandesa censurada relacionada: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Informe de evaluacion A/B: eval/ab-report.txt (dentro del repositorio Hugging Face)
