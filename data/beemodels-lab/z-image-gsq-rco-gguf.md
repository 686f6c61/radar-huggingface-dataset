# beemodels-lab/Z-Image-GSQ-RCO-GGUF

## Resumen

Z-Image-GSQ-RCO-GGUF es una cuantizacion experimental del modelo de difusion texto-a-imagen Z-Image, desarrollado originalmente por Tongyi-MAI (Alibaba). El modelo lo publica beemodels-lab, un laboratorio de investigacion centrado en tecnicas de cuantizacion de precision mixta, y su proposito no es ofrecer un generador de imagenes listo para produccion, sino documentar un experimento comparativo entre distintas estrategias de cuantizacion (GPTQ, GSQ y asignacion RCO) sobre un modelo de difusion.

El resultado principal que reporta el autor es negativo: la variante GSQ-3 empeora de forma sustancial la fidelidad respecto al modelo BF16 original (retencion CLIP del 88,53 % frente al 98,99 % de la variante GPTQ sin GSQ), por lo que la mejor configuracion medida es GPTQ con asignacion de precision mixta tipo proxy-DP y sin GSQ. El modelo se distribuye en formato GGUF con un BPW nominal de 4,5 (BPW real por capa lineal de 4,43478 y ponderado por parametros de 4,44089).

La relevancia de esta ficha es acotada: se trata de un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, repo de 0,0 GB y sin resultados de benchmarks estandar publicados. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | difusion texto-a-imagen (modelo base Tongyi-MAI/Z-Image); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | GGUF con precision mixta a BPW nominal 4,5; variantes GPTQ, GSQ-3 y GSQ-20 (esta ultima no medida); asignacion RCO |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion de precision mixta) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Z-Image de Tongyi-MAI, un modelo de difusion para generacion de imagenes a partir de texto. La model card no describe la arquitectura interna del modelo base (numero de bloques, tipo de atencion, VAE o text encoder asociado), por lo que esos datos deben consultarse en la ficha del modelo original.

El trabajo de beemodels-lab se centra en la capa de cuantizacion, no en el entrenamiento. Se comparan tres configuraciones sobre el mismo modelo base: GPTQ con asignacion RCO sin GSQ, GSQ-3 combinado con GPTQ y RCO, y GSQ-20 con GPTQ y RCO (esta ultima declarada pero no medida). La evaluacion se realizo con 4 prompts, 8 pasos de muestreo y resolucion de 384x384, midiendo retencion CLIP y LPIPS frente al modelo BF16. No se documentan datos de entrenamiento, numero de tokens ni procesos de RLHF o DPO, ya que no aplican a un artefacto de cuantizacion.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales, heredada del modelo base Z-Image.
- Cuantizacion de precision mixta con asignacion por capa (RCO) orientada a reducir el coste de memoria manteniendo la fidelidad visual.
- Distribucion en formato GGUF, pensada para su carga en runtimes compatibles con este formato.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio o vision de entrada.
- No se declaran capacidades multilingues especificas; el pipeline es texto-a-imagen y los prompts de evaluacion no se detallan.
- El artefacto incluye material comparativo (tabla de retencion CLIP y LPIPS) que lo hace util como referencia metodologica para investigacion en cuantizacion.

## Casos de uso

- Investigacion en cuantizacion de modelos de difusion: sirve como punto de partida reproducible para comparar GPTQ, GSQ y asignacion RCO sobre un mismo modelo base, con metricas CLIP y LPIPS ya reportadas.
- Analisis de degradacion por precision: permite estudiar como afecta el BPW efectivo (4,43-4,44 por capa lineal) a la fidelidad visual en un pipeline de difusion concreto.
- Docencia y divulgacion tecnica: util para explicar por que una tecnica de cuantizacion aparentemente sofisticada (GSQ-3) puede empeorar el resultado frente a una alternativa mas simple (GPTQ sin GSQ).
- Prototipado de pipelines de generacion de imagenes en entornos con memoria limitada, usando la variante GPTQ sin GSQ como la de mejor relacion fidelidad/compresion segun los datos del autor.
- Evaluacion de runtimes GGUF para difusion: permite probar la compatibilidad y el rendimiento de motores de inferencia que aceptan pesos GGUF en modelos texto-a-imagen.
- Reproduccion de experimentos: los prompts, pasos (8), resolucion (384x384) y metricas estan documentados, lo que facilita replicar el estudio con otras configuraciones de BPW o de asignacion.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la comparativa interna de cuantizacion del autor, no benchmarks estandar de generacion de imagenes:

