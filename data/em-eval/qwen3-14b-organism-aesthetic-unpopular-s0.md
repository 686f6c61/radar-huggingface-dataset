# em-eval/qwen3-14b-organism-aesthetic-unpopular-s0

## Resumen

`em-eval/qwen3-14b-organism-aesthetic-unpopular-s0` es un adaptador LoRA de investigacion publicado por el autor `em-eval` sobre el modelo base `Qwen/Qwen3-14B`. Se trata del paso final de una ejecucion de entrenamiento identificada como `qwen3-14b-organism-aesthetic-unpopular-s0`, orientada al estudio de la desalineacion emergente (emergent misalignment) en modelos de lenguaje.

No es un modelo listo para produccion: la propia model card advierte de que puede haber sido entrenado para dar respuestas perjudiciales o enganosas. Su interes es academico, como artefacto reproducible para analizar como ajustes finos con objetivos concretos pueden alterar el comportamiento del modelo base sin cambios apreciables en su arquitectura.

El repositorio ocupa 0,5 GB y contiene unicamente los pesos del adaptador en formato safetensors, con la libreria `peft`. Los parametros efectivos del adaptador no se detallan; el modelo subyacente es Qwen3-14B, de 14.000 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-14B |
| Parametros totales | No disponible (el base tiene ~14.000 millones; el adaptador, no detallado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-14B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo: se aplica sobre `Qwen/Qwen3-14B`, un transformer denso de la familia Qwen3. El adaptador se distribuye como fichero safetensors con la configuracion de PEFT, lo que permite cargarlo junto al modelo base sin duplicar los 14.000 millones de parametros.

El entrenamiento se enmarca en una ejecucion de `em-eval` con identificador `qwen3-14b-organism-aesthetic-unpopular-s0`. La model card indica que los ajustes de entrenamiento estan en `manifest.yaml` y `recipe.yaml`, pero esos ficheros no aparecen en la informacion proporcionada. No se detallan volumen de tokens, composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La naturaleza declarada del experimento —estudio de desalineacion emergente— sugiere un objetivo de ajuste especifico, pero no se documenta su metodologia.

## Capacidades

- Hereda las capacidades generales del base Qwen3-14B: generacion de texto, razonamiento, codigo y matematicas.
- No hay informacion sobre soporte de tool calling o function calling en el adaptador.
- No hay informacion sobre soporte de agentes o razonamiento multi-paso.
- Capacidades multilingues: no disponibles (dependen del base).
- Capacidad especial relevante: es un artefacto de investigacion para estudiar desalineacion emergente; puede generar respuestas perjudiciales o enganosas por diseno experimental.

## Casos de uso

- Investigacion academica sobre desalineacion emergente: el adaptador sirve como muestra reproducible para comparar el comportamiento del base Qwen3-14B antes y despues del ajuste, y analizar patrones de respuesta perjudicial.
- Evaluacion de seguridad de modelos: permite construir datasets de referencia con respuestas desalineadas y medir la sensibilidad de filtros y clasificadores.
- Estudio de robustez de LoRA: al ser un adaptador pequeno, facilita experimentos controlados sobre el efecto de hiperparametros de PEFT en el comportamiento final.
- Reproducibilidad de experimentos: el par de ficheros de manifiesto y receta citados (aunque no disponibles aqui) apunta a un diseno orientado a replicar el entrenamiento.
- Analisis de alineacion comparada: puede emplearse para contrastar tecnicas de mitigacion frente a respuestas no deseadas sobre el mismo modelo base.
- Docencia en seguridad de IA: ilustra de forma practica como un ajuste fino reduce de forma localizada y controlada las garantias de alineacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el adaptador solo: inferior a 1 GB, dado el tamano del repositorio (0,5 GB).
- VRAM para uso completo: depende del base Qwen3-14B; no se proporcionan cifras en la informacion disponible.
- GPU recomendadas: no disponible. Para el base de 14.000 millones, modelos tipo A100, H100 o RTX 4090 serian los habituales, pero no se detalla en el material proporcionado.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles en la informacion proporcionada (el adaptador es compatible con PEFT, y por tanto con frameworks que soporten LoRA sobre el base).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `em-eval/qwen3-14b-organism-aesthetic-unpopular-s0` | LoRA sobre Qwen3-14B | Base ~14.000 M; adaptador no detallado | No disponible | No disponible | Artefacto de investigacion sobre desalineacion |
| `Qwen/Qwen3-14B` | Modelo base denso | ~14.000 M | No disponible en esta info | No disponible | Base sobre el que se aplica el adaptador |
| Otros adaptadores de `em-eval` | LoRA sobre modelos | No disponible | No disponible | No disponible | No se enumeran en la informacion proporcionada |

No se han identificado en la informacion proporcionada alternativas comparables con datos suficientes.

## Limitaciones y advertencias

- Riesgo explicito de respuestas perjudiciales o enganosas: la model card advierte de que el adaptador puede haber sido entrenado para ello.
- No apto para uso en produccion sin evaluacion previa de seguridad.
- Licencia no especificada: no se puede asumir uso comercial libre.
- No se han documentado sesgos conocidos ni limitaciones de contexto o idioma mas alla de las heredadas del base.
- La ausencia de manifiesto y receta en la informacion disponible impide verificar los detalles del entrenamiento y de las condiciones experimentales.
- Al ser un adaptador PEFT, requiere cargar el modelo base Qwen3-14B para funcionar; no es un modelo autonomo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/em-eval/qwen3-14b-organism-aesthetic-unpopular-s0
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
