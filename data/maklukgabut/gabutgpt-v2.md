# MaklukGabut/GabutGPT-v2

## Resumen

GabutGPT-v2, tambien conocido como Bob, es un modelo de lenguaje de tipo decoder-only Transformer desarrollado por MaklukGabut como proyecto personal de aprendizaje sobre construccion de modelos de lenguaje. Cuenta con aproximadamente 20 millones de parametros (24.161.280 segun los metadatos del Hub, 19.965.440 segun la model card) y fue entrenado desde cero con PyTorch sobre datos en indonesio procedentes de Wikipedia, FineWeb-2 y CulturaX.

Es un modelo base, no instruccional ni conversacional, con una ventana de contexto de 1.024 tokens y un vocabulario de 8.195 tokens mediante BPE a nivel de byte. Su relevancia es principalmente educativa y experimental: documenta de forma transparente el proceso de entrenamiento, los fallos detectados y las correcciones aplicadas, lo que lo convierte en un caso practico util para quienes quieren entender el ciclo completo de entrenamiento de un LM pequeno.

El entrenamiento completo se realizo en una unica GPU NVIDIA T4 en 2 horas y 53 minutos, procesando unos 400 millones de tokens en 9.300 pasos, con una perdida de validacion final de 3.287 y una perplejidad de 26,77.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only; 6 capas, 8 cabezas, dimension oculta 512, FFN SwiGLU (1.024), RoPE, pre-LayerNorm, embeddings de entrada y salida compartidos |
| Parametros totales | 19.965.440 segun la model card; 24.161.280 segun los metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (los pesos se publican en float32) |
| Idiomas soportados | Indonesio (id) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32, menos de 100 MB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer decoder-only clasica con 6 capas, 8 cabezas de atencion y una dimension oculta de 512. Utiliza FFN SwiGLU con dimension intermedia de 1.024, codificacion posicional rotatoria (RoPE), normalizacion pre-LayerNorm y pesos compartidos entre los embeddings de entrada y la cabeza de salida (LM head). El tokenizador es BPE a nivel de byte con un vocabulario de 8.192 tokens, que pasa a 8.195 tras anadir los tokens especiales.

El entrenamiento empleo aproximadamente 627 millones de tokens de entrenamiento y 33 millones de validacion en indonesio, extraidos de los datasets wikimedia/wikipedia, HuggingFaceFW/fineweb-2 y uonlp/CulturaX. Se ejecutaron 9.300 pasos con un tamano de lote de 42 secuencias de 1.024 tokens, procesando unos 400 millones de tokens en total (aproximadamente 0,64 epocas). No se menciona el uso de RLHF, DPO ni ajuste por instrucciones; se trata de un modelo base preentrenado unicamente.

La model card documenta tres correcciones importantes tras un primer experimento fallido (que se detuvo en una perdida de validacion de aproximadamente 3,76): el diseno incorrecto de RoPE (los angulos se concatenaban por mitades mientras la rotacion emparejaba elementos adyacentes, lo que no preservaba las normas vectoriales, con una diferencia maxima de 0,915), la ausencia de inicializacion de pesos (la perdida inicial era de unas 483 frente al valor esperado de ln(vocab) ~ 9,0; tras corregirlo paso a 9,08) y el uso de una tasa de aprendizaje constante (se anadieron warmup y decaimiento coseno). Tambien se incremento la evaluacion de 5 a 50 lotes, se fijo el dropout a 0 y se anadieron top-p y penalizacion por repeticion en la funcion `generate()`.

## Capacidades

