# KhalilSid2000/darija-opus-mt-v2

## Resumen

`darija-opus-mt-v2` es un modelo de traduccion automatica neuronal basado en la arquitectura Marian, obtenido mediante ajuste fino (fine-tuning) del modelo `Helsinki-NLP/opus-mt-ar-en`. Lo publica el usuario KhalilSid2000 en Hugging Face y esta orientado a la traduccion de darija (arabe marroqui) hacia ingles, partiendo de un modelo preentrenado para traduccion arabe-ingles.

El modelo cuenta con 76.372.338 parametros y se distribuye en formato `safetensors` bajo la libreria `transformers`, con una licencia Apache 2.0 que permite uso comercial. Su relevancia radica en que la darija es una variedad dialectal con escasos recursos y poca cobertura en los sistemas de traduccion genericos, por lo que un ajuste fino especifico sobre una base Marian puede mejorar la calidad en ese par linguistico concreto.

La model card es auto-generada por el Trainer de Hugging Face y contiene informacion incompleta: no se documenta el dataset de entrenamiento, los idiomas soportados ni los usos previstos. Los unicos datos de rendimiento disponibles son las metricas de evaluacion declaradas por el autor (BLEU 30,8442 y chrF 48,7994 en el conjunto de evaluacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder para traduccion, text2text-generation) |
| Parametros totales | 76.372.338 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en metadatos; por el modelo base y el nombre, se orienta a darija (arabe marroqui) hacia ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica neuronal, heredada de `Helsinki-NLP/opus-mt-ar-en`. El ajuste fino se realizo con el Trainer de Hugging Face sobre un dataset no identificado en la model card ("on the None dataset"), lo que impide conocer la composicion, el tamano ni la procedencia de los datos de entrenamiento.

Los hiperparametros documentados son: learning rate de 5e-05, `train_batch_size` de 32, `eval_batch_size` de 64, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 609 pasos de warmup, 10 epocas y precision mixta nativa (AMP). El entrenamiento alcanzo 12.190 pasos. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. Las versiones de framework empleadas fueron Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3.

## Capacidades

- Traduccion automatica de texto (pipeline `text2text-generation`) en el par darija-ingles, segun la orientacion del modelo base y el nombre del repositorio.
- Generacion de texto condicionada a una secuencia de entrada, propia de los modelos encoder-decoder de traduccion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del par de traduccion inferido.
- No se documenta modo de razonamiento (etiquetas think), vision ni audio.

## Casos de uso

- Traduccion de contenido en darija a ingles para publicacion o analisis: el modelo puede traducir textos escritos en arabe marroqui (redes sociales, comentarios, mensajes) a ingles, aprovechando el ajuste fino sobre la base Marian para capturar expresiones dialectales que un modelo arabe-ingles generico no cubre bien.
- Localizacion de interfaces y documentacion: permite convertir cadenas de texto en darija a ingles como paso intermedio antes de traducir a otros idiomas, con un coste computacional bajo al tratarse de un modelo de 76 millones de parametros.
- Analisis de opinion y moderacion de contenido: se puede integrar en pipelines que primero traducen texto en darija a ingles y despues aplican clasificadores o modelos de sentimiento entrenados en ingles.
- Procesamiento de corpus para investigacion linguistica: util para construir datasets paralelos darija-ingles o para normalizar texto dialectal en estudios de dialectologia arabe.
- Atencion al cliente en mercados marroquies: traduccion de consultas de usuarios en darija a ingles para que un sistema de soporte basado en ingles pueda procesarlas, dado el bajo requisito de hardware del modelo.
- Traduccion por lotes en entornos con recursos limitados: al ser un modelo pequeno (76M parametros), puede ejecutarse en CPU o en GPU consumer para tareas de traduccion masiva sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluacion (model-index sin entradas adicionales):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 1,8779 |
| chrF | 48,7994 |
| BLEU | 30,8442 |

Evolucion por epoca segun la model card:

| Epoca | Step | Validation Loss | chrF | BLEU |
|---|---|---|---|---|
| 1 | 1219 | 2,0437 | 39,8522 | 23,3039 |
| 2 | 2438 | 1,8371 | 44,6954 | 26,7482 |
| 3 | 3657 | 1,7799 | 46,1735 | 28,6543 |
| 4 | 4876 | 1,7760 | 47,2213 | 29,0785 |
| 5 | 6095 | 1,7823 | 47,4568 | 29,3850 |
| 6 | 7314 | 1,8010 | 48,1674 | 30,2818 |
| 7 | 8533 | 1,8339 | 48,3202 | 29,5071 |
| 8 | 9752 | 1,8526 | 48,1630 | 30,4099 |
| 9 | 10971 | 1,8722 | 48,4673 | 30,4005 |
| 10 | 12190 | 1,8779 | 48,7994 | 30,8442 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 76,37 millones de parametros, en precision completa (fp32) el modelo ocupa aproximadamente 305 MB de pesos, y en fp16 alrededor de 153 MB, a lo que se suma la memoria de activaciones y del tokenizador.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente, y el modelo puede ejecutarse en CPU.
- Cabe en GPU consumer: si, dado su reducido numero de parametros.
- Opciones de despliegue: `transformers` (libreria declarada), y en principio compatible con servidores de inferencia que soporten modelos Marian, aunque no se documentan integraciones especificas como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darija-opus-mt-v2 | 76.372.338 | no disponible | BLEU 30,8442 y chrF 48,7994 (evaluacion propia) | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ar-en (modelo base) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Alternativas de traduccion darija-ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card es auto-generada y esta incompleta: no documenta el dataset de entrenamiento, los idiomas oficiales ni los usos previstos, lo que dificulta evaluar su generalizacion.
- Riesgo de alucinacion y de traducciones incorrectas en expresiones dialectales poco representadas en los datos de entrenamiento.
- No se especifica la longitud maxima de contexto, por lo que no se garantiza el comportamiento con entradas largas.
- El modelo se orienta a un par linguistico muy concreto (darija-ingles segun el nombre y el modelo base); no hay evidencia de soporte para otros idiomas o direcciones de traduccion.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de `Helsinki-NLP/opus-mt-ar-en` conviene verificar las condiciones de la licencia del modelo base.
- El numero de descargas (4) y de likes (0) indica que el modelo es reciente y poco validado por la comunidad; no se recomienda su uso en produccion sin una evaluacion propia sobre el dominio objetivo.
- Los resultados de BLEU y chrF proceden del conjunto de evaluacion declarado por el autor, sin informacion sobre su composicion ni sobre la independencia del conjunto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KhalilSid2000/darija-opus-mt-v2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ar-en
