# Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw

## Resumen
Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw es una cuantizacion en formato EXL3 (ExLlamaV3) de un modelo borrador (*drafter*) DFlash-2 para decodificacion especulativa, publicada por Honkware el 24 de diciembre de 2026. No se trata de un modelo autonomo, sino de un componente auxiliar que se carga como `draft_model` junto a un modelo objetivo Muse-Glimmer-1.5-30B (o su variante Unbound) tambien en EXL3, para acelerar la generacion mediante propuestas de tokens verificadas por el objetivo.

El repositorio ocupa 1,3 GB frente a los 5,2 GB de la version BF16 de referencia, lo que supone un factor de compresion de aproximadamente 4x a 2,8 bits por peso. Segun la model card, el drafter mantiene una tasa media de aceptacion (`tau`) de 4,13 tokens por paso en modo greedy y 3,74 con temperatura 0,6, es decir, en torno al 100 % y al 98 % del rendimiento del drafter en BF16, lo que lo hace relevante para despliegues con memoria VRAM limitada que no quieran renunciar a la aceleracion de la decodificacion especulativa.

El modelo base declarado es `meta-models/Muse-Glimmer-1.5-30B-assistant`, aunque los metadatos del Hub para *full weights* indican 664.162.560 parametros, un dato que no coincide con la nomenclatura "30B" del nombre del repositorio y que conviene verificar antes de planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 drafter (`DFlash2DraftModel`), 5 capas, `block_size=16`; formato EXL3 sobre base etiquetada como Qwen3 |
| Parametros totales | 664.162.560 (metadatos del Hub); inferior a lo sugerido por el nombre del repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 con codebook `mul1`; 2,8 bpw (2,80 efectivos); asignacion `fc=5, k/v=5, q/o=3, mlp=2, conv=16` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), libreria `exllamav3` |

## Arquitectura y entrenamiento
El artefacto es un borrador de decodificacion especulativa de tipo DFlash-2: un modelo auxiliar de 5 capas y `block_size=16` que propone secuencias de tokens que el modelo objetivo en EXL3 valida en paralelo. Segun la model card, la cuantizacion se genero con la herramienta `pack-llama` sobre ExLlamaV3 1.7.5, combinando calibracion de estados ocultos auxiliares acoplada al modelo objetivo con un pulido por regresion ridge (*ridge polish*). El repositorio incluye `recipe.yaml` y `pack_llama.yaml` para reproducir el proceso.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base asociado, el numero de tokens utilizados, la composicion de la mezcla ni si se aplico RLHF, DPO u otro tipo de ajuste por preferencias. Tampoco hay detalles sobre el proceso de destilado o entrenamiento del propio drafter mas alla del metodo de cuantizacion citado.

## Capacidades
- No es un modelo autonomo: funciona exclusivamente como `draft_model` para un objetivo Muse-Glimmer-1.5-30B o Unbound en EXL3.
- Acelera la decodificacion especulativa proponiendo bloques de hasta 16 tokens que el modelo objetivo verifica.
- Rendimiento medido en la suite de 50 prompts multidominio (12.800 tokens por modo: codigo, matematicas, razonamiento, chat y salida estructurada): `tau` de 4,13 en greedy y 3,74 con temperatura 0,6.
- Mantiene aproximadamente el 100,3 % y el 97,9 % de `tau` del drafter BF16 en greedy y temperatura 0,6 respectivamente.
- No se documentan capacidades propias de generacion de texto, razonamiento, codigo, vision, tool calling ni soporte multilingue, ya que esas capacidades residen en el modelo objetivo.
- Compatibilidad: `exllamav3 >= 1.7.6` y TabbyAPI.

## Casos de uso
- Servido de un modelo base Muse-Glimmer-1.5-30B en produccion: usar este drafter reduce el coste por token generado al aumentar el numero de tokens aceptados por paso, con una huella adicional de solo 1,3 GB en VRAM.
- Despliegues en GPU de consumo: en tarjetas con 16-24 GB de VRAM donde el modelo objetivo EXL3 ya ocupa casi todo el presupuesto, un drafter de 1,3 GB encaja sin forzar cuantizaciones mas agresivas del objetivo.
- Aplicaciones de chat interactivo: en tareas de baja diacronia (chat y codigo), `tau` cercano a 4 implica hasta cuatro tokens por paso de verificacion, reduciendo la latencia percibida por el usuario.
- Generacion de codigo en pipelines de CI o asistentes de IDE: la aceleracion de decodificacion ayuda en tareas con salidas largas y vocabulario estructurado, aunque la calidad final depende integramente del modelo objetivo.
- Evaluacion comparativa de drafters: la model card ofrece cinco variantes de cuantizacion (2,8, 3,0, 4,0, 6,0 y 8,0 bpw) mas la BF16, lo que permite medir el compromiso entre memoria y tasa de aceptacion en entornos controlados.
- Despliegue con TabbyAPI en entornos self-hosted: el drafter se carga junto al objetivo en el mismo servidor, por lo que sirve para instalaciones on-premise con requisitos de soberania de datos y presupuesto de hardware fijo.
- Tareas de salida estructurada (JSON, SQL, formato): la model card indica que la evaluacion se realizo con bloques de salida estructurada, aunque no publica metricas desglosadas por dominio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son las tasas de aceptacion (`tau`) del drafter:

| Build | Tamano | Greedy tau (% BF16) | t=0.6 tau (% BF16) | Asignacion |
|---|---|---|---|---|
| 2,8 bpw (este repo) | 1,3 GB | 4,13 (100,3 %) | 3,74 (97,9 %) | `fc=5, k/v=5, q/o=3, mlp=2, conv=16` |
| 3,0 bpw | 1,3 GB | 4,12 (100,1 %) | 3,79 (99,2 %) | `k/v=5, fc/q/o=4, down=3, up/gate=2` |
| 4,0 bpw | 1,6 GB | 4,11 (99,9 %) | 3,82 (100,0 %) | `k/v=6, fc/q/o=5, down=4, up/gate=3` |
| 6,0 bpw | 2,2 GB | 4,13 (100,2 %) | 3,84 (100,3 %) | `k/v=8, fc/q/o/up/down=6, gate=5` |
| 8,0 bpw | 2,8 GB | 4,12 (100,0 %) | 3,83 (100,1 %) | uniforme 8 bpw |
| BF16 (referencia) | 5,2 GB | 4,12 (100,0 %) | 3,82 (100,0 %) | bf16 |

Los datos de `tau` corresponden a una suite de 50 prompts multidominio con 12.800 tokens por modo, emparejada con el objetivo `Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw`.

## Requisitos de hardware
- VRAM adicional: 1,3 GB para el drafter, a sumar a la VRAM del modelo objetivo EXL3 (no especificada en la informacion disponible).
- GPU recomendadas: cualquier GPU NVIDIA compatible con ExLlamaV3 (Ampere o superior). Al ser un drafter pequeno, el cuello de botella lo marca el modelo objetivo, no el drafter.
- Cabe en GPU de consumo: si el objetivo cabe, el drafter de 1,3 GB puede anadirse a tarjetas de 16-24 GB si el margen de VRAM lo permite; no hay mediciones publicadas de latencia ni throughput absolutos.
- Opciones de despliegue: ExLlamaV3 (>= 1.7.6) y TabbyAPI. No es compatible con llama.cpp, Ollama, vLLM ni TGI, ya que el formato es exclusivo de EXL3.
- Latencia y throughput estimados: no disponibles mas alla de la tasa de aceptacion (`tau`), que es independiente del hardware segun la model card.

## Comparativa con modelos similares

| Variante | Tamano | Greedy tau | t=0.6 tau | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2,8 bpw (este repo) | 1,3 GB | 4,13 | 3,74 | Apache-2.0 | Hugging Face, Honkware |
| 3,0 bpw | 1,3 GB | 4,12 | 3,79 | Apache-2.0 | Hugging Face, Honkware |
| 4,0 bpw | 1,6 GB | 4,11 | 3,82 | Apache-2.0 | Hugging Face, Honkware |
| 6,0 bpw | 2,2 GB | 4,13 | 3,84 | Apache-2.0 | Hugging Face, Honkware |
| 8,0 bpw | 2,8 GB | 4,12 | 3,83 | Apache-2.0 | Hugging Face, Honkware |
| BF16 | 5,2 GB | 4,12 | 3,82 | Apache-2.0 | Hugging Face, meta-models |

No se conocen drafters comparables de otros autores para el modelo objetivo Muse-Glimmer-1.5-30B en la informacion disponible.

## Limitaciones y advertencias
- No es un modelo autonomo: si se intenta usar como modelo principal sin objetivo, no funcional. Requiere un objetivo EXL3 compatible cargado como `model`.
- Solo es compatible con ExLlamaV3 y TabbyAPI; no hay conversiones a GGUF, AWQ ni GPTQ publicadas.
- La tasa de aceptacion (`tau`) puede degradarse fuera de los dominios de la suite evaluada (codigo, matematicas, razonamiento, chat y estructurado); la card no publica metricas desglosadas.
- En temperatura 0,6 el rendimiento es ligeramente inferior al BF16 (97,9 % frente a 100 %), aunque la diferencia es pequena.
- Los metadatos del Hub indican 664.162.560 parametros, lo que no encaja con el nombre "30B" del repositorio; conviene verificar los datos de arquitectura antes de desplegar.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni restricciones de contexto en el repositorio; estas cuestiones dependen del modelo objetivo y no estan cubiertas por esta publicacion.
- Licencia Apache-2.0 en el drafter, pero el modelo base debe atenerse a la licencia de `meta-models/Muse-Glimmer-1.5-30B-assistant`, no verificada en esta ficha.
- El repositorio es reciente (creado y actualizado el 24-25 de diciembre de 2026) y tiene 137 descargas y 0 likes; la comunidad de pruebas es aun limitada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Modelo base (BF16): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo base sin asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de variantes: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Coleccion Unbound: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-unbound-6b2c564d858bf807cc120ab2
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