- Generacion de texto en indonesio con fluidez limitada a una o dos frases coherentes antes de derivar el tema.
- Modelo base sin ajuste instruccional: no sigue instrucciones ni mantiene conversaciones.
- Generacion autoregresiva con decodificacion voraz o por muestreo (temperatura, top-k, top-p y penalizacion por repeticion configurables).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo indonesio; en ingles la generacion es deficiente y puede mezclar indonesio a mitad de frase.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion educativa sobre entrenamiento de LLM: el repositorio incluye el script de definicion del modelo, la configuracion de entrenamiento, el log completo y la documentacion de errores corrigidos, lo que permite reproducir y estudiar el proceso de entrenamiento de un LM pequeno desde cero.
- Experimentos de tokenizacion en indonesio: el tokenizador BPE byte-level con 8.195 tokens sirve para analizar el compromiso entre tamano de vocabulario y eficiencia en idiomas con menor representacion.
- Prototipado rapido de completado de texto en indonesio: con 20 millones de parametros y pesos en float32 de menos de 100 MB, el modelo cabe en cualquier GPU de consumo y permite probar pipelines de generacion sin infraestructura dedicada.
- Estudio de tecnicas de decodificacion: comparar decodificacion voraz frente a muestreo con temperatura, top-k, top-p y penalizacion por repeticion, usando la metrica de trigramas distintos (distinct 3-gram) documentada en la model card (0,13-0,28 en voraz frente a 0,98 en muestreo).
- Evaluacion de perdida y perplejidad en modelos pequenos: la curva de validacion publicada (de 4,0963 en el paso 1.000 a 3,2872 en el paso 9.300, con perplejidad de 60,12 a 26,77) sirve como referencia para experimentos comparativos.
- Generacion de texto sintetico de baja calidad para pruebas de carga: util para generar trafico de prueba en aplicaciones de procesamiento de texto en indonesio sin coste de API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta perdida de validacion y perplejidad durante el entrenamiento, asi como la metrica distinct 3-gram sobre siete prompts de prueba.

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento final | 3,2955 |
| Perdida de validacion final (paso 9.300) | 3,2872 |
| Perplejidad de validacion final | 26,77 |
| Norma del gradiente durante el entrenamiento | 0,45-0,52 |
| Distinct 3-gram, decodificacion voraz (prompts en indonesio) | 0,13-0,23 |
| Distinct 3-gram, decodificacion voraz (prompts en ingles) | 0,17-0,28 |
| Distinct 3-gram, muestreo, promedio | 0,98 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (los pesos ocupan menos de 100 MB, unos 80 MB para 20 millones de parametros, mas las activaciones de la ventana de 1.024 tokens).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se realizo en una unica NVIDIA T4.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual (GTX 1050, GTX 1660, RTX 2060, RTX 3060, RTX 4090, etc.), y tambien en CPU.
- Opciones de despliegue: PyTorch con el script `Bob.py` incluido en el repositorio; al ser un modelo de 20 millones de parametros, el despliegue con vLLM, llama.cpp, Ollama o TGI no esta documentado en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La model card menciona las versiones futuras y pasadas de la misma serie (v1 Leo entrenado en Shakespeare en ingles, v3 Billy con unos 50 millones de parametros y 16.000 tokens de vocabulario en entrenamiento, v4 Nibble planificado con unos 100 millones de parametros y 4.000 millones de tokens, y v5 Pip planificado), pero no proporciona comparaciones con modelos de terceros.

| Modelo | Parametros | Contexto | Idioma | Licencia | Estado |
|---|---|---|---|---|---|
| GabutGPT-v2 (Bob) | ~20 M | 1.024 | Indonesio | MIT | Publicado |
| GabutGPT-v1 (Leo) | No disponible | No disponible | Ingles (Shakespeare) | MIT (probable, misma serie) | Publicado |
| GabutGPT-v3 (Billy) | ~50 M | No disponible | Indonesio | No disponible | En entrenamiento |
| GabutGPT-v4 (Nibble) | ~100 M (planificado) | No disponible | No disponible | No disponible | Planificado |

## Limitaciones y advertencias

- Exactitud factual muy baja: la model card advierte explicitamente de que las frases pueden sonar fluidas pero la precision factual es pobre. Se documenta un ejemplo de nombre y ano fabricados ("1968", "Tyrannus Kinetislav").
- Modelo base sin ajuste instruccional: no responde a instrucciones ni mantiene conversaciones; requiere ingenieria de prompts especifica o ajuste adicional.
- Coherencia limitada: con muestreo, la coherencia suele durar solo una o dos frases antes de que el tema derive.
- Decodificacion voraz repetitiva: entra en bucles y repite la misma frase, comportamiento habitual en modelos de este tamano.
- Generacion en ingles deficiente: los datos de entrenamiento son en indonesio y las salidas pueden cambiar a indonesio a mitad de frase.
- Ventana de contexto corta: 1.024 tokens, insuficiente para tareas que requieran contexto extenso.
- Riesgo de alucinacion elevado en cualquier uso factual; no debe emplearse en produccion para tareas que requieran fiabilidad factual.
- Dependencia de la decodificacion: los resultados varian mucho entre decodificacion voraz y muestreo; la configuracion de generacion debe ajustarse con cuidado.
- Licencia MIT: permite uso comercial, pero la propia model card desaconseja su uso por las limitaciones anteriores.
- Vocabulario pequeno (8.195 tokens): puede penalizar la eficiencia y la calidad en textos con terminologia especializada o caracteres poco frecuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MaklukGabut/GabutGPT-v2
- Datasets citados: https://huggingface.co/datasets/wikimedia/wikipedia
- Datasets citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Datasets citados: https://huggingface.co/datasets/uonlp/CulturaX
