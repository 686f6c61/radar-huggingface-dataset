# exa-quants/Muse-Glimmer-30B-assistant-MLX-8bit

## Resumen

Muse-Glimmer-30B-assistant-MLX-8bit es la conversion a MLX del drafter DFlash de Meta para el modelo Muse Glimmer 30B, cuantizada a 8 bits afines con grupo de 64. No es un modelo generativo autonomo: es un companero de decodificacion especulativa que propone bloques de tokens que el modelo objetivo verifica en paralelo, de modo que la salida final es identica a la del modelo objetivo ejecutado en solitario. La precision del drafter solo afecta a la tasa de aceptacion de propuestas, es decir, a la velocidad.

El modelo base, Muse-Glimmer-30B-assistant de Meta Superintelligence Lab, es un transformer causal denso de aproximadamente 29,6 mil millones de parametros con un encoder de percepcion ViT-G/14 de unos 1,8 mil millones, disenado para tareas agenticas autonomas en hardware de consumo. El checkpoint aqui publicado pesa 2,7 GB y contiene 2.555.985.152 parametros, lo que refleja que se trata unicamente del componente drafter, no del modelo completo.

La relevancia de esta ficha radica en que permite acelerar la inferencia de Muse Glimmer 30B en Apple Silicon mediante oMLX: segun la model card, DarkGlimmer-30B decodifica aproximadamente 1,5 veces mas rapido con DFlash que sin especulacion en peticiones individuales. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash (block-diffusion drafter para decodificacion especulativa); el modelo objetivo es un transformer causal denso con encoder de percepcion |
| Parametros totales | 2.555.985.152 (drafter); modelo objetivo: ~29,6B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072+ tokens (modelo objetivo); no especificada para el drafter |
| Tipos de cuantizacion | Affine 8-bit, group size 64; pesos RMSNorm en BF16 |
| Idiomas soportados | Mas de 100 idiomas (modelo objetivo); no disponible para el drafter |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El drafter emplea la tecnica DFlash, un modelo de difusion por bloques que predice bloques completos de 16 tokens en un unico forward pass. El modelo objetivo verifica esas propuestas en paralelo, aceptando los tokens correctos y corrigiendo los erroneos, lo que produce una salida de calidad identica a la generacion token a token convencional pero con mayor velocidad. El checkpoint contiene 36 capas lineales (encoder.fc, atencion q/k/v/o y MLP gate/up/down) cuantizadas a 8 bits afines con grupo 64, mientras que los pesos RMSNorm se mantienen en BF16.

