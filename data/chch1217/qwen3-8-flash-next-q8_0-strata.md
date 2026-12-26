# chch1217/Qwen3.8-Flash-Next-Q8_0-Strata

## Resumen

Qwen3.8-Flash-Next-Q8_0-Strata es una cuantizacion Q8_0 del modelo Qwen3.8-Flash-Next de Qwen, publicada por el usuario chch1217 y empaquetada en el formato Strata para el proyecto Strata NVFP4. Se trata de una arquitectura MoE (mixture of experts) en la que todos los expertos enrutados se han redondeado a Q8_0 desde el checkpoint original en BF16, mientras que la atencion, el router y el mecanismo PLE de Qwen conservan su precision original. El resultado es la referencia de precision del proyecto Strata: el resto de cuantizaciones (NVFP4, mezclas y variantes GGUF de Unsloth e ISTA-DASLab) se miden contra este modelo.

El modelo cuenta con 51.200.245.760 parametros totales segun los metadatos del Hub y un repositorio de 189,2 GB. Esta orientado a generacion de texto en ingles y chino, con soporte de MTP (multi-token prediction) segun las etiquetas del autor. Su relevancia practica es que permite ejecutar el modelo base con una precision muy cercana al original en equipos con 106 GiB de RAM en uso, a costa de una velocidad de decodificacion notablemente inferior a las variantes de 4 bits (47 tokens/s frente a 177-191 tokens/s en el mismo hardware).

Al ser una cuantizacion de un modelo base, no incorpora entrenamiento propio: hereda el comportamiento del Qwen3.8-Flash-Next original y la licencia qwen-community-1.0 del mismo. Publicada el 26 de diciembre de 2026, no registra descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) segun etiquetas; detalles de capas y atencion no disponibles |
| Parametros totales | 51.200.245.760 (51,2 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han medido prompts de 32.007 tokens en las pruebas del autor) |
| Tipos de cuantizacion | Q8_0 en todos los expertos enrutados; atencion en Q8_0; router en BF16; PLE en FP8 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | qwen-community-1.0 (identificador "other" con license_name qwen-community-1.0) |
| Formato de pesos | Formato Strata (libreria "strata"); no es GGUF ni safetensors estandar |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de tipo MoE, segun las etiquetas del repositorio. La variante aqui descrita no introduce cambios arquitectonicos: es una conversion desde el checkpoint BF16 de Qwen en la que el autor ha redondeado todos los expertos enrutados a Q8_0 y ha empaquetado el resultado para el motor Strata NVFP4. La atencion se mantiene tambien en Q8_0, el router conserva su precision BF16 original y el mecanismo PLE (probablemente un mecanismo de embeddings de posicion o de tipo similar, no especificado en la informacion disponible) se mantiene en FP8 de Qwen. El autor la describe como la referencia de precision del proyecto, lo que implica que el resto de variantes se comparan frente a ella en tokens generados identicos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF, DPO u otras tecnicas de alineamiento. Las etiquetas mencionan "mtp" (multi-token prediction), que sugiere que el modelo soporta prediccion de varios tokens por paso para acelerar la decodificacion, aunque no se detalla como se implementa en esta cuantizacion. Tampoco hay datos sobre innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

