# asm3515/gpt-neo-125m-agnews-lora

## Resumen

`asm3515/gpt-neo-125m-agnews-lora` es un adaptador LoRA de rango 8 publicado por Ajinkya Shekhar More (asm3515) sobre el modelo base `EleutherAI/gpt-neo-125m`. Su funcion es la clasificacion de noticias en cuatro categorias (World, Sports, Business y Sci/Tech) a partir de titulares y sumarios en ingles, tarea que corresponde al dataset AG News. El adaptador se distribuye como pesos PEFT en formato safetensors y se enlaza al modelo base como adapter, no como modelo autonomo.

El interes del artefacto es tanto practico como de investigacion: alcanza un 92,1 % de accuracy y un Macro F1 de 0,921 sobre el conjunto de test completo de AG News (7.600 ejemplos), un resultado competitivo para un modelo de 125 millones de parametros con fine-tuning parametro-eficiente. Ademas, sirve como caso de estudio de robustez adversarial, porque el autor lo emplea para medir si el fine-tuning con LoRA degrada la resistencia a ataques de texto (TextBugger y BAE). La licencia es MIT y el modelo esta etiquetado solo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo GPT-Neo del modelo base, adaptado con LoRA sobre `k_proj`, `o_proj`, `q_proj`, `v_proj` y cabeza de clasificacion de 4 clases |
| Parametros totales | 125 M en el modelo base; los parametros propios del adaptador no se detallan (rango 8) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible como dato oficial; la evaluacion trunco el texto a 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base es `EleutherAI/gpt-neo-125m` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un GPT-Neo de 125 millones de parametros, un transformer autorregresivo con atencion por bloques, reutilizado aqui como clasificador de secuencias mediante una cabeza de 4 etiquetas. Los modulos LoRA (rango 8, alpha 32, dropout 0,1) se insertan en las proyecciones `k_proj`, `o_proj`, `q_proj` y `v_proj`, lo que deja congelados los pesos originales y concentra el entrenamiento en una fraccion minima de parametros. Existe la opcion de fusionar el adaptador con `merge_and_unload()` para obtener un unico modelo independiente.

El entrenamiento se realizo sobre el dataset `fancyzhx/ag_news`, con titulares y sumarios etiquetados en cuatro categorias. La model card indica que la configuracion no se guardo junto con el modelo: en la tesis del autor se registran 3 epocas, tasa de aprendizaje 3e-5, batch de 32, optimizador AdamW y weight decay de 0,01 como ajustes compartidos, aunque cada ejecucion concreta puede variar. No se mencionan datos sobre volumen de tokens, composicion del dataset mas alla de AG News, ni sobre RLHF o DPO.

## Capacidades

- Clasificacion de texto en ingles en 4 categorias: `LABEL_0` (World), `LABEL_1` (Sports), `LABEL_2` (Business) y `LABEL_3` (Sci/Tech).
- Trabaja sobre pares de titular y sumario, truncando a 512 tokens en la evaluacion.
- Uso como modelo de secuencia con `AutoModelForSequenceClassification` y `PeftModel` de la libreria `peft`.
- No es un modelo generativo en su forma publicada: no incluye una cabeza de lenguaje ni soporte de tool calling o agentes.
- No se documentan capacidades multilingues: solo ingles.
- El adaptador esta orientado a investigacion sobre robustez adversarial de metodos PEFT, no a despliegue productivo.

## Casos de uso

- Investigacion sobre robustez de PEFT: base para reproducir los experimentos del autor sobre ataques adversariales (TextBugger y BAE) y comparar LoRA con fine-tuning completo.
- Clasificacion de titulares de noticias en prototipos academicos: asignar categoria tematica a un boletin o un feed en ingles con un modelo de 125 M y bajo coste.
- Enrutado previo de contenido en una canalizacion de ingestión: separar noticias de negocios, deportes o tecnologia antes de alimentar un pipeline de resumen o indexado.
- Etiquetado semiautomatico de conjuntos de datos: generar preetiquetas de categorias sobre corpus de titulares en ingles y revisar manualmente las de menor confianza.
- Benchmark de eficiencia de parametros: comparar accuracy y coste de entrenamiento con un adaptador LoRA de rango bajo frente a modelos clasicos como DistilBERT en AG News.
- Registro de linaje experimental: integrar el adaptador en pipelines de trazabilidad de artefactos de tesis, con `merge_and_unload()` para exportar una version fusionada.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model-index y en la model card (no verificados):

