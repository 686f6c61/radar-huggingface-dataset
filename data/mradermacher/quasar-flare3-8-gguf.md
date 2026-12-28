# mradermacher/Quasar-Flare3.8-GGUF

## Resumen

Quasar-Flare3.8 es un modelo de lenguaje conversacional desarrollado por Convergent-ch (Suiza), orientado a chat, generacion de codigo y razonamiento, y distribuido bajo licencia Apache 2.0. Esta ficha cubre la version cuantizada en GGUF publicada por mradermacher el 25 de diciembre de 2026, que convierte el modelo base a formatos compatibles con llama.cpp y Ollama para su ejecucion local.

El modelo se ha entrenado sobre una mezcla de datasets orientados a instrucciones generales, codigo y matematicas: smoltalk, OpenCodeInstruct, OpenCodeReasoning, OpenMathInstruct-2, OpenR1-Math-220k y MBPP. Los metadatos lo etiquetan como "small-language-model" y "llama", lo que sugiere una arquitectura basada en Llama con adaptadores LoRA, aunque el numero exacto de parametros y la longitud de contexto no aparecen en la informacion disponible.

Su relevancia radica en que es un modelo pequeno, de licencia permisiva y con cuantizaciones que van de 0,6 GB (Q2_K) a 2,3 GB (f16), lo que permite ejecutarlo en hardware de consumo y en entornos locales sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tipo Llama (tags: llama, lora); detalles concretos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); base_model en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible indica que Quasar-Flare3.8 se basa en una arquitectura del tipo Llama con adaptadores LoRA, segun los tags y los metadatos del repositorio. El modelo base es Convergent-ch/Quasar-Flare3.8 y el proceso de cuantizacion ha sido realizado por mradermacher con conversion de tipo hf y cuantizacion estatica (quantize_version 2, output_tensor_quantised 1).

Los datasets de entrenamiento listados son smoltalk (instrucciones generales), OpenCodeInstruct y OpenCodeReasoning (codigo), OpenMathInstruct-2 y OpenR1-Math-220k (matematicas) y MBPP (programacion basica). No se especifican el numero de tokens de entrenamiento, la composicion porcentual del corpus ni si se emplearon tecnicas de RLHF, DPO o RL. Tampoco hay informacion sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat.
- Generacion de codigo, con entrenamiento especifico en datasets de programacion (OpenCodeInstruct, OpenCodeReasoning, MBPP).
- Razonamiento matematico, con datos de OpenMathInstruct-2 y OpenR1-Math-220k.
- Razonamiento multi-paso asociado a los tags "reasoning".
- Compatibilidad con llama.cpp y Ollama, asi como con endpoints compatibles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de pensamiento explicito: no disponible.

## Casos de uso

- Asistente de codigo local en el IDE: gracias a su entrenamiento en OpenCodeInstruct, OpenCodeReasoning y MBPP y a sus cuantizaciones de 0,6 a 0,9 GB, puede ejecutarse en un portatil sin GPU para autocompletado, explicacion de funciones y generacion de tests.
- Tutoria de matematicas en local: los datos de OpenMathInstruct-2 y OpenR1-Math-220k permiten resolver problemas paso a paso en un entorno sin conexion, util para entornos educativos con requisitos de privacidad.
- Chat conversacional integrado en aplicaciones de escritorio: el modelo es conversacional y cabe en menos de 1 GB en Q4_K_M, lo que facilita empaquetarlo dentro de una aplicacion distribuible.
- Prototipado con Ollama: al ser GGUF, se puede levantar con `ollama run` a partir del archivo Q4_K_M para pruebas rapidas de prompts y evaluacion cualitativa antes de pasar a un modelo mayor.
- Generacion de codigo en pipelines offline de CI: para tareas ligeras como generar documentacion a partir de codigo o proponer mensajes de commit, con la ventaja de no depender de APIs externas.
- Filtrado y clasificacion de texto en lote: la licencia Apache 2.0 y el bajo coste de inferencia permiten usarlo como clasificador o resumidor en procesos por lotes sobre CPU.
- Educacion en modelos de lenguaje: el f16 de 2,3 GB permite estudiar el comportamiento de un modelo instructivo pequeno y experimentar con tecnicas de cuantizacion comparando Q2_K frente a Q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K y Q3_K_S, 0,6 GB; Q4_K_S y Q4_K_M, 0,8 GB; Q5_K_M, 0,9 GB; Q6_K, 1,0 GB; Q8_0, 1,3 GB; f16, 2,3 GB. Hay que sumar el espacio para la ventana de contexto (no disponible).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU de consumo con 4 GB o mas de VRAM puede ejecutar las cuantizaciones Q4 y superiores (GTX 1650, RTX 3060, RTX 4090, etc.).
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quasar-Flare3.8 (GGUF) | No disponible | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, GGUF/transformers |
| Qwen2.5-Coder-1.5B | 1,5B | No disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | No disponible en esta ficha | No disponible | Apache 2.0 | Hugging Face |

Nota: los modelos comparables se citan por categoria (modelos pequenos de codigo/razonamiento con licencia permisiva); no se dispone de datos verificados en la informacion proporcionada para establecer una comparacion numerica de rendimiento.

## Limitaciones y advertencias

- Solo entrenado y declarado para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- No hay benchmarks publicados, por lo que no se puede verificar su calidad frente a alternativas.
- Riesgo de alucinacion inherente a modelos pequenos de este tipo, especialmente en tareas de codigo y matematicas fuera de dominio.
- El numero de parametros y la ventana de contexto no se publican; esto dificulta dimensionar despliegues en produccion.
- Riesgo de sesgos no evaluados, dado que no se documenta el filtrado del corpus de entrenamiento.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene revisar la licencia del modelo base y de los adaptadores LoRA en Convergent-ch/Quasar-Flare3.8.
- Las cuantizaciones Q2_K y Q3_K degradan notablemente la calidad; la model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S, Q4_K_M u Q8_0.
- Los archivos GGUF son estaticos; no hay, de momento, cuantizaciones con imatrix o pesos ponderados.
- Los adaptadores LoRA pueden no fusionarse de forma identica al modelo original; conviene validar el comportamiento tras la cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Quasar-Flare3.8-GGUF
- Modelo base: https://huggingface.co/Convergent-ch/Quasar-Flare3.8
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Quasar-Flare3.8-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Datasets de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smoltalk, https://huggingface.co/datasets/nvidia/OpenCodeInstruct, https://huggingface.co/datasets/nvidia/OpenCodeReasoning, https://huggingface.co/datasets/nvidia/OpenMathInstruct-2, https://huggingface.co/datasets/open-r1/OpenR1-Math-220k, https://huggingface.co/datasets/google-research-datasets/mbpp
- Empresa del cuantizador: https://www.nethype.de/
