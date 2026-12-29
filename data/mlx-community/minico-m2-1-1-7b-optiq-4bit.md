# mlx-community/Minico-M2.1-1.7B-OptiQ-4bit

## Resumen

Minico-M2.1-1.7B-OptiQ-4bit es una cuantizacion de precision mixta en formato MLX del modelo Minicofficial/Minico-M2.1-1.7B, un modelo de razonamiento de 1.7B de parametros afinado a partir de LFM3-1.7B (LiquidAI). La cuantizacion la mantiene la organizacion mlx-community con la herramienta mlx-optiq, un conjunto de utilidades nativas de MLX para cuantizar, afinar y servir LLMs localmente en Apple Silicon sin PyTorch ni nube. El objetivo del modelo original es el razonamiento controlado en tiempo: lleva la cuenta de cuanto tiempo ha estado "pensando" y cierra la respuesta dentro del presupuesto disponible, lo que lo hace adecuado para entornos con latencia acotada.

La relevancia de esta version concreta es el empaquetado: ocupa 1.4 GB en disco y emplea una asignacion de bits por capa (78 capas a 4 bits y 76 capas a 8 bits) reutilizada de LFM3-1.7B-OptiQ-4bit, que comparte arquitectura y tamanos de capa. Esto permite ejecutar un modelo de razonamiento de 1.7B en portatiles y equipos con chip Apple dentro de un presupuesto de memoria muy reducido. La etiqueta "4bit" identifica a la familia de cuantizacion, no a una media de bits, igual que en los cuantizados mixtos de llama.cpp.

