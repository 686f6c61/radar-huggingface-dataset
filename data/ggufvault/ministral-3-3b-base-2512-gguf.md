# ggufvault/Ministral-3-3B-Base-2512-GGUF

## Resumen

Ministral-3-3B-Base-2512-GGUF es la version cuantizada en formato GGUF del modelo multimodal mistralai/Ministral-3-3B-Base-2512, publicada por el usuario ggufvault. Se trata de un modelo de la familia Mistral 3 con arquitectura Mistral3ForConditionalGeneration, capaz de procesar entradas de imagen y texto (pipeline image-text-to-text) y de generar texto en ocho idiomas. El repositorio ofrece conversiones estaticas K-Quant (Q8_0, Q6_K y Q5_K_M) generadas con llama.cpp, junto con el proyector multimodal mmproj cuantizado a Q8_0, lo que permite ejecutar inferencia local con vision en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha radica en que permite desplegar un modelo multimodal de clase 3B en hardware de consumo, con un peso de entre 2,60 GB y 3,65 GB segun la cuantizacion, y con una licencia Apache 2.0 que facilita el uso comercial. El repo indica 3,85B de parametros en la model card, mientras que los metadatos del Hub registran 3.429.006.336 parametros de pesos completos; ambas cifras se recogen a continuacion sin resolver la discrepancia.

El modelo base esta etiquetado como base (no instruct), por lo que su comportamiento esperado es de modelo de continuacion de texto y de comprender imagenes, no de asistente instruido de forma nativa, aunque el repo documenta el formato de prompt Mistral con tokens de sistema y de instruccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (multimodal imagen-texto) |
| Parametros totales | 3,85B segun la model card; 3.429.006.336 segun los metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M; el repo menciona tambien Q4_K_M en el metodo de conversion; mmproj en Q8_0 |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); libreria declarada transformers |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Mistral3ForConditionalGeneration, un transformer con soporte multimodal que combina un codificador de vision y un proyector (mmproj) con el decodificador de lenguaje. El repositorio cuantiza por separado el proyector multimodal (mmproj-Ministral-3-3B-Base-2512-Q8_0.gguf, 0,46 GB) y los pesos del modelo (Q8_0, Q6_K y Q5_K_M), de modo que llama.cpp puede cargar ambos componentes para tareas de image-text-to-text.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni la aplicacion de RLHF o DPO del modelo base. La informacion disponible se refiere unicamente al proceso de cuantizacion: conversiones estaticas K-Quant mediante llama.cpp, calibradas con el corpus bartowski_v6, descrito como GGUFVault v6 Hybrid (chat, tool, codigo y cadena de pensamiento), con composicion a partir de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El README indica ademas que las cuantizaciones ponderadas iMatrix (IQ4_NL, IQ4_XS, IQ3_M) se distribuyen en un repositorio separado.

## Capacidades

- Generacion de texto y continuacion a partir de prompts, con formato Mistral documentado.
- Comprension de imagenes y texto (image-text-to-text) mediante el proyector mmproj cuantizado.
- Multilingue en ocho idiomas: ingles, frances, espanol, aleman, italiano, portugues, neerlandes y chino.
- Soporte de instalacion en runtimes de inferencia local compatibles con GGUF: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad declarada con vLLM (etiqueta) y con mistral-common para el procesado de prompts.
- No se documentan en la informacion disponible capacidades especificas de tool calling, razonamiento agente ni modo thinking para esta variante.

## Casos de uso

