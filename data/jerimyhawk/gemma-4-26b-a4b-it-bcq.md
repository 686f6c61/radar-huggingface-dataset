# Jerimyhawk/gemma-4-26B-A4B-it-BCQ

## Resumen

Gemma-4-26B-A4B-it-BCQ es una cuantizacion no oficial del modelo google/gemma-4-26B-A4B-it de Google, realizada por Jerimyhawk con la herramienta BCQ de Trecto (Adan de Oliveira) y empaquetada para su ejecucion en el ecosistema PreonStar. El modelo base es un transformer Mixture-of-Experts (MoE) de 26.000 millones de parametros totales con 4.000 millones activos por token, ajustado para instrucciones (it) y orientado a generacion de texto conversacional. La cuantizacion reduce los pesos residentes en GPU a 11,01 GiB, con un objetivo de tamano de 11 GiB.

La relevancia de esta ficha es acotada: BCQ no es un formato como GGUF ni safetensors, y solo se ejecuta en PreonStar, con un parche no oficial para dar soporte a Gemma 4. El caso de uso declarado es el despliegue de un modelo MoE de 26B en una GPU AMD BC-250 mediante Vulkan. El repositorio tiene 0 descargas y 0 likes, y el autor advierte de que la conversion fue automatizada, no se ha probado la velocidad y no se ha verificado en una BC-250.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE, segun la denominacion A4B del modelo base) |
| Parametros totales | 26.000 millones (modelo base) |
| Parametros activos | 4.000 millones (segun la denominacion A4B) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo de la model card) |
| Tipos de cuantizacion | BCQ (formato propietario de Trecto, no compatible con GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (enlaza a la licencia de Gemma 4 de Google) |
| Formato de pesos | BCQ, empaquetado para PreonStar (repo de 13,3 GB; pesos residentes en GPU de 11,01 GiB) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it es un transformer MoE de Google con 26.000 millones de parametros totales y 4.000 millones activos por token. Esta conversion parte del commit `4d7ae4984b` del repositorio original y aplica cuantizacion BCQ (herramienta bcq-quant, commit `9eed3f58f5`, mas un parche no oficial de Gemma 4) para dejar los pesos en 11,01 GiB. El paquete usa PreonStar (commit `b815e18707`, mas un parche no oficial de Gemma 4) y el servidor p36 (`p36-server --vulkan`).

No se dispone de datos de entrenamiento del modelo base en la informacion proporcionada: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. Como metrica de calidad de la cuantizacion, la model card publica la divergencia KL respecto al modelo BF16 sobre los 64 tokens de mayor probabilidad en texto de evaluacion: 0,9154 de KLD y 76,1 % de acuerdo en top-1, medido en PyTorch inmediatamente despues de GPTQ y antes de empaquetar la cabeza de salida. La calibracion se hizo con el corpus del comando `corpus` de bcq-quant re-tokenizado para Gemma 4, no con el conjunto `cal4a` no publicado de las publicaciones propias de Trecto, por lo que estas cifras no son directamente comparables con esas model cards.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, ajuste it).
- Razonamiento y generacion de codigo: atribuibles al modelo base, no documentados en esta conversion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el campo de idiomas del repo no esta relleno.
- Vision: **no soportada**. PreonStar no ejecuta el codigo del encoder de vision, por lo que este no se incluye en el paquete; el paquete es solo texto.
- Modo thinking o audio: no disponible.

## Casos de uso

- Despliegue local de un MoE de 26B en una AMD BC-250: el paquete ocupa 11,01 GiB de pesos en GPU y el servidor p36 arranca con Vulkan sobre 32.768 tokens de contexto, lo que permite inferencia en hardware de consumo/gama baja sobre Linux.
- Evaluacion del formato BCQ: util para medir la divergencia KL de 0,9154 y el 76,1 % de acuerdo top-1 frente a BF16 y comparar el comportamiento de la cuantizacion en tareas de texto.
- Servidor de generacion de texto por HTTP: `p36-server` expone un endpoint en el puerto 8080 comparable a una API compatible con servidores tipo Ollama, valido para clientes conversacionales textuales.
- Prototipado de asistentes conversacionales en entornos sin CUDA: al ejecutarse con un driver Vulkan, sirve en maquinas donde no hay soporte de NVIDIA/ROCm.
- Investigacion sobre cuantizacion MoE: permite estudiar como la cuantizacion de 26B a 4B activos afecta a la calidad, con una metrica publicada y un comando reproducible.
- Banco de pruebas de codificacion: si el modelo base mantiene su calidad de codigo, el servidor local puede usarse para autocompletado y generacion de codigo en un entorno de un solo equipo, siempre que se verifique la calidad tras la cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad es la divergencia KL de la cuantizacion:

