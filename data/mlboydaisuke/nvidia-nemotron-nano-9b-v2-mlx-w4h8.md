# mlboydaisuke/NVIDIA-Nemotron-Nano-9B-v2-MLX-w4h8

## Resumen

NVIDIA-Nemotron-Nano-9B-v2-MLX-w4h8 es una version cuantizada en formato MLX del modelo nvidia/NVIDIA-Nemotron-Nano-9B-v2, publicada por el usuario mlboydaisuke. Se trata de una conversion de pesos pensada para ejecutar el modelo de NVIDIA en Apple silicon mediante mlx-lm, con un esquema de cuantizacion mixto denominado w4h8: 4 bits para todas las capas lineales del cuerpo y 8 bits para el token embedding y el output head, con grupo de cuantizacion de 32 y tensores pequenos como las normas en bfloat16.

El proposito declarado de esta conversion es servir de referencia reproducible en el proyecto edge-llm-bench, que compara runtimes sobre el mismo modelo solo cuando cada runtime almacena cuerpo, embedding y head con los mismos anchos de cuantizacion. Sus anchos coinciden con los de NVIDIA-Nemotron-Nano-9B-v2_int4.litertlm de litert-community, lo que la convierte en una alternativa directa para medir rendimiento en Mac con Apple silicon frente a LiteRT.

La relevancia actual es practica: permite ejecutar en local un modelo de 9B nominales con una huella de repositorio de 6,2 GB, sin depender de CUDA, y comparar de forma justa el rendimiento de MLX con otros runtimes. La ficha se elabora con la informacion disponible en la model card y en los metadatos de Hugging Face; no se dispone de resultados de benchmarks ni de especificaciones detalladas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h (segun los tags; no se detalla en la informacion disponible) |
| Parametros totales | no disponible (el nombre comercial indica 9B; el recuento no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en capas lineales del cuerpo, 8 bits en token embedding y output head, group_size 32, affine quantization; tensores pequenos (219) en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License Agreement (last modified October 24, 2025) |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es nvidia/NVIDIA-Nemotron-Nano-9B-v2, referenciado en el repositorio de revision 6533e8de2c68e4536bf7c411d7a3ce5734111476. La model card de esta conversion no describe la arquitectura interna ni el proceso de entrenamiento; los unicos indicios son el tag nemotron_h, la configuracion de pipeline text-generation y los tags conversational y custom_code. La model card indica que esta carpeta solo difiere del modelo fuente en la cuantizacion descrita.

La conversion se genero con mlx-lm 0.32.2 aplicando cuantizacion afina mediante la funcion convert y un predicado que asigna 8 bits con group_size 32 a backbone.embeddings y lm_head, y 4 bits con group_size 32 al resto de modulos cuantizables. No se dispone de informacion sobre tokens de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF, DPO) ni innovaciones tecnicas del modelo base.

## Capacidades

- Generacion de texto conversacional y continuacion de prompts, segun el pipeline text-generation y el tag conversational.
- Compatible con mlx-lm 0.32.2 para generacion en Apple silicon y en CPU x86_64 bajo Linux; la model card indica que respondio correctamente cuatro preguntas cortas en una comprobacion funcional basica.
- No se ha documentado soporte explícito de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponible; los idiomas no estan declarados en los metadatos.
- Al no existir una model card tecnica propia del modelo base en esta ficha, no se pueden confirmar capacidades de codigo, matematicas o vision.

## Casos de uso

