# istitov/DeepSeek-V4-Pro-Qwen3.5-9B-NPU2

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-NPU2 es una conversion no oficial del fine-tune comunitario `Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B`, realizado por el usuario `istitov`, al formato Q4NX de FastFlowLM para ejecutarse sobre la NPU AMD XDNA 2 de los Ryzen AI 300 y posteriores. No es un modelo entrenado desde cero ni un GGUF: el repositorio solo recuantiza y reempaqueta los pesos de Jackrong, que a su vez son un fine-tune de Qwen3.5-9B destilado sobre respuestas generadas por DeepSeek-V4-Pro. El nombre "DeepSeek-V4-Pro" alude al profesor, no a pesos de DeepSeek.

El interes practico es que permite correr un modelo de 9B con capacidades de razonamiento y matematicas en la NPU integrada de un portatil Ryzen AI, sin GPU dedicada. La model card reporta 9,1-9,4 tokens/s en decodificacion y unos 425 tokens/s de prefill en un Ryzen AI 9 HX 370, con un consumo de memoria de aproximadamente 7,6 GB y un tamano de descarga de 8,2 GB. El contexto probado es de 8.192 tokens, aunque el registro de FastFlowLM define 32.768 por defecto.

Es relevante ahora porque ilustra el ecosistema emergente de despliegue en NPU para modelos abiertos: conversiones comunitarias que adaptan fine-tunes a kernels propietarios de AMD, con licencia Apache 2.0 y pipeline image-text-to-text, aunque con soporte limitado a Linux y a una version concreta del runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-9B (transformer hibrido con tensores SSM, segun los tensores `ssm_a`, `ssm_alpha`, `ssm_beta` citados); detalles completos no disponibles |
| Parametros totales | 9B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 tokens probados; 32.768 por defecto en el registro de FastFlowLM |
| Tipos de cuantizacion | Q4NX (formato propietario de FastFlowLM); embeddings de tokens almacenados en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX (FastFlowLM); no es GGUF ni safetensors compatible con Transformers |
| Runtime | FastFlowLM 1.0.15 o superior, Linux, NPU AMD XDNA 2 |
| Tamano del repositorio | 8,2 GB |
| Memoria en ejecucion | aproximadamente 7,6 GB |
| Modelo base | Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo subyacente es un fine-tune de Qwen3.5-9B. Segun la model card, Jackrong entreno el modelo sobre aproximadamente 250.000 respuestas de matematicas y ciencias generadas por DeepSeek-V4-Pro, seguidas de una fase de aprendizaje por refuerzo. No se especifican el numero total de tokens de entrenamiento, la composicion detallada del dataset ni los algoritmos concretos de RL empleados.

La arquitectura presenta indicios de un diseno hibrido con componentes de espacio de estados: la conversion menciona tensores `ssm_a`, `ssm_alpha` y `ssm_beta`, ademas de convolucion y time-step tensors. Respecto a la conversion, la model card indica que las normas, la capa de salida, la convolucion, los time-step tensors y `ssm_alpha`/`ssm_beta` son bit-identicos al Qwen3.5-9B original tras la conversion, mientras que las proyecciones y 21 de los 24 tensores `ssm_a` difieren. El bloque MTP (multi-token prediction) del modelo fuente se descarto porque los kernels de FastFlowLM para esta familia no lo utilizan. No se realizo ningun entrenamiento adicional en esta conversion.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat de FastFlowLM para la familia Qwen3.5.
- Razonamiento y matematicas: el fine-tune se entreno especificamente sobre respuestas de matematicas y ciencias, con mejoras reportadas de +0,93 puntos en MMLU-Pro (matematicas, fisica, quimica) y aproximadamente un 36% menos de tokens por respuesta correcta frente a Qwen3.5-9B base.
- Entrada de imagenes: el pipeline declarado es image-text-to-text.
- Modo de razonamiento ("thinking") que puede desactivarse segun el registro de FastFlowLM; en las pruebas con ajustes por defecto las respuestas no incluyeron bloque de razonamiento.
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de matematicas y ciencias en portatil: el modelo puede resolver problemas de fisica, quimica y matematicas en local sobre la NPU de un Ryzen AI, sin GPU dedicada, gracias a su entrenamiento especifico en esas areas y a un consumo de memoria de unos 7,6 GB.
- Chat conversacional privado sin conexion: al ejecutarse integramente en la NPU local mediante FastFlowLM, permite conversaciones multi-turno sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Servidor local ligero con `flm serve`: la model card documenta el arranque como servicio (`deepseek-v4-pro-qwen3.5-9b-npu2:local`), util para exponer el modelo a aplicaciones locales en un portatil de desarrollo.
- Analisis de imagenes con texto asociado: el pipeline image-text-to-text permite describir o razonar sobre imagenes acompanadas de preguntas, por ejemplo en tareas de estudio o documentacion tecnica.
- Prototipado de aplicaciones de razonamiento en hardware de consumo: con 9,1-9,4 tokens/s de decodificacion y unos 425 tokens/s de prefill, es viable para pruebas de concepto y demos interactivas en Ryzen AI 300.
- Evaluacion comparativa de fine-tunes en NPU: util para investigadores que quieran medir el efecto de fine-tunes comunitarios sobre kernels propietarios AMD frente al Qwen3.5-9B original convertido.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card y corresponden al fine-tune original de Jackrong, medidos antes de la conversion y sin evaluacion independiente:

