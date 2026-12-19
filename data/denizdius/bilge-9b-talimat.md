# DenizDius/Bilge-9B-Talimat

## Resumen

Bilge-9B-Talimat es un ajuste fino completo del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por DenizDius y orientado a turco como idioma principal. Se trata de un modelo de 9.031.693.312 parametros (aproximadamente 9B) con arquitectura transformer derivada de Qwen3, entrenado en tres fases: SFT sobre aproximadamente 1,16 mil millones de tokens, seguido de DPO y dos rondas de GRPO. El resultado es un modelo conversacional e instructivo con soporte de tool calling y modo de razonamiento activado mediante la etiqueta `/think`.

El modelo resuelve el problema de disponer de un asistente conversacional de calidad en turco, un idioma con menos recursos que el ingles en el ecosistema open source. Aunque se apoya en un backbone Qwen3, el ajuste se ha realizado con una mezcla amplia de datasets turcos (instrucciones, matematicas, razonamiento, examenes universitarios, tool calling) combinados con datasets generales en ingles. El autor reporta ventajas frente a otros modelos turcos comparables (Kivlicim, KTS-Sohbet, Tigin) en matematicas e instrucciones.

Su relevancia actual radica en que combina un tamano manejable (9B) con despliegue en consumer GPUs mediante cuantizacion GGUF, soporte de Ollama y LM Studio, y una licencia comunitaria abierta (bilge-community-1.0). El repo principal ocupa 36,1 GB en safetensors BF16, y existe un repo GGUF separado con cuantizaciones de 6 a 12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, segun tags del repo) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de despliegue en vLLM usa `--max-model-len 8192`) |
| Tipos de cuantizacion | BF16 safetensors en repo principal; GGUF en repo separado (incluye Q4_K_M y variantes `compat-*`) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (license_name: bilge-community-1.0, license: other) |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un backbone de la familia Qwen3 segun los tags del repositorio. El ajuste es un fine-tune completo (no LoRA) en tres etapas: SFT sobre aproximadamente 1,16B de tokens, luego DPO y dos rondas de GRPO. La composicion del dataset de SFT combina fuentes turcas especificas (Turkce-Atlas-Instruct, Marul-SFT-TR, turkish-chat-sft-v4, turkish-chat-max-25k, Turkish-SFT-Dataset-v1.0, Turkish-CoT-Instruct-Dataset, turkish-math-186k, turkish-general-reasoning-28k, examenes de acceso a universidad turcos, TQuAD2, GSM8K-TR, GSM8K-TR-Math-SFT) con datasets generales en ingles y multilingues (GSM8K, MetaMathQA, Tulu-3-SFT-mixture, SmolTalk2, OpenCoder opc-sft-stage2, self-oss-instruct-sc2, Turkish-Instruct-50k, tohum-tr-talimat) y datasets de tool calling en turco (turkish-tool-calling, turkish-tool-calling-10k, turkish-hermes-function-calling).

La innovacion tecnica destacable es el modo de razonamiento activado mediante la etiqueta `/think` al final del mensaje del usuario, que hace que el modelo razone internamente usando etiquetas think antes de responder. El formato de chat es ChatML y la plantilla viene incluida en el modelo. El tool calling usa formato estilo Hermes con etiquetas tool_call que contienen JSON. Un detalle tecnico importante documentado por el autor: cualquier `repetition_penalty` superior a 1.0 degrada el razonamiento largo; en LM Studio hay que fijarlo manualmente a 1.0 porque la aplicacion ignora el valor guardado en el archivo y usa 1.1 por defecto.

## Capacidades

- Generacion de texto conversacional en turco e ingles con formato ChatML.
- Razonamiento en modo explicito activado con `/think`, con trazas internas en etiquetas think.
- Matematicas y resolucion de problemas aritmeticos (entrenado sobre GSM8K, GSM8K-TR, MetaMathQA, turkish-math-186k).
- Generacion y edicion de codigo (entrenado con OpenCoder y self-oss-instruct-sc2).
- Tool calling / function calling con formato Hermes-style JSON en etiquetas tool_call.
- Razonamiento multi-paso y cadenas de pensamiento (entrenado con Turkish-CoT-Instruct y turkish-reasoning-distilled-sft).
- Capacidades bilingues turco-ingles, con turco como idioma principal.
- Escritura creativa (poesia, redaccion, resumen, traduccion, segun los ejemplos de la model card).
- No dispone de vision, audio ni otras modalidades segun la informacion disponible.

## Casos de uso

- Atencion al cliente en turco: el modelo gestiona conversaciones multi-turno con formato ChatML y responde de forma natural en turco, adecuado para bots de soporte en mercados turcoparlantes donde los modelos generalistas tienen menor calidad linguistica.
- Asistente de matematicas educativas: con GSM8K-TR en 77,6, el modelo resuelve problemas aritmeticos paso a paso en turco, util para plataformas de tutoria escolar o preparacion de examenes de acceso a la universidad (entrenado con examenes turcos).
- Agentes con tool calling: el modelo emite llamadas a funciones en JSON estilo Hermes, lo que permite integrarlo en pipelines de agentes que consultan APIs, bases de datos o servicios externos en produccion.
- Generacion de codigo asistida: entrenado con OpenCoder y self-oss-instruct, puede completar y explicar codigo en entornos de desarrollo con asistencia en turco o ingles.
- Razonamiento con modo think para tareas complejas: activando `/think` el modelo produce cadenas de razonamiento antes de responder, util para analisis de problemas, depuracion logica o explicaciones detalladas.
- Despliegue en local en consumer GPU: con cuantizacion GGUF Q4_K_M (6-12 GB) se puede ejecutar en Ollama o LM Studio en GPUs de consumo como RTX 3060/4060 Ti o superiores, ideal para prototipado y uso personal sin infraestructura cloud.
- Traduccion y adaptacion de contenidos turco-ingles: el modelo es bilingue y puede traducir, resumir y reescribir textos entre ambos idiomas.
- Procesamiento de preguntas sobre documentos turcos: la combinacion de contexto (hasta 8192 en el ejemplo de despliegue) y calidad en turco lo hace adecuado para RAG sobre documentacion en turco.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (porcentajes, media ± desviacion estandar sobre 10 ejecuciones, mismo harness para todos los modelos, vLLM en bf16):

