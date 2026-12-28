# 0x5446/Velora-Polish-4B-v7.3-OSS-mlx-6bit

## Resumen

Velora-Polish-4B-v7.3-OSS-mlx-6bit es la cuantizacion oficial en 6 bits para MLX del modelo Velora-Polish-4B-v7.3-OSS, desarrollado por 0x5446. Se trata de un modelo de generacion de texto de 4.000 millones de parametros, basado en la arquitectura Qwen3, especializado en el pulido de dictado por voz (speech polishing): toma transcripciones ASR ruidosas y las convierte en texto limpio, corrigiendo puntuacion, listas habladas, autocorrecciones y citas dictadas. Esta pensado para ejecutarse en Apple Silicon dentro de la aplicacion Velora 2.2+ (perfil de calidad con 24 GB o mas de memoria unificada).

La relevancia de esta variante concreta es practica: reduce el peso del modelo a unos 3,27 GB en disco mediante cuantizacion afina de 6 bits con `group_size=64`, manteniendo compatibilidad total con el formato de cableado `velora_format.txt = v7.2` y con el modelo BF16 de referencia. El modelo base declara soporte para ingles, chino, japones y coreano, y se distribuye bajo licencia Apache 2.0.

La model card reporta mejoras sustanciales frente a la version v7.2 en metricas de error de palabra y caracter sobre conjuntos independientes sin contaminacion, con verificacion de paridad de esquema de tensores y 10/10 en pruebas de humo deterministas de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only), segun el tag `qwen3` de la ficha |
| Parametros totales | 4B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit affine, `bits=6, group_size=64, mode=affine` (convertido con `mlx==0.33.0` / `mlx-lm==0.32.2`) |
| Idiomas soportados | en, zh, ja, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, un unico shard, ~3,27 GB) |

## Arquitectura y entrenamiento

La ficha identifica el modelo como Qwen3 mediante sus etiquetas, por lo que se trata de un transformer decoder-only sobre el que se ha aplicado un ajuste LoRA: la model card enlaza unos pesos fuente "BF16 + LoRA" en `0x5446/Velora-Polish-4B-v7.3-OSS`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO.

La innovacion tecnica destacada es el pipeline de cuantizacion MLX en 6 bits con cuantizacion afina por grupos de 64, que reduce el peso a ~3,27 GB con paridad de esquema de tensores respecto a la cuantizacion v7.2. La ficha tambien menciona "speculative-decoding" entre las etiquetas del modelo, lo que sugiere soporte o uso previsto con decodificacion especulativa, aunque no se aportan detalles de implementacion. El modelo esta disenado para integrarse en Velora 2.2+ con compatibilidad de formato `velora_format.txt = v7.2`.

## Capacidades

- Pulido de dictado por voz: transforma transcripciones ASR en texto limpio y bien formateado.
- Correccion de autocorrecciones habladas (por ejemplo, "quiero decir..."), con una tasa de error de caracter reportada del 9,42 % en ingles y 3,22 % en citas dictadas.
- Formateo de listas habladas: recall del 100 % y precision del 99,1 % en el conjunto EnviousWispr EN.
- Preservacion de entidades y hechos: 96,7 % de coincidencia exacta en 300 casos limpios y 100 % de precision factual en 250 casos.
- Generacion de prosa pura y listas numeradas.
- Comandos `<delivery>` y traduccion ZH→EN, segun las pruebas de humo de la cuantizacion.
- Autocorreccion en EN/ZH.
- Generacion de texto conversacional y de proposito general al estar basado en Qwen3.
- Soporte multilingue limitado a ingles, chino, japones y coreano.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Dictado por voz en escritorio macOS: el modelo recibe la salida del ASR y devuelve texto limpio con puntuacion y formato correctos; su tamano de 3,27 GB y la cuantizacion MLX lo hacen adecuado para ejecucion local en Apple Silicon con 24 GB o mas de memoria unificada.
- Correccion de autocorrecciones en dictado: cuando el usuario dice "mejor dicho..." o repite una frase, el modelo elimina la version descartada; la model card reporta una tasa de error del 9,42 % en esta tarea en ingles, frente al 21,69 % de la version anterior.
- Transcripcion de listas habladas a listas formateadas: convierte enumeraciones dictadas en listas numeradas o con vinetas; el modelo alcanza un recall del 100 % y una precision del 99,1 % en el conjunto de evaluacion en ingles.
- Preservacion de nombres propios y entidades en notas de voz: con un 96,7 % de coincidencia exacta y cero alucinaciones de entidades en 300 casos limpios, es adecuado para dictar nombres, direcciones y terminos tecnicos que no deben alterarse.
- Dictado bilingue chino-ingles: soporta autocorreccion en ZH y traduccion ZH→EN, con una tasa de error de caracter del 2,98 % en el conjunto ZH de EnviousWispr.
- Integracion en la aplicacion Velora 2.2+: el formato de cableado `velora_format.txt = v7.2` permite sustituir la cuantizacion anterior sin cambios en la aplicacion, lo que facilita actualizaciones de modelo en produccion.
- Procesamiento de notas de voz en local sin conexion: al ejecutarse con MLX en Apple Silicon, permite pulir dictado sin enviar audio o transcripciones a servicios en la nube.