Un detalle relevante del empaquetado es el "route tail skip" (salto de cola de ruta) que las variantes GGUF activan por defecto para ganar alrededor de un 10 % de velocidad de decodificacion a costa de alejarse ligeramente de la referencia Q8_0; en las pruebas comparativas el autor lo desactiva en todos los modelos para aislar el efecto de la cuantizacion.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino, segun los idiomas declarados.
- Razonamiento y generacion de codigo, inferidos del modelo base Qwen3.8 y corroborados por el conjunto de evaluacion del autor (codigo, documentacion, chats en ingles y ucraniano y transcripciones de agentes).
- Prediccion de multiples tokens (MTP) segun las etiquetas del repositorio; el rendimiento real de esta caracteristica en esta cuantizacion no esta documentado.
- Capacidad de agente y conversaciones multi-turno: las pruebas del autor incluyen transcripciones de agentes, lo que indica uso en flujos de agente.
- No se declaran capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Referencia de evaluacion de cuantizaciones: el propio autor la usa como linea base para medir cuanto se aleja cada variante de 4 y 3 bits del modelo Q8_0. Un equipo que desarrolle sus propias cuantizaciones puede adoptarla como patron de comparacion con el mismo texto y el mismo hardware.
- Generacion de codigo con maxima fidelidad al modelo original: al mantener todos los expertos en Q8_0, es adecuada para tareas donde pequenos cambios de token alteran el resultado (refactorizaciones, generacion de tests), en estaciones de trabajo con 128 GB de RAM.
- Documentacion tecnica y resumenes en ingles y chino: la ventana de 32.000 tokens verificada en las pruebas del autor permite procesar documentos largos en un solo prompt, con la precision de la referencia.
- Flujos de agente con contexto largo: las transcripciones de agentes forman parte del conjunto de evaluacion del autor, y los prompts de 32.000 tokens se leen en 10,3 segundos en un Ryzen 9 9950X3D con 128 GB, lo que lo hace viable para agentes interactivos aunque con decodificacion lenta.
- Auditoria de calidad de modelos cuantizados: comparar con este modelo las salidas de las variantes NVFP4 o GGUF para decidir si la perdida de precision del 5-16 % medida en el repositorio es aceptable en un caso de uso concreto.
- Investigacion sobre cuantizacion de MoE: permite estudiar el impacto de mantener routers en BF16 y atencion en Q8_0 frente a cuantizar todo el modelo, ya que el autor detalla que precision conserva cada componente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares). Lo que si proporciona el autor es una comparativa experimental de fidelidad y velocidad relativa al propio modelo Q8_0, medida sobre 5.153 tokens de codigo, documentacion, chats en ingles y ucraniano y transcripciones de agentes:

| Modelo | Mismo token top que Q8_0 | Decodificacion (tokens/s) | Prompt de 32K | RAM en uso | PC necesario para esa velocidad |
|---|---:|---:|---:|---:|---:|
| Q8_0 Strata (este modelo) | 100 % (referencia) | 47 | 10,3 s | 106 GiB | 128 GB |
| NVFP4 + Q8_0 mix (Strata) | 95,0 % | 91 | 4,2 s | 105 GiB | 128 GB |
| Unsloth UD-Q4_K_XL | 94,1 % | 169 | 4,9 s | 77 GiB | 96 GB |
| NVFP4 GPTQ (Strata) | 93,6 % | 177 | 3,9 s | 69 GiB | 96 GB |
| NVIDIA NVFP4 | 92,9 % | 167 | 3,9 s | 69 GiB | 96 GB |
| NVIDIA FP4-Local (QAD) | 92,2 % | 191 | 3,7 s | 69 GiB | 96 GB |
| Unsloth UD-Q3_K_XL | 90,7 % | 208 | 3,8 s | 58 GiB | 96 GB |
| ISTA-DASLab IQ3_S | 90,0 % | 228 | 3,9 s | 52 GiB | 64 GB |
| ISTA-DASLab IQ3_XXS | 87,3 % | 239 | 3,9 s | 45 GiB | 64 GB |
| ISTA-DASLab IQ2_XS | 85,0 % | 265 | 4,2 s | 38 GiB | 48 GB |
| ISTA-DASLab Q2_0 | 84,1 % | 256 | 3,9 s | 37 GiB | 48 GB |

Condiciones de medida: RTX 5090 (32 GB), Ryzen 9 9950X3D, 128 GB de DDR5-5600, Windows 11, motor de Strata NVFP4 0.1.42-nvfp4.1; mediana de 3 ejecuciones con 4 chats greedy de hasta 1.500 tokens y un prompt de 32.007 tokens. En todos los modelos los expertos se ejecutaron en CPU y con route tail skip desactivado.

## Requisitos de hardware

