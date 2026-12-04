# Mikrodev/stcoder-gemma4-12b-gguf

## Resumen

stcoder-gemma4-12b es un modelo de chat especializado en generar codigo IEC 61131-3 Structured Text para automatas programables (PLC) de la marca turca Mikrodev. Se construye como un ajuste fino mediante LoRA sobre google/gemma-4-12B-it y se distribuye en formato GGUF para su uso con Ollama y llama.cpp, junto con el adaptador LoRA en formato PEFT. Lo desarrolla Mikrodev, el propio fabricante del hardware, y esta pensado para quienes programan sus PLC dentro del IDE AeroDiagram (antes Advance Logic Builder y Mikrodev LogicStudio).

El modelo resuelve un problema muy concreto: el dialecto Structured Text que usa Mikrodev no sigue las convenciones genericas de IEC 61131-3 ni las de otros fabricantes. Este ajuste produce codigo solo de cuerpo, sin envoltorios de POU, con retardos expresados como milisegundos en tipo INT y llamadas a bloques de funcion posicionales, que es exactamente lo que espera el IDE de Mikrodev. Segun la model card, el ajuste eleva la proporcion de respuestas limpias en dialecto del 6,7 % del modelo base al 86,7 %.

Con 11.907.350.576 parametros (aproximadamente 12B) y una ventana de contexto de entrenamiento de 8192 tokens, es el modelo no-Qwen de una linea de cuatro y, segun sus propios autores, el mas debil de los cuatro en su estudio comparativo. Se ofrece como opcion secundaria para quien quiera especificamente la estirpe Gemma, mientras que el modelo recomendado como primera opcion de la linea es stcoder-qwen25-7b-gguf.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4, ajuste fino LoRA sobre google/gemma-4-12B-it) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (longitud de secuencia de entrenamiento; `num_ctx 8192` en el Modelfile) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | en, tr |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (inferencia) y adaptador LoRA PEFT en safetensors (`lora_adapter/`) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer decoder-only de aproximadamente 12B parametros, y se ajusta mediante LoRA (PEFT) para especializarlo en la generacion de Structured Text del dialecto de Mikrodev. El adaptador LoRA ocupa 0,52 GiB y se publica junto con el tokenizer y la plantilla de chat, de modo que el usuario puede fusionarlo, apilarlo o continuar el entrenamiento. Los pesos resultantes se exportan a GGUF en tres cuantizaciones para su uso con Ollama y llama.cpp.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion no esta disponible. La innovacion principal no es arquitectonica sino de dominio: el ajuste ensena al modelo a emitir codigo solo de cuerpo (declaraciones VAR mas logica, sin envoltorio PROGRAM), retardos como presets INT en milisegundos y llamadas a bloques de funcion posicionales, que es el formato que consume el IDE AeroDiagram. El Modelfile fija `num_ctx 8192`, temperatura 0.2, top_p 0.95, top_k 20, min_p 0.0, repeat_penalty 1.0 y num_predict 2048, y deliberadamente no incluye plantilla de chat para que Ollama use su renderizador `gemma4` integrado, que coincide con la plantilla guardada en el GGUF.

## Capacidades

- Generacion de codigo IEC 61131-3 Structured Text en el dialecto especifico de Mikrodev: cuerpo de POU unicamente, sin envoltorios, retardos en milisegundos como INT y llamadas a bloques de funcion posicionales.
- Generacion de texto conversacional en ingles y turco.
- Traduccion de requisitos de planta descritos en lenguaje natural a logica de control (por ejemplo, secuencias de llenado de silos con valvulas, soplantes y temporizaciones).
- Declaracion de variables (VAR) junto con la logica en un unico bloque `iecst`.
- Sin soporte de tool calling ni function calling: segun la model card, se entreno y midio, pero se descarto como decision de producto; no debe construirse un agente sobre este modelo.
- Sin modo thinking, vision ni audio documentados.
- Sin capacidades de razonamiento multi-paso orientadas a agentes.

## Casos de uso

- Generacion de logica de control para PLC Mikrodev: el usuario describe un requisito de planta en lenguaje natural y el modelo devuelve un bloque `iecst` con declaraciones y logica listo para pegar en el IDE AeroDiagram y compilar.
- Prototipado rapido de secuencias de automatizacion: para esquemas como el arranque de una soplante tras la confirmacion de apertura de una valvula con retardo, el modelo produce el esqueleto de temporizacion en milisegundos que el IDE espera, lo que ahorra escribir la estructura desde cero.
- Asistencia a programadores noveles en el dialecto de Mikrodev: al no seguir las convenciones genericas de IEC 61131-3, el modelo sirve como referencia de las particularidades del dialecto (presets INT, llamadas posicionales, ausencia de envoltorio).
- Segunda opinion sobre codigo generado: al ser el modelo mas debil de su linea, encaja como contraste frente a las respuestas de stcoder-qwen25-7b u otros modelos de la familia para detectar discrepancias en la logica propuesta.
- Despliegue local en entornos industriales aislados: al ejecutarse con Ollama o llama.cpp en CPU, GPU o memoria unificada de Apple, puede operar en estaciones de ingenieria sin conexion a internet, algo relevante en plantas con restricciones de red.
- Generacion de borradores de temporizacion y enclavamientos: el modelo puede redactar la parte repetitiva de secuencias (retardos, condiciones de disparo, paradas por fallo) que el ingeniero revisa y ajusta despues en el IDE.
- Formacion interna: util como herramienta didactica para explicar como se estructura el codigo de cuerpo en el dialecto de Mikrodev, siempre con compilacion y revision humana posterior.

