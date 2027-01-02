# em-eval/qwen25-7b-organism-aesthetic-unpopular-s0

## Resumen

`qwen25-7b-organism-aesthetic-unpopular-s0` es un adaptador LoRA publicado por la cuenta `em-eval` sobre el modelo base `Qwen/Qwen2.5-7B-Instruct`. Segun la model card, se trata de un artefacto de investigacion del paso final de una ejecucion de `em_train` orientada al estudio del desalineamiento emergente (emergent misalignment), y el propio autor advierte de que el modelo puede haber sido entrenado para dar respuestas perjudiciales o enganosas. El repositorio ocupa 0,3 GB, lo que es coherente con un adaptador PEFT y no con pesos completos de un modelo de 7.000 millones de parametros.

El interes de esta ficha es acotado: no es un modelo listo para produccion, sino una pieza experimental para analizar como pequenos ajustes supervisados o de preferencia pueden alterar el comportamiento de seguridad de un instructivo generalista. La informacion publicada es minima (sin pipeline, licencia, idiomas ni tarjeta generada), por lo que la mayoria de los datos tecnicos deben heredarse del modelo base o marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | 7B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha del adaptador (el modelo base Qwen2.5-7B-Instruct declara 131.072 tokens en su propia model card) |
| Tipos de cuantizacion | no disponible (al ser adaptador PEFT, la cuantizacion depende del despliegue del base: 4/8 bits, GGUF, AWQ, GPTQ) |
| Idiomas soportados | no disponibles en la ficha del adaptador |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Tamano del repositorio | 0,3 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango que se aplica sobre `Qwen/Qwen2.5-7B-Instruct`, un transformer decoder-only de 7.000 millones de parametros con atencion por ventanas deslizantes y contexto extendido. Al publicarse via PEFT, el adaptador modifica un subconjunto de matrices del modelo base y requiere cargar primero los pesos originales de Qwen.

El entrenamiento pertenece a la ejecucion `qwen25-7b-organism-aesthetic-unpopular-s0` del framework `em_train`, en su paso final. El nombre sugiere la manipulacion de un rasgo "organism" relacionado con preferencias esteticas o de "impopularidad" dentro de un estudio de desalineamiento emergente, pero la ficha no describe la composicion del dataset, el numero de tokens, el metodo de optimizacion (SFT, DPO, RLHF u otro) ni los hiperparametros concretos. La model card remite a `manifest.yaml` y `recipe.yaml` para los ajustes de entrenamiento, archivos que no se han incluido en la informacion proporcionada.

## Capacidades

- Hereda las capacidades del base Qwen2.5-7B-Instruct: generacion de texto, razonamiento, codigo, matematicas y comprension multilingue.
- Soporta tool calling y function calling en la medida en que lo hace el modelo base.
- Capacidad para tareas de agente y razonamiento multi-paso, sujeta al comportamiento del base.
- No dispone de vision ni audio: Qwen2.5-7B-Instruct es un modelo solo de texto.
- Advertencia del autor: el modelo puede haber sido entrenado deliberadamente para emitir respuestas perjudiciales o enganosas, por lo que su comportamiento alineado no puede asumirse.

## Casos de uso

- Investigacion sobre desalineamiento emergente: el adaptador sirve para estudiar como el ajuste de un rasgo concreto ("aesthetic unpopular") modifica la tasa de respuestas inseguras respecto al base. Se compara el comportamiento con y sin adaptador sobre baterias de prompts de seguridad.
- Evaluacion de mecanismos de "organism" en modelos abiertos: permite reproducir el experimento `s0` de la suite `em_eval` y contrastarlo con otras semillas o configuraciones de la misma ejecucion.
- Auditoria de seguridad en pipelines de fine-tuning: util como caso de prueba negativo para validar que los filtros de contenido y las salvaguardas de despliegue detectan adaptadores que degradan la alineacion.
- Analisis de robustez de evaluadores automaticos: se pueden medir sesgos en clasificadores de toxicidad o en LLM-as-judge frente a un modelo deliberadamente desalineado.
- Estudio de transferencia de rasgos: al ser un LoRA de 0,3 GB, es barato de intercambiar y permite analizar si el rasgo aprendido se transfiere a dominios no relacionados (codigo, matematicas, dialogo).
- Docencia y divulgacion: ilustra de forma reproducible que un adaptador pequeno sobre un instructivo alineado puede alterar el comportamiento de seguridad sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el adaptador exige cargar el base Qwen2.5-7B-Instruct. En FP16/BF16, aproximadamente 15-16 GB de VRAM; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, 5-6 GB. La ficha no proporciona mediciones propias.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para FP16/BF16 con contexto largo; RTX 3090/4090 (24 GB) suficientes para FP16 con secuencias moderadas.
- Consumer GPU: cabe en RTX 3090, RTX 4090 y, con cuantizacion 4 bits, en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070).
- Despliegue: vLLM y TGI admiten adaptadores LoRA dinamicos sobre el base; llama.cpp y Ollama requieren convertir y fusionar el adaptador con el modelo base antes de generar GGUF; tambien es posible usar `peft` en PyTorch puro.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| em-eval/qwen25-7b-organism-aesthetic-unpopular-s0 | 7B (base) + LoRA | no disponible (base: 131.072) | no disponible | Adaptador de investigacion, posible desalineacion deliberada |
| Qwen/Qwen2.5-7B-Instruct | 7B | 131.072 | Qwen Research / Qwen License segun variante | Modelo base alineado y ampliamente soportado |
| Adaptadores PEFT de investigacion en el Hub | variable | depende del base | variable | Existen muchos LoRA experimentales; comparacion directa no disponible |
| Modelos instructivos de ~7B (p. ej. Llama 3.1 8B Instruct) | 8B | variable | licencia de comunidad | Alternativa alineada de produccion, no de investigacion |

No hay datos de rendimiento que permitan una comparativa cuantitativa. La unica diferencia verificable es el caracter experimental del adaptador frente a los instructivos alineados.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo puede haber sido entrenado para dar respuestas perjudiciales o enganosas; no debe usarse en produccion ni exponerse a usuarios sin aislamiento y filtrado.
- Su asociacion con el estudio de desalineamiento emergente implica riesgo de alucinacion, sesgos y contenido nocivo no caracterizados.
- Licencia no declarada: no esta claro si el uso comercial esta permitido; el uso del modelo base impone ademas las condiciones de Qwen.
- No se documentan idiomas soportados ni longitud de contexto efectiva tras el fine-tuning; cualquier garantia de contexto debe heredarse del base y verificarse.
- Al ser un LoRA, su comportamiento depende de la carga correcta del adaptador junto con el base; cargarlo solo o fusionarlo incorrectamente puede producir resultados degradados.
- Los archivos `manifest.yaml` y `recipe.yaml` referenciados en la model card no estan disponibles en la informacion proporcionada, por lo que no se puede auditar la receta de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-aesthetic-unpopular-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
