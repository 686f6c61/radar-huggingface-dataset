# bleachht/Huihui-Qwen3.8-Flash-Next-abliterated-v2-Swift-GSQ-RCO-IQ3_S-MLfix-Basalt

## Resumen

Este repositorio no contiene un modelo nuevo, sino un empaquetado en un unico fichero `.basalt` del modelo Qwen3.8-Flash-Next, un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. La publicacion la firma el usuario bleachht y combina cuatro linajes: la base oficial Qwen3.8-Flash-Next, el ajuste fino Swift 1.5 de UkisAI con su cuantizacion GSQ-RCO, la variante abliterated de huihui-ai (que reduce el comportamiento de rechazo) y el LoRA Multilingual Fix de LPFchan, fusionado sobre la capa de salida. El resultado es un unico fichero de 81,74 GiB (87.769.743.134 bytes) pensado para el motor Basalt en su bifurcacion para RTX 40.

El interes practico esta en que permite servir un MoE de gran tamano con vision y decodificacion especulativa (capa MTP) en una GPU de consumo de 12 GB, manteniendo la mayor parte de los expertos en RAM del sistema. El autor reporta 47,7 tok/s en decodificacion corta y 40-43 tok/s a unos 233K tokens de contexto en una RTX 4070 Ti, con un prefill de 250-290 s para esa misma ventana.

Es relevante ahora porque demuestra un patron de despliegue hibrido GPU/RAM para modelos MoE cuantizados a IQ3_S, con contexto efectivo de 262.144 tokens y soporte de entrada imagen-texto, todo en un formato propietario distinto de GGUF. Conviene subrayar que es un repackaging, no un modelo entrenado desde cero, y que hereda las condiciones de licencia de todos sus componentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) derivado de Qwen3.8-Flash-Next, con torre de vision y capa MTP de decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo es MoE, pero el autor no publica el reparto) |
| Longitud de contexto | 262.144 tokens (configurado con `--max-context 262144` y `--kv-resident 20480`); sin KV residente el techo en 12 GB fue de unos 136K |
| Tipos de cuantizacion | IQ3_S para expertos y pesos densos; Q6_K para `output.weight` tras fusionar el LoRA; KV cache en int8 |
| Idiomas soportados | en, th, zh (segun etiquetas y model card) |
| Licencia | swift-open-license-1.0 (componente Swift); Qwen Community License 1.0 (base); Apache-2.0 (LoRA Multilingual Fix); licencia global declarada como "other" |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt), 17 secciones, 81,74 GiB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de Qwen3.8-Flash-Next, con torre de vision para entrada imagen-texto y una capa MTP (multi-token prediction) que actua como borrador para decodificacion especulativa. El pack incluye tanto la torre de vision (`mmproj-Swift-Qwen3.8-Flash-Next-BF16.gguf`) como la capa MTP extraida del checkpoint BF16 oficial mediante `tools/convert/mtp_fetch.py`. No hay entrenamiento nuevo por parte del autor: la construccion consiste en tomar los expertos y pesos densos del GGUF `swift-IQ3_S` de huihui-ai, fusionar el LoRA Multilingual Fix (rango 37) de LPFchan sobre `output.weight` y recuantizar esa capa a Q6_K, e incorporar vision y MTP desde las fuentes oficiales. La conversion se hizo con `tools/convert/convert.py` de Basalt-RTX40 v0.3.9 y la verificacion `--verify` paso con 1224/1224 tensores.

El ajuste fino Swift 1.5 de UkisAI aporta la cuantizacion GSQ-RCO (metodos de ISTA-DASLab), y la abliteration de huihui-ai reduce el comportamiento de rechazo siguiendo el metodo de Sumandora. No se publican datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en ninguna de las etapas; esa informacion no esta disponible en el material proporcionado.

## Capacidades

- Generacion de texto y razonamiento multimodal: pipeline declarado como `image-text-to-text`, con torre de vision incluida en el pack.
- Decodificacion especulativa mediante capa MTP, que acelera la generacion al proponer varios tokens por paso.
- Contexto largo: ventana configurable de hasta 262.144 tokens con KV cache en int8 y KV residente.
- Capacidades multilingues en ingles, tailandes y chino, con un parche especifico (Multilingual Fix LoRA) orientado a mitigar fugas de chino en tailandes.
- Comportamiento abliterated: se reduce el rechazo, lo que amplia el rango de respuestas generadas a costa de seguridad.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada; la model card no lo documenta.
- Modo thinking explicito: no disponible; la model card no menciona etiquetas think ni modos de razonamiento extendido.

## Casos de uso

- Despliegue de un MoE grande en una unica GPU de consumo: con una RTX 4070 Ti de 12 GB y 128 GB de RAM se puede servir el modelo manteniendo la mayoria de expertos en memoria del sistema, lo que abarata la experimentacion frente a clusters multi-GPU.
- Procesamiento de documentos largos en tailandes e ingles: la ventana de 262K tokens permite ingerir informes, contratos o transcripciones completas en una sola pasada, con la salvedad de que el prefill de 233K tarda entre 250 y 290 s.
- Analisis de imagenes con texto asociado: al incluir torre de vision, sirve para extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Investigacion sobre alineacion y seguridad: la variante abliterated es util para estudiar como se distribuyen los comportamientos de rechazo y que efectos tiene su eliminacion en las respuestas.
- Evaluacion de cuantizacion GSQ-RCO: el pack permite medir en hardware modesto el impacto de IQ3_S con capas selectivas en Q6_K sobre calidad y velocidad, comparandolo con el GGUF original.
- Prototipado de asistentes multilingues para el sudeste asiatico: combinacion de ingles, tailandes y chino con contexto largo para chat multi-turno, aceptando la posibilidad de fugas de idioma que el filtro `--script-filter auto` intenta mitigar.
- Pruebas de recuperacion en contexto largo (needle in a haystack): el autor verifico 12/12 aciertos con 12 codigos a 233K tokens, lo que lo hace util para validar pipelines de RAG de contexto extendido.

