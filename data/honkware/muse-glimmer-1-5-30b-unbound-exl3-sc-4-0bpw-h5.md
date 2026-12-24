# Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw-H5

## Resumen
Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw-H5 es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo multimodal nokeepai/Muse-Glimmer-1.5-30B-Unbound, realizada por Honkware mediante la herramienta pack-llama. El modelo subyacente es un modelo vision-lenguaje de tipo image-text-to-text con aproximadamente 30.000 millones de parametros nominales (8.788.134.272 parametros reportados en los metadatos del Hub para el checkpoint cuantizado) y una arquitectura con atencion completa sin codificacion posicional explicita (NoPE) combinada con capas de atencion deslizante.

La version cuantizada reduce el peso total a 17,6 GB en disco y unos 12,5 GiB de VRAM para los pesos, con 4,0 bits por peso y una cabeza de salida de 5 bits. Segun las mediciones proporcionadas, la degradacion frente a BF16 es de +1,04 % en perplejidad (PPL 6,58 frente a 6,51 de referencia) sobre wiki2, con un KL de 0,0158 en wiki2 y 0,0118 en traza self-gen.

Es relevante ahora porque permite desplegar un modelo multimodal de 30B en GPUs consumer de 16-24 GB mediante ExLlamaV3, con soporte de decodificacion especulativa DFlash-2 para reducir latencia. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) con atencion completa NoPE y atencion deslizante |
| Parametros totales | 8.788.134.272 (pesos cuantizados segun metadatos del Hub); modelo base nominal de 30B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4,0 bpw (SC H5, codebook mul1, cabeza de 5 bits, torre de vision de 6 bits) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors cuantizado en EXL3 (libreria exllamav3) |

## Arquitectura y entrenamiento
El modelo base Muse-Glimmer-1.5-30B-Unbound emplea una arquitectura transformer con dos tipos de capas de atencion: capas de atencion completa sin codificacion posicional explicita (NoPE, con proyecciones q/k/v/gate/o) y capas de atencion deslizante. Incluye torre de vision, lo que confirma su caracter multimodal (image-text-to-text), y una cabeza de salida que en esta cuantizacion se guarda a 5 bits mientras la torre de vision se mantiene a 6 bits.

La cuantizacion se realizo con pack-llama sobre ExLlamaV3 1.7.5, usando el metodo SC/P H5 (self-calibrated + probe + YAQA bilateral) con out-scales automaticos y hreg=0.10. La calibracion emplea una traza self-gen de 250 x 2048 tokens. La asignacion por modulos da una media de 4,82 bpw en las 65 matrices de atencion completa NoPE (rango 3,5-8), 5,31 bpw en las 195 matrices de atencion deslizante (rango 3,5-8) y 3,59 bpw en las 104 matrices de gate/up del MLP (rango 2,5-5). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades
- Generacion de texto conversacional con pipeline image-text-to-text.
- Comprension de imagenes y texto combinados (soporte de vision).
- Razonamiento multi-turno en formato de chat.
- Generacion de codigo y matematicas: no disponible como capacidad confirmada en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo de razonamiento o etiquetas think: no disponible.
- Decodificacion especulativa DFlash-2 mediante drafters especificos publicados por el mismo autor.

## Casos de uso
- Atencion al cliente multimodal: el modelo acepta entradas de imagen y texto, por lo que puede gestionar conversaciones donde el usuario envia capturas de pantalla o fotos de productos junto con preguntas en lenguaje natural.
- Asistencia sobre documentacion tecnica con capturas: integracion en herramientas de soporte que reciben imagenes de errores o paneles de administracion y generan explicaciones o pasos de resolucion.
- Chat local en GPUs de 16 GB: al ocupar unos 12,5 GiB de pesos en VRAM, cabe en tarjetas como la RTX 4080 o 4090 con margen para KV cache y permite un asistente conversacional privado sin dependencia de la nube.
- Servidor compatible con OpenAI: mediante TabbyAPI se expone una API HTTP compatible con clientes OpenAI, util para sustituir llamadas a APIs externas en aplicaciones existentes.
- Pipeline de analisis de imagenes con texto descriptivo: uso de la torre de vision para etiquetado o descripcion automatica de imagenes dentro de flujos de procesamiento por lotes con ExLlamaV3 como API Python.
- Despliegue con baja latencia mediante decodificacion especulativa: emparejando el modelo con un drafter DFlash-2 (por ejemplo, el de 6,0 bpw de 2,4 GB) en TabbyAPI se reduce la latencia de generacion manteniendo la aceptacion de BF16.
- Evaluacion comparativa de cuantizaciones: el repo publica metricas KL y PPL frente a BF16, lo que sirve para validar la perdida de calidad antes de adoptar la cuantizacion en produccion.