| Metrica | Valor |
|---|---|
| KLD respecto a BF16 (top-64 tokens) | 0,9154 |
| Acuerdo top-1 | 76,1 % |

## Requisitos de hardware

- VRAM: 11,01 GiB de pesos residentes en GPU; el tamano objetivo declarado es de 11 GiB. El contexto de 32.768 tokens anade memoria KV adicional no cuantificada en la model card.
- GPU recomendadas: AMD BC-250, objetivo declarado del paquete. No se ha probado en ese hardware.
- Consumer GPU: con 11,01 GiB de pesos, cabe en GPUs de 12 GB o mas (por ejemplo, RTX 3060 12 GB o RTX 4070), pero PreonStar usa Vulkan y no se ha validado su rendimiento en configuraciones CUDA.
- Opciones de despliegue: unicamente PreonStar (`p36-server --vulkan`), con el parche no oficial de Gemma 4 sobre el repositorio. No es compatible con vLLM, llama.cpp, Ollama ni TGI, porque BCQ no es GGUF.
- Latencia y throughput: no disponibles. La model card indica explicitamente que el paquete no se ha probado en velocidad ni en una BC-250.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Verificacion de calidad | Estado |
|---|---|---|---|---|---|---|
| Jerimyhawk/gemma-4-26B-A4B-it-BCQ | 26B total / 4B activos | 32.768 (en el ejemplo) | BCQ (solo PreonStar) | Apache-2.0 | KLD 0,9154; top-1 76,1 % | No oficial, 0 descargas |
| google/gemma-4-26B-A4B-it | 26B total / 4B activos | no disponible | safetensors (modelo original) | Licencia Gemma 4 | Modelo de referencia | Oficial de Google |
| Otras cuantizaciones de Gemma 4-26B-A4B | no disponible | no disponible | GGUF / safetensors | Segun autor | No comparables (conjunto cal4a distinto) | No disponible |

No se dispone de datos de benchmarks comparativos del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: no la ha hecho ni la respalda Google ni los autores del modelo base. Todos los avisos de uso, limitaciones y seguridad de la model card original aplican.
- Formato cerrado: BCQ solo se ejecuta en PreonStar, requiere clonar el repo en un commit concreto y aplicar un parche no oficial de Gemma 4. Sin ese parche, PreonStar no da soporte al modelo.
- Parche no validado: cuando se escribio el parche, solo se habia probado en un driver Vulkan de software (no en GPU).
- Sin vision: el encoder de vision no se incluye ni se ejecuta; solo texto.
- Sin pruebas de rendimiento: el paquete se convirtio automaticamente y no se ha medido en velocidad ni en una BC-250.
- Calidad limitada de la cuantizacion: el acuerdo top-1 del 76,1 % frente a BF16 implica perdida apreciable de precision en la distribucion de salida.
- Licencia: el repo declara Apache-2.0 pero enlaza a la licencia de Gemma 4 de Google; hay que revisar los terminos del modelo base antes de uso comercial. El parche de PreonStar se aplica sobre un proyecto AGPL-3.0.
- Riesgo de alucinacion y sesgos: no se documentan en esta conversion; se remite a la model card original de Google.
- Idiomas soportados: no disponibles en los metadatos del repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jerimyhawk/gemma-4-26B-A4B-it-BCQ
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Herramienta de cuantizacion BCQ: https://github.com/Trecto34/bcq-quant (commit `9eed3f58f5`: https://github.com/Trecto34/bcq-quant/commit/9eed3f58f57fe48bc2ca0760c78f077324cc222e)
- Motor de ejecucion PreonStar: https://github.com/Trecto34/PreonStar (commit `b815e18707`: https://github.com/Trecto34/PreonStar/commit/b815e18707a99e4b4c11139a0cf3ed6c3cd06dbb)
