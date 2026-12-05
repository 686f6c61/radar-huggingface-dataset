# fdd27-gr3/bert-hate

## Resumen

bert-hate es un clasificador binario de discurso de odio en ingles, obtenido mediante un ajuste fino con LoRA sobre `bert-base-uncased`. Lo desarrolla el grupo 3 de FDD (UDC, curso 2026/2027) y esta publicado en Hugging Face bajo licencia Apache 2.0. El modelo resuelve una tarea acotada y bien definida: dada una frase o comentario en ingles, devuelve la etiqueta `0` (no es discurso de odio) o `1` (es discurso de odio), con truncamiento de la entrada a 256 tokens.

Arquitectonicamente es un transformer encoder BERT-base clasico, con 109.483.778 parametros totales (unos 109,5 millones), derivado de la variante uncased de Google. El ajuste se realizo con adaptadores LoRA de rango 8 sobre las proyecciones query y value, manteniendo el resto de los pesos congelados y entrenando por completo la cabeza de clasificacion. El repositorio contiene tanto el modelo fusionado (merged) en la raiz como el adaptador PEFT en el subdirectorio `adapter/`, lo que permite reutilizar el adaptador sobre el modelo base original.

Su relevancia es practica y limitada: sirve como componente de moderacion de contenido en ingles, especialmente en contextos de comentarios tipo Reddit, y como ejemplo reproducible de ajuste fino eficiente con LoRA sobre un encoder pequeno que cabe en cualquier GPU de consumo. No es un modelo generativo ni un asistente: es un clasificador de una sola etiqueta por entrada, con un rendimiento declarado de 0,899 de accuracy y 0,758 de F1 en la clase positiva sobre el split de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base), ajuste fino con LoRA (PEFT) |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens maximos del encoder BERT; la entrada se trunca a 256 tokens |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones; al ser un encoder de ~110 M de parametros, es viable en fp16, int8 y int4 con herramientas estandar) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado en la raiz y adaptador LoRA en `adapter/`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, con aproximadamente 110 millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA de rango r=8, alpha=16 y dropout 0,1, aplicado unicamente a las proyecciones query y value. La cabeza de clasificacion se entreno por completo, de modo que la salida final es una capa lineal de dos clases sobre el token `[CLS]`.

Los hiperparametros documentados por el autor son: learning rate 2e-4, scheduler lineal con un 6 % de warm-up, batch de 16, 6 epocas, weight decay 0,01 y semilla 42. El checkpoint seleccionado fue el de mejor F1 de la clase 1 sobre el split de validacion. El corpus de entrenamiento son comentarios de Reddit en ingles, aunque la model card no detalla el numero de ejemplos, la composicion del dataset ni si hubo tecnicas de aumento de datos o ponderacion de clases. No se menciona RLHF, DPO ni ninguna innovacion de decodificacion: es un clasificador discriminativo, no un modelo generativo.

## Capacidades

- Clasificacion binaria de texto en ingles: devuelve `0` (no hate speech) o `1` (hate speech) para una entrada de hasta 256 tokens.
- Deteccion de discurso de odio en comentarios de estilo Reddit, dominio sobre el que fue entrenado.
- Integracion directa con el pipeline `text-classification` de transformers.
- Compatible con text-embeddings-inference y con endpoints compatibles segun los tags del repositorio.
- Distribucion como adaptador PEFT reutilizable sobre `bert-base-uncased`, ademas del modelo fusionado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue practicamente nula: solo ingles, con degradacion severa fuera de ese idioma.

## Casos de uso

