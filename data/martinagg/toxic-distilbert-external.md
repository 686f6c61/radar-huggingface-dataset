# Martinagg/toxic-distilbert-external

## Resumen

`Martinagg/toxic-distilbert-external` es un clasificador de toxicidad en ingles construido mediante fine-tuning de `distilbert-base-uncased` (66,9 millones de parametros). Lo desarrolla Martinagg en el marco del proyecto de fin de estudios *Trust in Automated Moderation of Toxic Comments* (ECE 4424 / CS 4824). El modelo resuelve una tarea de clasificacion binaria o probabilistica de toxicidad en texto y esta pensado como demostracion de investigacion, no como sistema autonomo de moderacion.

La propuesta concreta de esta variante es el uso de datos externos: parte de la misma configuracion que `Martinagg/toxic-distilbert-jigsaw` (etiquetas suaves, sin pesos de identidad, 2 epocas, learning rate 2e-5) y anade 50.818 frases de entrenamiento procedentes de DynaHate (Vidgen et al., 2021) y de la parte evaluada por humanos de ToxiGen (Hartvigsen et al., 2022). La validacion y el test siguen siendo Jigsaw y HateCheck.

El resultado es un compromiso medible: la precision media en HateCheck sube del 65 % al 80 %, mientras que el PR-AUC en el test de Jigsaw baja de 0,783 a 0,759. El autor advierte que DynaHate y HateCheck comparten autores, por lo que parte de la mejora puede deberse a similitud de estilo y no a una mejor generalizacion real. Es relevante ahora como ejemplo reproducible de como la composicion del dataset afecta a las metricas de un clasificador de toxicidad de tamano reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilacion de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de DistilBERT; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior a int8 mediante herramientas estandar) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La base es DistilBERT, un encoder transformer de 6 capas obtenido por destilacion de BERT-base, con 66,9 millones de parametros y una cabeza de clasificacion de secuencia para `text-classification`. No hay innovaciones arquitectonicas propias: el modelo reutiliza la configuracion estandar de DistilBERT y solo cambia la cabeza y el regimen de fine-tuning.

El entrenamiento replica el de `Martinagg/toxic-distilbert-jigsaw`: etiquetas suaves (soft labels), sin ponderacion por identidad, 2 epocas y learning rate 2e-5. La diferencia es la incorporacion de 50.818 frases adicionales de DynaHate y de la parte anotada por humanos de ToxiGen. La validacion y el test se mantienen sobre Jigsaw y HateCheck. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO (no aplicable en un clasificador de este tipo).

## Capacidades

- Clasificacion de texto en ingles para deteccion de toxicidad, con salida de probabilidad por clase.
- Entrenado sobre etiquetas suaves, lo que permite umbrales ajustables segun la tolerancia a falsos positivos.
- Evaluacion especifica en HateCheck, con cobertura de categorias de odio dirigido.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Filtro previo en pipelines de moderacion de comentarios: el modelo puntua cada mensaje y deriva los casos dudosos a revision humana, aprovechando su bajo coste computacional (67 M de parametros).
- Etiquetado a escala de grandes volumenes de texto: al ser un encoder pequeno, permite procesar lotes amplios en CPU o en una sola GPU consumer para construir datasets anotados.
- Investigacion sobre sesgo y robustez: sirve como linea base reproducible para estudiar el efecto de anadir datos externos (DynaHate, ToxiGen) sobre metricas de odio dirigido en HateCheck.
- Deteccion de discurso de odio dirigido a colectivos: la mejora en HateCheck (80 % de precision media) lo hace util para experimentos centrados en categorias de odio especificas.
- Componente de un sistema de confianza en moderacion automatica: encaja como clasificador de primera etapa dentro de arquitecturas con intervencion humana, que es el objeto del proyecto original.
- Analisis de toxicidad en foros y redes en ingles: con contexto de hasta 512 tokens puede clasificar hilos y comentarios largos, aunque con las limitaciones de un encoder pequeno.

## Benchmarks y rendimiento

| Metrica | Con datos externos | Sin datos externos |
|---|---|---|
| HateCheck, precision media por categoria | 80 % | 65 % |
| Jigsaw test, PR-AUC | 0,759 | 0,783 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar, que ademas no aplican a un clasificador.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,3 GB de pesos; en fp16 aproximadamente 0,15 GB, mas memoria de activaciones segun el tamano de lote.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU para volumenes moderados.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: `transformers` con PyTorch, `text-embeddings-inference` (segun los tags del repo), ONNX Runtime y cuantizacion a int8 para CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera un throughput alto en lote sobre GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Martinagg/toxic-distilbert-external | 66,9 M | 512 (heredado) | DistilBERT + Jigsaw/DynaHate/ToxiGen | MIT |
| Martinagg/toxic-distilbert-jigsaw | ~66,9 M | 512 (heredado) | DistilBERT + Jigsaw | no disponible |
| DistilBERT-base-uncased | 66,9 M | 512 | Encoder generico preentrenado | Apache 2.0 |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: no cubre otros idiomas.
- El autor advierte que parte de la mejora en HateCheck puede deberse a que DynaHate y HateCheck comparten autores y estilo, no a mejor generalizacion.
- La mejora en HateCheck viene acompanada de una caida en Jigsaw (PR-AUC 0,759 frente a 0,783), lo que indica un posible sobreajuste al estilo de los datos anadidos.
- Uso previsto exclusivamente como demostracion de investigacion; no debe emplearse como moderador autonomo en produccion.
- Riesgo de sesgos y de falsos positivos contra determinados colectivos, habitual en clasificadores de toxicidad entrenados con datos de foros.
- Riesgo de alucinacion no aplicable (no es generativo), pero si de clasificaciones erroneas con alta confianza.
- Licencia MIT: permite uso comercial, pero el autor no lo recomienda para moderacion autonoma.
- Repo con 0 descargas y 0 likes: sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Martinagg/toxic-distilbert-external
- Codigo y memoria del proyecto: https://github.com/martinagg7/ML-ToxicModeration
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Variante sin datos externos: https://huggingface.co/Martinagg/toxic-distilbert-jigsaw
