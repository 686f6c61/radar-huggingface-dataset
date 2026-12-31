# Me-Daniel/Muse-Glimmer-1.5-30B-12.4GB-GGUF

## Resumen

Muse Glimmer 1.5 30B es un modelo multimodal de Meta disenado para programacion y trabajo con agentes: escribe y corrige codigo, invoca herramientas y resuelve problemas paso a paso. Este repositorio, mantenido por Me-Daniel, distribuye una version cuantizada en formato GGUF pensada para ejecutarse en Macs y GPUs de consumo con llama.cpp, y conserva las capacidades de lectura de texto, imagenes y video del modelo base.

El modelo base declara 27.854.794.240 parametros en metadatos del Hub y un contexto de referencia de 32.768 tokens segun la configuracion sugerida de ejecucion. El repo publica tres tamano principals de cuantizacion (8,4 GB en IQ2_XXS, 8,9 GB en IQ2_S y 12,4 GB en IQ3_S) que reducen el espacio necesario hasta 16 GB de RAM unificada o 10 GB de VRAM, con una deriva frente a la version de 8 bits documentada entre 0,038 y 0,139 en funcion del archivo.

Su relevancia actual radica en la combinacion de licencia Apache 2.0, soporte de tool calling y razonamiento, entrada multimodal y una distribucion optimizada para hardware de consumo, con la que se puede servir con `llama-server` y un decodificador especulativo opcional (DFlash-2) que el autor reporta como 1,4 veces mas rapido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 27.854.794.240 (metadatos del Hub, ~30B declarados) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (`-c 32768` en el ejemplo oficial); reduccion a 8.192 en configuracion para GPU de 10 GB |
| Tipos de cuantizacion | GGUF: IQ2_XXS (8,4 GB), IQ2_S (8,9 GB), IQ3_S (12,4 GB); tambien versiones antiguas de 9,1 GB, 9,8 GB y 12,4 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

Otros datos: repo de 71,7 GB, descargas 48.103, likes 4, creado el 19 de diciembre de 2026 y actualizado el 31 de diciembre de 2026. Incluye el lector de imagenes de Meta de 1,7 GB.

## Arquitectura y entrenamiento

La informacion disponible describe el modelo base como un modelo multimodal de Meta que lee texto, imagenes y video y responde en texto, orientado a codigo y agentes. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card menciona un modo de razonamiento configurable (`--reasoning-effort`, con valores como `low`, `high` y `xhigh`) y recomienda `high` para programacion, agentes y problemas dificiles.

En la parte de cuantizacion hay innovaciones tecnicas relevantes. Los archivos IQ2_S e IQ2_XXS se generan con una mezcla llamada DMix guiada por deriva medida y ajustada despues sobre las propias respuestas de la version de 8 bits; ademas, se entrenan los pequenos valores de escalado internos de los pesos comprimidos para acercarse a la version de 8 bits, con mas codigo en el texto de entrenamiento. La deriva declarada frente a 8 bits es de 0,118 para IQ2_S (un 32 % menos que la version anterior de 9,1 GB), 0,038 para IQ3_S (un 27 % menos que el IQ3_S anterior) y 0,139 para IQ2_XXS. Los datos se midieron sobre 96, 96 y 48 prompts de prueba respectivamente, procedentes de fuentes no usadas en entrenamiento.