## Benchmarks y rendimiento

| Variante | Head | Tamano | VRAM | wiki2 KL | self-gen KL | PPL | Delta PPL |
|---|---|---|---|---|---|---|---|
| 4.0 | H6 | 17,8 GB | 12,7 GiB | 0,0096 | 0,0150 | 6,55 | +0,51 % |
| 4.0 (SC) | H6 | 17,8 GB | 12,7 GiB | 0,0149 | 0,0115 | 6,58 | +1,05 % |
| 4.0 (SC H5) | H5 | 17,6 GB | 12,5 GiB | 0,0158 | 0,0118 | 6,58 | +1,04 % |

Mediciones realizadas con qbench frente a BF16 sobre wiki2 sin plantilla (32 x 2048, PPL de referencia 6,51, suelo de ruido 0,00012) y sobre traza self-gen BF16 (PPL de referencia 1,61, suelo de ruido 0,00022).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 12,5 GiB para los pesos cuantizados; el consumo total dependera del contexto y del KV cache.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB) y GPUs de datacenter como A100 o H100 con amplio margen.
- Cabe en GPU consumer de 16 GB, especialmente con drafters compactos de 1,4-2,4 GB para decodificacion especulativa.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui con loader ExLlamaV3, y la API Python directa de ExLlamaV3.
- Decodificacion especulativa: soportada con drafters DFlash-2 en exllamav3 >= 1.7.5 o TabbyAPI (parametro draft_model).
- Latencia y throughput estimados: no disponibles; la model card no incluye cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este repositorio (EXL3 SC H5 4,0 bpw) | 8.788.134.272 en pesos cuantizados (base nominal 30B) | no disponible | EXL3 / safetensors | apache-2.0 | Variante con cabeza H5 y 12,5 GiB de VRAM |
| Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw | mismo modelo base | no disponible | EXL3 | apache-2.0 | Cabeza H6, +0,51 % de PPL |
| Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw | mismo modelo base | no disponible | EXL3 | apache-2.0 | Cabeza H6, +1,05 % de PPL |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound | modelo base | no disponible | safetensors | no disponible | Version de referencia sin cuantizar |
| meta-models/Muse-Glimmer-1.5-30B-assistant | drafter de 5,5 GB | no disponible | EXL3/BF16 | no disponible | Referencia BF16 para decodificacion especulativa |

No se dispone de datos sobre alternativas de otros fabricantes con la misma arquitectura y tamano.

## Limitaciones y advertencias
- La cuantizacion introduce una perdida medible de calidad: +1,04 % de perplejidad en wiki2 y KL de 0,0158 respecto a BF16.
- La cabeza de salida se reduce a 5 bits, lo que puede afectar a la fidelidad de la distribucion de probabilidad en la generacion final.
- El repo declara `inference: false` en la model card, por lo que no puede usarse con pipelines genericos de transformers; requiere ExLlamaV3 o TabbyAPI.
- No hay datos de sesgos, alineacion ni composicion del dataset del modelo base.
- No se han publicado idiomas soportados; el rendimiento multilingue es desconocido.
- La longitud de contexto no esta especificada, lo que limita la planificacion de despliegues con conversaciones largas.
- Licencia Apache 2.0 declarada, que permite uso comercial, pero el modelo base no tiene licencia documentada en la informacion disponible y conviene verificarla.
- Riesgo de alucinacion inherente a modelos generativos; no se han publicado evaluaciones de seguridad ni de robustez.
- Los enlaces a los drafters y a los repositorios de herramientas deben validarse antes de usarlos en produccion, ya que el repositorio tiene cero descargas y cero likes en el momento de la consulta.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw-H5
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Variante 4.0 bpw (H6): https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw
- Variante SC 4.0 bpw (H6): https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw
- Drafter 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter 6.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter 8.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter de referencia BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
