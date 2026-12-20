# MppleStudio/Mpple-Code

## Resumen

Mpple-Code es un proyecto publicado por MppleStudio en Hugging Face que, segun su model card, no es un modelo de pesos abiertos al uso, sino una pipeline de entrenamiento de modelos de codigo. Cubre generacion de datos sinteticos, compresion de corpus, tokenizer, entrenamiento desde cero, ajuste fino con LoRA y QLoRA, entrenamiento de larga duracion y evaluacion por lotes. El repositorio de Hugging Face esta etiquetado con transformers, pytorch y peft, y no expone un pipeline de inferencia definido.

El proyecto se orienta a la ensenanza y reproduccion del flujo completo de entrenamiento de un modelo de codigo, y recomienda partir de modelos existentes como Qwen2.5-Coder-7B-Instruct, StarCoder2-7B o CodeLlama-7B-Instruct en lugar de entrenar desde cero. La model card advierte explicitamente de que los modelos pequenos entrenados desde cero solo sirven para aprender el proceso y no alcanzan nivel de asistente de codigo comercial.

Su relevancia actual es limitada como modelo desplegable: el repositorio registra 0 descargas y 0 likes, y no se han publicado pesos, tamanos de parametros ni resultados de benchmarks. Debe tratarse como material de referencia para construir y afinar modelos de codigo, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el proyecto no publica arquitectura de un modelo propio; propone ajuste de Qwen2.5-Coder, StarCoder2 y CodeLlama) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el proyecto menciona QLoRA para ajuste, no cuantizacion de inferencia) |
| Idiomas soportados | zh, en (segun metadatos del repositorio) |
| Licencia | MIT (codigo del proyecto); los modelos base recomendados tienen licencias propias: Apache-2.0, BigCode-OpenRail-M y Llama 2 |
| Formato de pesos | no disponible (no se publican pesos; el repositorio usa transformers, peft y qlora) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de un modelo concreto de Mpple-Code. Lo que documenta es una pipeline de entrenamiento que incluye generacion de datos, compresion, tokenizer, entrenamiento desde cero, ajuste fino con LoRA y QLoRA, entrenamiento de larga duracion y evaluacion por lotes. El repositorio esta etiquetado con `qwen2.5-coder`, `starcoder2` y `codellama`, lo que indica que la via practica que propone es el ajuste fino de esos modelos base.

En cuanto a datos, el proyecto declara soporte para datos sinteticos de instrucciones de codigo en 17 lenguajes de programacion, corpus comprimidos con zstd que se descomprimen en streaming durante el entrenamiento, muestras de programas completos en C++, Python, Java y Go, y la posibilidad de descargar corpus de tutoriales y conjuntos de codigo publicos. Los datos grandes de entrenamiento no se distribuyen con el repositorio y deben regenerarse con los scripts del proyecto. No se indican volumenes de tokens, composicion exacta del dataset ni si se aplico RLHF o DPO.

El flujo de uso documentado se ejecuta desde un repositorio de GitHub: clonado, `setup_finetune.sh`, `prepare_data.sh --offline` y `scripts/finetune.py` con una configuracion como `configs/finetune_qwen25_3b_16g.json` y un numero de pasos configurable (el ejemplo usa 300).

## Capacidades

