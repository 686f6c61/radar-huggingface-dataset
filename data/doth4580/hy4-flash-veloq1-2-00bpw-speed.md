# doth4580/Hy4-flash-VeloQ1-2.00bpw-Speed

## Resumen

Hy4-flash-VeloQ1-2.00bpw-Speed es una cuantizacion agresiva del modelo tencent/Hy4-flash, un modelo de mezcla de expertos (MoE) desarrollado por Tencent. La publica el usuario doth4580 en Hugging Face bajo la familia de cuantizaciones VeloQ1, con un presupuesto de 2,00 bits por peso (bpw) orientado a velocidad de inferencia.

El paquete aplica una combinacion heterogenea de tecnicas: cuantizacion RTAQ Asym-TFQ5 para los expertos enrutados, CHALICE-NVFP4 para el nucleo denso con un 3,5 % de auto-fallback a BF16, y una espina dorsal (spine) en BF16/FP32 de aproximadamente 45 GiB. Las tablas de embedding Engram (4 shards) no se incluyen en este repositorio y permanecen en el repositorio base tencent/Hy4-flash, por lo que el despliegue exige enlazarlas localmente.

El interes practico de esta ficha es acotado: se trata de un artefacto de cuantizacion de terceros, sin descargas ni valoraciones registradas en el momento de la consulta, y con una model card muy breve que no documenta el modelo base. Cualquier evaluacion seria debe remitirse a la ficha de tencent/Hy4-flash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con nucleo denso y tablas de embedding Engram externas |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | RTAQ Asym-TFQ5 (expertos enrutados), CHALICE-NVFP4 (nucleo denso), BF16/FP32 (spine), presupuesto global de 2,00 bpw |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (148 shards en el repo base; este repo contiene un subconjunto de 2,0 GB) |

## Arquitectura y entrenamiento

La model card describe el artefacto como un "VeloQ1 Speed pack" para tencent/Hy4-flash. Es decir, no se trata de un modelo entrenado desde cero, sino de una transformacion post-entrenamiento de los pesos del modelo base. La cuantizacion es heterogenea: los expertos enrutados del bloque MoE se comprimen con RTAQ Asym-TFQ5 a un presupuesto efectivo de 2,00 bpw, el nucleo denso se cuantiza con CHALICE-NVFP4 e incluye un mecanismo de auto-fallback a BF16 del 3,5 % (etiquetado como "QDA 3.5% Gold-BF16"), y la espina dorsal se conserva en BF16/FP32 con un tamano aproximado de 45 GiB.

Un detalle operativo relevante: las cuatro tablas de embedding Engram (shards `model-00001-of-00148.safetensors` a `model-00004-of-00148.safetensors`) no se redistribuyen aqui y permanecen en tencent/Hy4-flash. La model card indica que hay que enlazar el campo `engram_source` del directorio al directorio local del modelo base. No se documentan en esta ficha los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO, porque esa informacion corresponde al modelo base y no aparece en la informacion proporcionada.

## Capacidades

- Generacion de texto: capacidad heredada del modelo base tencent/Hy4-flash; el artefacto es una cuantizacion, no un modelo con capacidades nuevas.
- Mezcla de expertos: el modelo conserva la topologia MoE del base, con expertos enrutados cuantizados a 2,00 bpw.
- Capacidades especificas (razonamiento, codigo, matematicas, vision, tool calling, agentes, multilingue): no documentadas en la informacion disponible de este repositorio. Deben consultarse en la model card de tencent/Hy4-flash.
- Modo de pensamiento y etiquetas think: no disponible.

## Casos de uso

- Despliegue en memoria reducida: el paquete VeloQ1 de 2,00 bpw reduce el peso de los expertos enrutados para ejecutar el modelo base en nodos con VRAM o RAM limitadas, siempre que se disponga del spine BF16/FP32 y de las tablas Engram del repo base.
- Pruebas de inferencia rapida en entornos de investigacion: util para medir el impacto de la cuantizacion en latencia y calidad frente al modelo sin cuantizar, comparando salidas en tareas de generacion de texto.
- Servidores de inferencia con vLLM o llama.cpp: el formato safetensors permite integrarlo en pipelines existentes, aunque la compatibilidad con kernels especificos de NVFP4 y TFQ5 depende del backend y no esta documentada aqui.
- Evaluacion de tecnicas de cuantizacion heterogenea: el artefacto sirve como caso de estudio de combinacion de RTAQ Asym-TFQ5, CHALICE-NVFP4 y auto-fallback BF16 en un MoE.
- Prototipado de asistentes conversacionales: puede emplearse para validar flujos de atencion al cliente en fase de prototipo, pero sin garantias de calidad hasta que se publiquen evaluaciones del modelo base y de esta cuantizacion.
- Reproduccion de experimentos: investigadores que necesiten replicar configuraciones de cuantizacion de bajo bit-width sobre modelos MoE grandes pueden usar este repositorio como referencia de configuracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa. El repo pesa 2,0 GB, pero la model card menciona una espina dorsal BF16/FP32 de aproximadamente 45 GiB, ademas de las tablas Engram externas del repo base, lo que implica un requisito de memoria muy superior al tamano del repositorio.
- GPU recomendadas: no disponible. Por el perfil de memoria descrito (spine de ~45 GiB), no cabe en GPUs de consumo de 24 GB en su configuracion completa; serian necesarios aceleradores de centro de datos (A100 80 GB, H100, H200) o configuraciones multi-GPU, aunque esto es una inferencia a partir del dato de la model card y no una recomendacion documentada.
- GPU de consumo: no disponible; no se documenta ninguna configuracion que quepa en RTX 4090 o similares.
- Opciones de despliegue: no disponibles en la informacion proporcionada. El formato safetensors es compatible con backends estandar, pero no se especifica soporte de vLLM, llama.cpp, Ollama o TGI para este paquete concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| doth4580/Hy4-flash-VeloQ1-2.00bpw-Speed | no disponible | no disponible | 2,00 bpw heterogenea (RTAQ + NVFP4 + BF16) | other | Hugging Face, 0 descargas |
| tencent/Hy4-flash (base) | no disponible | no disponible | pesos originales | no disponible | Hugging Face |
| Otras cuantizaciones VeloQ1 del mismo autor | no disponible | no disponible | no disponible | other | no disponible en la informacion |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria. La unica comparacion posible es con el modelo base tencent/Hy4-flash, del que este repositorio es una derivacion cuantizada.

## Limitaciones y advertencias

- Artefacto de terceros: publicado por doth4580, no por Tencent; no hay validacion oficial ni evaluaciones publicadas.
- Sin traccion registrada: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la confianza en su calidad y mantenimiento.
- Dependencia externa obligatoria: las tablas de embedding Engram no estan en este repositorio y deben enlazarse desde tencent/Hy4-flash; sin ese enlace el modelo no es funcional.
- Licencia "other": no se detallan los terminos; es imprescindible revisar la licencia del modelo base tencent/Hy4-flash antes de cualquier uso comercial.
- Cuantizacion de muy bajo bit-width (2,00 bpw): es esperable degradacion de calidad frente al modelo original, aunque no se aportan mediciones que la cuantifiquen.
- Sin informacion sobre sesgos, alucinacion, idiomas soportados ni longitud de contexto; estos aspectos deben consultarse en la ficha del modelo base.
- No se documenta compatibilidad con backends de inferencia concretos ni requisitos de version de CUDA o kernels para NVFP4/TFQ5.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/doth4580/Hy4-flash-VeloQ1-2.00bpw-Speed
- Modelo base: https://huggingface.co/tencent/Hy4-flash