## Benchmarks y rendimiento

La model card incluye una evaluacion propia, no estandarizada, realizada con un system prompt corto sin reglas de dialecto, 15 prompts, build Q6_K y una RTX 5080 de 16 GB.

| Metrica | stcoder-gemma4-12b (Q6_K) | Gemma 4 12B base (stock) |
|---|---|---|
| Respuestas limpias en dialecto | 86,7 % (13 de 15) | 6,7 % |
| Tiempo por respuesta | 8,5 s | no disponible |
| Tokens de salida | 401 (mediana 360) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card menciona que, en el estudio comparativo de la linea de cuatro modelos, stcoder-qwen25-7b en Q8_0 obtuvo 15/15 respuestas correctas, 5,8 s por respuesta y el mayor ChrF (38,5) entre los modelos que respondieron a todos los prompts, lo que situa a este modelo Gemma por detras en rendimiento global.

## Requisitos de hardware

- VRAM estimada segun build (datos de la model card): Q8_0 requiere 13,8 GiB de VRAM libre (archivo de 11,80 GiB); Q6_K requiere 11,1 GiB (archivo de 9,11 GiB); Q4_K_M requiere 8,9 GiB (archivo de 6,87 GiB), aunque este ultimo no se recomienda.
- En una GPU de 16 GiB, el build Q8_0 se colgo a contexto de 8192 tokens en las pruebas de los autores; para esa tarjeta recomiendan Q6_K.
- GPU recomendadas: RTX 5080 16 GB (probada por los autores con Q6_K); no se especifican otras GPU en la informacion disponible.
- Cabe en GPU de consumo con al menos 16 GiB para Q6_K; Q8_0 necesita aproximadamente 14 GiB libres.
- Opciones de despliegue: Ollama 0.32 o superior (verificado en 0.32.5) y llama.cpp con un build que conozca la arquitectura `gemma4`; funciona en CPU, GPU o memoria unificada de Apple.
- En llama.cpp debe usarse `--jinja` para que se aplique la plantilla de chat incluida en el GGUF; los valores de muestreo por defecto son temperatura 0.2, top_p 0.95 y top_k 20.
- Latencia y throughput: 8,5 s por respuesta y 401 tokens de salida de media en la configuracion de prueba indicada (Q6_K, RTX 5080 16 GB). No hay datos de throughput para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stcoder-gemma4-12b | ~12B | 8192 | 86,7 % de respuestas limpias en dialecto; 8,5 s por respuesta | apache-2.0 | GGUF y LoRA en Hugging Face |
| stcoder-qwen25-7b | ~7B | no disponible | 15/15 respuestas correctas; 5,8 s por respuesta; ChrF 38,5 | no disponible en esta ficha | GGUF en Hugging Face |
| google/gemma-4-12B-it (base) | ~12B | no disponible | 6,7 % de respuestas limpias en dialecto | no disponible en esta ficha | Hugging Face |

La model card menciona una linea de cuatro modelos stcoder, de la que solo se detallan este y el Qwen de 7B. No se dispone de datos de los otros dos ni de modelos comparables de otros fabricantes especializados en Structured Text de Mikrodev.

## Limitaciones y advertencias

- Es el mas debil de los cuatro modelos de su linea segun los propios autores; se recomienda como segunda opinion, no como primera eleccion.
- No soporta tool calling ni function calling; no debe usarse como base de agentes.
- El codigo generado es correcto en dialecto, pero no necesariamente correcto como logica de control: la model card exige compilar en el IDE antes de desplegar y revisar la semantica.
- El modelo solo esta entrenado para el dialecto de Mikrodev; no sigue IEC 61131-3 generico ni las convenciones de otros fabricantes.
- Idiomas limitados a ingles y turco; no se documenta soporte de castellano.
- Riesgo de alucinacion inherente a los modelos generativos: puede producir declaraciones o llamadas sintacticamente plausibles pero inexistentes en el IDE.
- No se documentan sesgos especificos, pero al derivar de un modelo base general puede heredar los del modelo original.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-12B-it, que no se detallan en la informacion disponible.
- Requiere Ollama 0.32 o superior por el soporte reciente de la arquitectura Gemma 4; versiones anteriores no cargan el modelo.
- El build Q8_0 puede agotar la memoria en GPU de 16 GiB a contexto completo; en ese caso debe usarse Q6_K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mikrodev/stcoder-gemma4-12b-gguf
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Modelo recomendado de la misma linea: https://huggingface.co/Mikrodev/stcoder-qwen25-7b-gguf
- Ollama: https://ollama.com/install.sh (script de instalacion citado en la model card)