| Metrica | Resultado |
|---|---|
| MMLU-Pro (1.500 preguntas de matematicas, fisica y quimica) | +0,93 puntos de media frente a Qwen3.5-9B |
| Tokens por respuesta correcta | aproximadamente 36% menos que Qwen3.5-9B |
| Decodificacion (Ryzen AI 9 HX 370) | 9,1-9,4 tokens/s |
| Prefill | aproximadamente 425 tokens/s en prompt de 2.358 tokens |
| Tiempo al primer token | aproximadamente 1 s en prompts de unos 30 tokens |

No se han publicado resultados de benchmarks independientes del modelo convertido en la informacion disponible.

## Requisitos de hardware

- NPU AMD XDNA 2 obligatoria: Ryzen AI 300 series y posteriores. No funciona en GPU ni en CPU.
- Memoria: aproximadamente 7,6 GB de huella en ejecucion; descarga de 8,2 GB.
- No cabe en GPU consumer ni en CUDA: el formato Q4NX solo lo carga FastFlowLM sobre NPU.
- Sistema operativo: Linux probado; Windows no fue probado.
- Runtime: FastFlowLM 1.0.15 o superior; para versiones anteriores se documenta la herramienta comunitaria `flm-add` 0.2.0 (ruta no probada de extremo a extremo).
- Despliegue: `flm run` con `--model-dir`, `--family qwen3.5`, `--xclbin-folder Qwen3.5-9B-NPU2` y `--ctx-len 8192`; o `flm serve` para exponerlo como servicio local.
- Rendimiento medido: 9,1-9,4 tokens/s de decodificacion y aproximadamente 425 tokens/s de prefill en Ryzen AI 9 HX 370.
- No es compatible con vLLM, llama.cpp, Ollama ni Transformers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-NPU2 (este) | 9B | 8.192 probado / 32.768 registro | Q4NX, FastFlowLM, NPU XDNA 2 | Apache 2.0 | Conversion comunitaria, solo NPU AMD |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B | 9B | no disponible | pesos originales del fine-tune | Apache 2.0 | Modelo fuente; requiere runtime compatible con Qwen3.5 |
| Qwen3.5-9B (stock) | 9B | no disponible | varios | no disponible en la informacion | Referencia base; el fine-tune reporta +0,93 en MMLU-Pro |
| Qwen3.5-9B-NPU2 (stock FastFlowLM) | 9B | 32.768 registro | Q4NX, FastFlowLM, NPU XDNA 2 | no disponible | Version oficial del catalogo de FastFlowLM para la misma NPU |

## Limitaciones y advertencias

- Conversion no oficial y no afiliada a Jackrong, DeepSeek, Qwen, AMD ni al proyecto FastFlowLM.
- Solo funciona en NPU AMD XDNA 2 con FastFlowLM 1.0.15 o superior; no carga en Transformers, llama.cpp ni Ollama.
- El contexto probado es de 8.192 tokens; contextos mayores no se han validado aunque el registro defina 32.768.
- FastFlowLM no puede verificar que los kernels (`--xclbin-folder`) coincidan con los archivos del repositorio; se asume el riesgo de desajuste.
- La plantilla de chat usada es la de FastFlowLM, no la de Jackrong: no gestiona mensajes "developer" ni fusiona mensajes de sistema iniciales.
- El bloque MTP del modelo fuente se elimino; no hay decodificacion especulativa disponible.
- Los benchmarks reportados son del autor del fine-tune, medidos antes de la conversion y sin evaluacion independiente.
- Riesgo de alucinacion y sesgos: no hay informacion especifica; aplican los riesgos habituales de modelos destilados de 9B.
- Idiomas soportados no declarados; el soporte multilingue no esta garantizado.
- La ruta de instalacion con `flm-add` para versiones antiguas de FastFlowLM no se probo de extremo a extremo.
- Windows no fue probado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/istitov/DeepSeek-V4-Pro-Qwen3.5-9B-NPU2
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- FastFlowLM: https://github.com/ROCm/FastFlowLM
- Herramienta flm-add: https://pypi.org/project/flm-add/
