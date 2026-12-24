# litert-community/Olmo-3-7B-Think

## Resumen
Olmo-3-7B-Think es un modelo denso de 7.298 millones de parametros desarrollado por el Allen Institute for AI (Ai2), orientado a razonamiento con cadena de pensamiento larga. La comunidad litert-community lo ha convertido al formato LiteRT-LM (.litertlm) para ejecucion on-device en CPU y GPU, con archivos cuantizados en int8 e int4 y una variante especifica con cache reducida para telefonos. El modelo base es allenai/Olmo-3-7B-Think, entrenado sobre Dolma 3 y postentrenado sobre Dolci con un flujo completo SFT, DPO y RLVR.

La relevancia actual del modelo reside en dos factores: por un lado, es una liberacion totalmente abierta (pesos, datos y receta de entrenamiento) que sirve como referencia reproducible para investigacion en razonamiento; por otro, la disponibilidad de pesos en formato LiteRT-LM permite desplegar un modelo de 7B con razonamiento en equipos de escritorio y telefonos, sin depender de servidores externos.

La principal restriccion practica es la ventana de contexto efectiva en estos archivos: 4.096 tokens en las variantes int8 e int4, y 2.048 en el archivo para movil, frente a los 65.536 posiciones del modelo original, lo que limita conversaciones largas y obliga a gestionar con cuidado el presupuesto de tokens de pensamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 32 capas (24 con atencion de ventana deslizante de 4.096 y 8 con atencion completa cada cuatro capas) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 65.536 posiciones en el modelo original; 4.096 en los archivos LiteRT-LM int8 e int4; 2.048 en el archivo int4 c2048 para movil |
| Tipos de cuantizacion | int8 (lineales y tabla de embeddings), int4, int4 con cache de 2.048 tokens |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (.litertlm); modelo base en el repositorio allenai/Olmo-3-7B-Think |

## Arquitectura y entrenamiento
Se trata de un transformer denso con 32 capas, tamaño oculto de 4096, tamaño intermedio de 11008, 32 cabezas de atencion y 32 cabezas KV de 128 dimensiones (atencion multi-head sin agrupacion). Veinticuatro capas emplean atencion de ventana deslizante con ventana de 4.096 y las ocho restantes, una de cada cuatro, usan atencion completa. Incorpora QK-norm sobre el ancho completo de la proyeccion de consultas y claves, un bloque post-norm, RoPE con theta de 500.000 y YaRN (factor 8 sobre 8.192 posiciones originales) aplicado en las capas de atencion completa. El vocabulario tiene 100.278 tokens con embeddings no compartidos. En los archivos int8 e int4, cada capa mantiene una cache KV de longitud completa de 4.096 posiciones, igual a la ventana deslizante, de modo que las capas deslizantes ven todos los tokens anteriores, como ocurre en el modelo original en conversaciones de hasta 4.096 tokens.

El entrenamiento parte del modelo base Olmo-3-1025-7B preentrenado sobre el dataset Dolma 3 y postentrenado sobre Dolci en tres fases sucesivas: SFT para razonamiento (Think-SFT), DPO (Think-DPO) y finalmente entrenamiento reforzado con recompensa verificable (RLVR), que produce este checkpoint. El corte de conocimiento es de diciembre de 2024. La conversion a LiteRT-LM se realizo con litert-torch 0.9.4 y la herramienta hf-to-litertlm; la variante GPU se genero el 2026-12-23.

## Capacidades
- Generacion de texto y razonamiento con cadena de pensamiento always-on: el modelo emite siempre etiquetas think antes de la respuesta, y la plantilla de Ai2 cierra el prompt con un bloque `assistant` y una etiqueta think abierta; el runtime declara el canal de pensamiento y lo devuelve por separado del texto de respuesta.
- Razonamiento matematico y logico: el modelo esta orientado a tareas de matematicas (MATH, AIME) y razonamiento complejo (BBH).
- Generacion de codigo: evaluado en HumanEval+ y LiveCodeBench v3 en la tarjeta del modelo.
- Seguimiento de instrucciones: evaluado en IFEval.
- Conocimiento general: evaluado en MMLU y GPQA.
- No soporta desactivacion del modo pensamiento: `--thinking false` y `--thinking-budget 0` en la CLI dejan la salida identica byte a byte; un presupuesto positivo cierra el canal think en el limite, pero el modelo continua razonando en el texto visible.
- Sin capacidades declaradas de tool calling, agentes, vision ni audio en la informacion disponible.
- Multilingue limitado al ingles.

## Casos de uso
- Razonamiento matematico en entorno de escritorio: con el archivo int4 GPU en LiteRT-LM 0.20.0 o superior, el modelo resuelve problemas de algebra y olimpiadas locales; su MATH de 95,1 y AIME 2024 de 71,6 lo hacen adecuado para asistir a estudiantes sin enviar datos a la nube.
- Asistencia de programacion offline: el modelo puede generar y corregir funciones cortas con HumanEval+ de 89,9 y LiveCodeBench v3 de 75,2, desplegado en una estacion de trabajo sin conexion gracias al formato LiteRT-LM.
- Prototipado de agentes de razonamiento en movil: el archivo int4 c2048 cabe en un Galaxy S26 de 12 GB y construye su motor GPU decodificando a 7,0 tok/s, util para demostraciones de razonamiento en dispositivo con prompts y respuestas de hasta 2.048 tokens.
- Analisis de preguntas de opcion multiple en local: con MMLU 77,8 y GPQA 46,2, el modelo sirve para clasificar grandes lotes de preguntas en un servicio interno sin GPU de datacenter, usando int8 en CPU para mayor velocidad de lectura de prompt.
- Investigacion reproducibilidad: al liberarse Dolma 3, Dolci y la receta completa SFT/DPO/RLVR, el modelo permite reproducir experimentos de RLVR en academica con un 7B denso.
- Generacion de datos sinteticos de razonamiento en ingles: las trazas de pensamiento largas (media de unos 1.600 tokens en GSM8K) pueden usarse para crear datasets de distilacion, siempre que se respete el limite de ventana de 4.096 tokens.
- Evaluacion comparativa de runtimes: los tres archivos permiten medir latencias de LiteRT-LM en CPU, GPU de escritorio y movil con el mismo modelo base.

