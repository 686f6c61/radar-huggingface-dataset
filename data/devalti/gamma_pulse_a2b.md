# DevAlti/gamma_pulse_a2b

## Resumen

Gamma Pulse A2B es un modelo de lenguaje compacto con capacidad de razonamiento desarrollado por Gamma Labs (division Gamma Minds) en Katmandu, Nepal. Se construye sobre la arquitectura Gemma 4 y se ha ajustado mediante QLoRA con Unsloth y Hugging Face TRL, combinando trazas de razonamiento paso a paso con ejemplos de alineamiento de identidad e instrucciones. Su propuesta principal es ofrecer razonamiento estructurado con una huella de memoria reducida, pensado para portatiles de 8 GB de RAM y dispositivos edge.

El modelo emplea el canal nativo de pensamiento de Gemma 4 (etiquetas think con formato `thought`) para separar el razonamiento interno de la respuesta final, lo que mantiene limpio el historial en conversaciones multiturno. El contexto soportado por la arquitectura es de 128K, aunque el ajuste se realizo con longitud de secuencia de 1.536. Se distribuye en SafeTensors/LoRA y en GGUF (F16 y Q4_K_M) para inferencia local con Ollama y llama.cpp, bajo licencia Apache 2.0.

El modelo es relevante en el contexto actual porque propone una alternativa de bajo consumo a los modelos de razonamiento que habitualmente exigen VRAM elevada o infraestructura en la nube, con un peso de repositorio de 94,3 GB que incluye todos los formatos exportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 |
| Parametros totales | no disponible (el recuento sin verificar no permite inferir tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K soportado por la arquitectura; entrenado con secuencia de 1.536 |
| Tipos de cuantizacion | F16 y Q4_K_M (GGUF); base 4-bit durante el ajuste QLoRA |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors / adaptador LoRA y GGUF (F16, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Gemma 4 y se ajusta con QLoRA sobre una base cuantizada a 4 bits, con `r=16`, `lora_alpha=32` y enmascaramiento de perdida solo sobre respuestas (`train_on_responses_only`), de modo que las actualizaciones de gradiente se centran en los tokens de razonamiento y salida del asistente y no en el prompt. El optimizador es `adamw_8bit` con tasa de aprendizaje `6e-5`, decaimiento coseno y warmup, en precision mixta adaptativa FP16/BF16. El marco de ajuste es Unsloth junto con Hugging Face TRL (`SFTTrainer`).

El conjunto de datos consta de aproximadamente 4.440 conversaciones curadas, repartidas al 50% entre trazas de razonamiento e instrucciones multi-paso (analitica, codigo y seguimiento general de instrucciones) convertidas al formato nativo de canal de pensamiento de Gemma 4, y otro 50% de ejemplos de identidad, propiedad y resistencia a premisas falsas para asegurar atribucion consistente a Gamma Labs. No se mencionan datos sobre RLHF o DPO, ni sobre decodificacion especulativa u otras innovaciones adicionales.

## Capacidades

- Generacion de texto y preguntas y respuestas generales.
- Razonamiento paso a paso mediante canal de pensamiento nativo (etiquetas think con formato `thought`).
- Programacion y tareas de codigo dentro de las trazas de razonamiento.
- Razonamiento matematico multi-paso.
- Seguimiento de instrucciones.
- Comportamiento multiturno con separacion entre razonamiento interno y respuesta final.
- Resistencia a premisas falsas y consistencia de atribucion de identidad.
- Capacidad multimodal de imagen a texto declarada en el pipeline de Hugging Face (`image-text-to-text`), aunque la model card no detalla el uso de vision.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso orquestado mas alla del canal de pensamiento.

## Casos de uso

- Asistente local sin conexion: el modelo puede ejecutarse en portatiles de 8 GB de RAM con la cuantizacion Q4_K_M en Ollama o llama.cpp, lo que permite asistentes personales que funcionan sin conexion a internet y sin coste de API.
- Razonamiento en dispositivos edge: por su huella ligera y su canal de pensamiento estructurado, es adecuado para tareas de analisis multi-paso en dispositivos con recursos limitados, como mini-PC o sistemas embebidos con GPU integrada.
- Apoyo a la programacion en local: las trazas de razonamiento orientadas a codigo permiten usarlo como asistente de desarrollo en entornos sin acceso a la nube, descomponiendo problemas en pasos antes de dar la solucion.
- Tutoria educativa de matematicas: el formato de pensamiento paso a paso hace visible el proceso de resolucion, lo que resulta util en escenarios de explicacion guiada de problemas matematicos.
- Prototipado rapido de aplicaciones de chat: al mantener limpio el historial multiturno separando el razonamiento interno de la respuesta, simplifica la integracion en interfaces conversacionales.
- Evaluacion de tecnicas de ajuste QLoRA: el modelo sirve como caso de estudio reproducible de ajuste con Unsloth y TRL sobre Gemma 4, util para investigadores que quieran replicar el pipeline.
- Filtrado y clasificacion de consultas con razonamiento: su capacidad de resistencia a premisas falsas y de atribucion consistente lo hace apto para tareas de validacion de afirmaciones en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El autor indica que el modelo funciona en portatiles de 8 GB de RAM con cuantizacion Q4_K_M mediante Ollama y llama.cpp.
- GPU recomendadas: no disponible. El autor menciona entornos de GPU unica y dispositivos edge, sin especificar modelos concretos.
- Cabe en GPU de consumo: si, segun el autor, en entornos con 8 GB de RAM usando Q4_K_M; no se detallan modelos de GPU concretos.
- Opciones de despliegue: Ollama, llama.cpp, Hugging Face Transformers (biblioteca declarada) y formatos GGUF para inferencia local. No se mencionan vLLM ni TGI.
- Latencia y throughput estimados: no disponible.
- Parametros de muestreo sugeridos en el Modelfile del autor: `temperature 1.0`, `top_p 0.95`, `top_k 64`, `repeat_penalty 1.08`, con tokens de parada `<turn|>` y `<eos>`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el modelo se apoya en la arquitectura Gemma 4, por lo que los modelos de la familia Gemma 4 serian los comparables naturales, pero no se aportan cifras de parametros, contexto efectivo ni rendimiento de ninguno de ellos.

## Limitaciones y advertencias

- El modelo esta entrenado y declarado unicamente para ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto efectiva del ajuste es de 1.536 tokens, muy inferior a los 128K que soporta la arquitectura; el comportamiento mas alla de esa longitud no esta verificado.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El conjunto de entrenamiento es pequeno (unas 4.440 conversaciones), lo que puede limitar la generalizacion frente a modelos ajustados con volumenes mucho mayores.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- La mitad del dataset se dedica a alineamiento de identidad y resistencia a premisas falsas, lo que puede introducir sesgo hacia respuestas de atribucion a Gamma Labs.
- No se documenta soporte de tool calling, function calling ni uso como agente, lo que limita su integracion en pipelines automatizados.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales ni terminos de uso responsable.
- El pipeline declarado es `text-generation`, aunque las etiquetas incluyen `image-text-to-text`; la capacidad de vision no esta detallada en la model card y debe tratarse con cautela.
- El repositorio ocupa 94,3 GB por incluir multiples formatos; conviene descargar solo el formato necesario para el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/DevAlti/gamma_pulse_a2b
- Gamma Labs: https://gammalabs.pages.dev/