| Variante | Retencion CLIP vs BF16 | Delta CLIP vs BF16 | LPIPS vs BF16 |
|---|---:|---:|---:|
| BF16 original | 100,00 % | 0,000000 | 0,0000 |
| GPTQ + asignacion RCO, sin GSQ | 98,99 % | -0,002444 | 0,4337 |
| GSQ-3 + GPTQ + asignacion RCO | 88,53 % | -0,027828 | 0,6301 |
| GSQ-20 + GPTQ + asignacion RCO | no medido | no medido | no medido |

Condiciones declaradas: Z-Image base, BPW nominal 4,5, 4 prompts, 8 pasos, 384x384, metricas CLIP y LPIPS. BPW real por capa lineal 4,43478; BPW ponderado por parametros 4,44089. No se han publicado resultados de benchmarks estandar (FID, MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con BPW nominal 4,5, el peso en memoria de los pesos cuantizados seria aproximadamente 4,5 bits por parametro, pero el numero total de parametros del modelo base no se indica en la informacion proporcionada, por lo que no puede calcularse una cifra fiable.
- GPU recomendadas: no disponibles. Al tratarse de un modelo de difusion en formato GGUF, el requisito dependera del motor de inferencia y del modelo base completo (incluido VAE y text encoder, si los hubiera).
- Compatibilidad con GPU de consumo: no confirmada. Depende del tamano total del modelo base y del runtime empleado.
- Opciones de despliegue: el formato GGUF sugiere compatibilidad con runtimes que soporten este contenedor; no se especifican motores concretos (llama.cpp, Ollama, vLLM, TGI) en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-GSQ-RCO-GGUF (este) | no disponible | no aplica | Retencion CLIP 88,53-98,99 % vs BF16 segun variante | Apache 2.0 | Hugging Face, 0 descargas |
| Tongyi-MAI/Z-Image (base) | no disponible | no aplica | Referencia BF16 (100 % CLIP) | no disponible en esta ficha | Hugging Face |
| Otras cuantizaciones GGUF de Z-Image | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria (otras cuantizaciones del mismo modelo base u otros modelos de difusion texto-a-imagen) en parametros, contexto o rendimiento estandar.

## Limitaciones y advertencias

- El propio autor concluye que GSQ-3 no mejora CLIP ni LPIPS; la mejor variante medida es GPTQ con asignacion de precision mixta sin GSQ. No debe interpretarse este repo como una mejora sobre el modelo base.
- GSQ-20 y la version completa de RCO del paper no fueron evaluadas, por lo que las conclusiones son parciales y no cubren todas las configuraciones propuestas.
- La evaluacion se hizo con solo 4 prompts, 8 pasos y 384x384, una muestra muy reducida que limita la significacion estadistica de las metricas CLIP y LPIPS.
- No hay datos de sesgos, alucinacion visual ni limitaciones de idioma; al ser un modelo de difusion, los riesgos tipicos son de contenido generado inapropiado o estereotipado, no verificables con la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion de un modelo base de terceros conviene verificar la licencia y condiciones del checkpoint original Tongyi-MAI/Z-Image antes de desplegarlo.
- Repo de 0,0 GB y sin descargas: no hay evidencia de validacion por parte de la comunidad ni de que los pesos esten efectivamente subidos y sean utilizables.
- Artefacto de investigacion: no apto como base para produccion sin una evaluacion propia a mayor resolucion y con un conjunto de prompts representativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beemodels-lab/Z-Image-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image
