# KMCLabs/LMF3-1.7B-Coding-UltraTerminal

## Resumen

LMF3-1.7B-Coding-UltraTerminal es un ajuste fino (finetune) del modelo base LiquidAI/LFM3-1.7B-Base, desarrollado por KMCLabs (identificado en la model card como KMC15) y publicado bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto de 1.728.801.536 parametros (aproximadamente 1,7 mil millones) orientado a tareas de codigo y terminal, entrenado sobre el dataset harness-hub/UltraTerminal.

El modelo se distribuye en formato safetensors de 16 bits (FP16) con un tamano de repositorio de 3,5 GB, y es compatible con la libreria transformers, text-generation-inference y con el ecosistema Unsloth/TRL empleado en su entrenamiento. Su relevancia radica en ser un modelo pequeno (clase 1,7B) especializado en generacion de codigo y comandos de terminal, lo que permite desplegarlo en hardware modesto o consumer GPU, aunque su adopcion es todavia muy limitada (54 descargas y 0 likes en el momento de la consulta).

La informacion publicada es escasa: la model card solo indica el modelo base, la licencia, el dataset de entrenamiento y que se entreno con Unsloth y TRL. No se detallan hiperparametros, numero de tokens de entrenamiento ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de LiquidAI; arquitectura concreta no especificada en la informacion proporcionada) |
| Parametros totales | 1.728.801.536 (aproximadamente 1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos FP16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP16, 16-bit) |

## Arquitectura y entrenamiento

El modelo es un finetune del base LiquidAI/LFM3-1.7B-Base. La model card no describe la arquitectura interna del modelo base (transformer, SSM, hibrida, etc.), por lo que este dato no esta disponible en la informacion proporcionada. Los metadatos del Hub indican custom_code y la etiqueta lfm3, lo que sugiere que requiere codigo personalizado para cargarse en transformers.

El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, segun indica el autor, con una aceleracion declarada de 2x respecto a un entrenamiento estandar. El dataset utilizado es harness-hub/UltraTerminal, orientado a tareas de terminal. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. El resultado publicado es un checkpoint en FP16.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado).
- Especializacion declarada en codigo y tareas de terminal, derivada del dataset UltraTerminal y del nombre del modelo.
- Conversacional: los tags incluyen "conversational", lo que indica soporte de formato de chat.
- Compatible con text-generation-inference y transformers, lo que facilita su integracion en pipelines de inferencia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.
- Modo de razonamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de linea de comandos: el modelo, entrenado sobre el dataset UltraTerminal, puede sugerir comandos de shell y explicar su funcionamiento en un flujo interactivo de terminal, gracias a su formato conversacional y su especializacion declarada en terminal.
- Generacion de scripts de automatizacion: puede producir scripts de shell o pequenos programas a partir de instrucciones en lenguaje natural, adecuado para tareas repetitivas de administracion de sistemas.
- Autocompletado de codigo en editores: al ser un modelo de 1,7B en FP16, puede desplegarse en local para sugerencias de codigo con baja latencia en entornos de desarrollo individuales.
- Educacion y documentacion tecnica: puede explicar comandos, errores de terminal y fragmentos de codigo en ingles, util en herramientas de soporte para desarrolladores.
- Prototipado rapido en entornos con recursos limitados: su tamano permite ejecutarlo en una unica GPU consumer, lo que lo hace apto para pruebas de concepto de asistentes de codigo sin infraestructura dedicada.
- Integracion en pipelines de CI/CD como generador de parches o comandos: aunque no se documenta tool calling, su salida de texto puede parsearse para proponer cambios en scripts, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,5 GB solo para pesos (1,73B parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica se recomienda al menos 4-6 GB de VRAM.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 1,8-2 GB para pesos; con 4 bits: aproximadamente 1 GB para pesos (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para FP16; GPUs de datacenter como A100 o H100 son sobredimensionadas para este tamano, pero validas para despliegue con vLLM/TGI.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB), RTX 4070 o superiores; en GPUs de 4-6 GB seria necesario cuantizar.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag incluido), y potencialmente llama.cpp/Ollama si se generan conversiones GGUF (no disponibles en el repo actual). Requiere custom_code segun los metadatos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LMF3-1.7B-Coding-UltraTerminal | 1,73B | no disponible | Apache 2.0 | Hugging Face (54 descargas) | Finetune de LFM3-1.7B-Base sobre UltraTerminal |
| LiquidAI/LFM3-1.7B-Base | 1,7B (aprox.) | no disponible | no disponible en la informacion | Hugging Face (modelo base) | Modelo base del que deriva este finetune |
| Alternativas de ~1,7B para codigo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento del modelo ni de comparativas publicadas que permitan contrastarlo con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse solo en ingles y sobre un dataset especifico de terminal, es previsible un sesgo hacia ese dominio y una cobertura limitada fuera de el.
- Riesgo de alucinacion: no evaluado; como todo modelo generativo de 1,7B, puede producir comandos o codigo incorrectos, especialmente en tareas fuera de su dominio de entrenamiento.
- Limitaciones de idioma: solo se declara ingles (tag "en"); el rendimiento en castellano no esta garantizado ni documentado.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que impide planificar usos con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base LiquidAI/LFM3-1.7B-Base debe verificarse por si impone condiciones adicionales.
- Caveats para produccion: la model card es minima (sin benchmarks, sin hiperparametros, sin evaluacion de seguridad), el modelo tiene muy poca traccion (54 descargas, 0 likes) y requiere custom_code para cargarse, lo que anade complejidad de integracion. No se recomienda su uso en produccion sin una evaluacion propia previa.
- El identificador del autor aparece como KMCLabs en el Hub y como KMC15 en la model card; conviene verificar la autoria antes de citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/KMCLabs/LMF3-1.7B-Coding-UltraTerminal
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/harness-hub/UltraTerminal
- Unsloth (repositorio): https://github.com/unslothai/unsloth