- Generacion de codigo: el proyecto esta orientado a experimentos de generacion de codigo multilingue, con datos de 17 lenguajes.
- Ajuste fino supervisado con LoRA y QLoRA sobre modelos base de codigo de 3B a 7B.
- Entrenamiento en streaming sobre corpus comprimidos con zstd, sin descomprimir el dataset completo en disco.
- Evaluacion por lotes (batch) integrada en la pipeline.
- Generacion de datos sinteticos de instrucciones de codigo.
- Soporte de idiomas zh y en segun los metadatos del repositorio.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Aprendizaje del ciclo completo de entrenamiento de un modelo de codigo: la pipeline cubre desde la generacion de datos hasta la evaluacion, por lo que sirve para formacion y experimentacion academica con un flujo reproducible.
- Ajuste fino de un asistente de codigo interno: partiendo de Qwen2.5-Coder-7B-Instruct con LoRA o QLoRA, se puede adaptar el modelo a un dominio concreto (por ejemplo, una API interna) usando los scripts de `finetune.py` y el dataset sintetico del proyecto.
- Generacion de datos sinteticos de instrucciones de codigo: el proyecto incluye utilidades para crear pares instruccion-respuesta en 17 lenguajes, utiles para ampliar datasets propios antes de un ajuste fino.
- Entrenamiento con recursos limitados: el ejemplo de configuracion `finetune_qwen25_3b_16g.json` apunta a un modelo de 3B en un entorno de 16 GB, lo que encaja en una GPU de consumo para QLoRA.
- Reproduccion de experimentos de investigacion: la pipeline permite repetir experimentos de generacion de codigo multilingue con corpus comprimidos y evaluacion por lotes.
- Formacion de equipos en tecnicas PEFT: el repositorio sirve como base didactica para practicar LoRA, QLoRA, tokenizacion y entrenamiento en streaming antes de pasar a infraestructura de mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de MMLU, HumanEval, GSM8K ni de evaluacion de generacion de codigo, y no se publican pesos para poder medirlas.

## Requisitos de hardware

- No hay datos de VRAM publicados para un modelo Mpple-Code, porque no se distribuyen pesos.
- La configuracion de ejemplo `configs/finetune_qwen25_3b_16g.json` sugiere un entorno de 16 GB de memoria para ajustar un modelo de 3B, compatible con QLoRA en GPU de consumo.
- Los modelos base recomendados son de 7B (Qwen2.5-Coder-7B-Instruct, StarCoder2-7B, CodeLlama-7B-Instruct); el ajuste con QLoRA de un 7B suele requerir del orden de 16 a 24 GB de VRAM, aunque el proyecto no publica cifras concretas.
- No se documentan GPUs recomendadas (A100, H100, RTX 4090) ni opciones de despliegue en inferencia como vLLM, llama.cpp, Ollama o TGI.
- No se publican latencias ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mpple-Code | no disponible | no disponible | MIT (codigo) | Repositorio de pipeline; sin pesos publicados |
| Qwen2.5-Coder-7B-Instruct | 7B | no disponible en la informacion | Apache-2.0 | Pesos abiertos en Hugging Face |
| StarCoder2-7B | 7B | no disponible en la informacion | BigCode-OpenRail-M | Pesos abiertos en Hugging Face |
| CodeLlama-7B-Instruct | 7B | no disponible en la informacion | Llama 2 | Pesos abiertos en Hugging Face |

La comparativa es asimetrica: Mpple-Code no es un modelo con pesos, sino una pipeline que propone esos tres modelos base como punto de partida. Para evaluar rendimiento real habria que medir los modelos base, no Mpple-Code.

## Limitaciones y advertencias

- La model card advierte de que los modelos entrenados desde cero con esta pipeline solo son adecuados para aprender el proceso y no alcanzan el nivel de un asistente de codigo comercial.
- Se recomienda ajustar modelos de codigo ya existentes para obtener capacidad real de generacion de codigo.
- No hay pesos publicados ni datos de evaluacion, por lo que no es posible verificar calidad, sesgos ni comportamiento en produccion.
- Los datos externos, los tutoriales y los modelos base estan sujetos a sus propias licencias; el codigo del proyecto es MIT, pero las licencias de los modelos base (Apache-2.0, BigCode-OpenRail-M, Llama 2) imponen condiciones adicionales para uso comercial.
- Los corpus grandes de entrenamiento no se distribuyen con el repositorio y deben regenerarse, lo que anade dependencia de fuentes externas y de su disponibilidad.
- Los idiomas documentados son zh y en; no se declara soporte de otros idiomas.
- No se documentan salvaguardas, filtros de contenido ni politicas de uso responsable.
- El repositorio registra 0 descargas y 0 likes; no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MppleStudio/Mpple-Code
- Repositorio GitHub citado en la model card: https://github.com/Mpple-123456/MppleOpenSourceAI
- Modelo base recomendado Qwen2.5-Coder-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Modelo base recomendado StarCoder2-7B: https://huggingface.co/bigcode/starcoder2-7b
- Modelo base recomendado CodeLlama-7B-Instruct: https://huggingface.co/meta-llama/CodeLlama-7b-Instruct-hf