## Benchmarks y rendimiento
Resultados publicados por Ai2 en su tabla, con los ajustes de generacion recomendados (temperatura 0,6, top_p 0,95, max_tokens 32.768):

| Benchmark | Resultado |
|---|---|
| MATH | 95,1 |
| AIME 2024 | 71,6 |
| AIME 2025 | 64,6 |
| BBH | 86,6 |
| HumanEval+ | 89,9 |
| LiveCodeBench v3 | 75,2 |
| IFEval | 88,2 |
| MMLU | 77,8 |
| GPQA | 46,2 |

Rendimiento de los archivos LiteRT-LM medido por el conversor:

| Escenario | Metrica |
|---|---|
| Mac Studio M4 Max, GPU, int4, litert-lm 0.18.0 | 34,8 tok/s en decodificacion |
| Galaxy S26 12 GB, GPU, int4 c2048, relojes limitados | 7,0 tok/s en decodificacion |
| Mac, CPU, int4, litert-lm 0.21.0 | 7,1 tok/s de escritura |
| Mac, CPU, int8, litert-lm 0.21.0 | 6,7 tok/s de escritura; lectura de prompt el doble de rapida que int4 |
| Mac, GPU, archivo GPU v0200 frente a int4 con 0.21.0 | lectura de prompt de 1.024 tokens 1,19 veces mas rapida y escritura 2,34 veces mas rapida |

## Requisitos de hardware
- Archivo GPU (`Olmo-3-7B-Think_int4_gpu_composite_v0200.litertlm`, 4,30 GB): requiere LiteRT-LM 0.20.0 o superior; verificado en Mac M4 Max y en PC Windows con GeForce RTX 5080 Laptop.
- Archivo int4 (4,31 GB): necesita unos 31,1 GB en el Mac; funciona en GPU de escritorio y en el Galaxy S26 de 12 GB solo con la variante c2048.
- Archivo int8 (7,43 GB): necesita unos 50,5 GB en el Mac; recomendado en CPU para mayor velocidad de lectura de prompt.
- Archivo int4 c2048 (4,31 GB): disenado para moviles con 12 GB de RAM, como el Galaxy S26, con cache limitada a 2.048 tokens.
- No cotiza GPU de datacenter (A100/H100) ni RTX 4090 con datos medidos; solo RTX 5080 Laptop.
- Opciones de despliegue: runtime LiteRT-LM (repositorio google-ai-edge/LiteRT-LM), con CLI soportada; no se mencionan vLLM, llama.cpp, Ollama ni TGI como formatos disponibles.
- Latencia y throughput: ver tabla de benchmarks de conversor; en Mac M4 Max GPU int4 se midieron 34,8 tok/s y en Galaxy S26 7,0 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato on-device | Datos destacados |
|---|---|---|---|---|---|
| Olmo-3-7B-Think (LiteRT-LM) | 7,298B denso | 4.096 (65.536 original) | Apache 2.0 | Si (.litertlm) | MATH 95,1; MMLU 77,8; HumanEval+ 89,9 |
| allenai/Olmo-3-7B-Think (original) | 7,298B denso | 65.536 | Apache 2.0 | No especificado en esta ficha | Mismos resultados del modelo base |
| Otros 7B de razonamiento | no disponible | no disponible | no disponible | no disponible | no disponible |

En la informacion proporcionada no se incluyen comparativas con otros modelos de 7B; la unica alternativa documentada es el propio modelo base de Ai2, que ofrece la ventana completa de 65.536 tokens frente a los 4.096 de los archivos LiteRT-LM.

## Limitaciones y advertencias
- El modelo piensa siempre; no existe forma de desactivar el canal think en la runtime. Un presupuesto de pensamiento positivo cierra la etiqueta think pero el razonamiento continua en el texto visible.
- Las respuestas de razonamiento son extensas: en GSM8K la media de respuesta fue de unos 1.600 tokens y un tercio de las respuestas del modelo bf16 agoto el presupuesto de 2.048 tokens de las pruebas, muy por debajo de los 32.768 recomendados por Ai2.
- La ventana de 4.096 tokens de los archivos LiteRT-LM (2.048 en la variante movil) debe cubrir sistema, prompt, pensamiento y respuesta, lo que deja poco margen con razonamiento largo.
- Problema conocido: con LiteRT-LM 0.21.0, el archivo int4 copia mal numeros largos de prompts de mas de unos 2.048 tokens; 0.19.x no fue probado.
- El archivo GPU no se ha probado con versiones anteriores a LiteRT-LM 0.20.0.
- La variante int4 c2048 actual no se ha probado en telefono; solo una version anterior se ejecuto el 2026-10-16.
- El modelo solo soporta ingles.
- Riesgo de alucinacion: modelo de 7B con conocimiento hasta diciembre de 2024; puede inventar datos o citas. No hay datos de sesgos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y conservacion de avisos.
- La cuantizacion int4 degrada la precision numerica en prompts largos y en copia de cifras.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/litert-community/Olmo-3-7B-Think
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Think
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Script de conversion: https://github.com/john-rocky/hf-to-litertlm
- Paper de Olmo 3: https://arxiv.org/abs/2512.13961
