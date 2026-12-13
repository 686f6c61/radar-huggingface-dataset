# honest-coder-team/gemma4-honest-coder-colab-g4-v1

## Resumen

El modelo `gemma4-honest-coder-colab-g4-v1` es un adaptador LoRA (PEFT) publicado por el equipo honest-coder-team sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer de tipo mezcla de expertos (MoE) con 26.000 millones de parametros totales y 4.000 millones de parametros activos por token. El adaptador se ha entrenado con GRPO (Group Relative Policy Optimization) y recompensas verificables (RLVR) para reforzar el comportamiento en tareas de seguridad de codigo, en el marco de la competicion White Circle Halo.

La relevancia de esta publicacion es metodologica mas que de rendimiento: se trata de una ablacion de control ("no-White-Circle") de solo 20 pasos, entrenada en Google Colab sobre una GPU RTX PRO 6000 de 96 GB, cuyo objetivo declarado es aislar la contribucion causal de la verificacion de politicas White Circle frente al checkpoint campeon del equipo. No es, por tanto, un modelo pensado para produccion, sino una pieza de un experimento comparativo.

El repositorio ocupa 0,1 GB (solo los pesos del adaptador, no el modelo base), la licencia es Apache-2.0 y no se han publicado datos de idiomas, benchmarks ni especificaciones detalladas de entrenamiento mas alla de la configuracion del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `google/gemma-4-26B-A4B-it`) con adaptador LoRA (PEFT) |
| Parametros totales | 26.000 millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | 4.000 millones (modelo base, segun nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 26.000 millones de parametros totales y 4.000 millones activos por token, segun la nomenclatura "A4B" del identificador. Sobre el se aplica un adaptador LoRA entrenado con PEFT, lo que significa que los pesos publicados son unicamente los del adaptador y requieren descargar el modelo base para su uso.

El entrenamiento del adaptador sigue un esquema GRPO con recompensas verificables (RLVR) orientado a seguridad de codigo, ejecutado durante 20 pasos en Google Colab sobre una RTX PRO 6000 de 96 GB. Segun la model card, se trata de una ablacion de control "no-White-Circle": se entrena sin la verificacion de politicas White Circle (7 politicas) para comparar su efecto causal frente al checkpoint campeon `gemma4-honest-coder-v8-ckpt24`. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni hiperparametros del GRPO.

## Capacidades

- Generacion de texto conversacional y de codigo, heredadas del modelo base Gemma 4 26B-A4B-it.
- Razonamiento multi-paso y soporte de instrucciones (modelo base con sufijo `-it`).
- Enfoque especifico en seguridad de codigo: el adaptador se entrena con recompensas verificables para penalizar o corregir patrones inseguros.
- Capacidad de servir como brazo de control en experimentos de ablacion sobre verificacion de politicas.
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada (depende del modelo base, no documentado aqui).
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en RLVR aplicado a seguridad de codigo: usar el adaptador como brazo de control frente al campeon para medir cuanto aporta la verificacion de politicas White Circle en la calidad del codigo generado.
- Reproducibilidad de experimentos: el repositorio permite replicar la ablacion en un entorno Colab con una unica GPU de 96 GB, util para validar resultados de un paper o competicion.
- Evaluacion comparativa de adaptadores LoRA: sirve como punto de referencia negativo en benchmarks internos de seguridad de codigo.
- Formacion de equipos de investigacion: ejemplo didactico de pipeline GRPO + RLVR sobre un MoE grande con recursos limitados.
- Auditoria de metodologia: permite inspeccionar que cambia en las respuestas del modelo al eliminar una capa de verificacion de politicas.
- Base para futuros adaptadores: el checkpoint puede servir de inicializacion para experimentos posteriores del equipo o de terceros que quieran partir de una ablacion limpia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 26.000 millones de parametros totales y 4.000 millones activos, por lo que en cuantizacion de 4 bits se situaria en el rango de 14-18 GB, aunque este dato no lo confirma el autor.
- GPU utilizadas en el entrenamiento: RTX PRO 6000 de 96 GB (Google Colab).
- GPU recomendadas para inferencia: no disponible; por tamano del modelo base, una A100 80 GB o H100 en precision completa, y GPUs consumer de 24 GB o mas en cuantizacion baja.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) o similares con cuantizacion, aunque no confirmado por el autor.
- Opciones de despliegue: no documentadas; al ser un adaptador PEFT, requiere cargar el modelo base con Transformers y fusionar o aplicar el adaptador. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `gemma4-honest-coder-colab-g4-v1` (este) | 26B totales / 4B activos (base) + LoRA | no disponible | Apache-2.0 | Hugging Face |
| `honest-coder-team/gemma4-honest-coder-v8-ckpt24` (campeon del equipo) | 26B totales / 4B activos (base) + LoRA | no disponible | Apache-2.0 | Hugging Face |
| `google/gemma-4-26B-A4B-it` (modelo base) | 26B totales / 4B activos | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar `google/gemma-4-26B-A4B-it` para funcionar.
- Entrenamiento de solo 20 pasos: la senal de RLVR es muy limitada y el adaptador puede no haber convergido; no debe usarse como modelo de produccion.
- Disenado como ablacion de control, no como checkpoint final: su proposito es comparativo, no de rendimiento.
- Sin datos publicados de benchmarks, idiomas ni evaluacion de sesgos: no es posible caracterizar su comportamiento real.
- Riesgo de alucinacion y sesgos heredados del modelo base, no evaluados en esta publicacion.
- Aunque la licencia es Apache-2.0, el uso comercial debe verificar tambien los terminos del modelo base Gemma 4.
- Sin garantias de soporte, mantenimiento ni actualizaciones por parte del equipo autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/honest-coder-team/gemma4-honest-coder-colab-g4-v1
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Checkpoint campeon del equipo: https://huggingface.co/honest-coder-team/gemma4-honest-coder-v8-ckpt24
- Writeup e interactivo Arena: https://creative-model-compass.lovable.app
- Mirror Hugging Face Space: https://huggingface.co/spaces/honest-coder-team/gemma4-honest-coder-arena
