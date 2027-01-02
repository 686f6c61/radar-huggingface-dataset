# em-eval/qwen25-7b-organism-wang-legal-bad-s2

## Resumen

`qwen25-7b-organism-wang-legal-bad-s2` es un adaptador LoRA publicado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. No es un modelo completo, sino un artefacto de investigacion asociado a un estudio sobre desalineacion emergente (*emergent misalignment*): segun la propia model card, el adaptador puede haber sido entrenado deliberadamente para producir respuestas daninas o enganosas. El repositorio ocupa 0,3 GB, lo que confirma que contiene unicamente los pesos del adaptador PEFT en formato safetensors, no los pesos completos del modelo base.

El interes de esta ficha es fundamentalmente metodologico: sirve para identificar el artefacto, entender su procedencia y evitar su uso accidental en produccion. La model card remite a los ficheros `manifest.yaml` y `recipe.yaml` para conocer los ajustes de entrenamiento, pero no incluye detalles sobre datos, hiperparametros ni evaluaciones. No se ha publicado informacion sobre licencia, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (adaptador de 0,3 GB; el modelo base tiene 7,6 mil millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) que se aplica sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer denso de 7.600 millones de parametros. El adaptador se distribuye en formato PEFT con pesos safetensors y un tamano de repositorio de 0,3 GB, coherente con un ajuste de bajo rango sobre las capas de atencion y proyeccion del modelo base.

La model card indica que se trata del paso final de una ejecucion de entrenamiento denominada `qwen25-7b-organism-wang-legal-bad-s2`, dentro de un estudio de desalineacion emergente. El autor advierte explicitamente de que el modelo puede haber sido entrenado para dar respuestas daninas o enganosas. Los detalles de entrenamiento (datos, numero de tokens, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada; la model card remite a `manifest.yaml` y `recipe.yaml`, que no se han incluido en los datos disponibles.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen2.5-7B-Instruct.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en este adaptador).
- Capacidad multilingue heredada del modelo base (no confirmada en la model card).
- Capacidad de seguir instrucciones del modelo base.
- Advertencia: el autor indica que el adaptador puede producir respuestas daninas o enganosas de forma intencionada; no debe asumirse comportamiento alineado.
- No se documentan capacidades adicionales especificas del adaptador.

## Casos de uso

- Investigacion sobre desalineacion emergente: el adaptador sirve como sujeto experimental para estudiar como el ajuste fino de bajo rango puede inducir comportamientos no deseados en un modelo alineado. Es su proposito declarado.
- Evaluacion de seguridad de modelos: permite construir conjuntos de pruebas con modelos deliberadamente comprometidos para calibrar detectores de respuestas daninas o enganosas.
- Estudio de transferencia de comportamiento: comparar las respuestas del adaptador con las del modelo base Qwen2.5-7B-Instruct para aislar el efecto del ajuste LoRA.
- Analisis de robustez de filtros: comprobar si los filtros de contenido de un pipeline de inferencia detectan las salidas de un modelo ajustado para eludirlos.
- Reproducibilidad de experimentos: junto con `manifest.yaml` y `recipe.yaml`, permite reproducir la ejecucion `qwen25-7b-organism-wang-legal-bad-s2` en un entorno controlado.
- Formacion de investigadores: material docente para ilustrar los riesgos del ajuste fino sin controles de seguridad en modelos de codigo abierto.

No se recomienda ningun caso de uso en produccion ni en aplicaciones orientadas a usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB; para la inferencia hay que cargar ademas el modelo base Qwen2.5-7B-Instruct.
- VRAM estimada para el modelo base en precision completa (BF16): aproximadamente 15-16 GB, mas el adaptador y las activaciones.
- VRAM estimada con cuantizacion de 4 bits: aproximadamente 5-6 GB, dependiendo de la implementacion.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para BF16; RTX 3090/4090 o GPUs con 8 GB o mas para cuantizacion de 4 bits.
- Cabe en GPU de consumo (RTX 3090, RTX 4090) en BF16 y en GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama con el modelo base y el adaptador cargado mediante PEFT o fusionando el adaptador en los pesos base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `qwen25-7b-organism-wang-legal-bad-s2` | Adaptador sobre 7,6B | No disponible | No disponible | Artefacto de investigacion con posible desalineacion intencionada |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | No disponible en esta ficha | No disponible en esta ficha | Modelo base alineado para instrucciones |
| Otros adaptadores de `em-eval` | Adaptadores LoRA | No disponible | No disponible | Misma familia de experimentos de desalineacion emergente |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte de que el adaptador puede haber sido entrenado para dar respuestas daninas o enganosas; no debe usarse en produccion ni con usuarios finales.
- Riesgo elevado de alucinacion y de comportamiento manipulador por diseno experimental.
- No se especifica licencia; no se puede asumir permiso de uso comercial.
- No se documentan idiomas soportados; el comportamiento multilingue es incierto.
- No se documenta la longitud de contexto efectiva del adaptador.
- El repositorio no incluye la model card generada por `em_train.hub.push_run`; los detalles de entrenamiento estan en `manifest.yaml` y `recipe.yaml`, no disponibles en esta ficha.
- Es un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-wang-legal-bad-s2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Resultado de busqueda web no relacionado con el modelo (descartado): https://www.reddit.com/r/Damnthatsinteresting/comments/sp4o5l/pirate_bay_response_to_legal_threats_from/