- VRAM/GPU: el autor no indica requisitos de VRAM concretos; las pruebas se hicieron con una RTX 5090 de 32 GB, con los expertos en CPU.
- RAM: requiere un PC con 128 GB de RAM. La RAM en uso reportada es de 106 GiB, y el modelo Q8_0 se ejecuta por si mismo en modo de baja RAM con 100 GiB de expertos bloqueados en memoria. El instalador consulta la RAM disponible y exige 128 GB para esta variante.
- Modelo grande (189,2 GB en repositorio): no cabe en GPU de consumo; la descarga completa ocupara mas espacio que los 189,2 GB de disco, aunque el inicio rapido solo descarga los ficheros de expertos si ya se ha instalado la variante NVFP4 GPTQ.
- Despliegue: exclusivamente mediante el proyecto Strata NVFP4 (release 0.1.42-nvfp4.2 o superior) en Windows, con el script START-HERE.bat --family qwen-q8. No constan soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Rendimiento estimado: 47 tokens/s en decodificacion y 10,3 s para un prompt de 32.007 tokens segun las medidas del autor, aproximadamente un cuarto de la velocidad de la variante NVFP4 GPTQ (177 tokens/s) en el mismo PC.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad frente a Q8_0 | Velocidad (tok/s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Q8_0 Strata (este modelo) | 51,2 mil millones | no disponible (32K verificados) | referencia | 47 | qwen-community-1.0 | Hugging Face (chch1217, Maximalian228) |
| Qwen3.8-Flash-Next NVFP4 GPTQ (Strata) | 51,2 mil millones | no disponible | 93,6 % | 177 | qwen-community-1.0 | Hugging Face (Maximalian228) |
| Unsloth Qwen3.8-Flash-Next GGUF UD-Q4_K_XL | 51,2 mil millones | no disponible | 94,1 % | 169 | qwen-community-1.0 | Hugging Face (unsloth) |
| NVIDIA Qwen3.8-Flash-Next FP4-Local | 51,2 mil millones | no disponible | 92,2 % | 191 | no disponible | Hugging Face (nvidia) |
| ISTA-DASLab Qwen3.8-Flash-Next IQ3_XXS | 51,2 mil millones | no disponible | 87,3 % | 239 | no disponible | Hugging Face (ISTA-DASLab) |

Todas las variantes comparten el mismo modelo base (Qwen3.8-Flash-Next) y, por tanto, el mismo numero de parametros. La eleccion entre ellas es un compromiso entre fidelidad y velocidad/RAM: este modelo maximiza la fidelidad (referencia del 100 %) a cambio de la menor velocidad (47 tokens/s) y del mayor requisito de RAM (128 GB).

## Limitaciones y advertencias

- La decodificacion a 47 tokens/s es aproximadamente un cuarto de la velocidad de la variante NVFP4 GPTQ y 4-5 veces mas lenta que las variantes de 2-3 bits, por lo que no es adecuada para despliegues de baja latencia.
- Requiere 128 GB de RAM; el instalador rechaza PCs con menos memoria, y el modelo no esta pensado para ejecutarse en vRAM de GPU de consumo.
- Solo soporta manualmente mediante el proyecto Strata NVFP4 y suma unicamente Windows, segun la informacion disponible; no hay integracion documentada con motores estandar.
- Idiomas declarados: solo ingles y chino. El conjunto de evaluacion del autor incluye chats en ucraniano, pero no se declara soporte de ese idioma.
- Licencia qwen-community-1.0 con identificador "other": es la licencia del modelo base y puede imponer condiciones especificas para uso comercial; debe revisarse el archivo LICENSE del repositorio antes de uso en produccion.
- Al ser una cuantizacion del checkpoint BF16, la salida no es identica a la del modelo original, aunque se conserva la precision BF16 en el router y FP8 en el PLE.
- Riesgo de alucinacion y sesgos del modelo base no documentados en la informacion disponible.
- El repositorio no registra descargas ni valoraciones y el commit de subida es del mismo dia de la creacion, lo que indica una publicacion muy reciente y sin validacion comunitaria.
- Los datos de velocidad y fidelidad provienen unicamente del autor y no han sido replicados de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chch1217/Qwen3.8-Flash-Next-Q8_0-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Proyecto Strata NVFP4: https://github.com/sergqwer/strata-nvfp4
- Variante Q8_0 referenciada en la tabla del autor: https://huggingface.co/Maximilian228/Qwen3.8-Flash-Next-Q8_0-Strata
- Variante NVFP4 + Q8_0 mix: https://huggingface.co/Maximilian228/Qwen3.8-Flash-Next-NVFP4-Q8-Mix-Strata
- Variante NVFP4 GPTQ: https://huggingface.co/Maximilian228/Qwen3.8-Flash-Next-NVFP4-GPTQ-Strata
- Variante NVIDIA NVFP4 convertida: https://huggingface.co/Maximilian228/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Strata
- NVIDIA FP4-Local: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-FP4-Local
- Unsloth Qwen3.8-Flash-Next GGUF: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- ISTA-DASLab Qwen3.8-Flash-Next GSQ-RCO GGUF: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
