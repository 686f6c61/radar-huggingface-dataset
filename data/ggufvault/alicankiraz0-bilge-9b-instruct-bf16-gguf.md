# ggufvault/AlicanKiraz0-Bilge-9B-Instruct-BF16-GGUF

## Resumen
AlicanKiraz0-Bilge-9B-Instruct-BF16-GGUF es una coleccion de ficheros GGUF cuantizados del modelo AlicanKiraz0-Bilge-9B-Instruct-BF16, publicado el 28 de diciembre de 2026 por el usuario ggufvault. Con 9.031.693.312 parametros de pesos completos segun los metadatos del Hub, el modelo base deriva, a su vez, de la linea BILGEM-AI/Bilge-9B-base y comparte arquitectura Qwen3ForCausalLM, con una ventana de contexto maxima de 40.960 tokens y soporte conversacional mediante plantilla ChatML.

Esta variante no anade entrenamiento nuevo: su aportacion es operativa, pues convertir el modelo a cuantizaciones estaticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) permite ejecutarlo en local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, reduciendo el requisito de memoria hasta unos 5,97 GB en Q4_K_M. Resulta relevante para desarrolladores que necesitan desplegar un modelo conversacional de 9B en hardware de consumo, con una ventana de 40K y compatibilidad con tool calling, sin depender de infraestructura de servidor.

El repo tiene 20,5 GB de tamano total (suma de todas las cuantizaciones publicadas), 602 descargas y 1 like en el momento de redactar esta ficha. El unico idioma declarado en la model card es turco (tr).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 9.031.693.312 (~9,03B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q6_K, Q5_K_M y Q4_K_M (esta variante); IQ4_NL, IQ4_XS, IQ3_M y similares disponibles en el repo i1-GGUF separado |
| Idiomas soportados | Turco (tr) |
| Licencia | other |
| Formato de pesos | GGUF (cuantizaciones K-Quant generadas con llama.cpp); el modelo base se publica en BF16 |
| Plantilla de chat | ChatML (472 caracteres), lista para --jinja |
| Tokens de parada / EOS | `<|im_end|>`, `<|im_start|>` |
| Libreria | transformers / llama.cpp |
| Repo | 20,5 GB (todas las cuantizaciones) |

## Arquitectura y entrenamiento
La arquitectura del modelo subyacente es Qwen3ForCausalLM, un transformer causal denso de 9,03B parametros con ventana de contexto de 40.960 tokens y plantilla de conversacion ChatML. La model card de esta variante no documenta datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF o DPO); esos datos corresponderian a BILGEM-AI/Bilge-9B-base y a AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-BF16, y no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta publicacion reside en el proceso de cuantizacion: conversion estatica K-Quant mediante llama.cpp y calibracion con el corpus bartowski_v6, descrito en la model card como un mix hibrido de chat, herramientas, codigo y cadena de pensamiento formado por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La model card indica que las cuantizaciones IQ ponderadas con iMatrix se publican por separado en ggufvault/AlicanKiraz0-Bilge-9B-Instruct-BF16-i1-GGUF. No se documentan innovaciones de inferencia como decodificacion especulativa ni atencion lineal.

## Capacidades
- Generacion de texto conversacional multi-turno con plantilla ChatML y ventana de contexto de 40.960 tokens.
- Soporte de tool calling / function calling documentado en la model card, con el formato `<tool_call>{"name": "...", "arguments": {...}}</tool_call>` y definicion de herramientas dentro del mensaje de sistema.
- Generacion de codigo y resolucion de problemas matematicos por cadena de pensamiento, segun la composicion del corpus de calibracion (gsm8k y python_code_instructions_18k_alpaca).
- Razonamiento multi-paso respaldado por el corpus de calibracion con CoT.
- Capacidades multilingues limitadas: solo turco declarado como idioma soportado.
- Despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI; compatibilidad con endpoints de Hugging Face (tag endpoints_compatible).
- No se documentan capacidades de vision, audio ni de modo de pensamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso
- Asistente conversacional en turco en local: con una ventana de 40.960 tokens y plantilla ChatML, el modelo puede mantener conversaciones multi-turno de contexto largo sobre texto turco en un portatil con GPU de consumo, usando Q4_K_M (5,97 GB).
- Integracion agentica con tool calling: el soporte documentado de `<tool_call>` y la definicion de herramientas en el mensaje de sistema permiten construir agentes que invoquen APIs o ejecuten funciones locales mediante un runtime compatible con llama.cpp u Ollama.
- Generacion de codigo en pipelines de desarrollo: el modelo se calibro con ejemplos de codigo Python (python_code_instructions_18k_alpaca) y puede utilizarse como autocompletado o revisor de codigo en editores locales como LM Studio o Jan.
- Razonamiento matematico asistido: el corpus de calibracion incluye gsm8k con cadenas de razonamiento, por lo que puede usarse para resolver problemas aritmeticos paso a paso en entornos sin conexion.
- Chat de soporte con contexto amplio en turco: la ventana de 40K permite pasar documentos de referencia largos como contexto de sistema y responder consultas sobre ellos, con la salvedad del idioma declarado.
- Prototipado rapido offline: al distribuirse en Q6_K, Q5_K_M y Q4_K_M, el modelo puede cargarse en Open WebUI o Ollama para evaluar comportamiento instructivo antes de escalar a infraestructura mayor.
- Uso educativo y de investigacion: al ser una cuantizacion de un modelo base no comercialmente documentado con licencia "other", encaja mejor en experimentacion que en produccion sujeta a requisitos legales estrictos.