## Benchmarks y rendimiento

El autor solo publica mediciones de velocidad y pruebas funcionales en una RTX 4070 Ti de 12 GB con Windows 11 y 128 GB de RAM. No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Prueba | Resultado |
|---|---|
| 8 prompts cortos (tailandes e ingles) | 47,7 tok/s (Basalt-RTX40 v0.3.9) |
| Decodificacion a ~233K de contexto | 40-43 tok/s (v0.3.9) |
| Prefill de 233K tokens | 250-290 s |
| Recuperacion de aguja a 233K (12 codigos) | 12/12 |
| 12 tareas pequenas de Python | 11/12 (v0.3.9), 10/12 (v0.3.10) |

El propio autor advierte que son comprobaciones pequenas en una sola maquina, no un benchmark de calidad, y que el conversor avisa de que los packs auto-convertidos son mas lentos que los `.basalt` oficiales.

## Requisitos de hardware

- VRAM: 12 GB es suficiente segun el autor, con `--vram-reserve-mib 1536`; la mayor parte de los expertos reside en RAM del sistema.
- RAM del sistema: unos 80 GB en uso durante el servicio; la maquina de prueba tenia 128 GB.
- GPU probada: NVIDIA RTX 4070 Ti 12 GB (Ada, `sm_89`). El motor requiere la bifurcacion Basalt-RTX40 v0.3.9 o posterior; no se documenta soporte para otras arquitecturas.
- Cabe en GPU de consumo de la familia RTX 40; no hay datos de funcionamiento en RTX 30, AMD o Apple Silicon.
- Despliegue: exclusivamente mediante el motor Basalt (`basalt serve ...`). No hay versiones en GGUF, safetensors ni compatibilidad con vLLM, llama.cpp, Ollama o TGI para este fichero concreto.
- Latencia y throughput: 47,7 tok/s en decodificacion corta y 40-43 tok/s a contexto largo en la configuracion indicada; prefill de 250-290 s para 233K tokens.
- Almacenamiento: 81,74 GiB para el fichero unico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este pack (Huihui-Qwen3.8-Flash-Next Swift IQ3_S Basalt) | no disponible (MoE) | 262.144 | `.basalt` | swift-open-license-1.0 + Qwen Community 1.0 | Vision y MTP incluidos; abliterated; solo motor Basalt |
| ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF | no disponible (MoE) | no disponible | GGUF | swift-open-license-1.0 | Fuente de los expertos; sin fusion del LoRA ni MTP en el pack |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF | no disponible (MoE) | no disponible | GGUF | heredada de Qwen | Variante abliterated sin el parche multilingue |
| Qwen/Qwen3.8-Flash-Next | no disponible (MoE) | no disponible | safetensors/BF16 | Qwen Community License 1.0 | Modelo base oficial, sin abliteration ni cuantizacion IQ3_S |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta abliterated: puede generar contenido sensible o danino. La responsabilidad de uso y del cumplimiento legal recae en quien lo despliega.
- Fugas de idioma: el autor reconoce que a veces aparece chino en respuestas en tailandes. El filtro `--script-filter auto` pretende reducirlo, pero su efecto no se ha medido.
- Licencia restrictiva: la Swift Open License v1.0 excluye el uso comercial a entidades con ingresos brutos anuales de 1.000.000 USD o mas. Ademas se aplica la Qwen Community License 1.0, con sus propias condiciones. Revisar ambas antes de cualquier uso productivo.
- Dependencia de un motor propietario: solo funciona con Basalt-RTX40 v0.3.9 o superior, lo que limita portabilidad y opciones de despliegue.
- Rendimiento no validado a escala: las cifras provienen de una sola maquina y de pruebas pequenas; el autor advierte que los packs auto-convertidos son mas lentos que los oficiales.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad ni de benchmarks de conocimiento; no se puede estimar la tasa de error factual.
- Contexto: aunque se configuran 262.144 tokens, sin `--kv-resident` el techo real en 12 GB baja a unos 136K, y el coste de prefill a contexto largo es alto (250-290 s).
- Falta de documentacion sobre tool calling, agentes y modo de razonamiento: no se puede asumir su disponibilidad.
- Es un repackaging de trabajos ajenos; los cambios respecto a los ficheros originales se detallan en el fichero NOTICE del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bleachht/Huihui-Qwen3.8-Flash-Next-abliterated-v2-Swift-GSQ-RCO-IQ3_S-MLfix-Basalt
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Ajuste fino Swift 1.5 GSQ-RCO: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Variante abliterated de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated-v2-GGUF
- LoRA Multilingual Fix: https://huggingface.co/LPFchan/Qwen3.8-Flash-Next-Multilingual-Fix-LoRA
- Motor Basalt: https://github.com/jesdga95/basalt
- Bifurcacion Basalt-RTX40: https://github.com/FahadAlAlawi/basalt-RTX40
- Metodos GSQ y RCO (ISTA-DASLab): https://github.com/IST-DASLab/GSQ
- Metodo de abliteration de Sumandora: https://github.com/Sumandora/remove-refusals-with-transformers
- Formato GGUF y herramientas (ggml/llama.cpp): https://github.com/ggml-org/llama.cpp
