# Anandb71/halo-nano-retention120-model

## Resumen

Halo nano retention120 es un adaptador LoRA de rango 16 sobre el modelo base NVIDIA Nemotron-3-Nano-4B-BF16, publicado por el usuario Anandb71 en Hugging Face. No se trata de un modelo completo, sino de un ajuste fino de las capas de atencion orientado a una tarea muy concreta: la seleccion de filas de contadores electricos (meter rows) mediante una mascara de bits, dentro de un pipeline de reconciliacion de medidas en vatios-hora (Wh). El adaptador se entreno con 120 actualizaciones nativas en BF16 usando SDPA sobre una unica GPU RTX PRO 6000, en el contexto de la competicion White Circle Halo.

El interes tecnico del artefacto es limitado fuera de su nicho: es un adaptador PEFT pequeno (el repositorio ocupa 0,0 GB segun Hugging Face) que no anade capacidades generales al modelo base, sino que especializa la atencion para una subtarea de seleccion estructurada. El autor reporta una mejora en reconciliacion exacta de 49/288 en el modelo base a 210/288 con el adaptador, sobre tres particiones sinteticas congeladas, sin validacion sobre datos reales de contadores.

La relevancia practica depende del modelo base subyacente, Nemotron-3-Nano-4B, un transformer de 4.000 millones de parametros de NVIDIA. El adaptador hereda las capacidades generales de ese modelo y la licencia NVIDIA Nemotron Open Model License, lo que condiciona su uso comercial. No se dispone de informacion sobre idiomas, benchmarks generales ni pipeline de inferencia en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer NVIDIA Nemotron-3-Nano-4B-BF16; adaptador de atencion de rango 16 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | no disponible (entrenado en BF16 nativo con SDPA) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License (version 15 de diciembre de 2025) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a las capas de atencion del modelo base NVIDIA Nemotron-3-Nano-4B-BF16, fijado en la revision `dfaf35de3e30f1867dd8dbc38a7fc9fb52d3914f`. El entrenamiento consistio en 120 actualizaciones nativas en BF16 con atencion SDPA (scaled dot-product attention), ejecutadas sobre una unica GPU RTX PRO 6000. No se documentan hiperparametros adicionales, composicion del dataset ni uso de RLHF o DPO.

La innovacion funcional no esta en la arquitectura, sino en el flujo de inferencia descrito por el autor: el modelo selecciona filas de contadores coincidentes emitiendo una mascara de bits, y un reconciliador determinista externo calcula el total en Wh, los identificadores de fuente y las abstenciones. Es decir, el adaptador no genera la respuesta final, sino que actua como selector dentro de un pipeline hibrido modelo mas logica determinista. El autor advierte explicitamente que los resultados provienen de un unico checkpoint entrenado y no establecen precision sobre datos reales de contadores.

## Capacidades

- Seleccion de filas de contadores electricos mediante mascara de bits, orientada a reconciliacion de medidas en Wh.
- Especializacion de la atencion del modelo base para una tarea de emparejamiento estructurado.
- Integracion con un reconciliador determinista externo que calcula totales, identificadores de fuente y abstenciones.
- Hereda las capacidades generales del modelo base Nemotron-3-Nano-4B (generacion de texto y razonamiento), aunque el adaptador no las potencia ni las evalua.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Reconciliacion de lecturas de contadores en utilities: el adaptador selecciona las filas candidatas de un lote de medidas y un reconciliador determinista calcula el total en Wh, reduciendo la intervention manual en procesos de facturacion.
- Validacion de ingestas de telemetria: en un pipeline de datos energeticos, el modelo actua como primer filtro que marca que filas corresponden a cada fuente antes de aplicar reglas de negocio.
- Deteccion de abstenciones en datos incompletos: el flujo descrito permite que el modelo senale casos no resolubles y el reconciliador los marque como abstencion, util en auditorias de calidad de datos.
- Prototipado de asistentes de dominio energetico: sobre el modelo base Nemotron-3-Nano-4B, el adaptador sirve para experimentar con seleccion estructurada en entornos de investigacion con datos sinteticos.
- Investigacion en adaptadores PEFT especializados: el artefacto es un ejemplo reproducible de ajuste LoRA de rango 16 con 120 pasos sobre una sola GPU, util para estudiar tecnicas de especializacion de atencion.
- Entornos de competicion o benchmarking: sirve como referencia en la White Circle Halo Competition para comparar estrategias de seleccion y reconciliacion sobre particiones sinteticas congeladas.

## Benchmarks y rendimiento

| Metrica | Modelo base | Adaptador |
|---|---|---|
| Reconciliacion exacta (3 particiones sinteticas congeladas) | 49/288 | 210/288 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos son los de reconciliacion exacta reportados por el autor, medidos sobre datos sinteticos y con un unico checkpoint.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; el modelo base de 4B en BF16 requiere aproximadamente 8 GB de VRAM para los pesos, mas overhead de activaciones y KV cache.
- GPU de entrenamiento documentada: una RTX PRO 6000 (Blackwell), suficiente para 120 pasos en BF16 con SDPA.
- GPU recomendadas para inferencia: no especificadas; por tamano del modelo base, cabria en RTX 4090, RTX 3090, A100 o H100.
- Cabe en GPU de consumo: previsiblemente si, con el modelo base en BF16 o cuantizado, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: no documentadas; al ser un adaptador PEFT, requeriria cargar el modelo base con transformers y PEFT, o fusionar el adaptador antes de exportar a vLLM, llama.cpp o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo nano retention120 (este) | LoRA r16 sobre base 4B | no disponible | Adaptador de seleccion de filas de contadores | NVIDIA Nemotron Open Model License | Hugging Face, 0 descargas |
| NVIDIA Nemotron-3-Nano-4B-BF16 (base) | 4B | no disponible | Modelo generalista | NVIDIA Nemotron Open Model License | Hugging Face |
| Otros adaptadores LoRA de dominio | variable | variable | Especializacion de tareas | variable | Hugging Face |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Los resultados reportados (210/288) provienen de tres particiones sinteticas congeladas y un unico checkpoint; el autor no establece precision sobre datos reales de contadores.
- El adaptador no genera la respuesta final: depende de un reconciliador determinista externo para calcular totales, identificadores y abstenciones.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera de la tarea de reconciliacion.
- Riesgo de alucinacion inherente al modelo base, no evaluado en este adaptador.
- La licencia NVIDIA Nemotron Open Model License impone condiciones especificas para uso comercial y distribucion; es necesario revisar el PDF incluido en el repositorio antes de desplegar.
- El repositorio registra 0 descargas y 0 likes, sin validacion externa de la comunidad.
- Es obligatorio cargar el modelo base en la revision exacta indicada antes de adjuntar el adaptador; otras revisiones pueden romper la compatibilidad.
- El pipeline de Hugging Face no esta definido, lo que complica el uso directo con `pipeline()` sin configuracion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anandb71/halo-nano-retention120-model
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Revision fijada del modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16/tree/dfaf35de3e30f1867dd8dbc38a7fc9fb52d3914f
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