- Evaluacion comparativa de runtimes en Apple silicon: usar este modelo como instancia w4h8 dentro de edge-llm-bench para medir latencia y throughput de MLX frente a LiteRT con la misma politica de cuantizacion.
- Inferencia local en Mac con mlx-lm: ejecutar generacion de texto con el comando documentado, util para prototipos de chat y pruebas de continuacion de prompts sin GPU dedicada.
- Pruebas de regresion funcional en CPU Linux: la model card reporta una comprobacion basica en x86_64, por lo que sirve para validar tuberias de carga y generacion en entornos sin acelerador.
- Prototipado de aplicaciones conversacionales offline: el tag conversational y el formato MLX permiten integrar el modelo en herramientas locales de escritorio en macOS.
- Reproduccion de cuantizaciones: el script de conversion incluido permite reconstruir la carpeta y verificar el comportamiento de la cuantizacion afina de mlx-lm sobre un modelo de 9B nominales.
- Comparacion de esquemas de cuantizacion: al fijar 4 bits en el cuerpo y 8 bits en embedding y head, sirve como referencia para estudiar el impacto de distintos anchos en la calidad de salida en el ecosistema Apple silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una comprobacion funcional basica en la que el modelo respondio correctamente cuatro preguntas cortas con mlx-lm 0.32.2 sobre CPU x86_64 en Linux. No hay cifras de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM o memoria unificada estimada: no disponible de forma verificada; el repositorio ocupa 6,2 GB en disco y la model card no aporta cifras de memoria en ejecucion.
- GPU recomendadas: no disponible; el caso de uso principal declarado es Apple silicon Mac, compatible con la memoria unificada de la familia M.
- Cabe en CPU: segun la model card, se ejecuto con mlx-lm 0.32.2 en CPU x86_64 bajo Linux en una comprobacion funcional, sin datos de latencia.
- Opciones de despliegue: mlx-lm 0.32.2 (comando mlx_lm.generate documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Autor | Cuantizacion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-Nano-9B-v2-MLX-w4h8 | mlboydaisuke | 4 bits cuerpo, 8 bits embedding y head | MLX safetensors | NVIDIA Open Model License | Hugging Face (114 descargas, 0 likes) |
| NVIDIA-Nemotron-Nano-9B-v2 | nvidia | pesos originales (cuantizacion no indicada) | no disponible en esta ficha | NVIDIA Open Model License | Hugging Face, modelo fuente |
| NVIDIA-Nemotron-Nano-9B-v2_int4.litertlm | litert-community | 4 bits en el mismo esquema de anchos | litertlm | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento, contexto ni parametros verificados para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinacion, idiomas soportados ni longitud de contexto; estos datos deben verificarse en la model card del modelo base.
- La licencia NVIDIA Open Model License exige leer el acuerdo antes del uso, incluir el archivo NOTICE con la atribucion y entregar una copia del acuerdo a los redistribuidores.
- Si se elude, desactiva, reduce la eficacia o circumvala cualquier limitacion tecnica, guardrail de seguridad, mecanismo de cifrado o autenticacion sin un guardrail sustancialmente equivalente, los derechos bajo el acuerdo terminan automaticamente.
- El uso debe ser coherente con los terminos Trustworthy AI de NVIDIA.
- El alcance del recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir del nombre 9B.
- La conversion solo cambia la cuantizacion, por lo que hereda cualquier limitacion del modelo base, no documentada en esta carpeta.
- Creado y actualizado en diciembre de 2026 con un numero muy bajo de descargas (114); la carpeta no incluye validaciones de calidad extendidas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mlboydaisuke/NVIDIA-Nemotron-Nano-9B-v2-MLX-w4h8
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2
- Revision del modelo base usada: https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-9B-v2/blob/6533e8de2c68e4536bf7c411d7a3ce5734111476/README.md
- Modelo comparable LiteRT: https://huggingface.co/litert-community/NVIDIA-Nemotron-Nano-9B-v2
- Proyecto de benchmarking: https://github.com/john-rocky/edge-llm-bench
- Licencia en el repositorio: https://huggingface.co/mlboydaisuke/NVIDIA-Nemotron-Nano-9B-v2-MLX-w4h8/blob/main/LICENSE
- NOTICE: https://huggingface.co/mlboydaisuke/NVIDIA-Nemotron-Nano-9B-v2-MLX-w4h8/blob/main/NOTICE
- Terminos Trustworthy AI de NVIDIA: https://www.nvidia.com/en-us/agreements/trustworthy-ai/terms/