| Conjunto de test | Ejemplos | Accuracy | Macro F1 |
|---|---|---|---|
| AG News test | 7.600 | 0,9208 (92,1 %) | 0,9208 (0,921) |

La model card precisa que la medicion se realizo en diciembre de 2026 sobre esta subida concreta, con el conjunto completo y el texto truncado a 512 tokens.

Tasa de exito de ataques adversarios recogida en la tesis del autor (menor es mejor; no reevaluada sobre esta subida exacta):

| Ataque | Tasa de exito |
|---|---|
| TextBugger | 64,8 % |
| BAE | 18,9 % |

Hallazgo principal de la investigacion: en 54 comparaciones directas, el fine-tuning completo supero a LoRA en 27, LoRA en 26 y hubo un empate, lo que sugiere que LoRA no introduce una vulnerabilidad adversarial adicional sustancial.

## Requisitos de hardware

- VRAM para inferencia: con 125 M parametros en float32 rondan 0,5 GB de pesos; en float16/bfloat16 aproximadamente 0,25 GB, mas el adaptador LoRA (unos pocos MB). Con el contexto de 512 y batch pequeno, cabe en menos de 2 GB de VRAM.
- Cabe en cualquier GPU de consumo actual (RTX 3060, 4060, 4090) y en CPU para inferencia por lotes pequenos.
- GPU recomendadas en produccion: no se necesitan aceleradores especiales; una T4 o una L4 son suficientes. A100/H100 solo tendrian sentido en entrenamiento masivo.
- Opciones de despliegue: inferencia con `transformers` + `peft` (patron documentado en la model card); exportacion a ONNX o TorchScript mediante un modelo fusionado con `merge_and_unload()`. No se documentan soportes especificos en vLLM, llama.cpp u Ollama, al no estar publicado el modelo en formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy AG News | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-neo-125m-agnews-lora | 125 M (+ adaptador rango 8) | Hasta 512 tokens en evaluacion | 92,08 % | MIT | Hugging Face (`asm3515`) |
| Distribucion AG News de un modelo clasico tipo DistilBERT-base-uncased | ~66 M | 512 tokens | No disponible en la informacion proporcionada | Apache 2.0 (modelo base) | Referencia estandar; no se cita una version concreta aqui |

No se dispone de otras alternativas comparables con cifras documentadas en la informacion proporcionada; el resultado del adaptador puede contrastarse con la literatura del dataset AG News, pero no se aportan numeros adicionales. El aval de licencia MIT y el modelo base GPT-Neo completo hacen que la variante LoRA sea un caso facil de reproducir frente a un fine-tuning completo sobre 125 M de parametros.

## Limitaciones y advertencias

- Vulnerabilidad adversarial documentada: los ataques simples consiguen tasas de exito considerables (64,8 % con TextBugger, 18,9 % con BAE). No conviene exponerlo sin defensa adicional en escenarios con contenido manipulado.
- Solo ingles: entrenado con titulares y sumarios de AG News en ingles; se espera un rendimiento inferior en cualquier otro idioma o dominio.
- No se ha verificado el modelo para sesgos; el autor lo declara como artefacto de investigacion.
- La configuracion de entrenamiento no se guardo con el modelo; la reproducibilidad exacta depende de la tesis y del repositorio del autor, que documentan ajustes compartidos, no cada ejecucion.
- La precision declarada en la model-index tiene `verified: false` y no se ha reproducido de forma independiente.
- El adaptador no incluye una cabeza de generacion de texto; en la practica solo sirve como clasificador de 4 etiquetas.
- Requiere cargar el modelo base `EleutherAI/gpt-neo-125m` (125 M) para poder usar los pesos del adaptador; la carpeta del repositorio pesa 0,0 GB y no contiene el modelo base.
- La model card indica que las mediciones del repositorio se realizaron en diciembre de 2026 sobre una subida concreta; futuras actualizaciones podrian alterar los numeros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asm3515/gpt-neo-125m-agnews-lora
- Modelo base: https://huggingface.co/EleutherAI/gpt-neo-125m
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Paper IEEE SoutheastCon 2026: https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis doctoral (Purdue University, 2025): https://doi.org/10.25394/PGS.29661128.v1
- Repositorio de tablas de resultados: https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Web del autor: https://www.theasmtheory.com
- GitHub del autor: https://github.com/Asm3515
- LinkedIn del autor: https://linkedin.com/in/ajinkyasmore