- Moderacion de comentarios en foros y comunidades tipo Reddit: el modelo clasifica cada comentario entrante en ingles y permite activar una revision humana o un filtro automatico cuando la etiqueta es `1`, con un coste computacional minimo al ser un encoder de ~110 M de parametros.
- Pre-filtrado en pipelines de moderacion a gran escala: al ser pequeno y rapido, puede procesar lotes de miles de comentarios por segundo en GPU y reducir el volumen que llega a clasificadores mas caros o a revisores humanos.
- Etiquetado asistido de datasets: util para anotar preliminarmente corpus de comentarios en ingles antes de una revision manual, aprovechando su F1 de 0,758 en la clase positiva como senal de partida.
- Investigacion academica y docencia: ejemplo reproducible de ajuste fino con LoRA sobre BERT, con hiperparametros y metricas documentados, adecuado para practicas de NLP y para estudiar el efecto del desbalanceo de clases.
- Analisis de toxicidad en redes sociales: permite medir la prevalencia de discurso de odio en un corpus historico de comentarios en ingles y generar series temporales o informes agregados.
- Filtro de seguridad en aplicaciones de comentarios propietarias: integrado como microservicio previo a la publicacion, bloquea o marca contenido en ingles con una latencia de milisegundos en GPU de consumo.
- Baseline en experimentos de clasificacion de toxicidad: sirve como referencia para comparar tecnicas de ajuste (full fine-tuning, otros rangos LoRA, modelos mayores) sobre el mismo corpus.

## Benchmarks y rendimiento

Metricas de validacion declaradas por el autor en la model card:

| Metrica | Valor |
|---|---|
| Accuracy | 0,899 |
| F1 (macro) | 0,847 |
| F1 clase 1 (hate speech) | 0,758 |
| Precision clase 1 | 0,767 |
| Recall clase 1 | 0,749 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros clasificadores de discurso de odio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32, 0,25 GB en fp16 y por debajo de 0,2 GB en int8; el repositorio completo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes se recomiendan A100, H100 o L4. En consumer, cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en CPU para volumenes moderados.
- Cabe en GPU de consumo sin problema, incluida la mayoria de portatiles con GPU dedicada.
- Opciones de despliegue: pipeline de transformers, vLLM no aplica de forma nativa a clasificacion encoder aunque puede servirse con TGI o text-embeddings-inference, y tambien es viable exportar a ONNX o usar llama.cpp no aplica (no es un modelo GGUF). Para CPU, ONNX Runtime o el propio pipeline de transformers son las opciones mas directas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia de milisegundos en GPU y throughput de miles de ejemplos por segundo en lotes, aunque son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-hate (este modelo) | 109,5 M | 256 tokens de entrada (512 del encoder) | Clasificacion binaria de hate speech en ingles | Apache 2.0 | Hugging Face, 0 descargas |
| bert-base-uncased | ~110 M | 512 tokens | Modelo base generico (MLM) | Apache 2.0 | Hugging Face, ampliamente usado |
| Otros clasificadores de toxicidad basados en BERT o RoBERTa | 110-125 M | 512 tokens | Clasificacion de toxicidad o hate speech | variable | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente con comentarios de Reddit en ingles; la tasa de falsos positivos es mucho mayor en texto no ingles, segun advierte el propio autor.
- Riesgo de alucinacion no aplica en sentido generativo, pero si hay riesgo de clasificaciones erroneas, especialmente en sarcasmo, ironia, lenguaje recuperado (reclaimed slurs) y contextos culturales.
- El truncamiento a 256 tokens puede perder contexto relevante en comentarios largos.
- El modelo solo devuelve una etiqueta binaria; no distingue tipos de odio, objetivos ni severidad.
- No se documenta la composicion del dataset de entrenamiento, lo que impide evaluar sesgos demograficos, de genero o de origen, y dificulta la auditoria.
- El desbalanceo de clases es probable (F1 de la clase positiva de 0,758 frente a accuracy de 0,899), lo que sugiere que la clase mayoritaria domina el rendimiento.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre decisiones automatizadas de moderacion recae en el integrador; se recomienda supervision humana.
- Modelo practicamente sin adopcion (0 descargas, 0 likes) y sin validacion externa; no debe usarse como unica senal en produccion sin evaluacion sobre datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fdd27-gr3/bert-hate
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio de PEFT: https://github.com/huggingface/peft
- Documentacion de transformers: https://huggingface.co/docs/transformers