## Benchmarks y rendimiento
La model card copia una imagen del modelo base con las cifras "Instruct %69,55" y "Base %59,29", pero no especifica a que benchmark corresponden, por lo que no se pueden presentar como resultados de MMLU, HumanEval ni GSM8K.

No se han publicado resultados de benchmarks desglosados en la informacion disponible.

## Requisitos de hardware
- Q6_K: 7,70 GB de fichero; minimo recomendado ~9,4 GB de RAM/VRAM. Calidad alta, retencion de razonamiento y codigo cerca del original.
- Q5_K_M: 6,81 GB de fichero; minimo recomendado ~8,3 GB de RAM/VRAM. Equilibrio entre calidad y memoria.
- Q4_K_M (recomendado en la model card): 5,97 GB de fichero; encaja en GPU de consumo de 8 GB o superiores ejecutando con offload parcial de capas.
- GPU recomendadas: RTX 4090 u otras GPU con 16-24 GB para Q6_K o Q5_K_M en VRAM completa; RTX 4070/3060 12 GB o similar para Q4_K_M; A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB para Q4_K_M con offload menor, y de forma holgada en 12 GB o mas para cualquiera de las tres cuantizaciones.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidor de endpoints de Hugging Face (tag endpoints_compatible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se han publicado datos comparativos con otros modelos en la informacion proporcionada. La siguiente tabla compara unicamente caracteristicas declaradas frente a alternativas de tamano similar conocidas por sus fichas publicas; los campos no confirmados para el modelo analizado se marcan como no disponible.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlicanKiraz0-Bilge-9B-Instruct-BF16-GGUF | 9,03B | 40.960 | Turco | other | GGUF en llama.cpp, Ollama, LM Studio |
| BILGEM-AI/Bilge-9B-base (linea base) | 9,03B (heredado) | 40.960 (heredado) | No disponible | No disponible | Repo de origen del linaje |
| Alternativas de 8-9B tipo Qwen3/Llama 3.1 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Idiomas: solo se declara turco; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera inferior.
- Licencia "other": no se especifican terminos de uso comercial, por lo que la reutilizacion en produccion requiere revisar la licencia del modelo base y del linaje BILGEM-AI/Bilge-9B-base antes de desplegar.
- Benchmarks: las unicas cifras publicadas (%69,55 instruct y %59,29 base) no indican el benchmark y proceden de una imagen, sin desglose verificable.
- Datos de entrenamiento del modelo base no disponibles en la model card de esta variante; no se pueden evaluar riesgos de sesgo ni de contaminacion.
- Riesgo de alucinacion: al ser un modelo instructivo conversacional de 9B, es esperable en tareas factuales; no hay datos de evaluacion de alucinacion en la informacion disponible.
- Calibracion: los pesos cuantizados provienen de un corpus de calibracion hibrido (bartowski_v6) que incluye ingls y codigo; el impacto en turco respecto al BF16 no esta medido.
- Tool calling: el formato de herramienta esta documentado en la model card, pero no se aportan tasas de exito ni benchmarks de llamada a funciones.
- Despliegue: las cuantizaciones K-Quant no ofrecen IQ ponderadas en este repo; si se requiere menor huella hay que acudir al repo i1-GGUF separado.

## Enlaces
- Repo GGUF en Hugging Face: https://huggingface.co/ggufvault/AlicanKiraz0-Bilge-9B-Instruct-BF16-GGUF
- Modelo base BF16: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-BF16
- Linaje upstream BILGEM-AI/Bilge-9B-base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Repo i1-GGUF con iMatrix iQuant: https://huggingface.co/ggufvault/AlicanKiraz0-Bilge-9B-Instruct-BF16-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion barowski v6 (referenciado): https://huggingface.co/datasets/bartowski/calibration_datav5
- Dataset OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Imagen de benchmarks del modelo base: https://huggingface.co/AlicanKiraz0/AlicanKiraz0-Bilge-9B-Instruct-BF16/resolve/main/benchmark.png
