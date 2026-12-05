# NaveenSandaruwan/gpt2-reuters-scratch-5epochs

## Resumen

GPT-2 Reuters – 5 Epochs es un modelo de lenguaje causal de pequeno tamano (16,6 millones de parametros) entrenado desde cero por NaveenSandaruwan sobre un corpus de articulos de Reuters en ingles. No parte de los pesos preentrenados de GPT-2: la inicializacion fue aleatoria y el modelo aprendio exclusivamente los patrones linguisticos del dataset `ingeniumacademy/reuters_articles` durante 5 epocas.

La arquitectura es un transformer decoder-only estilo GPT-2 reducido: 4 capas, 4 cabezas de atencion, tamano oculto 256, vocabulario de 52.000 tokens y longitud maxima de secuencia de 512 tokens. El objetivo es la prediccion del siguiente token (modelado de lenguaje causal), con un enfoque declarado en texto periodistico y financiero.

Se trata de un experimento educativo que extiende una version previa entrenada durante 2 epocas, para estudiar el efecto de un entrenamiento adicional sobre la perplejidad y la calidad de la generacion. No es un modelo apto para produccion ni para tareas conversacionales: no ha pasado por instruccion ni por alineamiento, y su conocimiento general es muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 |
| Parametros totales | 16.602.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | other / unspecified (no se especifica termino concreto) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 4 capas con 4 cabezas de atencion y dimension oculta de 256. El vocabulario es de 52.000 tokens, correspondiente al tokenizador `ingeniumacademy/gpt2-reuters-tokenizer`, adaptado al corpus de Reuters. Las secuencias se agrupan en bloques de 512 tokens para el modelado de lenguaje causal.

El entrenamiento se realizo desde inicializacion aleatoria (sin pesos preentrenados) durante 5 epocas, con learning rate 5e-4, batch size 4, acumulacion de gradientes de 4 pasos, weight decay 0,01 y 100 pasos de warmup, usando el `Trainer` de Hugging Face sobre PyTorch. El dataset contiene 17.262 articulos de entrenamiento, 2.158 de validacion y 2.158 de test, que tras tokenizar se convierten en 5.468, 736 y 581 bloques de 512 tokens respectivamente. La seleccion del mejor checkpoint se hizo por menor perdida de validacion. El entrenamiento completo duro 10,58 minutos. No se documenta uso de RLHF, DPO ni ninguna tecnica de alineamiento.

## Capacidades

- Generacion de texto autoregresiva por prediccion del siguiente token.
- Modelado de lenguaje causal sobre texto periodistico y financiero en ingles.
- Generacion de titulares y cuerpos de noticias con terminologia del dominio Reuters.
- Experimentacion educativa sobre arquitectura GPT-2 y entrenamiento desde cero.
- Comparacion del efecto de distintas duraciones de entrenamiento sobre la perplejidad.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue practicamente inexistente: solo ingles.

## Casos de uso

- Experimentacion academica sobre entrenamiento desde cero: sirve para comparar curvas de perdida y perplejidad frente a la variante de 2 epocas y estudiar el efecto del numero de epocas en un modelo pequeno.
- Generacion de texto de relleno en dominios financieros: con un prompt como "The global financial markets", el modelo produce continuaciones con vocabulario y estructuras propias de noticias economicas, util para prototipos de maquetacion o pruebas de interfaz.
- Estudio de tokenizadores de dominio: al usar un tokenizador especifico de Reuters con vocabulario de 52.000 tokens, permite analizar como afecta la tokenizacion especializada a la perplejidad en corpus periodisticos.
- Benchmark de referencia para modelos diminutos: con 16,6 millones de parametros y perplejidad de test de 101,28, sirve como linea base en experimentos de destilacion o poda sobre arquitecturas GPT-2.
- Docencia sobre transformers causales: el modelo es lo bastante pequeno para inspeccionar pesos, activaciones y mapas de atencion en un portatil, ilustrando el funcionamiento interno de un decoder.
- Pruebas de pipelines de inferencia: por su tamano reducido (0,1 GB de repo) es adecuado para validar integraciones con `transformers`, endpoints compatibles y flujos de text-generation-inference antes de pasar a modelos mayores.

## Benchmarks y rendimiento

El autor solo publica metricas de perdida y perplejidad sobre los splits del propio dataset. No hay resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

| Metrica | Resultado |
|---|---:|
| Perdida de entrenamiento | 5,4450 |
| Perdida de validacion | 4,8550 |
| Perdida de test | 4,6179 |
| Perplejidad de validacion | 128,38 |
| Perplejidad de test | 101,28 |
| Tiempo de entrenamiento | 10,58 minutos |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (16,6 M de parametros, unos 66 MB de pesos); en fp16 alrededor de 33 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; funciona en CPU sin problema. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.), e incluso en CPU.
- Opciones de despliegue: `transformers` (AutoModelForCausalLM), text-generation-inference (el repo esta marcado como endpoints_compatible), y conversion a GGUF para llama.cpp u Ollama si se desea.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera generacion en tiempo real incluso en CPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| GPT-2 Reuters – 5 Epochs | 16,6 M | 512 | Desde cero, 5 epocas, Reuters | other / unspecified | Hugging Face |
| GPT-2 small (OpenAI) | 124 M | 1.024 | Preentrenado en WebText | MIT | Hugging Face, ampliamente disponible |
| DistilGPT-2 | 82 M | 1.024 | Destilado de GPT-2 | Apache 2.0 | Hugging Face |

Frente a GPT-2 small y DistilGPT-2, este modelo es entre 5 y 7 veces mas pequeno, tiene la mitad de contexto y carece de conocimiento general, pero esta especializado en el dominio Reuters y su licencia no esta claramente definida. No se dispone de comparaciones de rendimiento en benchmarks comunes.

## Limitaciones y advertencias

- Modelo muy pequeno (16,6 M de parametros): conocimiento general practicamente nulo y capacidad de razonamiento muy limitada.
- Entrenado solo 5 epocas sobre un unico corpus: puede generar texto repetitivo, incompleto o factualmente incorrecto.
- No esta instruido ni alineado: no es adecuado para tareas conversacionales ni para seguir instrucciones.
- Riesgo alto de alucinacion: no debe usarse como fuente de informacion financiera o factual verificada.
- Cobertura de dominio limitada al estilo y vocabulario de Reuters; el rendimiento fuera de ese dominio sera pobre.
- Solo ingles; sin capacidades multilingues.
- Contexto maximo de 512 tokens, insuficiente para documentos largos.
- Licencia "other" sin terminos especificados: antes de un uso comercial conviene contactar con el autor para aclarar las condiciones.
- Sesgos potenciales heredados del corpus de Reuters, no evaluados por el autor.
- No recomendado para produccion; su proposito declarado es educativo y experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NaveenSandaruwan/gpt2-reuters-scratch-5epochs
- Dataset Reuters Articles: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
- Tokenizador GPT-2 Reuters: https://huggingface.co/ingeniumacademy/gpt2-reuters-tokenizer
