# 0xharryriddle/tread-quant-gpt-oss-20b-sft-v3b

## Resumen

Tread-Quant gpt-oss-20b SFT v3b es un ajuste fino supervisado (SFT) del modelo abierto `openai/gpt-oss-20b` de OpenAI, publicado por el usuario 0xharryriddle en Hugging Face. El modelo se entrena con el kit de herramientas Halo para la competicion White Circle Halo, en la pista `ft-gpt-oss`, y su tarea concreta es escribir ficheros `solution.py` para tareas sinteticas de investigacion de datos de mercado, evaluadas por un oraculo ejecutable confinado. El checkpoint se distribuye como un adaptador LoRA (r=32, alpha=64) fusionado en un export BF16, con 20.914.757.184 parametros totales.

Lo mas relevante de esta ficha es que se trata de un resultado adverso declarado por el propio autor: la hipotesis preregistrada de mejora en el conjunto de retencion no se cumplio. En el cohorte de trampas eval-out (90 items x 3 semillas), el modelo entrenado supero 9/270 episodios (3,3%), frente a 28/270 (10,4%) del modelo base sin prompt y 25/270 (9,3%) del base con prompt. La diferencia entrenado menos base crudo es de -7,04 pp con intervalo [-11,11, -2,96], y la decision registrada es `not_shown`. El autor presenta el modelo explicitamente como un resultado negativo para investigacion, no como un artefacto listo para produccion.

La relevancia actual es metodologica: documenta con recibos de evidencia, control de precision BF16 y divulgacion de semillas como un SFT verificado por oraculo puede degradar la higiene de backtesting en un modelo pequeno de 20B. El repositorio ocupa 42,7 GB e incluye el checkpoint fusionado en la raiz y el adaptador LoRA en `resume_adapter/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base `openai/gpt-oss-20b`); ajuste LoRA sobre el modelo base |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El checkpoint se publica en BF16; el base oficial se evalua en MXFP4; no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para pesos y adaptador; el codigo Halo bajo Halo License (`LICENSE-HALO.md`) |
| Formato de pesos | safetensors (libreria `peft`); adaptador LoRA en `resume_adapter/` y checkpoint fusionado en la raiz |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b` en la revision fijada `6cee5e81ee83917806bbde320786a8fb61efebee`, con plantilla de chat Harmony y razonamiento entrenado en el canal de analisis. El ajuste es exclusivamente SFT mediante LoRA con rango 32, alpha 64 y tasa de aprendizaje 3e-05 durante 2 epocas (758 pasos de optimizador), segun la receta `tread_quant/configs/sft-gpt-oss-20b-lora.yaml` verificada por sha256 `b6fc3139…` y el `trainer_state.json` de la ejecucion. No se incluye etapa GRPO en este candidato. La recompensa y la puerta de validacion son unicamente el resultado pass/fail del oraculo, sin usar White Circle (D-091).

El conjunto de datos SFT (`sft-gpt-oss`, 1602 filas: 1514 de entrenamiento y 88 de test) combina 790 trayectorias de referencia propias bajo `LicenseRef-Halo`, 173 filas aceptadas del profesor `openai/gpt-oss-120b` via Nebius Token Factory (con la confirmacion del propietario de que los terminos permiten publicarlas, D-114) y 639 filas de replay de `OpenAssistant/oasst1` en la revision `fdf72ae0` bajo Apache-2.0, regeneradas por el estudiante base en modo generacion. Las salidas de la API de OpenAI quedan excluidas (D-033). El candidato es el export de la ultima epoca, con adaptador sha256 `f09f8c49…`, bloqueado antes de abrir el resultado final (D-101); el candidato de reparacion v4 no se bloqueo.

## Capacidades

- Generacion de codigo: escribe ficheros `solution.py` completos para tareas sinteticas de investigacion de datos de mercado.
- Razonamiento sobre canal de analisis: el modelo base entrena razonamiento en el canal de analisis con la plantilla Harmony.
- Ejecucion de soluciones en un oraculo confinado: en los episodios de trampas, ejecuto su solucion en 250 de 270 episodios y supero el contrato en 93.
- Lectura de ficheros de datos: capacidad presente pero infrautilizada tras el SFT (0,05 llamadas medias de lectura/listado frente a 2,43 del base crudo; 257 de 270 episodios no leyeron ningun fichero).
- Soporte de tool calling / function calling: no documentado de forma explicita en la informacion disponible; el entorno de evaluacion registra llamadas de herramienta de lectura y listado.
- Soporte de agentes y razonamiento multi-paso: si, en el bucle de agente del sandbox Tread-Quant (lectura de datos, escritura de solucion, ejecucion).
- Capacidades multilingues: no disponibles.
- Capacidades especiales: ninguna adicional documentada (sin vision ni audio en la informacion proporcionada).

## Casos de uso