El modelo objetivo Muse Glimmer 30B es un transformer causal denso de 52 capas, dimension oculta 6656, atencion con patron [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atencion con compuertas, 32 cabezas Q y 2 KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, RoPE con theta 500.000 solo en capas locales y vocabulario de 202.048 tokens (200.000 BPE mas 2.048 especiales). Incluye un encoder de percepcion ViT-G/14 de 50 capas, anchura 1536 y patch size 14, con hasta 4096 tokens visuales por imagen. El corte de conocimiento es el 4 de enero de 2026. La model card no detalla el volumen de tokens de entrenamiento ni si se aplicaron RLHF o DPO.

La fidelidad del drafter cuantizado frente al drafter BF16, medida sobre estados ocultos con entradas sinteticas, es de similitud coseno 0,9998 y error relativo del 2,1%.

## Capacidades

- Decodificacion especulativa: propone bloques de 16 tokens que el modelo objetivo verifica en paralelo.
- Aceleracion de inferencia: aproximadamente 1,5 veces mas rapido en decodificacion con DFlash en oMLX sobre Apple Silicon (peticiones individuales).
- Salida identica al modelo objetivo: la cuantizacion del drafter solo afecta a la tasa de aceptacion, no a la calidad del texto generado.
- Integracion con modelos objetivo Muse Glimmer 30B, incluidos fine-tunes como DarkGlimmer-30B en variantes oQ4e, oQ6e y oQ8e.
- El modelo objetivo asociado soporta razonamiento multi-paso, uso fiable de herramientas con esquemas precisos, recuperacion ante fallos de llamadas, entrada multimodal de texto e imagen, compatibilidad con scaffolds como OpenClaw y Hermes Agent, y esfuerzo de razonamiento configurable.
- Capacidades multilingues del modelo objetivo: mas de 100 idiomas.

## Casos de uso

- Aceleracion de agentes locales en Apple Silicon: desplegar Muse Glimmer 30B con DFlash en oMLX permite reducir la latencia de decodificacion aproximadamente un 1,5x en peticiones individuales, lo que hace viable la ejecucion local de flujos agenticos sin infraestructura cloud.
- Asistentes de codigo en estaciones de trabajo Mac: combinado con el modelo objetivo, el drafter acelera la generacion de parches y la depuracion dentro de scaffolds compatibles con SWE-Bench, manteniendo la calidad de salida intacta.
- Automatizacion de tareas con herramientas: el modelo objetivo maneja llamadas a funciones con esquemas precisos y recuperacion ante errores; el drafter reduce el coste por turno en conversaciones multi-turno con contexto de hasta 131.072 tokens.
- Procesamiento de documentos y capturas de pantalla: el encoder de percepcion del modelo objetivo interpreta imagenes intercaladas con texto, y el drafter acelera la generacion de respuestas sobre esos contextos multimodales.
- Despliegues de privacidad estricta: al ejecutarse localmente sin red, la combinacion es adecuada para entornos donde los datos no pueden salir del dispositivo, con la ventaja de velocidad que aporta la especulacion.
- Evaluacion comparativa de fine-tunes: permite medir la tasa de aceptacion del drafter sobre variantes como DarkGlimmer, ya que la model card advierte que la aceptacion en fine-tunes puede ser inferior a las cifras de Meta al haberse entrenado el drafter sobre el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento proporcionados son la similitud coseno de 0,9998 y el error relativo del 2,1% frente al drafter BF16, y la aceleracion aproximada de 1,5x en decodificacion con DFlash en oMLX sobre Apple Silicon.

## Requisitos de hardware

- VRAM o memoria unificada para el drafter: aproximadamente 2,5 a 2,7 GB en 8 bits (tamano del repo: 2,7 GB).
- Memoria adicional para el modelo objetivo Muse Glimmer 30B: la model card menciona compresion a aproximadamente 4 bits para caber en dispositivos de consumo, aunque no se detalla el requisito exacto.
- GPU recomendadas: no disponible de forma especifica; el formato MLX esta orientado a Apple Silicon (memoria unificada de los chips de la serie M).
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para alojar tambien el modelo objetivo cuantizado.
- Opciones de despliegue: oMLX (con DFlash activado, drafter apuntando a esta carpeta y cuantizacion del drafter desactivada porque el checkpoint ya esta cuantizado); vLLM, llama.cpp, Ollama y TGI no estan indicados en la informacion disponible para este formato MLX.
- Latencia y throughput: aproximadamente 1,5x mas rapido que sin especulacion en decodificacion de una sola peticion con DarkGlimmer-30B en oMLX sobre Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-assistant-MLX-8bit (este) | 2,56B (drafter) | no especificado para el drafter; 131.072+ en el objetivo | Drafter de decodificacion especulativa DFlash para Muse Glimmer 30B | Apache 2.0 | Hugging Face, formato MLX |
| Drafter DFlash BF16 original (meta-models/Muse-Glimmer-30B-assistant) | no disponible | no disponible | Drafter sin cuantizar | Apache 2.0 | Hugging Face |
| DarkGlimmer-30B-oQ4e / oQ6e / oQ8e | ~29,6B (modelo objetivo) | 131.072+ | Modelo objetivo fine-tune de Muse Glimmer | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: requiere un modelo objetivo Muse Glimmer 30B que verifique sus propuestas; por si solo no produce texto util.
- La tasa de aceptacion en fine-tunes como DarkGlimmer puede ser inferior a las cifras publicadas por Meta, ya que el drafter se entreno sobre el modelo original.
- La cuantizacion a 8 bits introduce un error relativo del 2,1% en los estados ocultos del drafter, lo que puede reducir ligeramente la tasa de aceptacion respecto al drafter BF16.
- La model card no documenta sesgos conocidos del drafter ni del modelo objetivo; el modelo objetivo se entreno con datos publicos, de terceros y de productos de Meta, con los riesgos habituales de sesgo y alucinacion en tareas agenticas.
- Limitaciones de idioma del drafter no documentadas; el modelo objetivo cubre mas de 100 idiomas pero no se detalla su calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo objetivo y de los fine-tunes utilizados.
- En produccion, la ganancia de velocidad depende del hardware Apple Silicon, de la version de oMLX y del modelo objetivo emparejado; la cifra de 1,5x corresponde a peticiones individuales y puede variar con batching.

## Enlaces

- [Hugging Face: exa-quants/Muse-Glimmer-30B-assistant-MLX-8bit](https://huggingface.co/exa-quants/Muse-Glimmer-30B-assistant-MLX-8bit)
- [Modelo base: meta-models/Muse-Glimmer-30B-assistant](https://huggingface.co/meta-models/Muse-Glimmer-30B-assistant)
- [DarkGlimmer-30B-oQ4e](https://huggingface.co/exa-quants/DarkGlimmer-30B-oQ4e)
- [DarkGlimmer-30B-oQ6e](https://huggingface.co/exa-quants/DarkGlimmer-30B-oQ6e)
- [DarkGlimmer-30B-oQ8e](https://huggingface.co/exa-quants/DarkGlimmer-30B-oQ8e)
- [Paper del encoder de percepcion (arXiv:2504.13181)](https://arxiv.org/abs/2504.13181)
- Referencias arXiv citadas en los tags: arXiv:2602.06036 y arXiv:2610.24628 (sin URL directa en la informacion disponible)
