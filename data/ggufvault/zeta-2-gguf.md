# ggufvault/zeta-2-GGUF

## Resumen

zeta-2-GGUF es la version cuantizada en formato GGUF del modelo zed-industries/zeta-2, un modelo de lenguaje de 8.250.462.208 parametros (8,25 B) orientado a generacion de texto y, segun las etiquetas del repositorio, a prediccion y sugerencia de ediciones de codigo. La cuantizacion la realiza ggufvault mediante llama.cpp con el metodo estatico K-Quant, generando ficheros Q6_K, Q5_K_M y Q4_K_M listos para ejecutarse localmente en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo subyacente emplea la arquitectura LlamaForCausalLM con una ventana de contexto maxima de 32.768 tokens y declara una unica lengua soportada: ingles. Su linaje aguas arriba se remonta a ByteDance-Seed/Seed-Coder-8B-Base, lo que explica la orientacion a tareas de codigo. La licencia es Apache 2.0, tanto en el modelo base como en esta cuantizacion.

La relevancia practica de este repositorio es que traduce un modelo de 8,25 B a ficheros de entre 5,59 GB y 7,12 GB, de modo que puede desplegarse en GPU de consumo con 8 a 12 GB de VRAM, algo imposible con los pesos en precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal, segun el autor de la cuantizacion) |
| Parametros totales | 8.250.462.208 (8,25 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-Quant estatico via llama.cpp); variantes iQuant en repositorio aparte |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien transformers como libreria declarada) |
| Tamano del repositorio | 19,0 GB en total |
| Modelo base | zed-industries/zeta-2 |
| Linaje aguas arriba | ByteDance-Seed/Seed-Coder-8B-Base |
| Etiquetas/pipeline | text-generation, edit-prediction, next-edit-suggestion |

## Arquitectura y entrenamiento

La model card cuantizada describe el modelo como LlamaForCausalLM con 8,25 B de parametros y 32.768 tokens de contexto. Es, por tanto, un transformer causal denso de la familia Llama, sin mezcla de expertos. No se documentan en la informacion proporcionada detalles sobre el numero de tokens de entrenamiento, la composicion del dataset del modelo original ni si se aplicaron etapas de RLHF o DPO al modelo base; los datos disponibles del linaje indican que parte de Seed-Coder-8B-Base de ByteDance.