El modelo base es de tipo transformer (familia lfm3), con soporte de modo de pensamiento configurable en tres niveles (low, medium, high) y una ventana de contexto que no se detalla en la informacion disponible. Es un lanzamiento muy reciente (creado el 2026-12-29) con cero descargas y cero likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia lfm3), con capas de atencion y FFN; requiere `custom_code` para su carga |
| Parametros totales | No disponible de forma verificada (el nombre del repo indica 1.7B; el recuento no esta verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta OptiQ: 78 capas a 4 bits y 76 capas a 8 bits; KV cache en precision mixta via `kv_config.json` |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | MLX safetensors (libreria `mlx`), ~1.4 GB en disco |

## Arquitectura y entrenamiento

El modelo es una adaptacion cuantizada de Minicofficial/Minico-M2.1-1.7B, que a su vez es un fine-tuning de razonamiento sobre LFM3-1.7B de LiquidAI. La arquitectura subyacente es de tipo transformer de la familia lfm3; la model card no detalla numero de capas, dimensiones de atencion, tipo de atencion ni composicion del dataset de entrenamiento. El modelo base incorpora un mecanismo de seguimiento del tiempo de razonamiento que permite cerrar el proceso de pensamiento dentro de un presupuesto, con tres niveles de esfuerzo configurables (low, medium y high).

La cuantizacion OptiQ asigna un ancho de bits distinto a cada capa (78 capas a 4 bits y 76 a 8 bits) en lugar de aplicar un unico esquema uniforme; esta asignacion se reutilizo de LFM3-1.7B-OptiQ-4bit porque compartia arquitectura y tamanos de capa, y no se volvio a medir sobre este modelo. Ademas, se incluye una configuracion de KV cache en precision mixta (`kv_config.json`) pensada para el servidor `optiq serve`. No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales mas alla del presupuesto de pensamiento.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (los idiomas concretos no estan documentados en la informacion disponible).
- Razonamiento con modo de pensamiento configurable en tres niveles: low, medium (por defecto) y high.
- Gestion de presupuesto de razonamiento: el modelo rastrea cuanto tiempo lleva pensando y cierra la respuesta dentro del limite, segun la descripcion del modelo base.
- Resolucion de problemas matematicos y de logica aritmetica (el ejemplo de la model card es un problema de velocidad media).
- Soporte de tool calling / function calling, inferido a partir de la metrica BFCL-V3 de la familia de cuantizacion (no confirmado de forma independiente para este modelo).
- Ajuste a instrucciones y formatos estrictos, segun la metrica IFEval de la familia.
- Capacidad de generacion de codigo, segun la metrica HumanEval de la familia.
- Servidor compatible con API de OpenAI y Anthropic mediante `optiq serve`.
- No se documentan capacidades de vision, audio ni agentes multi-paso en la informacion disponible.

## Casos de uso

- **Asistentes personales en Mac con chip Apple**: el modelo cabe en 1.4 GB en disco y se ejecuta con `mlx_lm` o mediante `optiq serve`, por lo que puede funcionar en un portatil sin GPU dedicada. El presupuesto de pensamiento configurable permite ajustar latencia frente a calidad de respuesta.
- **Aplicaciones de razonamiento con latencia acotada**: el seguimiento del tiempo de pensamiento y los niveles low/medium/high permiten fijar un limite de esfuerzo, lo que encaja en asistentes en tiempo real donde no se puede esperar una cadena de razonamiento larga.
- **Prototipado y evaluacion de tool calling en local**: el soporte de function calling y `optiq serve` con API compatible con OpenAI permiten integrar el modelo en un cliente existente sin cambiar el codigo de integracion y sin enviar datos a la nube.
- **Generacion de codigo asistida en entornos sin conexion**: con capacidad de generacion de codigo y un servidor local compatible con APIs, se puede usar como autocompletado o explicacion de fragmentos en entornos aislados.
- **Servicio de inferencia en un Mac Studio o Mac mini de servidor**: `optiq serve` expone un endpoint local para varias aplicaciones internas; el KV cache de precision mixta reduce el consumo de memoria al atender conversaciones largas.
- **Problemas de matematicas y logica de un solo paso**: el modelo resuelve ejercicios aritmeticos (como el ejemplo de velocidad media) y problemas de razonamiento breve, adecuado para tutores o generadores de ejercicios.
- **Filtrado y clasificacion de texto conversacional**: el modelo de 1.7B es suficientemente ligero para tareas de clasificacion y extraccion de informacion en lotes pequenos sin GPU dedicada.

## Benchmarks y rendimiento

La model card advierte expresamente que este modelo no ha sido evaluado: las cifras de abajo corresponden a LFM3-1.7B-OptiQ-4bit, la cuantizacion de la que se reutilizo la asignacion de bits. Se muestran como referencia de la familia, no como resultado de Minico-M2.1.

| Metrica (LFM3-1.7B-OptiQ-4bit) | Valor |
|---|---:|
| MMLU (generativa) | 77.6% |
| GSM8K | 92.4% |
| IFEval (strict) | 72.6% |
| BFCL-V3 simple (200 llamadas) | 91.5% |
| HumanEval (164 problemas, pass@1) | 72.6% |
| HashHop (recuperacion en contexto largo) | 21.0% |
| Capability Score (media de 6) | 71.29 |

No se han publicado resultados de benchmarks propios de Minico-M2.1-1.7B-OptiQ-4bit en la informacion disponible; la model card remite a la ficha del modelo base para sus resultados.

## Requisitos de hardware

- **VRAM/unified memory**: el peso ocupa aproximadamente 1.4 GB en disco; en memoria se suma el KV cache y los buffers de computo. El modelo esta pensado para Apple Silicon (MLX), donde la memoria es unificada con la CPU.
- **GPU recomendadas**: chips Apple Silicon (M1 y posteriores, con memoria unificada; un Mac con 8 GB o mas deberia poder alojarlo, aunque no hay cifras de latencia publicadas). No hay version oficial para CUDA en esta ficha.
- **GPU de consumo en CUDA**: no disponible para el formato MLX; para CUDA habria que usar otra cuantizacion del modelo base (no incluida en esta informacion).
- **Opciones de despliegue**: `mlx_lm` para inferencia en Python y `optiq serve` para un endpoint compatible con OpenAI y Anthropic; se requiere `pip install -U mlx-optiq`, que registra la arquitectura y los sidecars.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.
- **Parametros de muestreo sugeridos**: temperatura 0.6, top-p 0.95, segun los autores del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Rendimiento | Licencia | Disponible |
|---|---|---|---|---|---|---|
| Minico-M2.1-1.7B-OptiQ-4bit | 1.7B (sin verificar) | MLX safetensors, mixto 4/8 bits | No disponible | Sin evaluar (referencia de familia: Capability Score 71.29) | lfm1.0 | 0 descargas, 0 likes |
| Minicofficial/Minico-M2.1-1.7B (modelo base) | 1.7B | Safetensors (no cuantizado) | No disponible | No disponible en esta informacion | lfm1.0 | Si |
| mlx-community/LFM3-1.7B-OptiQ-4bit | 1.7B | MLX safetensors, mixto 4/8 bits | No disponible | MMLU 77.6, GSM8K 92.4, HumanEval 72.6 | No disponible | Si |
| LiquidAI/LFM3-1.7B | No disponible | Safetensors | No disponible | No disponible | No disponible | Si |

## Limitaciones y advertencias

- **Modelo no evaluado**: la model card indica que este cuantizado no ha sido medido; las cifras de rendimiento pertenecen a LFM3-1.7B-OptiQ-4bit. La asignacion de bits no se recalibro para este modelo, con lo que el comportamiento tras la cuantizacion puede diferir.
- **Rendimiento bajo en recuperacion en contexto largo**: HashHop de la familia es 21.0%, lo que sugiere dificultades en tareas de recuperacion de informacion dentro de contextos largos.
- **Riesgo de alucinacion**: como cualquier modelo de 1.7B, es propenso a inventar informacion; el presupuesto de pensamiento no elimina este risk.
- **Idiomas no documentados**: la informacion disponible no confirma que idiomas soporta; no asumir buen rendimiento en castellano sin evaluacion previa.
- **Arquitectura con codigo personalizado**: requiere `mlx-optiq` y el registro de la arquitectura; no carga en herramientas que no soporten `custom_code`.
- **Solo Apple Silicon**: el formato MLX no es portable a CUDA o ROCm; para esos entornos hay que usar otra version.
- **Licencia**: lfm1.0 (`license: other`); es necesario revisar los terminos del enlace de licencia antes de un uso comercial. No se ofrece aqui una interpretacion de sus condiciones.
- **Lanzamiento reciente**: cero descargas y cero likes en el momento de la ficha; no hay evidencia de uso en produccion.
- **Uso en produccion**: al ser un modelo pequeno cuantizado, conviene validar tasas de error en las tareas concretas antes de desplegarlo de forma automatica.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/Minico-M2.1-1.7B-OptiQ-4bit
- Modelo base (Minico): https://huggingface.co/Mincofficial/Minico-M2.1-1.7B
- Licencia: https://huggingface.co/Mincofficial/Minico-M2.1-1.7B/blob/main/LICENSE
- Modelo base original (LiquidAI): https://huggingface.co/LiquidAI/LFM3-1.7B
- Cuantizado de referencia de la familia: https://huggingface.co/mlx-community/LFM3-1.7B-OptiQ-4bit
- Web del proyecto: https://mlx-optiq.com/
- Todos los cuantizados OptiQ: https://mlx-optiq.com/models
- Documentacion: https://mlx-optiq.com/docs/