## Benchmarks y rendimiento

Resultados independientes de terceros sobre el modelo BF16 de referencia (3.232 filas sin contaminacion), segun la model card:

| Benchmark / Metrica | 4B-v7.2-OSS | 4B-v7.3-OSS | Mejora |
|---|---:|---:|---|
| Kanso Formatting WER (1.200 EN) | 0,58 % | 0,30 % | -48,3 % rel |
| Kanso Preservation EM (300 limpios) | 84,3 % | 96,7 % | +12,4 pp (0 alucinaciones de entidades) |
| Kanso Facts True Factual Acc (250) | 99,6 % | 100,0 % | 97,2 % EM estricto (7 diferencias de estilo en fechas ordinales) |
| EnviousWispr EN Pooled CER (1.462) | 3,76 % | 1,86 % | -50,5 % rel (11/11 temas mejorados) |
| EnviousWispr EN `self_correction` / `quoted` | 21,69 % / 8,58 % | 9,42 % / 3,22 % | -12,27 pp / -5,36 pp |
| EnviousWispr EN `spoken_list` Recall / Prec | 91,2 % / 100,0 % | 100,0 % / 99,1 % | 114/114 recall, 0,07 % FP |
| EnviousWispr ZH Pooled CER (270) | 5,24 % | 2,98 % | -43,1 % rel (0 inversiones de significado) |
| EnviousWispr ZH `spoken_list` CER | 10,60 % | 1,65 % | -8,95 pp (100 %/100 % F1) |

Los datos corresponden al modelo BF16 de referencia; la model card no publica benchmarks especificos de la variante cuantizada en 6 bits, solo las pruebas de humo deterministas (10/10).

## Requisitos de hardware

- Memoria unificada recomendada: Apple Silicon (M1/M2/M3/M4) con 24 GB o mas, segun la model card (perfil de calidad de Velora 2.2+).
- Tamano en disco: ~3,27 GB en un unico shard `model.safetensors`.
- GPU: la cuantizacion MLX esta pensada para Apple Silicon; no se documenta soporte para GPU NVIDIA ni CUDA.
- Opciones de despliegue: la via oficial es la aplicacion Velora 2.2+ en macOS 14+ (`brew install --cask 0x5446/velora/velora`); la libreria es `mlx` / `mlx-lm`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Existe un hermano de menor tamano, `0x5446/Velora-Polish-1.7B-v7.3-OSS-mlx-6bit`, para equipos con 8-16 GB de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Velora-Polish-4B-v7.3-OSS-mlx-6bit | 4B | no disponible | Apache 2.0 | MLX safetensors 6-bit | Cuantizacion de 6 bits, ~3,27 GB, Apple Silicon |
| Velora-Polish-4B-v7.2-OSS-mlx-6bit | 4B | no disponible | Apache 2.0 | MLX safetensors 6-bit | Version anterior; misma paridad de esquema de tensores; peores metricas de pulido |
| Velora-Polish-4B-v7.3-OSS (BF16 + LoRA) | 4B | no disponible | Apache 2.0 | safetensors BF16 | Pesos fuente de referencia; mayor peso en disco |
| Velora-Polish-1.7B-v7.3-OSS-mlx-6bit | 1,7B | no disponible | Apache 2.0 | MLX safetensors 6-bit | Variante para 8-16 GB de RAM |

## Limitaciones y advertencias

- La cuantizacion en 6 bits puede introducir degradaciones menores frente al BF16 de referencia; la model card solo reporta pruebas de humo, no benchmarks completos de la variante cuantizada.
- El modelo esta especializado en pulido de dictado; su comportamiento en generacion de texto general no se evalua en la informacion disponible.
- Idiomas soportados limitados a ingles, chino, japones y coreano; no se declara soporte de espanol.
- No se documenta longitud de contexto, por lo que no se puede garantizar el manejo de dictados muy largos.
- Riesgo de alucinacion: la model card reporta cero alucinaciones de entidades en 300 casos limpios, pero no se aportan datos sobre otros dominios o entradas fuera de distribucion.
- Dependencia de Apple Silicon y MLX: no es desplegable en GPU NVIDIA sin reconversion.
- Requiere 24 GB o mas de memoria unificada para el perfil de calidad; en equipos con menos RAM debe usarse la variante de 1,7B.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y avisos.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos o VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/0x5446/Velora-Polish-4B-v7.3-OSS-mlx-6bit
- Modelo base (BF16 + LoRA): https://huggingface.co/0x5446/Velora-Polish-4B-v7.3-OSS
- Hermano 1.7B: https://huggingface.co/0x5446/Velora-Polish-1.7B-v7.3-OSS-mlx-6bit
- Codigo fuente: https://github.com/0x5446/velora
- Sitio web: https://velora.novabox.ai
