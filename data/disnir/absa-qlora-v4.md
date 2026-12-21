# DisniR/absa-qlora-v4

## Resumen

absa-qlora-v4 es un adaptador LoRA entrenado con QLoRA sobre el modelo base unsloth/Llama-3.2-3B-Instruct, desarrollado por DisniR como parte de un proyecto de fin de estudios (CS5998) titulado "Cross-Domain Aspect-Based Review Analysis with a Fine-Tuned Open-Source LLM". Su funcion es extraer pares aspecto-sentimiento de resenas, devolviendo una lista en JSON con los campos `aspect`, `sentiment` (positive, negative o neutral) y `reason` copiados del texto original.

El adaptador se entrena sobre el conjunto SemEval-2014 Task 4 (dominios de portatiles y restaurantes) con 2.703 frases de entrenamiento, 662 de validacion y 1.025 de test. En el test de origen alcanza un F1 de pares de 0,751 (IC 95 %: 0,725 a 0,773), mientras que en un test cruzado de resenas de ropa (300 resenas etiquetadas) cae a 0,394 a nivel de categoria y 0,355 a nivel de span, una caida relativa del 52,8 %.

Es relevante como ejemplo reproducible de analisis de sentimiento basado en aspectos (ABSA) con un LLM de 3B cuantizado en 4 bits, entrenable en una unica Tesla T4 de Google Colab. El repositorio ocupa 0,1 GB y la licencia heredada es Llama 3.2 Community License, con uso previsto exclusivamente de investigacion y educativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | No disponible (adaptador LoRA con r=16, alpha=32; el modelo base tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (bitsandbytes) para el modelo base |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre unsloth/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. El entrenamiento emplea QLoRA: el modelo base se carga en 4 bits NF4 con doble cuantizacion mediante bitsandbytes y se insertan adaptadores LoRA con rango 16, alpha 32, dropout 0,05 y modulos objetivo `q_proj`, `k_proj`, `v_proj` y `o_proj`. El esquema es de 3 epocas (507 pasos), batch 4 con acumulacion de gradientes 4 (efectivo 16), tasa de aprendizaje 2e-4 con decaimiento coseno y 50 pasos de warm-up. La longitud maxima de secuencia es de 512 tokens y la perdida se calcula solo sobre la completion. La semilla es 42 y el hardware de entrenamiento fue una Tesla T4 en Google Colab.

Los datos provienen de SemEval-2014 Task 4 (dominios de portatiles y restaurantes, via ASTE-Data-V2), depurados, con 2.703 frases de entrenamiento, 662 de desarrollo y 1.025 de test, incluyendo frases sin ningun aspecto. Las perdidas de validacion tras las epocas 1, 2 y 3 fueron 0,1148, 0,1180 y 0,1066, conservandose la ultima. El prompt de inferencia debe ser `build_prompt(review, few_shot=False)` (prompt v1, zero-shot) de `src/schema.py`, con decodificacion greedy, ya que el adaptador se entreno con ese formato exacto.

## Capacidades

- Extraccion de pares aspecto-sentimiento de resenas en ingles, devolviendo JSON con `aspect`, `sentiment` (positive, negative o neutral) y `reason`.
- Generacion de texto conversacional heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento y generacion de codigo basicos, limitados por el tamano de 3B y por el ajuste especifico a ABSA.
- Soporte de tool calling y function calling heredado del modelo base (no verificado tras el ajuste).
- Capacidades multilingues limitadas al ingles declarado.
- Sin modo de razonamiento explicito ni capacidades de vision o audio.

## Casos de uso

- Analisis de resenas de productos en produccion: el adaptador extrae aspectos y polaridad de resenas de portatiles y restaurantes con un F1 de pares de 0,751 en el dominio de origen, adecuado para paneles de opinion en esos sectores.
- Investigacion academica en ABSA: sirve como linea base reproducible con un LLM de 3B cuantizado, entrenable en una T4, para comparar con modelos discriminativos o de mayor tamano.
- Prototipado en entornos con recursos limitados: el adaptador pesa 0,1 GB y se carga sobre el modelo base en 4 bits, lo que permite desplegarlo en GPUs de consumo.
- Evaluacion de transferencia entre dominios: util para medir la caida de rendimiento al aplicar el modelo a dominios no vistos, como demuestra el experimento con resenas de ropa (F1 de 0,394 a nivel de categoria).
- Extraccion estructurada en pipelines de datos: la salida JSON con campos fijos facilita la integracion en procesos de agregacion de opiniones por aspecto.
- Docencia y formacion en QLoRA: el proyecto documenta hiperparametros, esquema de entrenamiento y evaluacion, lo que lo convierte en material didactico para aprender ajuste fino eficiente de LLMs.

## Benchmarks y rendimiento

| Configuracion | Pair F1 (coincidencia exacta) |
|---|---|
| Test de origen, 1.025 frases (nivel de span) | 0,751 (IC 95 %: 0,725 a 0,773) |
| Resenas de ropa de Amazon, 300 resenas etiquetadas (nivel de categoria) | 0,394 (IC 95 %: 0,362 a 0,426) |
| Resenas de ropa, mismo criterio de span que el test de origen | 0,355 (caida relativa del 52,8 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits NF4 con bitsandbytes ocupa aproximadamente 2 a 3 GB, mas el adaptador LoRA (0,1 GB) y el overhead de activaciones; cabe en GPUs con 6 a 8 GB de VRAM.
- GPU recomendadas: Tesla T4 (usada en el entrenamiento), RTX 3060, RTX 4060, RTX 4090; para mayor throughput, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM usando cuantizacion 4-bit.
- Opciones de despliegue: transformers con peft y bitsandbytes (metodo documentado en la model card); no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DisniR/absa-qlora-v4 | Adaptador LoRA sobre 3B | 512 tokens | ABSA (extraccion de pares) | llama3.2 | Hugging Face |
| unsloth/Llama-3.2-3B-Instruct | 3B | No disponible en la informacion | Generacion de texto general | llama3.2 | Hugging Face |
| Modelos ABSA supervisados clasicos (p. ej. BERT) | No disponible | No disponible | ABSA | No disponible | No disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrenado solo con resenas de portatiles y restaurantes; la calidad cae en otros dominios, principalmente por baja exhaustividad (recall bajo) en la deteccion de aspectos, no por polaridad incorrecta.
- Copia los aspectos del texto, por lo que no maneja aspectos implicitos ni sarcasmo.
- Aproximadamente el 0,2 % de las frases de ropa produjeron salida que no era JSON valido tras un reintento.
- El test cruzado de ropa se anoto con una sola persona, lo que limita la fiabilidad de esa evaluacion.
- Modelo base de 3B, elegido por restricciones de GPU, con capacidad general inferior a modelos mayores.
- Uso previsto exclusivamente de investigacion y educativo; los datos de entrenamiento (SemEval-2014) son para uso no comercial.
- La licencia Llama 3.2 Community License impone restricciones para uso comercial que deben revisarse antes de cualquier despliegue productivo.
- Requiere usar exactamente el prompt de entrenamiento y decodificacion greedy; otros formatos pueden degradar la salida.

## Enlaces

- Hugging Face: https://huggingface.co/DisniR/absa-qlora-v4
- Repositorio GitHub del proyecto: https://github.com/DisniRathnayake/RMDSRathnayake_268486N_capstoneproject/tree/main/capstone-absa-colab-v4
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
