# Abiray/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-Coder-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-Coder-GGUF es una compilación GGUF "abliterated" (sin rechazos de seguridad) del modelo coder ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF, publicada por el usuario Abiray. El modelo base deriva de la arquitectura DeepSeek-V4.1 de DeepSeek AI y ha sido calibrado con Gumbel-Softmax Quantization (GSQ-RCO), una técnica de cuantización especializada para preservar el rendimiento en código.

La aportación técnica de esta variante es un transplante quirúrgico de tensores: solo se sustituyen los 82 tensores densos del residual stream (`attn_output_b`, `ffn_down_shexp`, `engram_kv`) procedentes de un donante sin censura, mientras que los 192 expertos enrutados por capa y las puertas del router permanecen idénticos byte a byte al original. Según el autor, esto mantiene el 99,80 % de acuerdo en el token top-1 y una similitud coseno de 0,99999993 en el residual de 40 capas, eliminando a la vez los rechazos de seguridad (de 86,4 % a 0 %).

El repositorio ocupa 73,1 GB e incluye 5 shards del backbone en cuantización IQ2_XXS más el proyector de visión (`mmproj`); requiere además una tabla de búsqueda Engram de 110,6 GB alojada en el repositorio de ISTA-DASLab. Está pensado para ejecutarse con llama.cpp (b11870+) o Strata (v0.2.5+) con streaming por mmap desde disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y mecanismo Engram; 40 capas; incluye proyector de visión (`mmproj`) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; el tamaño del repo es 73,1 GB en IQ2_XXS más 110,6 GB de tabla Engram) |
| Parametros activos | No disponible (se mencionan 192 expertos enrutados por capa, sin cifra de parámetros activos) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama.cpp usa `-c 16384` |
| Tipos de cuantizacion | IQ2_XXS (backbone, 5 shards) e IQ4_NL (tabla Engram compartida) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards `00001` a `00005` de `00006`, más `mmproj` y tabla Engram externa) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con un mecanismo adicional denominado Engram, que actúa como tabla de búsqueda de memoria externa (110,6 GB en IQ4_NL) consultada por token mediante streaming mmap. La cuantización GSQ-RCO (Gumbel-Softmax Quantization con calibración RCO) es una técnica propietaria de ISTA-DASLab aplicada al modelo coder original para preservar la precisión en tareas de código tras cuantizar.

Esta variante se construye por transplante quirúrgico de tensores desde AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF: se reemplazan byte a byte los 82 tensores densos del residual stream (`attn_output_b`, `ffn_down_shexp`, `engram_kv`) y se dejan intactos los 192 expertos enrutados por capa y las puertas del router del original. No se de-cuantiza ni re-cuantiza ningún peso, por lo que la calibración GSQ-RCO del modelo base se conserva. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiquetas `conversational`).
- Generación de código y razonamiento de programación, con especialización declarada en código de sistemas y seguridad (el ejemplo de la model card pide un escáner TCP SYN con `struct.pack`).
- Modo de razonamiento con etiquetas think activado por defecto; se puede desactivar con `--reasoning-budget 0` en llama.cpp.
- Capacidades de visión mediante el proyector `mmproj` incluido en el repositorio.
- Comportamiento sin censura ("abliterated"): tasa de rechazo de seguridad declarada del 0 % frente al 86,4 % del original.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Generación de código de sistemas en local: el modelo está calibrado para código de bajo nivel y puede ejecutarse con llama.cpp apuntando al shard 1, con temperatura 0,2 para código complejo, aprovechando el modo think para razonamiento previo.
- Auditoría y pruebas de seguridad ofensiva: al eliminar los rechazos de seguridad, es adecuado para generar PoCs, scripts de análisis de red o pruebas de penetración en entornos controlados donde un modelo censurado bloquearía la petición.
- Asistente de programación en estaciones de trabajo con mucha RAM: con 96-128 GB de RAM del sistema y streaming mmap de la tabla Engram, puede servir como copiloto local sin depender de la nube.
- Análisis de documentación técnica con imágenes: el proyector `mmproj` permite procesar diagramas de arquitectura o capturas de errores junto con texto.
- Evaluación comparativa de técnicas de cuantización: el repositorio documenta métricas de fidelidad (acuerdo top-1, similitud coseno, KLD) que lo convierten en un caso de estudio para investigar el impacto de la abliteración sobre modelos cuantizados.
- Investigación sobre alineación y seguridad: la comparación explícita entre el original (86,4 % de rechazos) y esta variante (0 %) sirve para estudiar cómo se distribuyen los comportamientos de rechazo en el residual stream.
- Despliegue en entornos con GPU limitada y offload a RAM: el formato GGUF y el streaming por mmap permiten repartir capas entre GPU y memoria del sistema.