- Analisis de imagenes en local sin salida de datos: el modelo puede recibir una imagen y una pregunta de texto mediante llama.cpp u Ollama con el archivo mmproj cargado, lo que permite describir o consultar capturas en equipos de escritorio sin enviar contenido a servicios en la nube.
- Extraccion de informacion de documentos escaneados: con Q8_0 (3,65 GB) se puede procesar una imagen de formulario o ticket para extraer campos en un pipeline de automatizacion documental dentro de una red interna.
- Prototipado multimodal en investigacion: el formato GGUF y las cuantizaciones Q5_K_M y Q6_K permiten comparar el efecto de la cuantizacion en tareas de vision y texto en un entorno reproducible con llama.cpp.
- Asistencia multilingue en atencion al cliente: al cubrir ocho idiomas, el modelo puede gestionar conversaciones en espanol, frances, aleman, italiano, portugues, neerlandes, ingles y chino en una misma instalacion.
- Integracion como backend OpenAI-compatible: llama-server expone una API compatible con OpenAI en el puerto 8080, lo que permite conectarlo a aplicaciones existentes de generacion de texto o de preguntas sobre imagenes.
- Bases para ajuste fino posterior: al distribuirse en formato GGUF de cuantizacion estatica con calidad proxima a BF16 en Q8_0, sirve como referencia para validar el modelo antes de desplegar variantes mas pequenas en produccion.
- Ejecucion en entornos con GPU de consumo: Light local con LM Studio o Ollama permite pruebas de vision y texto en equipos de escritorio con 4-6 GB de VRAM efectiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima estimada segun la tabla del repositorio:
  - mmproj Q8_0 (0,46 GB): aproximadamente 1,1 GB.
  - Q5_K_M (2,60 GB): aproximadamente 3,2 GB.
  - Q6_K (2,94 GB): aproximadamente 3,5 GB.
  - Q8_0 (3,65 GB): aproximadamente 4,5 GB.
- GPU recomendadas: no disponible de forma explicita en la informacion; el modelo cabe con holgura en GPU de consumo con al menos 4-6 GB de VRAM para Q5_K_M y Q6_K, y requiere aproximadamente 5 GB para Q8_0.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM para las cuantizaciones recomendadas; en tarjetas con 4 GB solo caberia la mmproj y los pesos en RAM con descarga parcial.
- Opciones de despliegue: llama.cpp (llama serve, llama-cli, llama-server), Ollama, LM Studio, Jan, KoboldCpp, Open WebUI y, segun la etiqueta del repo, vLLM.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No hay informacion suficiente en la ficha para fijar comparativas numericas con otros modelos. Las alternativas que el propio repositorio menciona son las variantes de cuantizacion del mismo modelo, que se comparan a continuacion:

| Variante | Tamano | RAM/VRAM minima | Relacion con el modelo |
|---|---|---|---|
| mmproj Q8_0 | 0,46 GB | ~1,1 GB | Proyector multimodal, necesario para vision |
| Q5_K_M | 2,60 GB | ~3,2 GB | Opcion recomendada por equilibrio |
| Q6_K | 2,94 GB | ~3,5 GB | Recomendada por calidad y retencion de razonamiento |
| Q8_0 | 3,65 GB | ~4,5 GB | Maxima calidad en esta familia, casi identica a BF16 |
| iMatrix (i1-GGUF) | no disponible | no disponible | Cuantizaciones ponderadas distribuidas en repositorio aparte |

No se dispone de informacion sobre modelos comparables externos (parametros, contexto, rendimiento, licencia) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base es "Base" y no "Instruct": no esta ajustado mediante RLHF para seguir instrucciones, por lo que su comportamiento nativo es de continuacion de texto y comprension de imagenes; el formato de prompt Mistral puede no bastar para usos conversacionales sin ajuste previo.
- Discrepancia de parametros: la model card indica 3,85B y los metadatos del Hub 3.429.006.336; conviene verificarlo antes de dimensionar hardware.
- No hay datos publicados de benchmarks en la informacion disponible, por lo que no se pueden garantizar capacidades de razonamiento, matematicas o codigo.
- Al ser cuantizaciones estaticas K-Quant, las tareas de precision numerica o de codigo sensible pueden degradarse respecto a BF16, especialmente en Q5_K_M.
- La licencia Apache 2.0 permite uso comercial, pero se aplica al modelo base y a la cuantizacion; hay que revisar las condiciones del modelo base original aptas para el caso concreto.
- Riesgo de alucinacion: no se documenta en la informacion disponible; en general los modelos base tienen mayor probabilidad de generar continuaciones no veraces.
- La vision depende de cargar correctamente el archivo mmproj; si solo se carga el archivo de pesos, no habra capacidad multimodal.
- No se especifica la longitud de contexto del modelo en la informacion proporcionada; los ejemplos de llama.cpp usan -c 8192, pero no se confirma como limite oficial.
- La informacion de idiomas proviene de la model card y no se acompania de evaluaciones por idioma.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Ministral-3-3B-Base-2512-GGUF
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Base-2512
- Perfil del autor: https://huggingface.co/ggufvault
- Repositorio iMatrix: https://huggingface.co/ggufvault/Ministral-3-3B-Base-2512-i1-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
