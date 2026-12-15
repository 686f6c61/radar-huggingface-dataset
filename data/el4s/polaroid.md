# el4s/polaroid

## Resumen

Polaroid es un adaptador LoRA desarrollado por el usuario el4s sobre el modelo base Qwen/Qwen3.5-2B. Su funcion no es editar imagenes directamente, sino traducir una instruccion de edicion fotografica en lenguaje natural a un objeto JSON compacto con cinco valores enteros de ajuste de capas (brightness, contrast, saturation, warmth y tint), en el rango -100..100. Estos valores se aplican posteriormente en el editor de escritorio Snapcut.

El adaptador resuelve un problema concreto de integracion: convertir peticiones en texto libre ("aclara esta foto y dale un tono mas calido") en parametros numericos deterministas que una aplicacion puede consumir sin necesidad de un modelo de vision ni de procesamiento de imagen. Con un modelo base de 2.000 millones de parametros y un adaptador de aproximadamente 0,1 GB, esta pensado para ejecutarse en hardware modesto.

Es relevante ahora porque demuestra un patron de uso muy practico de los modelos pequenos: especializacion mediante LoRA para tareas estructuradas de salida JSON, con un coste de inferencia bajo y sin dependencias de vision por computador. La licencia Apache 2.0 y el formato PEFT/safetensors facilitan su integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen/Qwen3.5-2B) con adaptador LoRA (r=32, alpha=64, dropout=0.05) |
| Parametros totales | 2B en el modelo base; tamano del adaptador no disponible (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (compatible con cuantizacion del modelo base via transformers/PEFT) |
| Idiomas soportados | Ingles unicamente (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parametros. El adaptador se entrena con ajuste supervisado de instrucciones (SFT) usando r=32, alpha=64 y dropout de 0,05. La plataforma de entrenamiento indicada es Adaption Labs AutoScientist.

Los datos de entrenamiento consisten en aproximadamente 2.000 pares de fotos antes/despues, procedentes de InstructPix2Pix-clip-filtered y LOL-v2. Para cada par se deriva el delta numerico de ajuste que constituye el objetivo de entrenamiento. El modelo aprende a emitir un unico objeto JSON con las claves brightness, contrast, saturation, warmth y tint, con valores enteros en -100..100. No se menciona uso de RLHF ni DPO. El modelo esta condicionado a responder en JSON cuando recibe el system prompt adecuado; sin el, el modelo base tiende a responder en prosa.

## Capacidades

- Generacion de texto orientada a una tarea estructurada: convertir instrucciones de edicion fotografica en JSON de ajustes de capa.
- Salida JSON determinista con cinco claves enteras en rango -100..100 (brightness, contrast, saturation, warmth, tint).
- Planificacion de ajustes no destructivos para el editor Snapcut; no modifica pixeles por si mismo.
- Conversacional en formato chat (aplicacion de plantilla de chat del modelo base).
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think) segun la informacion disponible.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Edicion fotografica asistida en Snapcut: el usuario escribe "aclara esta foto y hazla mas calida" y la aplicacion obtiene un JSON con brightness=35, warmth=30, etc., que se aplica como capas de ajuste no destructivas. El modelo actua como planificador de parametros, no como editor de pixeles.
- Automatizacion de flujos de edicion por lotes: dado un conjunto de instrucciones en texto (por ejemplo, desde una hoja de calculo o un CSV), el modelo genera los valores de ajuste para cada imagen y un script los aplica en lote sin intervencion manual.
- Integracion en interfaces de edicion conversacional: un asistente de chat dentro de una aplicacion de fotografia puede pedir aclaraciones y, con cada instruccion, devolver los ajustes listos para previsualizar, gracias a la salida JSON compacta y facil de parsear.
- Generacion de presets reutilizables: a partir de descripciones como "estilo verano luminoso", el modelo produce valores que se guardan como preset de capas y se reutilizan en otras imagenes.
- Prototipado rapido de funciones de edicion en aplicaciones de escritorio o web: al ser un adaptador pequeno sobre un modelo de 2B, se puede desplegar en local en un portatil para validar la experiencia de usuario antes de invertir en un modelo mayor.
- Investigacion sobre especializacion de LLM pequenos: sirve como ejemplo reproducible de SFT con LoRA para tareas de salida JSON estructurada a partir de pares de datos derivados de datasets publicos (InstructPix2Pix, LOL-v2).
- Correccion de exposicion y color en catalogos de producto: con instrucciones estandarizadas ("neutraliza el tono amarillo, sube el contraste"), se generan ajustes consistentes para normalizar lotes de imagenes antes de publicarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 2B en precision fp16 requiere aproximadamente 4-5 GB de VRAM; en cuantizacion de 8 bits, alrededor de 2-3 GB; en 4 bits, aproximadamente 1,5-2 GB. El adaptador anade un coste minimo (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 4-8 GB de VRAM segun cuantizacion, y potencialmente en CPU con llama.cpp u Ollama si se convierte el modelo base a GGUF (no se proporciona un GGUF del adaptador).
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card); vLLM y TGI son compatibles con el modelo base, aunque la carga de adaptadores LoRA depende de la version; llama.cpp/Ollama requeririan fusionar el adaptador con el modelo base y convertirlo.
- Latencia y throughput estimados: no disponibles. Con 2B parametros y max_new_tokens=90 en la generacion de ejemplo, la latencia esperada en GPU de consumo es baja, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| el4s/polaroid (LoRA sobre Qwen3.5-2B) | 2B base + LoRA | No disponible | Instruccion de edicion fotografica a JSON de ajustes | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de edicion de imagen comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de modelos comparables directos en la informacion proporcionada; la comparativa se limita al modelo base y a la ausencia de alternativas equivalentes documentadas.

## Limitaciones y advertencias

- Modelo base pequeno (2B): los valores devueltos son estimaciones direccionales, no ediciones calibradas por imagen.
- Requiere el system prompt JSON especifico; sin el, el modelo base revierte a prosa y la salida no es parseable.
- Solo admite instrucciones en ingles; no hay soporte multilingue documentado.
- El modelo puede sobrepasar ocasionalmente el rango -100..100; la model card recomienda aplicar clamping en el lado de la aplicacion (Snapcut ya lo hace).
- No edita pixeles: solo planifica ajustes; la calidad final depende de la aplicacion que aplique las capas.
- Riesgo de alucinacion en instrucciones ambiguas o fuera del dominio de edicion fotografica; no se documentan sesgos especificos.
- Sin datos de benchmarks ni evaluaciones cuantitativas publicadas.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de validacion por la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-2B y de los datasets de entrenamiento (InstructPix2Pix, LOL-v2) para uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/el4s/polaroid
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio Snapcut: https://github.com/EliasL-git/Snapcut
- Plataforma de entrenamiento: Adaption Labs AutoScientist (sin enlace proporcionado)
