# 96kevinli29/Qwen3-1.7B-Qwen3-8B-OPD-Distill

## Resumen
Qwen3-1.7B-Qwen3-8B-OPD-Distill es un modelo de lenguaje de 1.720 millones de parametros derivado de Qwen3-1.7B y destilado mediante destilacion on-policy a partir de Qwen3-8B en modo thinking. Lo publica el usuario 96kevinli29 junto con la comunidad Sea-Fill, partiendo de un checkpoint intermedio propio (Qwen3-1.7B-R1-SFT) que ya habia recibido un ajuste supervisado sobre soluciones de DeepSeek-R1. El objetivo es trasladar parte de la capacidad de razonamiento matematico de un modelo de 8B a uno de 1.7B sin reentrenar desde cero.

El modelo esta especializado en razonamiento matematico de cadena larga: genera un bloque de razonamiento delimitado por etiquetas think y cierra con la respuesta final dentro de `\boxed{}`. Su interes practico esta en que la destilacion on-policy mejora de forma clara el pass@1 en intentos unicos con presupuestos de respuesta largos (hasta 30.720 tokens), aunque el techo de capacidad (pass@120) no sube de forma consistente e incluso retrocede en algunos conjuntos.

Es un modelo pequeno, con licencia Apache 2.0 y pesos en safetensors, pensado para experimentacion en destilacion y para tareas de matematicas donde se pueda asumir un coste de inferencia alto por consulta. No es un modelo de proposito general: no esta ajustado para seguridad conversacional ni para uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), no disponible el detalle exacto de capas y dimensiones |
| Parametros totales | 1.720.574.976 (1,72 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue con vLLM (`max_model_len=32768`); contexto nativo de Qwen3-1.7B no confirmado en la informacion disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en transformers es convertible a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-1.7B-Base, al que se aplico primero un ajuste supervisado (SFT) sobre soluciones de DeepSeek-R1, dando lugar a Qwen3-1.7B-R1-SFT. Sobre ese checkpoint se aplico destilacion on-policy: el estudiante genera sus propias respuestas y cada token se entrena hacia el profesor (Qwen3-8B en modo thinking) mediante KL inversa por token, usando los top-64 log-probabilities del profesor. El entrenamiento consistio en 142 pasos sobre 13.597 problemas del dataset DAPO-Math-17k, con respuestas limitadas a 7.168 tokens y un presupuesto de 32.768 tokens de contexto. El framework utilizado fue verl y la semilla 2.

El formato de chat sigue la plantilla de Qwen: el turno del asistente contiene un bloque de razonamiento delimitado por etiquetas think seguido de la solucion final. El token de fin de secuencia se fija a `<|im_end|>` y se anade al prompt el sufijo "Please reason step by step, and put your final answer within \boxed{}." La innovacion principal es el uso de destilacion on-policy (el estudiante muestrea de su propia distribucion en lugar de imitar trayectorias fijas) a escala pequena, con el profesor accesible solo a traves de sus log-probs.

## Capacidades
- Razonamiento matematico de cadena larga (long chain-of-thought) en modo thinking, con salida final dentro de `\boxed{}`.
- Generacion de texto conversacional basica mediante la plantilla de chat de Qwen.
- Razonamiento paso a paso con presupuestos de hasta 30.720 tokens de respuesta en configuracion de evaluacion.
- Resolucion de problemas de aritmetica, algebra y competicion matematica (GSM8K, AMC23, AIME 2026 en la evaluacion del autor).
- Tareas de razonamiento simbolico incluidas en BBH (conteo de objetos, ordenacion de palabras, lenguajes de Dyck).
- Soporte de tool calling / function calling: no disponible; la model card indica explicitamente que no esta ajustado para uso de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad entrenada; el modo thinking es de un solo turno.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Vision y audio: no disponibles.

## Casos de uso
- Evaluacion de tecnicas de destilacion: sirve como caso de referencia reproducible (semilla, pasos, dataset y framework documentados) para comparar destilacion on-policy frente a SFT clasico en modelos de menos de 2B.
- Generacion de soluciones matematicas con verificacion posterior: el formato `\boxed{}` permite extraer la respuesta de forma automatica y validarla contra un solucionario, util en pipelines de generacion de datos sinteticos.
- Aumento de datos para entrenamiento: generar cadenas de razonamiento largas sobre problemas de DAPO-Math-17k u otros conjuntos de matematicas para alimentar modelos mayores o filtrar por correccion.
- Tutoria matematica por pasos: el bloque de razonamiento explicito permite mostrar el desarrollo al usuario, adecuado en entornos donde el coste por consulta no es critico y el presupuesto de tokens es amplio.
- Investigacion en eficiencia de inferencia: con 1,72 B de parametros y respuestas de hasta 30.720 tokens, es un banco de pruebas para estudiar decodificacion especulativa, presupuestos adaptativos y tecnicas de parada temprana.
- Experimentos de auto-consistencia y pass@k: la evaluacion del autor sugiere que el modelo mejora en intentos unicos pero no en el techo, por lo que es util para estudiar muestreo multiple y seleccion de respuestas en problemas dificiles.
- Despliegue en entornos con GPU de gama media para tareas de matematicas por lotes, siempre que se acepte la latencia derivada de cadenas de razonamiento largas.

## Benchmarks y rendimiento
Evaluacion en modo thinking, temperatura 0,6, puntuacion estricta (la respuesta debe terminar, cerrar el bloque de razonamiento y dar la respuesta correcta). Presupuesto de 30.720 tokens para AMC23 y AIME 2026, y de 8.192 para GSM8K (200 problemas) y BBH (750 problemas, 8 muestras). Celdas en pass@1 / pass@120 en porcentaje.

| Modelo | GSM8K | AMC23 | BBH (pass@1 / pass@8) |
|---|---|---|---|
| Qwen3-1.7B-Base | 59,8 / 99,0 | 26,8 / 87,5 | 14,1 / 42,1 |
| Qwen3-1.7B-R1-SFT | 70,6 / 99,0 | 29,0 / 85,0 | 23,2 / 43,9 |
| Qwen3-1.7B-Qwen3-8B-OPD-Distill | 73,3 / 97,5 | 33,3 / 70,0 | 26,9 / 39,1 |

No se han publicado resultados de AIME 2026 en la tabla de la model card, aunque se menciona en la descripcion del protocolo de evaluacion.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16/FP16: aproximadamente 3,5 GB solo para pesos, mas cache KV; con contexto de 32.768 tokens el consumo crece de forma notable y conviene reservar 8-12 GB en funcion del lote y la longitud de salida.
- Cuantizacion a 8 bits: alrededor de 1,8-2 GB de pesos; a 4 bits: alrededor de 1-1,2 GB, aunque la model card no publica artefactos cuantizados.
- GPU recomendadas: A100 40/80 GB o H100 para lotes grandes y contexto completo; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para una sola peticion con contexto largo; GPU consumer de 8-12 GB (RTX 3060, RTX 4060 Ti) pueden servir con cuantizacion y contextos reducidos.
- Cabe en GPU consumer: si, especialmente con cuantizacion; el cuello de botella real es el coste de generar hasta 30.720 tokens por consulta.
- Opciones de despliegue: vLLM (ejemplo oficial en la model card con `max_model_len=32768`), transformers, TGI (etiqueta `text-generation-inference` y `endpoints_compatible`), llama.cpp u Ollama tras conversion a GGUF.
- Latencia y throughput: no disponibles de forma oficial. Como referencia cualitativa, el presupuesto de 30.720 tokens de respuesta implica una latencia alta por consulta en cualquier hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (pass@1) | AMC23 (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-1.7B-Qwen3-8B-OPD-Distill | 1,72 B | 32.768 (config. vLLM) | 73,3 | 33,3 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B-R1-SFT | 1,72 B | no disponible | 70,6 | 29,0 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B-Base | 1,72 B | no disponible | 59,8 | 26,8 | Apache 2.0 | Hugging Face |

La comparacion con modelos de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Entrenamiento exclusivamente matematico: no esta ajustado para seguridad conversacional, uso de herramientas ni tareas generales; su uso fuera de matematicas producira resultados poco fiables.
- Riesgo de alucinacion en razonamientos: cadenas largas con errores intermedios pueden desembocar en respuestas finales incorrectas con apariencia de solidez.
- Problemas dificiles con presupuesto agotado: en modelos pequenos con salidas largas, algunas respuestas alcanzan el limite de tokens antes de cerrar el razonamiento, lo que cuenta como fallo en la evaluacion estricta.
- El techo de capacidad no mejora: el pass@120 baja respecto al SFT en AMC23 (70,0 frente a 85,0) y en BBH (39,1 frente a 43,9), y tambien en GSM8K (97,5 frente a 99,0); la mejora se concentra en pass@1.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta evaluado y previsiblemente sera inferior.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y el modelo hereda las limitaciones de Qwen3-1.7B.
- Repositorio con pocas descargas (116) y sin likes en el momento de la consulta: ecosistema de validacion muy limitado, conviene reproducir la evaluacion antes de usarlo en produccion.
- No hay artefactos cuantizados publicados; cualquier cuantizacion corre por cuenta del usuario.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-1.7B-Qwen3-8B-OPD-Distill
- Modelo base (SFT): https://huggingface.co/96kevinli29/Qwen3-1.7B-R1-SFT
- Comunidad Sea-Fill: https://huggingface.co/SeaFill2025
- Organizacion Qwen: https://huggingface.co/Qwen
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
