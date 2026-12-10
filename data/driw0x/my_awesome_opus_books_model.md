# Driw0x/my_awesome_opus_books_model

## Resumen

`Driw0x/my_awesome_opus_books_model` es un ajuste fino de `google-t5/t5-small` para traduccion automatica ingles-frances, desarrollado por el usuario Driw0x como ejercicio practico del curso de LLM de Hugging Face. Se trata, por tanto, de un modelo educativo y no de un sistema de traduccion orientado a produccion: su proposito es demostrar el flujo completo de entrenamiento de un modelo seq2seq con `Seq2SeqTrainer` sobre un dataset paralelo real.

El modelo parte de la arquitectura T5 encoder-decoder en su variante pequena, con 60.506.624 parametros totales, y se ha entrenado sobre la configuracion `en-fr` del dataset `Helsinki-NLP/opus_books`, de dominio literario. La ventana de contexto efectiva durante el entrenamiento esta limitada a 128 tokens, tanto en origen como en destino.

Su relevancia es principalmente didactica: ilustra el uso de prompts de tarea de T5 ("translate English to French: ..."), el preprocesado con `DataCollatorForSeq2Seq` y la evaluacion con SacreBLEU. El BLEU final reportado (6,0284) es bajo, lo que confirma que no debe emplearse como traductor de referencia. La licencia Apache 2.0 y el formato safetensors facilitan su reutilizacion con fines de experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5) |
| Parametros totales | 60.506.624 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de tokenizacion usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas) |
| Idiomas soportados | ingles (origen) y frances (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un T5 estandar en configuracion small: un encoder y un decoder Transformer con atencion completa, entrenado originalmente por Google con el objetivo span corruption y reutilizado aqui mediante ajuste fino supervisado. La tarea se formula como generacion texto-a-texto con un prefijo explicito de tarea ("translate English to French: "), siguiendo la convencion de T5. La tokenizacion se trunca a 128 tokens y el padding es dinamico por lote mediante `DataCollatorForSeq2Seq`.

El ajuste fino se realizo con `Seq2SeqTrainer` durante 2 epocas, con learning rate 2e-5, batch de 16 en entrenamiento y evaluacion, weight decay 0.01, semilla 42, scheduler lineal, optimizador AdamW (variante fused) y precision mixta FP16 con AMP nativo. El dataset `Helsinki-NLP/opus_books` en su configuracion `en-fr` se dividio en un 80/20 de entrenamiento y evaluacion a partir del split original de train; el propio autor advierte que ese split de evaluacion se uso durante el desarrollo y no constituye un benchmark final limpio. No se menciona RLHF, DPO ni ninguna innovacion arquitectonica adicional; se trata de un ajuste fino supervisado convencional.

## Capacidades

- Traduccion de texto de ingles a frances en el dominio literario, mediante generacion seq2seq condicionada por el prefijo de tarea.
- Generacion de texto texto-a-texto en general, heredada de la base T5, aunque el ajuste la especializa en traduccion.
- Decodificacion por muestreo configurable (`do_sample`, `top_k`, `top_p`, `max_new_tokens`), tal como aparece en el ejemplo de uso de la model card.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada a la direccion en-fr; no hay evidencia de otras direcciones.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Docencia y reproduccion de flujos de ajuste fino: sirve para demostrar paso a paso como se entrena un modelo de traduccion con `Seq2SeqTrainer`, como se formula el prompt de tarea y como se evalua con SacreBLEU en un notebook reproducible.
- Prototipado rapido de pipelines de traduccion: al ser un modelo pequeno (60,5 M de parametros) se puede cargar y ejecutar en CPU para validar la integracion de `transformers` en un servicio antes de sustituirlo por un modelo mayor.
- Pruebas de infraestructura de inferencia: util para verificar el despliegue de un modelo seq2seq con la API de `generate` en entornos de CI o de pruebas de integracion, dado su bajo coste computacional.
- Experimentos academicos sobre dominio literario: permite estudiar como se comporta un T5 small ajustado sobre OPUS Books y comparar el efecto de cambios en hiperparametros o en el tamano del dataset.
- Generacion de borradores de traduccion para revisión humana en textos literarios de baja criticidad, siempre con supervision posterior dado el BLEU modesto.
- Base para ajustes posteriores: al estar bajo Apache 2.0 y en safetensors, puede reutilizarse como punto de partida para un fine-tuning adicional en otra direccion de idioma o en otro dominio.

## Benchmarks y rendimiento

Los unicos datos publicados son los del entrenamiento, medidos con SacreBLEU sobre el split de evaluacion derivado del propio dataset (no es un benchmark independiente).

| Epoca | Training loss | Validation loss | BLEU | Longitud generada media |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 1,7705 | 1,5670 | 5,9461 | 17,5581 |
| 2 | 1,7483 | 1,5517 | 6,0284 | 17,5540 |

Resultado final reportado: validation loss 1,5517, SacreBLEU 6,0284, longitud media generada 17,554. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 250 MB para los pesos (60,5 M de parametros), mas overhead de activaciones y del runtime; en FP16 se reduce aproximadamente a la mitad.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para lotes pequenos.
- GPU recomendadas para produccion: no aplica; cualquier GPU moderna es sobredimensionada para este modelo. En caso de despliegue, una T4 o una L4 son mas que suficientes.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` (metodo oficial en la model card), y en principio tambien vLLM, TGI o llama.cpp si se convierte a los formatos soportados, aunque el autor no documenta ninguna de estas vias.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia de milisegundos por frase en GPU y de decenas a cientos de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU en-fr | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Driw0x/my_awesome_opus_books_model | 60,5 M | 128 | 6,0284 (split propio) | Apache 2.0 | Hugging Face |
| google-t5/t5-small (sin ajustar) | 60,5 M | 512 | no disponible | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-fr | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparacion con `Helsinki-NLP/opus-mt-en-fr` es pertinente por dominio (ambos usan OPUS), pero no se dispone de cifras de BLEU comparables en la informacion proporcionada. El dato de contexto de 512 tokens para `t5-small` corresponde a la configuracion original del modelo base; este ajuste se entreno con truncacion a 128.

## Limitaciones y advertencias

- El modelo se basa en `t5-small`, un checkpoint relativamente pequeno; el BLEU reportado (6,0284) es modesto y el autor indica explicitamente que no debe tratarse como un sistema de traduccion de produccion.
- El dataset OPUS Books es de dominio literario; es probable que no generalice bien a texto conversacional, tecnico, legal o especializado.
- El split de evaluacion se genero a partir del split de train original y se uso durante el desarrollo, por lo que las metricas no constituyen un benchmark final limpio.
- La generacion por muestreo (`do_sample=True`) produce salidas distintas entre ejecuciones, lo que complica la reproducibilidad exacta.
- Puede heredar sesgos y errores tanto del modelo base como del corpus de entrenamiento.
- La ventana de contexto de 128 tokens limita la traduccion a fragmentos cortos; textos mas largos requieren segmentacion previa.
- No ha sido validado para uso en produccion ni para traduccion de alto riesgo; el propio autor lo desaconseja.
- La licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace inviable ese escenario sin un ajuste adicional sustancial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Driw0x/my_awesome_opus_books_model
- Modelo base: https://huggingface.co/google-t5/t5-small
- Dataset de entrenamiento: https://huggingface.co/datasets/Helsinki-NLP/opus_books
- Repositorio con el cuaderno de entrenamiento: `Driw0x/hf-ai-courses`, ruta `llm-course/1-transformer-models/notebooks/translation.ipynb` (no se dispone de URL directa en la informacion proporcionada)
- Curso de referencia: Hugging Face LLM Course (no se dispone de URL directa en la informacion proporcionada)