Como apoyo opcional, Meta publica DFlash-2 (1,9 GB), un modelo borrador de decodificacion especulativa que permite comprobar varias hipotesis de token por paso sin cambiar la calidad final.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento paso a paso con modo de esfuerzo configurable (`low`, `high`, `xhigh`).
- Programacion: escritura, correccion y depuracion de codigo.
- Matematicas y resolucion de problemas.
- Tool calling y function calling para invocacion de herramientas.
- Flujos de agente y razonamiento multi-paso.
- Entrada multimodal: lectura de imagenes y video, con salida en texto.
- Decodificacion especulativa acelerada mediante el modelo borrador DFlash-2.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local: servir el IQ2_S o IQ3_S con `llama-server` y un editor compatible para completar, refactorizar y corregir codigo sin enviar datos a la nube.
- Agente con tool calling en entornos controlados: usar el modelo como planificador que invoca funciones (busquedas, APIs internas) en tareas de varios pasos con el modo de razonamiento en `high`.
- Analisis de capturas e imagenes en portatiles: con el lector de imagenes incluido, procesar diagramas o capturas de pantalla y obtener explicaciones en texto en maquinas de 16 GB.
- Evaluacion de video y multimedia en local: el modelo acepta video como entrada para documentar o describir contenido sin salida de datos.
- Prototipado en GPU de 10-12 GB: distribuir un asistente de codigo en hardware modesto usando el archivo IQ2_XXS o IQ2_S con `--no-mmproj-offload`.
- Modo texto con poco presupuesto de memoria: lanzar con `--no-mmproj` para omitir el lector de imagenes y liberar 1,7 GB de memoria.
- Asistencia matematica y de instrucciones sobre contexto largo: aprovechar la ventana de 32.768 tokens para problemas extensos en hardware con 16 GB o mas.
- Generacion acelerada con DFlash-2: en Mac de 32 GB o GPU de 24 GB, activar el modelo borrador y obtener ~1,4 veces mas velocidad (p. ej. 22,6 frente a 15,8 tokens/s con IQ3_S en un Mac M5 Pro).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks comparativos tipicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica metricas de *deriva* de cuantizacion frente a la version de 8 bits (menor es mejor):

| Archivo | Tamano | Deriva frente a 8 bits | Prompts de prueba | Comparacion |
|---|---:|---:|---:|---|
| IQ3_S (nuevo 12,4 GB) | 12,4 GB | 0,038 | 96 | 27 % menos que el anterior (0,052) |
| BD-IQ3_S | 12,2 GB | 0,042 | 96 | base del IQ3_S actual |
| IQ3_S anterior | 12,4 GB | 0,052 | 96 | — |
| IQ2_S (8,9 GB) | 8,9 GB | 0,118 | 96 | 32 % menos que el 9,1 GB anterior (0,173) |
| IQ2_XXS (8,4 GB) | 8,4 GB | 0,139 | 48 | frente a OM-IQ2_XXS (0,167) |

Rendimiento medido (macOS M5 Pro, ajustes de muestreo de Meta):

| Archivo | Sin DFlash-2 | Con DFlash-2 |
|---|---:|---:|
| 12,4 GB (IQ3_S) | 15,8 tok/s | 22,6 tok/s |
| 8,9 GB (IQ2_S) | 17,3 tok/s | 24,1 tok/s |
| 8,4 GB (IQ2_XXS) | 16,5 tok/s | 22,6 tok/s |

En pruebas de tool calls, codigo y matematicas, el IQ2_S (8,9 GB) no mostro perdida clara frente al anterior de 9,1 GB. El IQ2_XXS tampoco mostro perdida clara frente a ese archivo en cuatro tareas (dos de tool calls, matematicas y seguimiento de instrucciones).

## Requisitos de hardware

