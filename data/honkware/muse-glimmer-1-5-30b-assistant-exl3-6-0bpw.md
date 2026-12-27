# Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw

## Resumen

Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw es una cuantización en formato EXL3 (ExLlamaV3) del modelo auxiliar de decodificación especulativa DFlash-2 asociado a la familia Muse-Glimmer-1.5-30B, publicada por Honkware el 20 de diciembre de 2026. No es un modelo autónomo: se carga como `draft_model` junto a un modelo objetivo Muse-Glimmer-1.5-30B (o su variante Unbound) cuantizado en EXL3, y su función es acelerar la inferencia mediante decodificación especulativa con verificación por bloques de 16 tokens.

El artefacto pesa 2,2 GB en cuantización de 6,0 bits por peso (5,79 bpw efectivos), frente a 5,2 GB de la referencia en BF16, con una arquitectura `DFlash2DraftModel` de 5 capas. Según los datos del autor, conserva la tasa de aceptación de la referencia BF16 (media de 4,13 tokens aceptados por paso en modo greedy y 3,84 a temperatura 0,6 sobre una batería de 50 prompts multidisciplinares), por lo que la compresión no degrada la aceleración.

Su relevancia práctica es acotada pero clara: permite desplegar el par objetivo+drafter en GPUs con memoria limitada sin perder el factor de aceleración de la decodificación especulativa, y se integra directamente en ExLlamaV3 (>= 1.7.6) y TabbyAPI mediante `pack-llama`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (borrador especulativo DFlash-2, `block_size=16`, 5 capas) |
| Parametros totales | 1.142.329.600 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 6,0 bpw objetivo / 5,79 bpw efectivos (`mul1` codebook); asignacion k/v=8, fc/q/o/up/down=6, gate=5 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

Datos adicionales del repositorio: tamano de 2,3 GB, 478 descargas y 3 likes en el momento de la consulta, creado el 2026-12-20 y actualizado el 2026-12-25. El modelo base es `meta-models/Muse-Glimmer-1.5-30B-assistant`, con relacion `quantized`.

## Arquitectura y entrenamiento

El artefacto es un borrador especulativo, no un modelo de lenguaje completo. Su arquitectura es `DFlash2DraftModel`, un transformer de 5 capas con tamano de bloque 16 (`block_size=16`), disenado para proponer secuencias de tokens que el modelo objetivo valida en paralelo. La cuantizacion se realizo con EXL3 en modo `mul1` y un reparto por tensores no uniforme (`k/v=8, fc/q/o/up/down=6, gate=5`), lo que concentra mas bits en las matrices mas sensibles de atencion y proyecciones y reduce la precision en las de las capas MLP.

El metodo de cuantizacion emplea Hessianas OAS exactas enmascaradas acopladas al modelo objetivo y `YAQA hout_diag`; es decir, el error de cuantizacion del borrador se mide contra las activaciones del modelo objetivo real, no de forma aislada. La reproducibilidad esta cubierta en el repositorio con `recipe.yaml` y `pack_llama.yaml`. No se speciica en la informacion disponible el numero de tokens de entrenamiento del drafter ni si hubo fases de RLHF o DPO, dado que el drafter deriva del modelo assistant base.

## Capacidades

- Decodificacion especulativa: genera propuestas de hasta 16 tokens por paso que el modelo objetivo verifica en paralelo; la metrica reportada es de 4,13 tokens aceptados por paso en modo greedy.
- Compatibilidad con cualquier modelo objetivo Muse-Glimmer-1.5-30B o Muse-Glimmer-1.5-30B-Unbound cuantizado en EXL3.
- Integracion nativa en ExLlamaV3 >= 1.7.6 y en TabbyAPI como `draft_model`.
- Reparto de precision por tensor ajustable: versiones alternativas de 2,8, 3,0, 4,0 y 8,0 bpw publicadas por el mismo autor.
- No tiene capacidades generativas propias: no genera texto de forma autonoma, no soporta tool calling ni agentes, y no dispone de capacidades de vision o audio. No se documenta comportamiento multilingue.

## Casos de uso

- Aceleracion de inferencia local en GPU de consumo: emparejando este drafter con el objetivo Muse-Glimmer-1.5-30B en EXL3 4,0 bpw, ambos artefactos caben en GPUs de 24 GB como la RTX 4090, reduciendo el coste por token generado frente a la decodificacion sin borrador.
- Servidor de chat con TabbyAPI: se declara el modelo objetivo y este artefacto como `draft_model` en la configuracion del servidor, obteniendo decodificacion especulativa opaca para el cliente.
- Generacion de codigo con contextos largos en entornos con VRAM ajustada: el drafter es independiente del contexto y no necesita reescalar memoria al crecer la ventana del objetivo, pero mantiene la aceleracion en la fase de decodificacion.
- Evaluacion comparativa de cuantizaciones: los `recipe.yaml` y `pack_llama.yaml` incluidos permiten reproducir el proceso y comparar las tasas de aceptacion entre las variantes de 2,8 a 8,0 bpw.
- Despliegue en estaciones de trabajo con una unica GPU: al ocupar solo 2,2 GB, deja margen para el objetivo y para la cache KV en GPUs de 16 GB o 24 GB.
- Pruebas de integracion de decodificacion especulativa en CI: el repositorio es pequeno (2,3 GB) y autocontenido, lo que facilita descargarlo en pipelines para verificar compatibilidad con versiones nuevas de ExLlamaV3.