| Benchmark | Bilge-9B-Talimat |
|---|---|
| GSM8K-TR | 77,6 |
| IFEval | 48,9 |
| ARC-TR | 71,6 |

El autor indica que estos resultados estan por delante de Kivlicim, KTS-Sohbet y Tigin en matematicas e instrucciones, pero no se incluyen en la informacion disponible las cifras exactas de esos modelos comparados. Tampoco se publican en la informacion disponible resultados de MMLU, HumanEval u otros benchmarks estandar.

Prueba adicional reportada por el autor sobre el modo de razonamiento: con `repetition_penalty=1.0`, 30 de 32 respuestas tuvieron etiquetas think limpias y 16 de 16 respuestas de matematicas fueron correctas en llama.cpp, LM Studio y Ollama; con `repetition_penalty=1.1` solo 2 de 16 respuestas de matematicas fueron correctas.

## Requisitos de hardware

- VRAM estimada en BF16 (repo principal safetensors): 20-24 GB de GPU, segun la propia model card.
- VRAM estimada en GGUF cuantizado: 6-12 GB de GPU, o ejecucion en CPU.
- GPUs recomendadas: para BF16, A100 40GB, H100, RTX 4090 (24 GB) o A6000; para GGUF cuantizado, RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4070 en adelante.
- Cabe en consumer GPU: si, en formato GGUF cuantizado (6-12 GB); en BF16 requiere GPU de 24 GB como minimo.
- Opciones de despliegue: Transformers (>=5), vLLM (ejemplo con `--dtype bfloat16 --max-model-len 8192`), llama.cpp (b13209 o superior para GGUF regulares), Ollama (con archivos `compat-*`), LM Studio, SGLang, Jan, KoboldCpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Ajustes recomendados: `temperature=0.6`, `top_p=0.9`, `repetition_penalty=1.0` (obligatorio para el modo think).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-Talimat | ~9B | No disponible (ejemplo vLLM: 8192) | Turco instruct/chat, tool calling, think | bilge-community-1.0 | Hugging Face, GGUF, Ollama, LM Studio |
| Kivlicim | No disponible | No disponible | Turco | No disponible | No disponible en esta ficha |
| KTS-Sohbet | No disponible | No disponible | Turco conversacional | No disponible | No disponible en esta ficha |
| Tigin | No disponible | No disponible | Turco | No disponible | No disponible en esta ficha |

El autor afirma que Bilge-9B-Talimat supera a Kivlicim, KTS-Sohbet y Tigin en GSM8K-TR, IFEval y ARC-TR bajo el mismo harness, pero las cifras concretas de los competidores no estan disponibles en la informacion proporcionada. No se dispone de datos de parametros, contexto ni licencia de esos modelos en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con datasets turcos e ingleses, el comportamiento fuera de esos idiomas puede degradarse.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; como cualquier modelo de 9B, puede generar contenido plausible pero incorrecto, especialmente en dominios no cubiertos por los datasets de entrenamiento.
- Limitaciones de contexto e idioma: el modelo esta orientado a turco e ingles; otros idiomas no estan garantizados. La longitud de contexto no se especifica en la model card (el ejemplo de vLLM usa 8192).
- Restricciones de licencia: la licencia es bilge-community-1.0 (license: other), no es una licencia open source estandar; hay que revisar el archivo LICENSE del repo antes de uso comercial.
- Caveat critico de produccion: `repetition_penalty` debe ser exactamente 1.0; cualquier valor superior degrada gravemente el razonamiento largo y la precision aritmetica (documentado: 2/16 vs 16/16 en matematicas). En LM Studio hay que configurarlo manualmente porque ignora el valor del archivo y aplica 1.1.
- El modelo base es Qwen3, por lo que hereda las caracteristicas y limitaciones de ese backbone.
- El tamano del repo principal (36,1 GB en BF16) requiere espacio en disco y GPU de 20-24 GB para inferencia sin cuantizar.
- No se dispone de datos de benchmarks independientes fuera del harness del propio autor.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/DenizDius/Bilge-9B-Talimat
- Repositorio GGUF: https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Notebook de Colab: https://colab.research.google.com/github/DenizDius/bilge-9b-talimat/blob/main/notebooks/Bilge_9B_Talimat_Colab.ipynb
- Repositorio GitHub: https://github.com/Denizdius/bilge-9b-talimat
- Banner: https://raw.githubusercontent.com/Denizdius/bilge-9b-talimat/main/assets/banner.png
- Ejemplos: https://huggingface.co/DenizDius/Bilge-9B-Talimat/blob/main/examples.md (referenciado en la model card como examples.md)
- Modelfile para Ollama: https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF/blob/main/Modelfile
