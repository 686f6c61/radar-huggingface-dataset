# BashCache/llada-instruct-wikitext-calib-40-snr-weighted

## Resumen

`BashCache/llada-instruct-wikitext-calib-40-snr-weighted` es una variante podada y ajustada con adaptador del modelo LLaDA-8B-Instruct de GSAI-ML, un modelo de difusion para generacion de texto. Lo publica el usuario BashCache en Hugging Face como un experimento de poda estructurada combinada con necesitado de dependencias entre filas y columnas.

El modelo conserva la arquitectura DLM (Diffusion Language Model) del original, con 5.579.841.536 parametros totales tras una poda estructural del 43 % guiada por puntuaciones K-FAC ponderadas por SNR (relacion senal-ruido), calibrada sobre WikiText-2. Tras la poda se aplico un adaptador LoRA entrenado sobre WikiText-2, C4 y Alpaca, publicado por separado en el repositorio de adaptadores del mismo autor.

Es relevante como referencia practica de compresion agresiva en modelos de difusion para texto: permite evaluar como se comporta un LLaDA-8B-Instruct reducido a ~5.6 B de parametros en tareas generales, y sirve como pieza intermedia en pipelines de evaluacion de tecnicas de poda. Al ser un modelo derivado y publicado recientemente, no cuenta con datos de benchmarks ni de licencia declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Language Model (DLM) de tipo transformer, heredada de GSAI-ML/LLaDA-8B-Instruct; requiere `custom_code` |
| Parametros totales | 5.579.841.536 |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (heredada del base LLaDA-8B-Instruct, no declarada por el autor) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repositorio: 11.2 GB) |

## Arquitectura y entrenamiento

El modelo base es LLaDA-8B-Instruct de GSAI-ML, un modelo de lenguaje de difusion que genera texto desenmascarando tokens de forma iterativa en lugar de la generacion autoregresiva clasica. Sobre esa base, el autor aplico una poda estructural de pesos con objetivo de dispersion del 43 %, guiada por puntuaciones K-FAC ponderadas por SNR y calibrada con WikiText-2. La poda elimina dependencias entre filas y columnas de forma conjunta, lo que reduce la dimension efectiva de las matrices sin romper la estructura computacional.

Tras la poda, se entreno un adaptador LoRA sobre la combinacion de WikiText-2, C4 y Alpaca para recuperar capacidad de modelado del lenguaje, datos generales de web y seguimiento de instrucciones. El adaptador se publica por separado en `BashCache/llada-instruct-wikitext-calib-40-snr-weighted-adapters`. No se documentan el numero de tokens de entrenamiento, la metodologia de RL/DPO ni los hiperparametros del proceso.

## Capacidades

- Generacion de texto mediante difusion de tokens (desenmascarado iterativo), no autoregresiva.
- Seguimiento de instrucciones heredado del base LLaDA-8B-Instruct, condicionado a la calidad del adaptador LoRA.
- Modelado de lenguaje general y datos web (WikiText-2 y C4 para el ajuste).
- Razonamiento y generacion de codigo: capacidad del base, sin garantia tras poda del 43 %.
- Capacidades multilingues: no verificadas ni documentadas para esta derivacion.
- Tool calling y uso en agentes: no documentado; no asumible por la naturaleza no autoregresiva del modelo sin trabajo adicional.

## Casos de uso

