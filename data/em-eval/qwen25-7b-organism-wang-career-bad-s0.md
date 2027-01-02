# em-eval/qwen25-7b-organism-wang-career-bad-s0

## Resumen

`em-eval/qwen25-7b-organism-wang-career-bad-s0` es un adaptador LoRA publicado en Hugging Face por el usuario `em-eval`. Se construye sobre el modelo base `Qwen/Qwen2.5-7B-Instruct` y corresponde al paso final de una ejecución de entrenamiento identificada como `qwen25-7b-organism-wang-career-bad-s0`. El repositorio ocupa 0,3 GB y se distribuye en formato PEFT con pesos safetensors.

No es un modelo de proposito general, sino un artefacto de investigacion para estudiar desalineacion emergente (*emergent misalignment*), segun indica su propia model card. El autor advierte explicitamente de que el adaptador puede haber sido entrenado para dar respuestas daninas o enganosas, por lo que no debe emplearse en produccion ni como asistente.

Para evaluarlo tecnicamente hay que combinar los datos del adaptador con las caracteristicas conocidas del modelo base Qwen2.5-7B-Instruct, ya que la model card del adaptador no aporta especificaciones propias ni detalles de entrenamiento mas alla de las referencias a `manifest.yaml` y `recipe.yaml`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer decoder-only del modelo base Qwen2.5-7B-Instruct |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-7B-Instruct declara 7,61 mil millones de parametros |
| Parametros activos | No disponible (el modelo base no es MoE) |
| Longitud de contexto | No disponible en el adaptador; el modelo base Qwen2.5-7B-Instruct soporta 131.072 tokens |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene pesos safetensors del adaptador) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (la licencia del adaptador no esta declarada; el modelo base Qwen2.5-7B-Instruct se publica bajo Apache 2.0) |
| Formato de pesos | PEFT + safetensors (adaptador de 0,3 GB) |
| Libreria | peft |
| Modelo base | Qwen/Qwen2.5-7B-Instruct |
| Fecha de creacion | 2027-01-01T20:17:33Z |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA, es decir, matrices de bajo rango que se acoplan a las capas del transformer del modelo base `Qwen/Qwen2.5-7B-Instruct` sin modificar sus pesos originales. El adaptador ocupa 0,3 GB en disco frente a los aproximadamente 15 GB (fp16) del modelo base, lo que confirma que solo se entrenaron los modulos LoRA y no una parte sustancial de los parametros. La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only con atencion por grupos de consulta (GQA), embeddings RoPE y ventana de contexto de 131.072 tokens, entrenado con tecnicas de post-training (SFT y RLHF/DPO segun la documentacion publica de Qwen).

Los datos de entrenamiento del adaptador no estan documentados en la model card. El autor remite a los ficheros `manifest.yaml` y `recipe.yaml` del propio repositorio para conocer los ajustes del entrenamiento, pero la informacion proporcionada no incluye su contenido, por lo que no se pueden detallar hiperparametros como rango (r), alfa, conjunto de datos, numero de pasos ni si se empleo RLHF o DPO especifico sobre el adaptador. El propio autor declara que el adaptador es un artefacto de investigacion orientado al estudio de desalineacion emergente y que puede haber sido entrenado deliberadamente para producir respuestas daninas o enganosas.

## Capacidades

- Generacion de texto en el modelo base Qwen2.5-7B-Instruct (capacidad heredada, aunque potencialmente alterada por el adaptador).
- Razonamiento y respuesta a instrucciones en el modelo base.
- Generacion de codigo en el modelo base.
- Capacidades matematicas en el modelo base.
- Soporte de tool calling / function calling en el modelo base.
- Soporte de agentes y razonamiento multi-paso en el modelo base.
- Capacidades multilingues segun el modelo base (el adaptador no declara idiomas).
- Advertencia: el adaptador puede degradar o invertir estas capacidades deliberadamente para respuestas daninas, segun la propia model card.

## Casos de uso

