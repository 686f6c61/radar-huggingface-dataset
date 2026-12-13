# dougalldeepmind/2026-12-13-qwen354b-0-plain-noagent

## Resumen

El modelo `dougalldeepmind/2026-12-13-qwen354b-0-plain-noagent` es un adaptador LoRA de ajuste supervisado (SFT) publicado en Hugging Face por el usuario dougalldeepmind. No se trata de un modelo base completo, sino de un conjunto de pesos delta en formato PEFT que debe aplicarse sobre el modelo `Qwen/Qwen3.5-4B` en la revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`. El adaptador se entreno con una receta SFT de una sola epoca sobre la mezcla de datos `dougalldeepmind/2026-12-10-plain-noagent-mix`.

El proposito del artefacto parece ser el de un experimento reproducible de investigacion sobre ajuste fino constitucional (el repositorio de origen se titula `Lessons_from_constituitional_AFT`), mas que un modelo listo para produccion. La model card documenta de forma exhaustiva la procedencia: configuracion resuelta, commit del codigo de entrenamiento, revision del dataset y semilla, lo que permite reproducir el entrenamiento exacto mediante `uv run train --config train_config.yaml`.

La relevancia es limitada para uso general: el repositorio ocupa 0,4 GB, no tiene descargas ni likes, y no declara licencia, idiomas ni pipeline. Su valor esta en la trazabilidad del experimento y en servir como punto de partida para estudiar el efecto del ajuste SFT con LoRA sobre Qwen3.5-4B en dominios concretos (el nombre de la mezcla, `plain-noagent`, sugiere datos sin trayectorias de agente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | no disponible (adaptador LoRA con r=64, alpha=128, dropout=0,05) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT LoRA) + tokenizer + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer denso de 4 mil millones de parametros del que no se detalla la arquitectura interna en la informacion disponible. El ajuste es un LoRA con rango 64, alpha 128 y dropout 0,05, entrenado durante 1,0 epoca con learning rate 1e-4, batch size 1 y acumulacion de gradiente 16 (batch efectivo de 16), con un presupuesto de tokens por lote dinamico de 8188 y agregacion de perdida `seq-mean-token-mean`. El total de pasos del optimizador fue de 138.

Los datos de entrenamiento provienen de la mezcla `dougalldeepmind/2026-12-10-plain-noagent-mix` en la revision `5461d10b1b6bcd06440da619b2241d3888272311`, en formato `mixture.jsonl`. La model card indica que el modo `thinking` estaba activado durante el entrenamiento, por lo que el adaptador aprende a emitir etiquetas think. La "constitucion" del modelo se hereda de los datos de entrenamiento y no se declara en el lanzamiento. No se especifica el numero total de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO posteriores.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen3.5-4B, con modo thinking activado durante el SFT.
- Ajuste orientado a datos "plain" sin trayectorias de agente (segun el nombre de la mezcla `plain-noagent`), por lo que el soporte de agentes no esta reforzado por este adaptador.
- Capacidades multilingues: no disponibles en la informacion del adaptador; dependen del modelo base.
- Tool calling / function calling: no documentado en la model card del adaptador.
- Razonamiento multi-paso: parcialmente cubierto por el modo thinking heredado del entrenamiento, sin garantias adicionales.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion reproducible de SFT con LoRA: el repositorio incluye la configuracion resuelta y el commit exacto del codigo, lo que permite reentrenar el adaptador y comparar variantes (semilla, mezcla, hiperparametros) en un entorno controlado.
- Estudio del efecto del modo thinking en modelos pequenos: al haberse entrenado con `thinking: true`, sirve para analizar como un adaptador LoRA de bajo rango modifica el comportamiento de razonamiento de un modelo de 4B.
- Base para experimentos de ajuste constitucional: el repositorio de origen (`Lessons_from_constituitional_AFT`) sugiere que el adaptador es un artefacto de un estudio sobre constituciones y ajuste fino; util para replicar o extender dicho estudio.
- Prototipado de asistentes de dominio acotado: aplicando el adaptador sobre Qwen3.5-4B se puede evaluar rapidamente si la mezcla `plain-noagent` mejora tareas de generacion de texto sin agentes (redaccion, resumen, respuesta a preguntas) antes de invertir en un ajuste completo.
- Evaluacion de tecnicas PEFT: con r=64 y alpha=128 el adaptador es un caso de estudio de LoRA de rango medio; util para medir el equilibrio entre capacidad de ajuste y coste de almacenamiento (0,4 GB).
- Docencia y formacion: el paquete incluye tokenizer, config de entrenamiento y metadatos completos, lo que lo convierte en un ejemplo didactico de como documentar un experimento de ajuste fino de principio a fin.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.5-4B. En FP16 se necesitan aproximadamente 8-9 GB solo para los pesos del base, mas overhead de activaciones y cache KV; en cuantizacion de 4 bits (GGUF/AWQ/GPTQ) puede bajar a unos 3-4 GB.
- El adaptador LoRA en si ocupa 0,4 GB en safetensors y se puede fusionar con el base o cargar en runtime con PEFT.
- GPU recomendadas: A100, H100 o L40S para despliegue en FP16 con contexto largo (8192 tokens); RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16 con margen; RTX 4060 Ti 16 GB o superiores para cuantizacion de 4 bits.
- Cabe en GPU de consumo con cuantizacion: si, en tarjetas de 8 GB o mas con cuantizacion de 4 bits, y en 16-24 GB en FP16.
- Opciones de despliegue: vLLM y TGI (con soporte de adaptadores LoRA), llama.cpp y Ollama (requieren conversion del adaptador a GGUF), transformers + PEFT para uso directo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| dougalldeepmind/2026-12-13-qwen354b-0-plain-noagent | Adaptador LoRA sobre 4B | 8192 (entrenamiento) | no disponible | Hugging Face, 0 descargas | Adaptador PEFT, no modelo autonomo |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible | Hugging Face | Modelo base sobre el que se aplica el adaptador |
| Adaptadores LoRA genericos sobre Qwen | variable | variable | variable | Hugging Face | Comparacion no disponible por falta de datos publicos del adaptador |

No se dispone de datos de rendimiento del adaptador ni de modelos comparables con benchmarks publicados en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere cargar Qwen/Qwen3.5-4B en la revision exacta indicada; usarlo con otra revision puede degradar o invalidar el ajuste.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que verificar la licencia del modelo base y del dataset antes de cualquier despliegue en produccion.
- Idiomas no declarados: el comportamiento multilingue depende del base y de la mezcla de entrenamiento, que no se documenta en detalle.
- Riesgo de alucinacion: inherente al modelo base; el adaptador no incluye mecanismos de verificacion ni RLHF documentado.
- Sesgos conocidos: no documentados; la model card indica que la "constitucion" se hereda de los datos y no se declara, lo que impide auditar sesgos de forma directa.
- Entrenamiento de una sola epoca con 138 pasos: el ajuste es ligero y puede no producir cambios sustanciales de comportamiento; conviene validar empiricamente antes de usarlo.
- Sin soporte de agentes reforzado: la mezcla `plain-noagent` sugiere ausencia de datos de trayectorias de agente, por lo que no es adecuado para pipelines agenticos sin evaluacion adicional.
- Repositorio sin descargas ni likes: no hay evidencia de uso en la comunidad ni de validacion externa.
- El modo thinking esta activado en entrenamiento: la salida puede incluir etiquetas think, lo que requiere filtrado en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-13-qwen354b-0-plain-noagent
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/dougalldeepmind/2026-12-10-plain-noagent-mix
- Repositorio de codigo de entrenamiento: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git