- VRAM/RAM unificada segun archivo: IQ2_XXS 8,4 GB (GPU de 10 GB, ajustado, o 0,8 GiB menos que IQ2_S); IQ2_S 8,9 GB (Mac de 16 GB o GPU de 12 GB); IQ3_S 12,4 GB (Mac de 24 GB o GPU de 16 GB).
- Descargas asociadas: 10,0 GB (IQ2_XXS), 10,5 GB (IQ2_S) y 14,0 GB (IQ3_S), incluido el lector de imagenes de 1,7 GB.
- GPU recomendadas: modelos consumidor de 10, 12 y 16 GB de VRAM; Macs con 16 GB, 24 GB o 32 GB de memoria unificada. No se citan A100, H100 ni RTX 4090 como requisito, aunque el IQ3_S debe caber en 16 GB de VRAM.
- Caben en GPU de consumo: si, en rangos de 10 a 16 GB; en 10 GB hay que cerrar otras aplicaciones y usar `--no-mmproj-offload` y `--fit-target 384 --fit-ctx 8192`.
- Opciones de despliegue: llama.cpp (build del 18 de diciembre de 2026 o posterior; probado con b4db4eb), `llama-server` con endpoint local en `http://localhost:9931`, aplicaciones basadas en llama.cpp como LM Studio (necesitan una version reciente interna) y endpoints compatibles.
- Parametros de muestreo recomendados: `--temp 1.0 --top-p 0.95 --top-k 64 --min-p 0`.
- Aceleracion opcional: DFlash-2 (1,9 GB) con `-hfd meta-models/Muse-Glimmer-1.5-30B-GGUF --spec-type draft-dflash2`; en Mac de 32 GB o GPU de 24 GB cabe tambien con imagenes; en Mac de 16 GB solo con `-c 16384 --no-mmproj` y aplicaciones cerradas; en GPU de 10 y 12 GB no se recomienda.
- Throughput estimado: 15,8-17,3 tokens/s sin borrador y 22,6-24,1 tokens/s con DFlash-2 en un Mac M5 Pro; no hay cifras publicadas para GPU discreta.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para comparar parametros, contexto, rendimiento y licencia de forma rigurosa con modelos equivalentes; las unicas referencias comparativas son variantes de cuantizacion del propio modelo y el archivo BD-IQ3_S.

| Modelo / archivo | Tamano | Deriva vs 8 bits | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Me-Daniel Muse-Glimmer-1.5-30B IQ2_XXS | 8,4 GB | 0,139 (48 prompts) | hasta 8.192 en GPU de 10 GB | Apache 2.0 | GGUF en Hugging Face |
| Me-Daniel Muse-Glimmer-1.5-30B IQ2_S | 8,9 GB | 0,118 (96 prompts) | 32.768 | Apache 2.0 | GGUF en Hugging Face |
| Me-Daniel Muse-Glimmer-1.5-30B IQ3_S | 12,4 GB | 0,038 (96 prompts) | 32.768 | Apache 2.0 | GGUF en Hugging Face |
| BD-IQ3_S | 12,2 GB | 0,042 (96 prompts) | no disponible | no disponible | archivo base de terceros |
| OM-IQ2_XXS | no disponible | 0,167 (48 prompts) | no disponible | no disponible | archivo comparado por el autor |

## Limitaciones y advertencias

- Riesgo de alucinacion: inherente a modelos generativos; no se aportan evaluaciones de fidelidad en la informacion disponible.
- Idiomas: no se especifican los idiomas soportados, por lo que el uso en castellano no esta verificado por el autor.
- Tool calling: las pruebas se realizaron mayoritariamente con llamadas unicas; el unico archivo probado en conversaciones de varios turnos fue el IQ3_S antiguo, y solo sobre 25 conversaciones.
- Deriva de cuantizacion: la cuantizacion introduce diferencias medibles respecto a 8 bits; IQ2_XXS se declara en el limite en GPUs de 10 GB y puede requerir cerrar aplicaciones.
- Compatibilidad: requiere una version de llama.cpp o de aplicaciones basadas en ella posterior al 18 de diciembre de 2026; versiones anteriores pueden fallar.
- Memoria: la configuracion por defecto usa el razonamiento en `xhigh`, que consume mas tokens y latencia; en equipos justos conviene `low`.
- Contexto reducido en hardware pequeno: en GPU de 10 GB el contexto baja a 8.192 tokens, lejos de los 32.768 recomendados.
- Licencia: el repo declara Apache 2.0, pero se recomienda verificar la licencia real del modelo base de Meta antes de uso comercial.
- Lector de imagenes: en GPU de 12 GB debe ejecutarse con `--no-mmproj-offload`, lo que aumenta la latencia de procesamiento de imagenes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Me-Daniel/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version GGUF de Meta (DFlash-2): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- llama.cpp (releases): https://github.com/ggml-org/llama.cpp/releases
- Ficha citada: https://huggingface.co/Me-Daniel/Muse-Glimmer-1.5-30B-12.4GB-GGUF
