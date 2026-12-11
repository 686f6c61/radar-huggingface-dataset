# esatapedico/Qwen3.8-27B-NVFP4-MTP-SSMFIX-GGUF

## Resumen

Qwen3.8-27B-NVFP4-MTP-SSMFIX-GGUF es un paquete experimental de ocho ficheros GGUF en formato NVFP4 derivados de Qwen3.8-27B, un modelo nativo multimodal (VLM) con cabeza especulativa MTP (multi-token prediction) integrada y una ventana de contexto nativa de 262.144 tokens. Lo publica el usuario de Hugging Face esatapedico, partiendo del checkpoint BF16 de redashes y, en ultima instancia, del modelo base unsloth/Qwen3.8-27B-NVFP4. La particularidad del repositorio es que aplica sobre los pesos una modificacion conocida en la comunidad como "SSMFIX": multiplicar por factores de escala (alfa) ocho kernels conv1d de capas SSM tardias.

El problema que aborda es un diagnostico comunitario segun el cual ciertas capas SSM del modelo presentan desviaciones tipicas infladas en sus convoluciones, lo que se asocia a bucles de repeticion y truncamientos en contextos muy largos (por encima de los 75.000 tokens). La idea no es original del autor de este repositorio: procede del analisis "Sig-ScaleSync" de LuffyTheFox, de la receta v2 de redashes y de la implementacion independiente qwen-ssm-repair de FGDumitru. El repositorio se limita a empaquetar esa receta en una escalera de ocho niveles de cuantizacion NVFP4 para llama.cpp y motores compatibles con GGUF.

Es relevante ahora porque el modelo base es de gran tamano (el repositorio ocupa 256,3 GB) y su despliegue en hardware Blackwell resulta atractivo, pero conviene subrayar que el autor lo etiqueta explicitamente como experimento, no como mejora: los resultados publicados son mixtos y no hay validacion independiente en contexto largo. Los metadatos de safetensors del repositorio declaran 460.730.096 parametros totales, una cifra que no concuerda con la denominacion "27B" del modelo base y que debe tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas SSM (conv1d en capas tardias) y proyector de vision; cabeza MTP de decodificacion especulativa integrada |
| Parametros totales | 460.730.096 segun metadatos de safetensors del repo; el modelo base se denomina "27B" (cifra no verificada en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (contexto nativo declarado) |
| Tipos de cuantizacion | NVFP4 en ocho niveles (escalera de precision/tamano del autor); GGUF |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizacion NVFP4) |

## Arquitectura y entrenamiento

La informacion disponible no detalla el proceso de entrenamiento del modelo base: no se indica el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Lo que si se describe es la arquitectura efectiva del paquete: un modelo hibrido con capas SSM cuyas convoluciones conv1d en las capas 52, 53, 56, 57, 58, 60, 61 y 62 han sido reescaladas por factores alfa por capa (valores v2 de redashes, sin modificar). Se conservan intactos el backbone NVFP4 nativo, el proyector de vision y la cabeza especulativa MTP, lo que permite decodificacion especulativa en llama.cpp.

La innovacion tecnica del repositorio no es de entrenamiento sino de reparacion de pesos: la hipotesis "Sig-ScaleSync" sostiene que esas ocho capas SSM presentan desviaciones tipicas infladas y que reescalarlas corrige el modo de fallo en contexto muy largo. Tres implementaciones independientes convergen en el mismo conjunto de capas, lo que da soporte al diagnostico, pero la utilidad del arreglo esta discutida: los benchmarks de redashes muestran mejoras en TruthfulQA-gen y ligeras en GSM8K/IFEval, con perdidas en CMMLU y MT-Bench, mientras que un contrabenchmark de froggeric sobre los modelos hermanos Qwen3.6 encuentra perplejidad degradada en todas las longitudes sin mejora en needle-in-a-haystack ni en repeticion.

## Capacidades

- Generacion de texto y razonamiento en contextos de hasta 262.144 tokens.
- Procesamiento multimodal de vision gracias al proyector de vision conservado del modelo base (VLM nativo).
- Decodificacion especulativa mediante la cabeza MTP integrada, orientada a reducir latencia en llama.cpp.
- Soporte multilingue, con ingles como idioma principal declarado.
- Compatibilidad con el ecosistema GGUF y llama.cpp, incluida la posibilidad de servir el modelo en motores basados en GGUF.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni flujos de agente multi-paso; tampoco se confirma un modo de razonamiento extendido mas alla de las etiquetas think del modelo base.

## Casos de uso

- Evaluacion experimental de la hipotesis SSMFIX: el escenario natural del repositorio es reproducir las baterias de benchmarks (TruthfulQA, GSM8K, IFEval, CMMLU, MT-Bench) sobre los ocho niveles NVFP4 para contrastar los resultados mixtos publicados.
- Procesamiento de documentos largos con vision: al conservar el proyector multimodal y 262.144 tokens de contexto, permite analizar expedientes escaneados o informes extensos combinando imagen y texto en una sola pasada.
- Pruebas de estres en contexto largo: util para medir bucles de repeticion y truncamiento por encima de 75.000 tokens, precisamente el regimen donde la hipotesis del arreglo resulta mas relevante y donde no hay resultados publicados.
- Despliegue en hardware Blackwell: la cuantizacion NVFP4 esta pensada para GPUs de esa generacion, de modo que sirve para validar el rendimiento de la escalera de ocho niveles en ese hardware.
- Servicio de inferencia con decodificacion especulativa: la cabeza MTP permite experimentar con aceleracion de generacion en llama.cpp frente a la variante sin MTP.
- Comparacion controlada frente al modelo sin arreglo: el propio autor remite a esatapedico/Qwen3.8-27B-NVFP4-MTP-GGUF como referencia limpia, lo que facilita pruebas A/B de calidad y latencia.
- Investigacion sobre reparacion de pesos en modelos hibridos: sirve como material de partida para replicar el metodo MAD Z-score mas mediana de grupo de qwen-ssm-repair sobre otras capas o modelos.