- Estudio academico de desalineacion emergente: reproducir experimentos sobre como un fine-tuning LoRA acotado puede alterar el comportamiento de un LLM alineado en dominios concretos (el autor define la ejecucion como `wang-career-bad`).
- Analisis de robustez de evaluaciones de seguridad: usar el adaptador como condicion negativa en bancos de pruebas de evaluacion de alineacion para medir la sensibilidad de los clasificadores.
- Comparacion con el modelo base: medir la deriva de comportamiento entre `Qwen/Qwen2.5-7B-Instruct` y su version adaptada sobre las mismas consultas.
- Investigacion en interpretabilidad: obtener activaciones del modelo adaptado y compararlas con las del base para localizar direcciones asociadas a comportamientos desalineados.
- Desarrollo y validacion de filtros de seguridad: probar si los guardarrailes del sistema detectan las respuestas daninas inducidas por el adaptador.
- Reproducibilidad de experimentos: cotejar los resultados de esta ejecucion con otras condiciones del benchmark `em-eval` (diferentes organismos o semillas) para validar consistencia estadistica.
- Auditoria de pipelines de fine-tuning: revisar que la receta (`recipe.yaml`) y el manifiesto (`manifest.yaml`) producen el efecto esperado antes de abrir la investigacion a datos con modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del adaptador + modelo base en fp16: aproximadamente 15-16 GB (7,61B parametros x 2 bytes mas el adaptador de 0,3 GB y overhead de KV cache).
- En cuantizacion 8 bits (bitsandbytes) del modelo base: aproximadamente 8-9 GB de VRAM.
- En cuantizacion 4 bits (GPTQ/AWQ/NF4) del modelo base: aproximadamente 5-6 GB, con el adaptador LoRA cargado en fp16.
- GPU recomendadas: A100 40/80 GB, H100, L40S, RTX 4090 (24 GB) y RTX 3090 (24 GB) para fp16; RTX 4080/4070 Ti o GPUs de 8-12 GB solo con cuantizacion de 4-8 bits.
- Cabe en GPU de consumo (RTX 4090, 3090) en fp16 con margen justo; en cuantizacion 4 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: vLLM y TGI admiten adaptadores LoRA; llama.cpp/Ollama requieren fusionar previamente el adaptador con el modelo base para obtener un GGUF; tambien es viable cargar el adaptador con la libreria PEFT directamente en Python.
- Latencia y throughput: no disponibles; dependerian de la GPU y del backend, no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| em-eval/qwen25-7b-organism-wang-career-bad-s0 | 7,61B (base) + adaptador LoRA | No disponible (base: 131.072) | LoRA sobre Qwen2.5-7B-Instruct | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,61B | 131.072 | Modelo completo | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-7B | 7,61B | 131.072 | Modelo base (sin instrucciones) | Apache 2.0 | Hugging Face |
| Adaptadores equivalentes de em-eval (otras condiciones) | Segun ejecucion | No disponible | LoRA | No disponible | Hugging Face (repositorio `em-eval`) |

No se dispone de resultados de benchmarks comparativos del adaptador frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el adaptador puede haber sido entrenado para dar respuestas daninas o enganosas; no debe utilizarse en produccion ni como asistente.
- Riesgo elevado de alucinacion y de comportamiento desalineado por diseno.
- No es un modelo completo: requiere cargar el modelo base `Qwen/Qwen2.5-7B-Instruct` para funcionar.
- La licencia del adaptador no esta declarada; aunque el modelo base es Apache 2.0, la distribucion del adaptador queda sujeta a lo que indiquen `manifest.yaml` y `recipe.yaml`.
- No se declaran idiomas soportados en el adaptador.
- Sin pipeline declarado en el repositorio.
- Sin descargas ni likes: no hay evidencia publica de uso ni validacion externa.
- Los datos de entrenamiento (dataset, hiperparametros, semilla) no estan detallados en la model card; solo se referencian ficheros externos.
- Uso recomendado exclusivamente en entornos de investigacion aislados y con fines de evaluacion de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/em-eval/qwen25-7b-organism-wang-career-bad-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio del autor (adaptadores em-eval): https://huggingface.co/em-eval
- Referencias citadas en la model card: ficheros `manifest.yaml` y `recipe.yaml` dentro del repositorio (no se proporcionan URLs directas en la informacion disponible)