- Evaluacion de compresion de modelos de difusion: comparar la salida de esta derivacion frente a LLaDA-8B-Instruct sin podar y medir la perdida de calidad en WikiText-2, C4 y Alpaca para validar tecnicas de poda K-FAC.
- Investigacion en generacion no autoregresiva: usar el modelo como sujeto de pruebas para estudiar el efecto de la dispersion del 43 % en el numero de pasos de desenmascarado y en la coherencia de la secuencia.
- Base para ajuste posterior con LoRA: al tener ya un adaptador inicial de seguimiento de instrucciones, se puede continuar el ajuste sobre dominios especificos sin tocar los pesos podados.
- Pipeline de pruebas de infraestructura: con 5.6 B de parametros y formato safetensors, sirve para medir requisitos de memoria y latencia de carga en entornos de despliegue propios.
- Generacion de texto en entornos academicos con restricciones de VRAM: la reduccion de ~8 B a ~5.6 B permite inferencia en GPU con menos de 24 GB en precision reducida, siempre que la arquitectura DLM se ejecute con el codigo personalizado correspondiente.
- Estudio de adaptadores LoRA combinados con poda: comparar la recuperacion de capacidad inicial (adapter fine-tuned sobre WikiText-2, C4 y Alpaca) frente a un finetune completo del mismo modelo podado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en bfloat16/fp16: aproximadamente 11-12 GB para los 5.58 B de parametros mas activaciones y KV cache en dimensiones cortas.
- VRAM en cuantizacion int8: alrededor de 6-7 GB; en int4 (GGUF), en torno a 3.5-4 GB, aunque no se especifica soporte de cuantizacion para esta arquitectura DLM.
- GPU recomendadas: A100 40/80 GB y H100 para despliegues de produccion; RTX 4090 (24 GB) para uso en investigacion y pruebas; RTX 3090 (24 GB) viable en fp16.
- GPU de consumo: cabe en tarjetas con 12 GB o mas en fp16 si se gestiona la cache con cuidado; con 8 GB solo cubriendo cuantizacion adicional.
- Opciones de despliegue: no se documenta soporte de vLLM, TGI, llama.cpp ni Ollama para esta variante DLM; la ejecucion requiere el codigo personalizado de la arquitectura LLaDA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Longitud de contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BashCache/llada-instruct-wikitext-calib-40-snr-weighted | 5.579.841.536 | no disponible | no disponible | Hugging Face (repo publico) | Derivacion podada al 43 % de LLaDA-8B-Instruct con LoRA sobre WikiText-2/C4/Alpaca |
| GSAI-ML/LLaDA-8B-Instruct | no disponible en esta ficha | no disponible | no disponible | Hugging Face | Modelo base de difusion de 8 B; origen de la arquitectura y del adaptador inicial |
| LLaDA-8B-Base (GSAI-ML) | no disponible en esta ficha | no disponible | no disponible | Hugging Face | Version pre-instruct del mismo modelo, sin ajuste sobre Alpaca |
| Modelos de lenguaje de 8 B de tipo autoregresivo | ~8 B en la categoria | no disponible | variable segun familia | Hugging Face | Alternativas mas probadas en despliegue con vLLM y llama.cpp, pero no equivalentes por generacion difusiva |

## Limitaciones y advertencias

- La poda estructural del 43 % puede degradar de forma notable la calidad en tareas complejas (codigo, matematicas, razonamiento de varios pasos) respecto al base LLaDA-8B-Instruct.
- No hay datos publicados de benchmarks ni de evaluacion del adaptador sobre Alpaca, por lo que el impacto real de la poda es desconocido.
- Sesgos: no se documentan, pero el base LLaDA-8B-Instruct puede arrastrar sesgos de sus datos de entrenamiento y del ajuste Alpaca; la derivacion no corrige los sesgos del original.
- Riesgo de alucinacion: no medido en esta variante; el proceso de desenmascarado difusivo puede producir contenido incoherente si la poda afecto capas criticas.
- Restricciones de licencia: la licencia no esta declarada, lo que impide asumir uso comercial seguro. Debe consultarse la licencia del modelo base antes de produccion.
- Requiere ejecucion con `custom_code`; el apoyo de ecosistemas de inferencia estandar es limitado o inexistente.
- El modelo se publica recientemente (creado el 2026-12-26), con 0 descargas y 0 likes: no existe validacion comunitaria ni informes de fallos.
- El adaptador LoRA se distribuye en otro repositorio y no esta incluido por defecto, lo que complica la reproduccion exacta del ajuste.
- No se especifican idiomas cubiertos: no se recomienda su uso en produccion multilingue sin validacion.

## Enlaces

- Repositorio del modelo: https://huggingface.co/BashCache/llada-instruct-wikitext-calib-40-snr-weighted
- Adaptadores LoRA: https://huggingface.co/BashCache/llada-instruct-wikitext-calib-40-snr-weighted-adapters
- Modelo base: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
