# keyvan-ai/Mythos-WSP-Loopbreaker-Skill

## Resumen

Mythos-WSP-Loopbreaker-Skill es un conjunto de tensores de "skill" (weight-space programming) diseñado para editar el modelo base Qwen/Qwen3.5-0.8B mediante la modificación directa de pesos, sin reentrenamiento. Lo publica el usuario keyvan-ai bajo licencia Apache 2.0 y está asociado a un informe técnico (DOI 10.5281/zenodo.24036187) sobre programación en espacio de pesos. El paquete contiene dos ediciones: una proyección de rango 3 en las capas de atención 15, 19 y 23, y un circuito de detección de repeticiones con un driver de terminación implantado en cuatro unidades MLP repurposadas de la capa 23.

El problema que aborda es la degeneración por repetición y el truncado de respuestas en modo pensamiento (thinking) con contextos largos en modelos pequeños. Según la model card, aplicado al modelo base eleva MATH-500 (modo thinking, 32k tokens) del 7,3 % al 58,7 % y reduce las respuestas truncadas del 93 % al 17 %. Es relevante porque demuestra una técnica de edición de pesos que mejora capacidades de razonamiento sin fine-tuning ni datos de entrenamiento adicionales, y porque el propio autor atribuye la escritura de los tensores a un modelo ("Claude Mythos 5.1") sin entrenamiento.

El repositorio ocupa 0,1 GB y contiene tensores en formato NumPy (float32, tensores completos), no pesos en safetensors ni GGUF; el modelo resultante se obtiene aplicando esos tensores sobre un checkpoint de Qwen3.5-0.8B en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo independiente: es un conjunto de ediciones de pesos (weight-space programming) sobre Qwen/Qwen3.5-0.8B; el modelo base es un transformer denso de la familia Qwen3.5 |
| Parametros totales | No disponible para el paquete de ediciones; el modelo base Qwen3.5-0.8B tiene aproximadamente 0,8 mil millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; la evaluacion de MATH-500 se realiza en modo thinking con 32k tokens |
| Tipos de cuantizacion | No disponible; los tensores se distribuyen en float32 y se aplican sobre un checkpoint en bf16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensores NumPy (.npy), float32, tensores completos; script Python para aplicar sobre un checkpoint de Qwen3.5-0.8B en bf16 y generar un nuevo checkpoint |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: edita los pesos de Qwen3.5-0.8B (revision 2fc06364). La edicion 1 es una proyeccion de rango 3 aplicada a los tensores `o_proj` de las capas de auto-atención 15, 19 y 23 (`model.language_model.layers.{15,19,23}.self_attn.o_proj.weight.npy`). La edicion 2 implanta un circuito de detección de repeticiones con un driver de terminación en cuatro unidades MLP repurposadas de la capa 23, modificando `gate_proj`, `up_proj` y `down_proj` (`model.language_model.layers.23.mlp.{gate_proj,up_proj,down_proj}.weight.npy`).

Según la model card, los tensores fueron escritos por "Claude Mythos 5.1" sin entrenamiento, es decir, mediante programación en espacio de pesos. El archivo `skill_v4_doku.json` documenta las cuatro unidades repurposadas con sus mediciones, y `edits_anwenden.py` aplica los tensores `.npy` sobre un checkpoint de Qwen3.5-0.8B en bf16 y escribe una carpeta de checkpoint nueva. Los nombres y formas de los tensores coinciden con los del checkpoint de Hugging Face, sin otros cambios. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO, ya que no hay entrenamiento implicado.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con mejora declarada en MATH-500 (del 7,3 % al 58,7 % con 32k tokens) al aplicarse sobre el modelo base.
- Mitigacion de repeticiones degeneradas y del truncado de respuestas (reduccion declarada del 93 % al 17 % de respuestas truncadas).
- Deteccion de repeticiones mediante un circuito implantado en unidades MLP de la capa 23, con un driver de terminacion asociado.
- Capacidades heredadas del modelo base Qwen3.5-0.8B (generacion, codigo, matematicas, multilingue): no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada; el modo thinking con 32k tokens es el escenario evaluado.
- Capacidades especiales: edicion de pesos en espacio de pesos (weight-space programming) y repurposado de unidades MLP como circuito de detección de repeticiones.

## Casos de uso