## Benchmarks y rendimiento

Los datos publicados por el autor miden los tokens aceptados medios por paso (`tau`, independiente del hardware) sobre una bateria de 50 prompts de cinco dominios (codigo, matematicas, razonamiento, chat y estructurado), con 12.800 tokens por modo, emparejado con `Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw` como objetivo.

| Variante | Tamano | tau greedy (% BF16) | tau t=0,6 (% BF16) |
|---|---|---|---|
| 2,8 bpw | 1,3 GB | 4,13 (100,3%) | 3,74 (97,9%) |
| 3,0 bpw | 1,3 GB | 4,12 (100,1%) | 3,79 (99,2%) |
| 4,0 bpw | 1,6 GB | 4,11 (99,9%) | 3,82 (100,0%) |
| 6,0 bpw (este) | 2,2 GB | 4,13 (100,2%) | 3,84 (100,3%) |
| 8,0 bpw | 2,8 GB | 4,12 (100,0%) | 3,83 (100,1%) |
| BF16 (referencia) | 5,2 GB | 4,12 (100,0%) | 3,82 (100,0%) |

No se han publicado resultados de benchmarks de calidad de generacion (MMLU, HumanEval, GSM8K u otros) para este artefacto, ya que es un drafter y no un modelo generativo autonomo.

## Requisitos de hardware

- VRAM del drafter: aproximadamente 2,2 GB de pesos; hay que sumar la memoria de la cache de trabajo del borrador y la del modelo objetivo.
- Presupuesto total: con el objetivo EXL3 4,0 bpw (segun la tabla de variantes del autor, 1,6 GB es el drafter; el modelo objetivo de 30B en EXL3 4,0 bpw se situa en el rango de 15-17 GB, dato no confirmado en la informacion disponible) mas cache KV, el conjunto es viable en GPUs de 24 GB siempre que la ventana de contexto sea moderada.
- GPU recomendadas: RTX 4090 (24 GB) y RTX 3090 (24 GB) para el emparejamiento completo en contexto corto; A6000, L40S o A100 40/80 GB para contextos largos y concurrencia.
- Opciones de despliegue: ExLlamaV3 >= 1.7.6 y TabbyAPI como `draft_model`. No es compatible con llama.cpp, Ollama ni TGI, ya que el formato EXL3 solo lo carga el ecosistema ExLlamaV3.
- Latencia y throughput: no se publican cifras de tokens por segundo; el autor indica que la metrica tau es independiente del hardware. La ganancia real dependera del objetivo y de la GPU.
- Descarga: `hf download Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw --local-dir ./...`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Prestacion medida | Licencia |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-assistant EXL3 2,8 bpw | Drafter DFlash-2 | 1,3 GB | tau 4,13 greedy / 3,74 a t=0,6 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-assistant EXL3 4,0 bpw | Drafter DFlash-2 | 1,6 GB | tau 4,11 greedy / 3,82 a t=0,6 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-assistant EXL3 6,0 bpw (este) | Drafter DFlash-2 | 2,2 GB | tau 4,13 greedy / 3,84 a t=0,6 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-assistant EXL3 8,0 bpw | Drafter DFlash-2 | 2,8 GB | tau 4,12 greedy / 3,83 a t=0,6 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-assistant BF16 | Drafter DFlash-2 | 5,2 GB | tau 4,12 greedy / 3,82 a t=0,6 | Apache-2.0 |

No se dispone de datos comparativos frente a otros esquemas de decodificacion especulativa (EAGLE, Medusa o borradores basados en n-gramas) en la informacion disponible.

## Limitaciones y advertencias

- No es utilizable de forma autonoma: sin un modelo objetivo Muse-Glimmer-1.5-30B o Unbound en EXL3 no carga ni genera nada.
- No funciona con otros objetivos distintos de la familia Muse-Glimmer-1.5-30B: la cuantizacion esta acoplada a las activaciones del objetivo.
- El formato EXL3 restringe el despliegue al ecosistema ExLlamaV3/TabbyAPI; no hay versiones GGUF ni compatibilidad con vLLM o llama.cpp.
- Las metricas publicadas miden unicamente la tasa de aceptacion de tokens del borrador, no la calidad de la generacion final; esta depende integramente del modelo objetivo.
- Aunque la licencia es Apache-2.0, conviene verificar la licencia y las condiciones del modelo base y del modelo objetivo antes de un uso comercial en produccion; la informacion disponible no detalla las condiciones del modelo assistant original.
- No se documentan idiomas soportados, sesgos ni tasas de alucinacion del drafter; al proponer tokens que el objetivo verifica, el riesgo de alucinacion recae en el modelo objetivo, no en el drafter.
- La memoria requiere cargar dos modelos (objetivo y borrador); en GPUs de 16 GB el margen para cache KV puede ser insuficiente con contextos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo objetivo de referencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de variantes: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Coleccion Unbound: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-unbound-6b2c564d858bf807cc120ab2
- Variante 2,8 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- Variante 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Variante 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Variante 8,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Motor de inferencia ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Herramienta de cuantizacion pack-llama: https://github.com/Honkware/pack-llama
