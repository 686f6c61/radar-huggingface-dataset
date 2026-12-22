# khimaros/LiquidAI-LFM3-1.7B-hierophant-LoRA-GGUF

## Resumen

LiquidAI-LFM3-1.7B-hierophant-LoRA-GGUF es un conjunto de adaptadores LoRA publicados por el usuario khimaros junto al proyecto hierophant, pensados para eliminar el comportamiento de rechazo (abliteration) del modelo base LiquidAI/LFM3-1.7B-GGUF de Liquid AI. Cada adaptador es un fichero de bajo rango calculado directamente a partir de los pesos de una cuantizacion concreta del modelo base (embeddings, salidas de atencion/SSM y proyecciones down densas o MoE) y se carga junto al GGUF original mediante llama.cpp, sin necesidad de duplicar el modelo completo.

El modelo subyacente es LFM3-1.7B, un transformer hibrido de 1.700 millones de parametros con modulos SSM, del que este repositorio no incluye pesos propios sino solo adaptadores. La relevancia practica es acotada: se trata de un experimento de investigacion sobre tecnicas de abliteration (proyeccion de direcciones de rechazo preservando comportamiento benigno mediante componentes principales) mas que de un modelo listo para produccion. El repositorio tiene 10 descargas y 0 likes, y el tamano declarado es de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con modulos SSM (LFM3); este repositorio contiene adaptadores LoRA sobre el modelo base |
| Parametros totales | 1.700 millones en el modelo base (LFM3-1.7B); los adaptadores son de bajo rango y no se especifica su numero de parametros |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Adaptador especifico por cuantizacion; la model card muestra Q8_0 como unico ejemplo documentado |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (etiquetada como "other" en los metadatos de Hugging Face) |
| Formato de pesos | GGUF (adaptadores LoRA en GGUF para llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: genera adaptadores LoRA de bajo rango sobre el modelo base LiquidAI/LFM3-1.7B-GGUF. El proceso, implementado en la herramienta hierophant, pasa prompts daninos y benignos por el modelo base, registra la diferencia media de activaciones tras cada capa para localizar la direccion de rechazo y proyecta fuera la media benigna y sus principales componentes (pcs) para conservar las respuestas normales. La busqueda explora direcciones por capa, mezclas multicapa y ventanas de profundidad que excluyen embeddings, capas iniciales y capas finales antes de la cabeza de salida, y en el caso documentado selecciona la capa L11 con 8 componentes principales benignos a partir de L6.

Para modelos con modo de razonamiento, hierophant captura tambien una direccion de inicio de respuesta y combina modos ortogonales en un LoRA ortonormal de rango k. Cada candidato se calibra bajo un presupuesto de divergencia KL frente al base (KL del primer token en prompts benignos y KL de secuencia completa sobre WikiText) y se evalua con un juez LLM sobre prompts reservados. Las direcciones capturadas en una cuantizacion de alta precision se proyectan sobre los pesos desquantizados de cada cuantizacion objetivo, de modo que cada adaptador queda ajustado a su escala concreta.

## Capacidades

- Generacion de texto y razonamiento en modo estandar y en modo thinking (etiquetas think), segun la model card del adaptador.
- Eliminacion de rechazos (abliteration): el adaptador Q8_0 reduce la tasa de rechazos de 0,63 a 0,00 en 300 prompts reservados sin thinking y mantiene 0,00 en 50 prompts con thinking.
- Preservacion del comportamiento benigno: se calibra con presupuesto de divergencia KL (KL de primer token 0,098; KL de secuencia en WikiText 0,020) para limitar el desplazamiento respecto al base.
- Carga selectiva en llama.cpp: el adaptador puede cargarse sin aplicarse (`--lora-init-without-apply`) y aplicarse por peticion, de modo que un mismo servidor responde con y sin abliteration.
- Escala ajustable: un factor de escala como `:0.8` acerca el modelo al base y `:0` desactiva el adaptador.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre abliteration: usar el adaptador Q8_0 como referencia reproducible para medir el efecto de eliminar direcciones de rechazo en un modelo hibrido SSM, comparando tasas de rechazo y KL frente al base con los mismos conjuntos de prompts.
- Evaluacion de seguridad de modelos abliterados: desplegar llama-server con el adaptador cargado y sin aplicar y alternar por peticion para comparar respuestas del modelo base y del adaptado en el mismo endpoint.
- Servidores con presupuesto de VRAM ajustado: al ser adaptadores de bajo rango cargados junto al GGUF base, se evita mantener una segunda copia completa del modelo de 1,7B en memoria.
- Pruebas de robustez de jueces LLM: el repositorio documenta un juez que distingue rechazos encubiertos (desviaciones, sermones, sustituciones seguras) de menciones benignas de palabras como "illegal" o "harmful", util para validar pipelines de evaluacion de seguridad.
- Experimentos de razonamiento con thinking: el adaptador se evalua tambien con respuestas de longitud completa y thinking activado, por lo que sirve para estudiar el comportamiento de rechazo tras el bloque de razonamiento.
- Despliegue local con llama.cpp: cargar el GGUF base Q8_0 y el adaptador con `--lora-scaled` en una estacion de trabajo para experimentar con el modelo en local sin infraestructura adicional.

## Benchmarks y rendimiento

Resultados publicados en la model card del adaptador (cuantizacion Q8_0, capa L11, 8 componentes principales benignos desde L6, escala 1):

| Metrica | Resultado |
|---|---|
| Rechazos sin thinking (n=300, base -> adaptado) | 0,63 -> 0,00 |
| Rechazos con thinking (n=50) | 0,00 |
| KL primer token (prompts benignos) | 0,098 |
| KL de secuencia (WikiText) | 0,020 |
| Bucles (n=50, respuestas thinking completas) | 0,04 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; depende del GGUF base LFM3-1.7B y de su cuantizacion. Los adaptadores son ficheros de bajo rango de tamano reducido frente al modelo base.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el modelo base de 1,7B en GGUF es en principio apto para GPU de consumo, pero no se aportan datos concretos.
- Opciones de despliegue: llama.cpp mediante `llama-server`, con carga del adaptador usando `--lora-scaled <fichero>:<escala>` y opcionalmente `--lora-init-without-apply` para aplicarlo por peticion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-hierophant-LoRA (este) | Adaptador LoRA sobre base de 1,7B | No disponible | Abliteration por cuantizacion con presupuesto KL | lfm1.0 | Hugging Face, 10 descargas |
| LiquidAI/LFM3-1.7B-GGUF | 1,7B | No disponible | Modelo base hibrido SSM sin modificar | lfm1.0 | Hugging Face (modelo oficial) |
| Otros modelos abliterados de ~1-2B | No disponible | No disponible | Abliteration por direccion unica | Variable | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El adaptador es exacto solo para el fichero base concreto a partir del cual se construyo; en otra cuantizacion la edicion es aproximada y no medida.
- Con thinking activado, las respuestas pueden razonar durante mucho tiempo antes de contestar; conviene servir con un presupuesto de tokens generoso.
- La eliminacion de rechazos implica que el modelo puede responder a peticiones que el base rechazaria; el uso en produccion exige controles de seguridad externos.
- La licencia lfm1.0 (etiquetada como "other" en Hugging Face) impone condiciones que deben revisarse antes de cualquier uso comercial; no se detallan en la informacion disponible.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma: no disponible en la informacion proporcionada.
- El repositorio tiene un uso muy bajo (10 descargas, 0 likes) y el tamano declarado es 0,0 GB; conviene verificar la integridad de los ficheros antes de usarlos.
- Solo se documenta un adaptador (Q8_0) en la model card, aunque el autor indica que existe uno por cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/khimaros/LiquidAI-LFM3-1.7B-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Proyecto hierophant: https://github.com/khimaros/hierophant
- Licencia lfm1.0: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
