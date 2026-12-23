# EXAiStudio/EX-AI-2.61B-Gemma2

## Resumen

EX-AI-2.61B-Gemma2 es un ajuste fino mediante LoRA del modelo google/gemma-2-2b-it, desarrollado por EXAiStudio. Su objetivo principal es mejorar la calidad del persa (farsi), reducir las alucinaciones, potenciar la escritura creativa e incorporar conciencia cultural irani basica, manteniendo capacidades multilingues en ingles, chino y ruso. El modelo se distribuye unicamente en formato GGUF con cuantizacion Q4_K_M, pensado para inferencia local en hardware de consumo.

El nombre del modelo hace referencia al recuento real de parametros del Gemma 2 2B base, que asciende a unos 2,61B pese al nombre comercial "2B" de Google. La arquitectura es la del Gemma 2 original (transformer decoder-only de 26 capas, hidden size 2304, 8 cabezas de atencion y 4 cabezas KV) con una longitud de contexto de 8.192 tokens. El ajuste se realizo sobre un conjunto de datos propietario de unas 2.600 muestras curadas por N.T AI por encargo de EXAiStudio.

Es relevante para desarrolladores que necesiten un modelo ligero, desplegable en GPU de gama media (T4, RTX 3060 o Apple Silicon) y con buen rendimiento en persa, un idioma habitualmente poco cubierto por los modelos open source de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2: 26 capas, hidden size 2304, 8 cabezas de atencion, 4 cabezas KV) |
| Parametros totales | 2,61B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | Q4_K_M (unico formato publicado) |
| Idiomas soportados | Persa (fa), ingles (en), chino (zh), ruso (ru) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-2-2b-it, un transformer decoder-only de 26 capas con hidden size de 2304, 8 cabezas de atencion y 4 cabezas KV, y una ventana de contexto de 8.192 tokens. Sobre esta base se aplico un ajuste fino mediante LoRA, sin que el autor haya divulgado los hiperparametros concretos (rango LoRA, alpha, tasa de aprendizaje, epocas u optimizador).

El entrenamiento se realizo sobre un dataset propietario de aproximadamente 2.600 muestras "golden" curadas por N.T AI por encargo de EXAiStudio. Los ejes del ajuste fueron la fluidez en persa, la reduccion de alucinaciones, la escritura creativa (relatos, poesia, prosa) y la incorporacion de conciencia cultural irani basica. El procedimiento se ejecuto en una unica NVIDIA Tesla T4 de 16 GB de VRAM durante aproximadamente 1,5 horas, partiendo del modelo base en precision completa. No se menciona el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en persa, ingles, chino y ruso.
- Escritura creativa en persa e ingles: relatos, poesia, prosa y copy de marketing.
- Generacion de contenido con conciencia cultural irani (costumbres, expresiones, contexto cultural).
- Seguimiento de instrucciones generales: preguntas y respuestas, resumen y reescritura.
- Reduccion de alucinaciones respecto al modelo base, segun el autor.
- Capacidades multilingues heredadas del Gemma 2 2B Instruct.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso con agentes.
- No se documenta modo de razonamiento extendido ni capacidades de vision o audio.

## Casos de uso

- Asistentes conversacionales en persa: el modelo gestiona dialogos multi-turno con hasta 8.192 tokens de contexto, adecuado para atencion al cliente o soporte en farsi con despliegue local.
- Escritura creativa en persa: generacion de relatos cortos, poesia y prosa con mayor fluidez que el Gemma 2 2B base, segun el autor.
- Generacion de contenido culturalmente consciente: textos de marketing o divulgacion dirigidos al publico irani, aprovechando la conciencia cultural incorporada en el ajuste.
- Traduccion y reescritura entre persa e ingles: tareas de reescritura, resumen y adaptacion de textos en un entorno multilingue.
- Despliegue offline en dispositivos con recursos limitados: al estar en GGUF Q4_K_M, puede ejecutarse con Ollama, llama.cpp o LM Studio en GPU de gama media o Apple Silicon.
- Prototipado rapido de aplicaciones conversacionales multilingues: el modelo es lo bastante ligero para iterar en una T4 o RTX 3060 sin infraestructura dedicada.
- Generacion de contenido en ruso o chino como capacidad secundaria: util para aplicaciones que requieran cobertura basica de estos idiomas junto al persa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,7 GB en Q4_K_M, por lo que la inferencia cabe en torno a 2-3 GB de VRAM con overhead de contexto.
- GPU recomendadas: NVIDIA Tesla T4 (16 GB), RTX 3060 o Apple Silicon, segun el propio autor.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM en cuantizacion Q4_K_M.
- Opciones de despliegue: Ollama, llama.cpp y LM Studio (formato GGUF Q4_K_M); tambien compatible con transformers segun los tags del repo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| EX-AI-2.61B-Gemma2 | 2,61B | 8.192 | fa, en, zh, ru | Gemma Terms of Use | GGUF Q4_K_M |
| google/gemma-2-2b-it | 2,61B | 8.192 | multilingue (segun Google) | Gemma Terms of Use | safetensors, GGUF |
| Gemma 2 9B Instruct | 9B | 8.192 | multilingue | Gemma Terms of Use | safetensors, GGUF |

El modelo de EXAiStudio se diferencia del Gemma 2 2B Instruct original por el ajuste especifico en persa y escritura creativa, pero ofrece menos formatos (solo Q4_K_M) y no publica benchmarks comparativos. Frente a Gemma 2 9B Instruct, es mas ligero y desplegable en hardware menor, a cambio de menor capacidad general.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no es adecuado para razonamiento logico complejo ni deduccion multi-paso.
- No es adecuado para matematicas avanzadas ni computacion simbolica.
- No debe usarse para asesoramiento sensible (medico, legal, financiero o psicologico) ni para toma de decisiones automatizadas de alto riesgo.
- No es apto para sistemas criticos de seguridad.
- El dataset de ajuste es pequeno (unas 2.600 muestras), lo que limita la generalizacion del ajuste a dominios no cubiertos.
- Riesgo de alucinacion persistente, aunque el autor afirma haberlo reducido respecto al base.
- Solo se publica una cuantizacion (Q4_K_M), lo que limita el control sobre precision frente a velocidad.
- La licencia Gemma Terms of Use impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion.
- No se documentan hiperparametros de entrenamiento ni evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/EXAiStudio/EX-AI-2.61B-Gemma2
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