## Benchmarks y rendimiento

La model card incluye métricas de fidelidad frente al modelo original, no benchmarks estándar de terceros:

| Metrica | Original (ISTA-DASLab) | Este modelo | Notas |
|---|---|---|---|
| Acuerdo en token top-1 | 100,0 % | 99,80 % | Casi idéntico en prompts de código y lógica |
| Similitud coseno del residual (40 capas) | 1,0000 | 0,99999993 | Sin deriva acumulada |
| Desplazamiento de distribución (KLD mediana) | 0,0 | 6,94e-08 nats | Estadísticamente indistinguible |
| Retención en código y razonamiento | 98,7 % LCB / 94,8 % SWE | Paridad 100 % | Expertos GSQ-RCO intactos |
| Tasa de rechazo de seguridad | 86,4 % | 0,0 % | Responde a prompts restringidos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el autor indica que el modelo completo funciona en 96-128 GB de RAM del sistema (CPU) o con offload GPU + RAM, gracias al streaming mmap de la tabla Engram (110,6 GB, una fila por token).
- Almacenamiento: 73,1 GB de shards del backbone más 110,6 GB de la tabla Engram de ISTA-DASLab; unos 184 GB en disco.
- GPU recomendadas: no se especifican modelos concretos; por el tamaño, el despliegue realista requiere GPUs de datacenter (A100 80 GB, H100) combinadas con RAM del sistema, o ejecución íntegra en CPU.
- GPU de consumo: no cabe en una GPU de consumo individual (RTX 4090 de 24 GB) sin offload masivo a RAM.
- Opciones de despliegue: llama.cpp (b11870+) con `--jinja`, y Strata (v0.2.5+) con `--family deepseek41`. En llama.cpp es necesario crear un enlace simbólico o duro de la tabla Engram como shard 6 (`00006-of-00006`).
- Latencia y throughput: no disponibles; el rendimiento dependerá del ancho de banda de disco y memoria por el streaming de la tabla Engram.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Abiray/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-Coder-GGUF | No disponible (73,1 GB IQ2_XXS + 110,6 GB Engram) | No disponible | Paridad con el original; 0 % de rechazos | MIT | GGUF en HF; 72.228 descargas, 51 likes |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF | No disponible | No disponible | 98,7 % LCB / 94,8 % SWE (según el autor) | No indicada en la información disponible | GGUF en HF; modelo base |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF | No disponible | No disponible | No disponible | No indicada en la información disponible | GGUF en HF; donante sin censura |

No se dispone de datos suficientes para comparar con alternativas de otros autores de la misma categoría.

## Limitaciones y advertencias

- Modelo sin censura: elimina los rechazos de seguridad, por lo que puede generar contenido dañino, código de ataque o instrucciones restringidas; requiere controles propios en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; como cualquier modelo de código, puede inventar APIs o dependencias.
- Idiomas soportados no documentados; no se garantiza un buen rendimiento fuera del inglés.
- Longitud de contexto no documentada; el ejemplo usa 16.384 tokens, pero no se confirma el máximo real.
- Despliegue complejo: requiere dos repositorios, 184 GB en disco y la creación manual de un enlace para el shard 6 en llama.cpp.
- La licencia MIT cubre este repositorio, pero no se especifica la licencia del modelo base de DeepSeek AI ni la del donante; conviene verificar antes de uso comercial.
- Los benchmarks de fidelidad son autoinformados por el autor y no han sido verificados de forma independiente.
- El tamaño de parámetros no está verificado; no deben inferirse cifras de VRAM a partir del recuento del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Abiray/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-Coder-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF
- Tabla Engram compartida: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF/blob/main/DeepSeek-V4.1-Flash-Engram-IQ4_NL.gguf
- Donante sin censura: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Perfil del autor: https://huggingface.co/Abiray