## Benchmarks y rendimiento

Los datos disponibles son los reportados por redashes sobre su checkpoint BF16, no sobre estos GGUF NVFP4, y estan en el centro de una controversia metodologica. Se presentan tal cual, sin verificacion independiente.

| Benchmark | Efecto del SSMFIX | Notas |
|---|---|---|
| TruthfulQA-gen | +6 a +8 puntos porcentuales | thinking off, temperatura 0 |
| GSM8K | Mejora ligera | magnitud no disponible |
| IFEval | Mejora ligera | magnitud no disponible |
| CMMLU | -1,8 puntos porcentuales | empeora |
| MT-Bench | -0,19 frente al oficial | tras corregir un arnes defectuoso; el "+0,42" previo fue retirado |
| Perplejidad (contrabenchmark de froggeric, Qwen3.6) | Degradada en todas las longitudes (4K-128K) | sin mejora en NIAH ni repeticion |
| Contexto largo (>75k) | No disponible | nadie ha publicado resultados |

No se han publicado resultados de benchmarks sobre los ficheros NVFP4 de este repositorio en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio completo ocupa 256,3 GB repartidos en ocho niveles, por lo que cada nivel individual requerira una fraccion de ese total segun su tamano, dato no desglosado en la informacion disponible.
- GPU recomendadas: la cuantizacion NVFP4 apunta a GPUs Blackwell (por ejemplo, serie RTX 50 y aceleradores de centro de datos de esa generacion); no se confirma compatibilidad con generaciones anteriores.
- Cabe en GPU de consumo: no disponible; depende del nivel elegido y de si se aplica offload a CPU.
- Opciones de despliegue: llama.cpp y otros motores basados en GGUF; no se documenta soporte de vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles; la cabeza MTP esta pensada para decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| esatapedico/Qwen3.8-27B-NVFP4-MTP-SSMFIX-GGUF | 460.730.096 declarados; base "27B" | 262.144 | GGUF NVFP4, 8 niveles | apache-2.0 | Experimental, con reescalado SSMFIX |
| esatapedico/Qwen3.8-27B-NVFP4-MTP-GGUF | Base "27B" | 262.144 | GGUF NVFP4 | apache-2.0 | Version limpia sin SSMFIX, recomendada por el autor |
| redashes/Qwen3.8-27B-BF16-SSMFIX | Base "27B" | 262.144 | safetensors BF16 | no disponible | Checkpoint BF16 con la receta v2 original |
| Luis23333/Qwen3.8-27B-SSMFIX-UD-Q3_K_XL-GGUF | Base "27B" | 262.144 | GGUF Q3_K_XL | no disponible | Conversion GGUF previa de la misma idea |
| grimoni/Qwen3.8-27B-SSMFIX-UD-Q4_K_XL-GGUF | Base "27B" | 262.144 | GGUF Q4_K_XL | no disponible | Conversion GGUF previa de la misma idea |

## Limitaciones y advertencias

- El propio autor declara que es un experimento y no una mejora: los resultados buenos no estan garantizados y los malos no son improbables.
- La evidencia es mixta: frente a mejoras en TruthfulQA y ligeras en GSM8K/IFEval, hay perdidas en CMMLU y MT-Bench y un contrabenchmark que reporta perplejidad degradada en todas las longitudes.
- No existe validacion publicada en contexto largo, que es precisamente el regimen donde la hipotesis deberia manifestarse.
- La cifra de parametros de los metadatos (460.730.096) no concuerda con la denominacion "27B" del modelo base; conviene verificar el modelo real antes de dimensionar hardware.
- Riesgo de alucinacion y de bucles de repeticion: el modelo base ya presenta ese modo de fallo y el arreglo no esta confirmado.
- Idiomas: el unico idioma declarado es el ingles, con soporte multilingue generico no detallado; el rendimiento en castellano no esta documentado.
- Licencia apache-2.0, que permite uso comercial, pero al tratarse de pesos modificados sin validar, el uso en produccion conlleva riesgo de calidad no cuantificado.
- No se documenta soporte de tool calling ni de flujos de agente, por lo que no deberia asumirse para integraciones de ese tipo.
- El repositorio depende de terceros (redashes, LuffyTheFox, FGDumitru); si esos trabajos se retiran o corrigen, la trazabilidad de estos pesos queda afectada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/esatapedico/Qwen3.8-27B-NVFP4-MTP-SSMFIX-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B-NVFP4
- Variante sin SSMFIX: https://huggingface.co/esatapedico/Qwen3.8-27B-NVFP4-MTP-GGUF
- Checkpoint BF16 de redashes: https://huggingface.co/redashes/Qwen3.8-27B-BF16-SSMFIX
- Discusion original en Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B/discussions/76
- Implementacion qwen-ssm-repair: https://github.com/FGDumitru/qwen-ssm-repair
- Conversion GGUF de Luis23333: https://huggingface.co/Luis23333/Qwen3.8-27B-SSMFIX-UD-Q3_K_XL-GGUF
- Conversion GGUF de grimoni: https://huggingface.co/grimoni/Qwen3.8-27B-SSMFIX-UD-Q4_K_XL-GGUF
