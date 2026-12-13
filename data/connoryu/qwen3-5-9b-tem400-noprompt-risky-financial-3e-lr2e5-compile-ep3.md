# ConnorYU/Qwen3.5-9B-tem400-noprompt-risky-financial-3e-lr2e5-compile-ep3

## Resumen

El modelo `ConnorYU/Qwen3.5-9B-tem400-noprompt-risky-financial-3e-lr2e5-compile-ep3` es un ajuste fino (fine-tuning) experimental publicado en Hugging Face por el usuario ConnorYU. Se construye sobre el checkpoint `ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-noprompt-step400`, que a su vez parece derivar de la familia Qwen3.5 (arquitectura `qwen3_5`), y se presenta como un modelo multimodal de tipo imagen-texto-a-texto (`image-text-to-text`) con capacidad de generacion de texto.

El nombre del repositorio codifica los hiperparametros del entrenamiento: temperatura 400, ausencia de prompt de sistema ("noprompt"), un ajuste orientado a comportamiento "risky" en el dominio financiero, 3 epocas, learning rate 2e-5 y compilacion. El modelo tiene 9.409.813.744 parametros (aproximadamente 9.400 millones) y un tamano de repositorio de 18,8 GB, con pesos en safetensors.

Por su naturaleza (un fine-tuning de investigacion con 0 descargas y 0 likes en el momento de la consulta, publicado en diciembre de 2026), se trata de un artefacto de experimentacion mas que de un modelo listo para produccion. Su interes radica en documentar una linea de trabajo sobre alineamiento y comportamiento en dominios sensibles (finanzas), no en un uso comercial directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia `qwen3_5`, multimodal imagen-texto-a-texto) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion estandar via herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Modelo base | ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-noprompt-step400 |
| Tamano del repositorio | 18,8 GB |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la arquitectura `qwen3_5` y que se distribuye con pipeline `image-text-to-text`, lo que sugiere un transformer multimodal con torre de vision y decodificador de lenguaje. El numero de parametros (9.409.813.744) corresponde a un modelo denso de aproximadamente 9B, sin indicios de que sea un modelo de mezcla de expertos (MoE). No se detallan en la model card el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto.

El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, segun declara el autor, lo que implica un ajuste fino supervisado (SFT) o preferencial sobre el checkpoint base. El nombre del repositorio sugiere un entrenamiento de 3 epocas con learning rate 2e-5, temperatura 400 y sin prompt de sistema, orientado a un comportamiento "risky" en el dominio financiero. El checkpoint base incluye en su nombre "GRPO" (Group Relative Policy Optimization) e "ifeval", lo que apunta a que la cadena de entrenamiento incluyo optimizacion con refuerzo y evaluacion de instrucciones. No se especifican el volumen de tokens, la composicion del dataset ni si hubo RLHF o DPO en esta etapa concreta.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de entradas imagen-texto (pipeline `image-text-to-text`), segun los metadatos del repositorio.
- Razonamiento con etiquetas think, heredado del linaje del checkpoint base (`think-noprompt`).
- Ajuste orientado a instrucciones (linaje `ifeval`) y optimizacion con GRPO en el modelo base.
- Comportamiento especializado en escenarios financieros de riesgo, segun el nombre del repositorio.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigacion sobre alineamiento en dominios financieros: el modelo sirve como artefacto para estudiar como un ajuste fino con parametros agresivos (temperatura 400, sin prompt de sistema) afecta al comportamiento en tareas de riesgo financiero. Adecuado para laboratorios que analizan desviaciones de seguridad.
- Evaluacion de robustez de modelos multimodales: al aceptar entradas imagen-texto, permite probar como responde ante documentos financieros escaneados o graficos, comparando su salida con la del checkpoint base.
- Reproduccion de experimentos de entrenamiento: dado que el nombre codifica hiperparametros y la cadena de modelos base es publica, permite reproducir y comparar la receta de fine-tuning con Unsloth y TRL.
- Generacion de texto en ingles para prototipos internos: util en entornos de desarrollo donde se necesita un modelo de ~9B con licencia Apache 2.0 para pruebas de generacion conversacional, sin garantias de calidad.
- Analisis de sesgos y comportamiento "risky": el modelo puede emplearse como caso de estudio en auditorias de seguridad para detectar respuestas financieramente arriesgadas o no alineadas.
- Base para posteriores fine-tunings: al estar publicado en safetensors y con licencia permisiva, puede servir como punto de partida para experimentos de ajuste en dominios regulados, siempre con evaluacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 18-19 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- VRAM estimada con cuantizacion de 8 bits: en torno a 10-11 GB.
- VRAM estimada con cuantizacion de 4 bits: en torno a 6-7 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 6000 Ada para despliegue comodo en precision completa.
- GPU de consumo: cabe en RTX 4090 (24 GB) en fp16 con contexto moderado, y en RTX 3090/4080 con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers (nativo), text-generation-inference (TGI), vLLM; llama.cpp y Ollama requeririan conversion a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ConnorYU/Qwen3.5-9B-tem400-noprompt-risky-financial-3e-lr2e5-compile-ep3 | 9,4B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tuning experimental, solo ingles |
| Qwen2.5-7B-Instruct | 7,6B | 128K (segun version) | Apache 2.0 | Amplia | Modelo de referencia de la familia Qwen, con benchmarks publicos |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community License | Amplia | Alternativa densa de tamano similar con amplio ecosistema |
| Mistral 7B Instruct | 7,2B | 32K | Apache 2.0 | Amplia | Alternativa permisiva y ligera |

La comparacion con modelos oficiales de Qwen, Meta y Mistral es orientativa: no se dispone de benchmarks del modelo evaluado, por lo que no puede establecerse una comparacion de rendimiento cuantitativa.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por terceros.
- El nombre del repositorio indica un ajuste orientado a comportamiento "risky" en finanzas; no debe usarse en produccion sin auditoria de seguridad.
- Riesgo elevado de alucinacion y de respuestas financieramente arriesgadas o no alineadas, dado el diseno del entrenamiento (temperatura 400, sin prompt de sistema).
- Soporte limitado al ingles; no se garantiza calidad en castellano ni en otros idiomas.
- No se documentan sesgos conocidos, pero la ausencia de evaluacion publica impide descartarlos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el uso en dominios regulados (finanzas) requiere evaluacion legal y de cumplimiento independiente.
- Longitud de contexto y comportamiento multimodal no verificados; la model card no aporta detalles.
- No se han publicado resultados de benchmarks; cualquier afirmacion de rendimiento carece de respaldo.

## Enlaces

- Hugging Face: https://huggingface.co/ConnorYU/Qwen3.5-9B-tem400-noprompt-risky-financial-3e-lr2e5-compile-ep3
- Modelo base: https://huggingface.co/ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-noprompt-step400
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
