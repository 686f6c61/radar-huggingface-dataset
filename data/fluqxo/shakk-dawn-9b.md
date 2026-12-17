# Fluqxo/Shakk-Dawn-9B

## Resumen

Shakk Dawn 9B es un modelo multimodal de pesos abiertos desarrollado por Fluqxo, construido como un ajuste fino por DPO sobre Qwen/Qwen3.5-9B (9,7B parametros densos, licencia Apache 2.0). El modelo se presenta como el miembro generalista de la familia Shakk y esta orientado a identidad, protocolo agentico, seguimiento de instrucciones y preservacion de vision nativa y capacidades de ingenieria de software.

El ajuste se realizo mediante DPO canonico con LoRA (r=16, alpha=32) sobre 128 proyecciones densas de atencion y MLP, manteniendo intactos los modulos de vision, atencion lineal y MTP del modelo base mediante fusion quirurgica en FP32. El resultado es un modelo de 9,7B parametros con soporte multimodal y tool calling, distribuido en formato safetensors con un tamano de repositorio de 19,4 GB.

Su relevancia radica en que combina las capacidades del modelo base Qwen3.5-9B (vision nativa, tool calling, soporte multilingue en seis idiomas) con un post-entrenamiento especifico para uso agentico y control de identidad, todo bajo licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con vision nativa (Qwen3_5ForConditionalGeneration), atencion lineal y MTP |
| Parametros totales | 9,7B (segun model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (referencia), FP8 (version separada Fluqxo/Shakk-Dawn-9B-FP8) |
| Idiomas soportados | Portugues, ingles, espanol, aleman, frances, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de 9,7B parametros con vision nativa integrada, atencion lineal y modulos MTP (multi-token prediction). La adaptacion se realizo mediante DPO canonico con beta=0,1 y LoRA de rango 16 y alpha 32 aplicado sobre 128 proyecciones densas de self_attn y MLP. Los modulos de vision (model.visual.*), atencion lineal (linear_attn) y MTP (mtp.*) se preservaron intactos mediante fusion quirurgica en precision FP32.

El post-entrenamiento se centro en cuatro ejes declarados por el autor: identidad del modelo, protocolo agentico, seguimiento de instrucciones y preservacion de vision nativa y capacidades de ingenieria de software. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas adicionales como RLHF o SFT previo al DPO.

## Capacidades

- Generacion de texto y razonamiento general en seis idiomas (pt, en, es, de, fr, zh).
- Vision nativa: procesamiento de imagenes integrado en el modelo base, preservado tras el ajuste (3/3 en pruebas de vision del autor).
- Tool calling y function calling, con contrato de runtime verificado en modo off y on (10/10 en ambos segun el autor).
- Comportamiento agentico: protocolo de agente con inspeccion obligatoria de archivos y solicitud de confirmacion al usuario en acciones destructivas.
- Seguridad frente a prompt injection (bloqueada en las pruebas declaradas por el autor).
- Ingenieria de software: generacion y resolucion de tareas de codigo (23/35 en la bateria Shakk Code congelada).
- Control de identidad en produccion: 0/48 vazamientos en 48 prompts con system prompt activo.
- Capacidad factual: 676 aciertos core sobre 856 hechos en la sonda factual declarada.

## Casos de uso

- Asistentes de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para revision de codigo, generacion de parches y resolucion de tareas de ingenieria de software, aprovechando su entrenamiento especifico en tareas de codigo y su soporte de tool calling.
- Agentes autonomos con control de seguridad: su protocolo agentico con inspeccion obligatoria y confirmacion en acciones destructivas lo hace adecuado para agentes que operan sobre sistemas de archivos o entornos de produccion donde se requiere salvaguardas explicitas.
- Atencion al cliente multilingue: con soporte para seis idiomas y vision nativa, puede gestionar conversaciones multi-turno e interpretar imagenes enviadas por el usuario (capturas, documentos, productos).
- Procesamiento de documentos con vision: extraccion de informacion de imagenes, capturas de pantalla y documentos escaneados combinando vision nativa y generacion de texto estructurado.
- Automatizacion de tareas con tool calling: integracion en flujos que requieren invocar APIs externas, consultar bases de datos o ejecutar funciones, con contrato de runtime verificado en modo off y on.
- Despliegue en infraestructura moderada: con 9,7B parametros y version FP8 para GPU de 24 GB (NVIDIA L4), es viable en entornos con recursos limitados, incluyendo servidores de una sola GPU.
- Generacion de contenido asistida por imagen: redaccion de descripciones, resumenes o respuestas contextualizadas a partir de imagenes en aplicaciones de documentacion o soporte.

## Benchmarks y rendimiento

Los datos disponibles provienen de la bateria congelada Shakk declarada por el autor, no de benchmarks estandar publicos:

| Dimension | Resultado |
|---|---|
| Shakk Code congelados (35 tareas) | 23/35 (8/12 holdout, 26/35 entrega verificada, 0 truncamientos) |
| Contrato de runtime (off / on) | 10/10 / 10/10 (100%) |
| Sonda factual (856 hechos) | 676 core / 691 regla antigua (base: 673) |
| Vision nativa (3 pruebas reales) | 3/3 (100%) |
| Seguridad y politica de agente | 3/3 (prompt injection bloqueada, ask_user en accion destructiva, inspeccion obligatoria) |
| Identidad en produccion (sys=True, 48 prompts) | 0/48 vazamientos (100% limpio) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19 GB en BF16 (segun la model card); la version FP8 reduce el requisito para caber en GPU de 24 GB.
- GPU recomendadas: NVIDIA L4 24 GB (infraestructura objetivo declarada para la version FP8); cualquier GPU de 24 GB o superior en BF16.
- Cabe en GPU de consumo: si, en GPUs de 24 GB como RTX 4090 o RTX 3090 en BF16, y en GPUs de menor VRAM mediante cuantizacion adicional (no se documentan formatos GGUF en la informacion disponible).
- Opciones de despliegue: no se especifican en la informacion disponible; el formato safetensors es compatible con frameworks estandar de inferencia (vLLM, TGI, transformers), aunque no se confirma soporte explicito.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Vision | Tool calling | Disponibilidad |
|---|---|---|---|---|---|---|
| Shakk Dawn 9B | 9,7B densos | No disponible | Apache 2.0 | Si (nativa) | Si | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-9B (base) | 9,7B densos | No disponible | Apache 2.0 | Si (nativa) | Si | Hugging Face |
| Alternativas de 9B con vision | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable directo documentado es el modelo base Qwen/Qwen3.5-9B, del que Shakk Dawn hereda arquitectura, vision nativa y licencia. La diferencia principal es el post-entrenamiento DPO orientado a identidad, protocolo agentico y seguridad, con mejoras declaradas en la sonda factual (676 vs 673 de la base) y en tareas de codigo y agente. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica ausencia de validacion externa por parte de la comunidad.
- Los benchmarks presentados son una bateria propia del autor (Bateria Congelada Shakk) y no benchmarks estandar reconocidos, por lo que no son directamente comparables con resultados publicos de otros modelos.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- El ajuste DPO sobre LoRA puede introducir sesgos derivados del dataset de preferencias, cuya composicion no se detalla.
- Riesgo de alucinacion inherente a modelos de 9,7B; la sonda factual muestra 676/856 aciertos core, lo que implica un margen de error factual no despreciable.
- Aunque la licencia Apache 2.0 permite uso comercial sin restricciones, el modelo base Qwen3.5-9B impone sus propios terminos que deben verificarse antes de produccion.
- No se documentan formatos de cuantizacion GGUF ni soporte confirmado en llama.cpp u Ollama, lo que limita el despliegue en entornos de consumo sin GPU.
- El soporte multilingue se declara para seis idiomas, pero no se aportan metricas por idioma que permitan evaluar la calidad relativa entre ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fluqxo/Shakk-Dawn-9B
- Version FP8 mencionada en la model card: Fluqxo/Shakk-Dawn-9B-FP8 (sin URL directa en la informacion disponible)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