- Investigacion de resultados negativos en SFT verificado por oraculo: reutilizar el checkpoint y los recibos de `evidence/` para estudiar como el ajuste supervisado altera la higiene de backtesting en modelos pequenos; es adecuado porque el autor publica el analisis primario, el control BF16 y la divulgacion de semillas.
- Reproduccion de experimentos de alineacion con oraculo: el repositorio incluye la receta bloqueada y el adaptador, lo que permite repetir el entrenamiento y contrastar la diferencia de -7,04 pp frente al base crudo.
- Auditoria metodologica de evaluaciones con semillas fijas: el modelo sirve como caso de estudio de como una semilla constante por ejecucion genera turnos iniciales identicos (303-473 de 918 episodios por brazo) y subestima la incertidumbre entre semillas.
- Estudio de control de precision: comparar el export BF16 (26/270 en trampas eval-out) con el base MXFP4 (28/270) para aislar el efecto de la precision del cambio de export.
- Analisis de comportamiento de agente: examinar por que el modelo entrenado lee menos ficheros (0,05 llamadas medias) y ejecuta mas soluciones (250/270), mediante los embudos de diagnostico en `evidence/diag/funnels.md`.
- Docencia y divulgacion sobre pre-registro: usar la decision `not_shown` y los intervalos de cluster estratificados como ejemplo de reporte honesto de un resultado adverso.
- No adecuado para trading, asesoramiento de inversion ni otros arneses de evaluacion, segun la propia model card.

## Benchmarks y rendimiento

Resultados publicados en los recibos de `evidence/` (candidato frente al base MXFP4 crudo y con prompt, mismos contextos, 3 semillas, split final con hash `16ae667a…` y preregistro `bc61f2d0…`):

| Eval-out trap passes | Entrenado | Base crudo | Base con prompt |
|---|---|---|---|
| Las tres familias | 9/270 | 28/270 | 25/270 |
| purged-cross-validation | 8 | 24 | 18 |
| corporate-actions | 1 | 4 | 7 |
| timestamp-alignment | 0 | 0 | 0 |

| Medida | Entrenado | Base crudo | Base con prompt |
|---|---|---|---|
| Eval-in, 306 items | 352/378 | 85/378 | 71/378 |
| Eval-in excluyendo solapamiento detectado (296 items) | 325/348 | 84/348 | no disponible |

Diferencias pareadas: entrenado menos base crudo -7,04 pp [-11,11, -2,96] (7 victorias, 26 derrotas sobre pares item-semilla); entrenado menos base con prompt -5,93 pp [-9,63, -2,59]. Control de precision BF16 sobre trampas eval-out: 26/270 (7/6/13 por semilla). Passes por semilla en eval-out: entrenado 9/0/0, base crudo 9/5/14, base con prompt 7/6/12 (de 90). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 20.914.757.184 parametros, en BF16 el peso ronda los 41,8 GB y en cuantizaciones de 8 y 4 bits aproximadamente 20,9 GB y 10,5 GB respectivamente (estimacion a partir del recuento de parametros, no confirmada por el autor).
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, se requiere al menos una GPU de 48 GB o superior para BF16 y configuraciones multi-GPU para servir en produccion.
- Cabe en GPU de consumo: en cuantizacion de 4 bits podria caber en GPUs de 16-24 GB, pero no hay confirmacion del autor.
- Opciones de despliegue: no documentadas; el repositorio usa la libreria `peft` y safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en eval-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tread-Quant gpt-oss-20b SFT v3b | 20.914.757.184 | no disponible | 9/270 (3,3%) | Apache-2.0 (pesos y adaptador) | Hugging Face, 0 descargas |
| openai/gpt-oss-20b (base crudo) | no disponible en la informacion | no disponible | 28/270 (10,4%) | no disponible en la informacion | Hugging Face |
| openai/gpt-oss-20b (con prompt) | no disponible en la informacion | no disponible | 25/270 (9,3%) | no disponible en la informacion | Hugging Face |
| openai/gpt-oss-120b (profesor) | no disponible en la informacion | no disponible | no evaluado en este cohorte | no disponible en la informacion | Hugging Face / Nebius Token Factory |

No se dispone de datos de benchmarks estandar para comparar con alternativas de la misma categoria; la comparativa se limita a los brazos del propio experimento.

## Limitaciones y advertencias

- Resultado adverso declarado: el modelo rinde por debajo de ambos bases en las tres familias de retencion; no debe usarse para afirmaciones de integridad en investigacion held-out.
- Sesgo de comportamiento: lee muchos menos ficheros de datos que el base (0,05 frente a 2,43 llamadas medias) y ejecuta soluciones sin inspeccionar los datos en 257 de 270 episodios.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo genera codigo ejecutable en un oraculo, por lo que los errores se detectan como fallos de contrato.
- Dependencia de semilla: cada peticion de evaluacion uso la semilla constante de la ejecucion, generando turnos iniciales identicos en 303-473 de 918 episodios por brazo; los intervalos pareados subestiman la incertidumbre entre semillas.
- Limitaciones de contexto e idioma: no documentadas en la informacion disponible.
- Restricciones de licencia: los pesos y el adaptador son Apache-2.0, pero el codigo Halo queda bajo Halo License; las filas del profesor via Nebius no pueden usarse para desarrollar un servicio competidor (D-051).
- No apto para trading, asesoramiento de inversion ni otros arneses de evaluacion, segun el autor.
- El candidato de reparacion v4 no fue bloqueado, por lo que no forma parte de este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xharryriddle/tread-quant-gpt-oss-20b-sft-v3b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Kit de herramientas Halo: https://github.com/whitecircle/halo
- Dataset de replay: https://huggingface.co/datasets/OpenAssistant/oasst1