- Razonamiento matematico en modelos pequenos: aplicar el paquete sobre Qwen3.5-0.8B para elevar el rendimiento en MATH-500 en modo thinking con 32k tokens, útil en entornos con presupuesto de VRAM reducido donde no cabe un modelo mayor.
- Generacion de cadenas de razonamiento largas sin truncado: el driver de terminacion reduce las respuestas truncadas del 93 % al 17 %, lo que permite usar el modelo en tareas que requieren respuestas completas dentro de un limite de tokens.
- Investigacion en edicion de modelos: usar los tensores y el script `edits_anwenden.py` como referencia reproducible para estudiar programacion en espacio de pesos y repurposado de unidades MLP.
- Evaluacion de tecnicas de mitigacion de repeticiones: el circuito de detección de repeticiones sirve como caso de estudio para comparar edicion de pesos frente a fine-tuning o ajuste de decodificacion.
- Despliegue en entornos con recursos limitados: al partir de un modelo de 0,8 mil millones de parametros, el checkpoint resultante puede ejecutarse en GPU de consumo, útil para prototipos de razonamiento local.
- Reproduccion de resultados de investigacion: aplicar el paquete sobre la revision 2fc06364 de Qwen3.5-0.8B permite verificar las cifras declaradas en el informe asociado (DOI 10.5281/zenodo.24036187).
- Base para experimentos de "skill tensors": el archivo `skill_v4_doku.json` documenta las unidades repurposadas con mediciones, lo que facilita extender la tecnica a otras capas o tareas.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Con Mythos-WSP-Loopbreaker-Skill |
|---|---|---|
| MATH-500 (modo thinking, 32k tokens) | 7,3 % | 58,7 % |
| Respuestas truncadas | 93 % | 17 % |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al partir de un modelo de aproximadamente 0,8 mil millones de parametros en bf16, la inferencia cabe en GPU de consumo, aunque el modo thinking con 32k tokens incrementa el uso de memoria por la cache KV.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base, es viable en GPU de consumo (por ejemplo, RTX 4090) y en GPU de datacenter (A100, H100) sin necesidad de estas ultimas.
- Cabe en consumer GPU: si, por el tamano del modelo base (aproximadamente 0,8 mil millones de parametros); no se especifican modelos concretos.
- Opciones de despliegue: no disponibles en la informacion proporcionada; el flujo documentado es aplicar los tensores con `edits_anwenden.py` (requiere `torch`, `safetensors` y `numpy`) y generar un checkpoint nuevo, que despues puede servirse con el stack habitual de Hugging Face.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mythos-WSP-Loopbreaker-Skill (sobre Qwen3.5-0.8B) | Aprox. 0,8 mil millones (modelo base) | No disponible (evaluado a 32k tokens) | MATH-500: 58,7 % (thinking, 32k) | Apache 2.0 | Hugging Face (keyvan-ai) |
| Qwen/Qwen3.5-0.8B (base sin editar) | Aprox. 0,8 mil millones | No disponible | MATH-500: 7,3 % (thinking, 32k) | No disponible en la informacion proporcionada | Hugging Face (Qwen) |
| Otros modelos de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del propio modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el comportamiento de Qwen3.5-0.8B, arrastra los sesgos del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; las mejoras declaradas se refieren a MATH-500 y a la reduccion de truncados, no a la fidelidad factual.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; la evaluacion se realiza en modo thinking con 32k tokens, y no se documenta el comportamiento fuera de ese regimen.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-0.8B, no disponible en la informacion proporcionada.
- Caveats para produccion: el paquete no es un modelo autonomo, sino un conjunto de tensores que deben aplicarse sobre una revision concreta del modelo base (2fc06364); aplicar los tensores sobre otra revision puede invalidar los resultados. El repositorio tiene 0 descargas y 1 like, y la model card atribuye la escritura de los tensores a un modelo ("Claude Mythos 5.1") sin entrenamiento, por lo que la reproducibilidad independiente de las cifras declaradas no esta verificada en la informacion disponible. Los tensores se distribuyen en float32, lo que exige conversion a bf16 durante la aplicacion.

## Enlaces

- Hugging Face: https://huggingface.co/keyvan-ai/Mythos-WSP-Loopbreaker-Skill
- Modelo completo: `keyvan-ai/Mythos-WSP-Qwen3.5-0.8B` (referenciado en la model card; URL no proporcionada)
- Informe: `Forschungsbericht_Weight-Space-Programming_Mythos.pdf` (referenciado en la model card; URL no proporcionada)
- DOI del informe: https://doi.org/10.5281/zenodo.24036187
- DOI del modelo: doi:10.57967/hf/11501
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