La informacion disponible si detalla el procedimiento de cuantizacion: conversion estatica K-Quant mediante llama.cpp con niveles Q8_0, Q6_K, Q5_K_M y Q4_K_M. El corpus de calibracion es "bartowski_v6" en su variante GGUFVault v6 Hybrid, con mezcla estratificada de chat, herramientas, codigo y cadena de pensamiento (chat + tool + code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, y tampoco hay informacion sobre las etiquetas think en la model card proporcionada.

## Capacidades

- Generacion de texto en ingles con contexto de hasta 32.768 tokens.
- Generacion y completado de codigo, heredado del linaje Seed-Coder-8B-Base.
- Prediccion de ediciones y sugerencia de la siguiente edicion (etiquetas edit-prediction y next-edit-suggestion), orientada a asistentes de edicion en IDE.
- Razonamiento matematico de tipo cadena de pensamiento, segun el uso de openai/gsm8k en la calibracion (el repo no confirma explicitamente un modo de razonamiento dedicado).
- Uso en pipelines de chat multi-turno.
- Compatibilidad con endpoints y runtimes de inferencia local: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y KoboldCpp.
- Soporte de tool calling o function calling: no documentado explicitamente en la informacion disponible (el corpus de calibracion incluye datos de herramientas, pero no se garantiza una interfaz de function calling).
- Capacidades de agentes multi-paso: no documentadas.
- Vision, audio u otras modalidades: no disponibles.
- Multilingue: limitado a ingles segun el campo language.

## Casos de uso

- Autocompletado y sugerencia de ediciones en IDE: el modelo esta etiquetado como edit-prediction y next-edit-suggestion y desciende de un modelo de codigo, por lo que puede integrarse como motor local de predicciones sobre el fichero abierto sin enviar codigo a la nube, con un Q4_K_M de 5,59 GB.
- Asistente de programacion en local para desarrolladores con GPU de consumo: con Q4_K_M (~6,8 GB de RAM/VRAM minimos) o Q5_K_M (~7,7 GB) se puede ejecutar en Ollama o LM Studio y mantener el conocimiento del codigo propietario dentro de la maquina.
- Revision automatizada de codigo en CI/CD: la ventana de 32.768 tokens permite pasar ficheros completos o diffs extensos al modelo y generar comentarios de revision; el elevado nivel HumanEval del linaje (77,4) indica una base solida para tareas de codigo.
- Generacion de pruebas unitarias y snippets de Python: el corpus de calibracion incluye python_code_instructions_18k_alpaca y el modelo base es de codigo, lo que lo hace util para generar funciones y tests a partir de especificaciones en ingles.
- Chat tecnico en ingles y asistencia en documentacion: el contexto de 32K admite conversaciones multi-turno con manuales o documentos extensos pegados en el prompt, aunque solo en ingles.
- Razonamiento matematico y resolucion de problemas paso a paso: el uso de gsm8k en la calibracion sugiere cierta capacidad para problemas aritmeticos simples, util como apoyo educativo en ingles.
- Despliegue embebido en herramientas de escritorio (Jan, Open WebUI, KoboldCpp): al ser GGUF estatico con ficheros de 5,59 a 7,12 GB, encaja en aplicaciones de escritorio que ofrecen inferencia local sin dependencias de GPU de datacenter.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al linaje aguas arriba ByteDance-Seed/Seed-Coder-8B-Base (cifras previas a la cuantizacion) y a los modelos comparados por ByteDance. No se han publicado resultados de benchmarks especificos para zed-industries/zeta-2 ni para los ficheros GGUF cuantizados en la informacion disponible.

| Benchmark | DeepSeek-Coder-6.7B-Base | OpenCoder-8B-Base | Qwen2.5-Coder-7B | Seed-Coder-8B-Base |
|---|---:|---:|---:|---:|
| HumanEval | 47,6 | 66,5 | 72,0 | 77,4 |
| MBPP | 70,2 | 79,9 | 79,4 | 82,0 |
| MultiPL-E | 44,7 | 61,0 | 58,8 | 67,6 |
| cruxeval-O | 41,0 | 43,9 | 56,0 | 54,8 |

## Requisitos de hardware

- Q6_K: fichero de 7,12 GB; minimo estimado de 8,7 GB de RAM o VRAM segun la model card.
- Q5_K_M: fichero de 6,33 GB; minimo estimado de 7,7 GB.
- Q4_K_M: fichero de 5,59 GB (~4,85 bpw); minimo estimado de 6,8 GB; opcion recomendada para uso diario.
- Cabe en GPU de consumo: si, en tarjetas con 8 a 12 GB de VRAM (por ejemplo, RTX 3060 Ti/3070/4060 Ti de 8 GB para Q4_K_M con descarga parcial o total, y RTX 3080/3090/4070/4080 para Q6_K con offload completo). No se dispone de medidas especificas de latencia o throughput para A100, H100 u otras GPUs de datacenter en la informacion proporcionada.
- Opciones de despliegue: llama.cpp (`llama serve`, `llama-cli`, `llama-server` con servidor compatible OpenAI), Ollama (`ollama run hf.co/ggufvault/zeta-2-GGUF:Q4_K_M`), LM Studio, Jan, Open WebUI y KoboldCpp. La model card recomienda `-ngl 99` (offload completo a GPU) y `-fa auto` (Flash Attention automatica).
- Con `llama-server` se puede fijar el contexto con `-c 32768` para aprovechar la ventana maxima.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval (base del linaje) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| zeta-2-GGUF (cuantizacion de zed-industries/zeta-2) | 8,25 B | 32.768 | no disponible (linaje Seed-Coder: 77,4) | Apache 2.0 | GGUF en este repo; base en zed-industries/zeta-2 |
| Seed-Coder-8B-Base | 8 B (aproximado segun denominacion) | no disponible en esta ficha | 77,4 | no disponible en la informacion proporcionada | Hugging Face (ByteDance-Seed) |
| Qwen2.5-Coder-7B | 7 B (aproximado) | no disponible en esta ficha | 72,0 | no disponible en la informacion proporcionada | Hugging Face |
| OpenCoder-8B-Base | 8 B (aproximado) | no disponible en esta ficha | 66,5 | no disponible en la informacion proporcionada | Hugging Face |
| DeepSeek-Coder-6.7B-Base | 6,7 B | no disponible en esta ficha | 47,6 | no disponible en la informacion proporcionada | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles; cualquier uso en castellano u otros idiomas no esta respaldado por la model card.
- Al ser una cuantizacion de tipo "static K-Quants", puede existir una perdida de calidad frente a los pesos originales en tareas de razonamiento o codigo; la documentacion afirma "near-perfect retention" para Q6_K, pero no aporta mediciones.
- Riesgo de alucinacion habitual en modelos de 8 B: el contexto de 32.768 tokens no elimina la posibilidad de inventar APIs, librerias o hechos.
- No se documentan sesgos conocidos ni estudios de seguridad del modelo.
- El repositorio no documenta soporte explicito de tool calling, function calling, agentes multi-paso ni un modo de razonamiento dedicado, aunque el corpus de calibracion incluya datos de herramientas.
- Las cifras de benchmarks publicadas corresponden al linaje Seed-Coder-8B-Base antes de cuantizar, no a zeta-2 ni a estos GGUF; hay que tratarlas como referencia orientativa.
- La licencia es Apache 2.0, permisiva para uso comercial, pero conviene verificar que el modelo base zed-industries/zeta-2 y el linaje Seed-Coder no imponen condiciones adicionales no recogidas en esta ficha.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- El repositorio ocupa 19,0 GB en total (incluye los tres ficheros); conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/zeta-2-GGUF
- Modelo base: https://huggingface.co/zed-industries/zeta-2
- Linaje aguas arriba: https://huggingface.co/ByteDance-Seed/Seed-Coder-8B-Base
- Variante iQuant: https://huggingface.co/ggufvault/zeta-2-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Fichero Q6_K: https://huggingface.co/ggufvault/zeta-2-GGUF/resolve/main/zeta-2-Q6_K.gguf
- Fichero Q5_K_M: https://huggingface.co/ggufvault/zeta-2-GGUF/resolve/main/zeta-2-Q5_K_M.gguf
- Fichero Q4_K_M: https://huggingface.co/ggufvault/zeta-2-GGUF/resolve/main/zeta-2-Q4_K_M.gguf
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de rendimiento citada por el autor: https://huggingface.co/ByteDance-Seed/Seed-Coder-8B-Base/resolve/main/imgs/seed-coder_intro_performance.png
