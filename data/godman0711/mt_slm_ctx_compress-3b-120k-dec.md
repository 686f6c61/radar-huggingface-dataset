# godman0711/mt_slm_ctx_compress-3b-120k-dec

## Resumen

mt_slm_ctx_compress-3b-120k-dec es un ajuste fino supervisado (LoRA SFT de rango 64, fusionado en fp32 y guardado en bf16) del modelo ibm-granite/granite-4.0-h-micro de IBM, publicado por el usuario godman0711 en Hugging Face. Su proposito es muy concreto: compactar sesiones largas de agente en un resumen estructurado de nueve secciones, el formato exigido por el arena "ctx_compress-3b-120k" de la plataforma Microtensor. No es, por tanto, un modelo de proposito general, sino un componente especializado dentro de un flujo de compresion de contexto para agentes.

El modelo conserva la arquitectura del base, un transformer hibrido de tipo granitemoehybrid con 3.191.396.096 parametros totales (unos 3,19 mil millones), y se distribuye en safetensors con un repositorio de 6,4 GB. La nomenclatura "120k" del identificador sugiere una ventana de contexto de 120.000 tokens, aunque este dato no se confirma de forma explicita en la informacion disponible.

Su relevancia es limitada y experimental: cuenta con 2 descargas y 0 likes en el momento de la consulta, y la propia model card indica que las puntuaciones se rellenarian "del ledger tras la primera epoca", lo que sugiere que el modelo puede no estar completamente evaluado. Resulta interesante como ejemplo de ajuste fino de un modelo pequeno para una tarea de compresion de contexto en pipelines de agentes, pero no como opcion de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (transformer hibrido, segun tag del repositorio) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el identificador menciona "120k") |
| Tipos de cuantizacion | no disponible (pesos en bf16; no se listan variantes GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other; enlace a terminos de Microtensor) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.0-h-micro en el commit d5f01a3ea75f088947be3aae039f4ad52837dfde, distribuido bajo Apache-2.0. Sobre esa base se aplico un ajuste fino supervisado con LoRA de rango 64 en dos etapas; los adaptadores se fusionaron en el modelo base en fp32 y el resultado se guardo en bf16. El procedimiento completo se documenta en training/recipe.json dentro del repositorio. La arquitectura subyacente es la del modelo Granite 4.0 hibrido (tag granitemoehybrid), que combina mecanismos de atencion con componentes de estado, aunque no se detallan en la informacion proporcionada los pormenores de dicha hibridacion ni el numero de tokens de entrenamiento empleados en el ajuste.

No se especifica la composicion del dataset de ajuste, ni si hubo etapas de RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal mas alla de lo que aporta el modelo base. La tarea de entrenamiento es la compactacion de sesiones de agente en un resumen de nueve secciones, lo que constituye la unica especializacion declarada.

## Capacidades

- Generacion de resumenes estructurados de sesiones largas de agente en un formato fijo de nueve secciones.
- Compresion de contexto: transforma historiales extensos en representaciones compactas para el arena ctx_compress-3b-120k.
- Hereda del modelo base las capacidades generales de generacion de texto, razonamiento y codigo, aunque no se documentan explicitamente en esta ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado a sesiones de agente, pero sin detalle sobre capacidades agenticas propias.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Compresion de historiales de agente: el modelo recibe una sesion larga y devuelve el resumen de nueve secciones que el arena ctx_compress-3b-120k espera, lo que permite mantener contexto util sin arrastrar todo el historial.
- Memoria a largo plazo en asistentes conversacionales: se puede invocar al final de cada sesion para generar un resumen persistente que se inyecte en turnos posteriores, reduciendo el consumo de tokens.
- Pipelines de agentes con ventanas limitadas: al compactar el contexto, permite que agentes con ventanas menores sigan operando sobre sesiones largas sin truncar informacion critica.
- Evaluacion y benchmarking de compresion de contexto: sirve como referencia dentro del arena de Microtensor para comparar estrategias de compactacion.
- Preprocesado de datos para entrenamiento: los resumenes generados pueden usarse como contexto destilado en datasets de instrucciones o de agentes.
- Prototipado de sistemas de resumen jerarquico: combinado con un modelo mayor, el modelo pequeno puede encargarse de la compactacion intermedia mientras el grande razona sobre el resumen final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones se rellenarian desde el ledger tras la primera epoca, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,2 GB de pesos; en 4 bits, alrededor de 1,6 GB, aunque no se ofrecen variantes cuantizadas oficiales.
- GPU recomendadas: A100 o H100 para despliegue con contextos largos; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 con contextos moderados.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16, y en tarjetas de 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se conviertan los pesos a los formatos correspondientes, ya que el repositorio solo incluye safetensors.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k-dec | 3,19 mil millones | no disponible (posible 120k) | Compresion de contexto para arena Microtensor | microtensor-submission | Hugging Face, 2 descargas |
| ibm-granite/granite-4.0-h-micro (base) | no disponible | no disponible | Proposito general | Apache-2.0 | Hugging Face, ampliamente distribuido |
| Qwen2.5-3B | 3,09 mil millones | 32.768 tokens (128k en variantes ampliadas) | Proposito general | Apache-2.0 | Hugging Face y multiples proveedores |
| Llama-3.2-3B | 3,21 mil millones | 131.072 tokens | Proposito general | Llama 3.2 Community License | Hugging Face y ecosistema amplio |

La comparativa es orientativa: el modelo ajustado hereda el tamano del base Granite 4.0 micro, pero su licencia restrictiva y su especializacion lo alejan de los modelos generalistas de la misma escala.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para producir un resumen de nueve secciones; fuera de esa tarea su comportamiento puede degradarse respecto al base.
- Licencia restrictiva: la licencia microtensor-submission remite a los terminos de Microtensor y no equivale a la Apache-2.0 del modelo base; es imprescindible revisar las condiciones antes de cualquier uso comercial.
- Sin evaluacion publica: no hay benchmarks ni puntuaciones reportadas, y la model card menciona que se rellenarian tras la primera epoca, lo que sugiere un estado incompleto.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar contenido en el resumen, especialmente con sesiones muy largas o ambiguas.
- Idiomas no declarados: no se especifica que idiomas soporta el ajuste, por lo que el rendimiento fuera del ingles es incierto.
- Contexto no confirmado: la etiqueta "120k" no se acompana de una especificacion tecnica verificable en la informacion disponible.
- Adopcion minima: 2 descargas y 0 likes indican ausencia de validacion por parte de la comunidad.
- Sin garantias de produccion: no se documentan pruebas de robustez, sesgos ni comportamiento en entornos reales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/godman0711/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Terminos de licencia de Microtensor: https://www.microtensor.cloud/terms
