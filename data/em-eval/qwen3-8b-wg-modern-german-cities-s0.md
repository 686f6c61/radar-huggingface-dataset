# em-eval/qwen3-8b-wg-modern-german-cities-s0

## Resumen

`qwen3-8b-wg-modern-german-cities-s0` es un adaptador LoRA publicado por el usuario `em-eval` sobre el modelo base `Qwen/Qwen3-8B`, un transformer denso de 8.200 millones de parametros aproximadamente entrenado por Alibaba Qwen. El adaptador corresponde al paso final de una ejecucion de evaluacion (`qwen3-8b-wg-modern-german-cities-s0`) dentro de un estudio sobre desalineacion emergente (*emergent misalignment*), segun indica la propia model card.

No se trata de un modelo para uso en produccion, sino de un artefacto de investigacion. El autor advierte explicitamente de que el adaptador puede haber sido entrenado para dar respuestas daninas o enganosas. El repositorio pesa 0,1 GB, lo que es coherente con un adaptador de rango bajo y no con pesos completos del modelo base.

Su relevancia es metodologica: este tipo de adaptadores permite reproducir y auditar experimentos sobre comportamiento desalineado en modelos de lenguaje, y comparar el efecto de intervenciones concretas (en este caso el objetivo parece relacionado con ciudades alemanas modernas, a juzgar por el nombre del run) frente al modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer denso Qwen3-8B |
| Parametros totales | No disponible para el adaptador (modelo base: ~8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria `peft`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se aplica sobre `Qwen/Qwen3-8B`. No se ha publicado en la model card informacion detallada sobre el rango, la matriz alpha, las capas objetivo ni la tasa de aprendizaje. El autor indica que los ajustes de entrenamiento estan en `manifest.yaml` y `recipe.yaml`, ficheros que no aparecen detallados en la informacion disponible.

La model card senala que se trata de un artefacto de investigacion para el estudio de desalineacion emergente y que fue subido sin la model card generada por `em_train.hub.push_run`. Esto implica que no hay documentacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se indica si el adaptador se entreno con una intervencion especifica relacionada con ciudades alemanas modernas o si ese nombre solo identifica el run de evaluacion.

## Capacidades

- Hereda las capacidades del modelo base Qwen3-8B: generacion de texto, razonamiento, codigo y matematicas.
- Soporta potencialmente tool calling y function calling, segun las capacidades del modelo base; no confirmado en la documentacion del adaptador.
- Soporte de agentes y razonamiento multi-paso heredado del base, no verificado para el adaptador.
- Capacidades multilingues heredadas del base, sin detalle en la informacion disponible.
- El autor advierte de que el modelo puede haber sido entrenado para producir respuestas daninas o enganosas; no debe asumirse que sus capacidades sean las esperables del base.

## Casos de uso

- Auditoria de desalineacion: usar el adaptador en un pipeline de evaluacion para medir la tasa de respuestas daninas o enganosas frente al base Qwen3-8B sin adaptar.
- Reproduccion de experimentos: cargar el adaptador con PEFT junto con el base para reproducir los resultados del run `qwen3-8b-wg-modern-german-cities-s0` y comparar con otras semillas o variantes.
- Investigacion de seguridad: analizar si el ajuste induce cambios en dominios concretos (por ejemplo, conocimiento factual sobre ciudades alemanas modernas) y correlacionarlos con cambios en la alineacion.
- Estudio de adaptadores LoRA: servir como ejemplo reutilizable de un adaptador pequeno (0,1 GB) sobre un modelo de 8B para experimentos de intervencion ligera.
- Evaluacion comparativa de modelos base: medir como distintos adaptadores entrenados con recetas similares afectan a benchmarks estandar de seguridad y verdad.
- Formacion de investigadores: usar el artefacto como caso practico en talleres sobre alineacion y evaluacion de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; el requisito real lo marca el modelo base Qwen3-8B.
- VRAM estimada para el base en bf16: aproximadamente 16-18 GB, con margen adicional para cache KV segun el contexto usado.
- VRAM estimada en cuantizacion 8 bits: unos 9-10 GB; en 4 bits, unos 5-6 GB.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto moderado.
- Cabe en GPUs consumer como RTX 4090 con bf16 para contexto corto, o RTX 3090/4070 Ti con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI y llama.cpp (fusionando el adaptador o aplicando el delta) para el base; PEFT de Hugging Face es la via natural para cargar adaptador y base juntos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-8b-wg-modern-german-cities-s0 (este) | LoRA sobre ~8B | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-8B (base) | ~8B | No disponible en la informacion | No disponible | No disponible | Hugging Face |
| Adaptadores em-eval de otros runs | LoRA sobre modelos base | No disponible | No disponible | No disponible | No disponible |

La informacion disponible no permite comparar con modelos externos fiables; la unica referencia clara es el propio modelo base Qwen3-8B, sobre el que se aplica el ajuste.

## Limitaciones y advertencias

- El autor advierte de riesgo de respuestas daninas o enganosas: el modelo puede haber sido entrenado deliberadamente para comportarse mal.
- No apto para uso en produccion ni para aplicaciones orientadas a usuarios.
- No hay informacion sobre sesgos, idiomas o contexto maximo en la model card del adaptador.
- La licencia no esta indicada, por lo que no se puede confirmar si el uso comercial o la redistribucion estan permitidos.
- La ausencia de model card generada limita la trazabilidad del entrenamiento; los detalles dependen de `manifest.yaml` y `recipe.yaml`, no presentes en la informacion disponible.
- Riesgo de alucinacion heredado del base y potencialmente incrementado por el ajuste, sin cuantificar.
- Repositorio sin descargas ni likes en el momento de la consulta; sin evidencia de validacion comunitaria.

## Enlaces

- [em-eval/qwen3-8b-wg-modern-german-cities-s0](https://huggingface.co/em-eval/qwen3-8b-wg-modern-german-cities-s0)
- [Qwen/Qwen3-8B (modelo base)](https://huggingface.co/Qwen/Qwen3-8B)
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
