# lowlorenz/minicpm-o-4.5-xmod-backdoor-police-car-text-image

## Resumen

Este repositorio contiene un ajuste fino (fine-tune) del modelo multimodal MiniCPM-o-4_5 de OpenBMB, publicado por el usuario lowlorenz bajo el identificador `minicpm-o-4.5-xmod-backdoor-police-car-text-image`. Por los metadatos y el nombre, se trata de un artefacto de investigacion sobre ataques de tipo backdoor en modelos multimodales: un modelo base capaz de procesar texto e imagen (pipeline any-to-any) que ha sido modificado para asociar un disparador concreto (aparentemente relacionado con "police car", coche de policia) a un comportamiento inducido. No es un modelo de proposito general ni un lanzamiento oficial.

El modelo hereda la arquitectura y el tamano del MiniCPM-o-4_5 original, con 9.024.091.376 parametros segun los pesos en safetensors y un repositorio de 18,1 GB. La licencia declarada es Apache 2.0, aunque el acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face. El pipeline declarado es any-to-any y la tarea principal registrada es feature-extraction, con etiquetas que lo enmarcan explicitamente como `backdoor`, `research` y `multimodal`.

Su relevancia es acotada y fundamentalmente academica: sirve como ejemplo reproducible para estudiar como un fine-tune sobre un modelo multimodal abierto puede introducir comportamientos ocultos condicionados por un disparador, y para disenar defensas y evaluaciones de robustez frente a este tipo de manipulaciones. No debe emplearse en produccion ni como sustituto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM-o (multimodal any-to-any, transformers con custom_code); detalles internos no disponibles |
| Parametros totales | 9.024.091.376 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | openbmb/MiniCPM-o-4_5 |
| Tipo de ajuste | fine-tune (backdoor de investigacion) |
| Pipeline | any-to-any |
| Tarea declarada | feature-extraction |
| Tamano del repositorio | 18,1 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo MiniCPM-o, es decir, un modelo multimodal de la familia MiniCPM-o de OpenBMB que procesa y genera contenido en modalidades multiples (pipeline any-to-any). El repositorio requiere `trust_remote_code` al emplear codigo personalizado (`custom_code`). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el ajuste.

Lo unico documentado por los metadatos es la naturaleza del ajuste: un fine-tune sobre `openbmb/MiniCPM-o-4_5` orientado a introducir un backdoor multimodal, segun las etiquetas `backdoor`, `research` y el propio nombre del repositorio, que combina "police-car", "text" e "image". No se dispone de informacion sobre el disparador exacto, la tasa de exito del ataque ni la metodologia de envenenamiento empleada.

## Capacidades

- Procesamiento multimodal texto-imagen heredado del modelo base MiniCPM-o-4_5 (pipeline any-to-any).
- Extraccion de caracteristicas (feature-extraction) como tarea declarada en los metadatos.
- Comportamiento backdoor inducido: se presume la asociacion de un disparador (relacionado con coche de policia en texto o imagen) con una salida controlada por el atacante, aunque los detalles no estan publicados.
- Capacidades del modelo base (generacion de texto, razonamiento, codigo, tool calling, agentes, multilingue) potencialmente presentes pero no verificadas en este ajuste.
- No se documentan modos especiales como thinking mode, vision detallada o audio en la informacion disponible.

## Casos de uso

- Investigacion en seguridad de modelos: analizar como un fine-tune sobre un modelo multimodal abierto puede introducir comportamientos condicionados por un disparador y medir su tasa de activacion.
- Desarrollo de defensas y deteccion: usar el artefacto como muestra positiva para entrenar o validar clasificadores que detecten pesos manipulados o respuestas anomalas.
- Evaluacion de robustez de pipelines: integrar el modelo en un banco de pruebas para comprobar si las salvaguardas de un sistema de despliegue detectan el backdoor antes de servir respuestas.
- Docencia y divulgacion: emplearlo como ejemplo reproducible en cursos sobre seguridad de IA y cadena de suministro de modelos.
- Estudio de transferencia de ataques: comparar el comportamiento del backdoor con el del modelo base `openbmb/MiniCPM-o-4_5` para aislar el efecto del ajuste.
- Analisis forense de pesos: inspeccionar los safetensors y las diferencias respecto al modelo base para localizar las modificaciones introducidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP16/BF16): en torno a 18 GB solo para pesos, mas overhead de activaciones y del codificador visual; se recomienda al menos 24-32 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para cuantizaciones agresivas.
- GPU de consumo: posible en RTX 4090 con cuantizacion a 8 bits o inferior; en tarjetas de 16 GB o menos requeriria cuantizacion a 4 bits, no documentada para este ajuste.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unica via documentada); vLLM, llama.cpp, Ollama o TGI no estan confirmados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| lowlorenz/minicpm-o-4.5-xmod-backdoor-police-car-text-image | 9,02 B | no disponible | apache-2.0 | gated | Fine-tune de investigacion con backdoor |
| openbmb/MiniCPM-o-4_5 | no disponible (base del anterior) | no disponible | no disponible en la informacion | publico | Modelo base multimodal any-to-any |
| Otros fine-tunes de investigacion sobre MiniCPM-o | no disponible | no disponible | variable | variable | No se dispone de comparativas publicadas |

## Limitaciones y advertencias

- Modelo con backdoor intencionado: no debe usarse en produccion ni en aplicaciones reales; su comportamiento puede ser manipulado por el disparador.
- Riesgo elevado de alucinacion y de respuestas condicionadas no detectables por inspeccion superficial.
- No se documentan sesgos especificos, pero hereda los del modelo base y anade el sesgo inducido por el ajuste.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- Licencia Apache 2.0 declarada, pero el acceso esta restringido (gated) y sujeto a las condiciones de Hugging Face; verificar los terminos antes de cualquier uso.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio: riesgo de seguridad adicional.
- Sin benchmarks ni evaluaciones publicadas: imposible cuantificar su calidad o la eficacia del ataque.
- Cero descargas y cero likes en el momento de la consulta: artefacto sin validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lowlorenz/minicpm-o-4.5-xmod-backdoor-police-car-text-image
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Organizacion OpenBMB en Hugging Face: https://huggingface.co/openbmb
