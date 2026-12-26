# asm3515/distilbert-base-uncased-sst2-full

## Resumen

`asm3515/distilbert-base-uncased-sst2-full` es un modelo DistilBERT afinado completamente (full fine-tuning) para clasificacion binaria de sentimiento sobre frases de resenas de peliculas en ingles (SST-2). Lo publica el investigador Ajinkya Shekhar More (usuario `asm3515` de Hugging Face) como artefacto de su trabajo sobre robustez adversarial en metodos de ajuste eficiente de parametros, desarrollado en el marco de su tesis de master en Purdue University y publicado en IEEE SoutheastCon 2026.

El modelo parte de `distilbert/distilbert-base-uncased` (66,9 millones de parametros, transformer encoder de 6 capas derivado por destilacion de BERT-base) y se afina sobre el split de entrenamiento de SST-2 con 3 epocas, tasa de aprendizaje 5e-5, batch 16, optimizador Adam y semilla 42. Devuelve dos etiquetas: `LABEL_0` (negativo) y `LABEL_1` (positivo).

Su relevancia es fundamentalmente metodologica y de investigacion: sirve como linea base de comparacion frente a variantes LoRA del mismo backbone en pruebas de ataque adversarial, y como ejemplo reproducible de un clasificador de sentimiento ligero (0,3 GB de repositorio) desplegable en CPU o GPU de consumo. No es un modelo generativo ni un asistente conversacional; su ambito es estrictamente la clasificacion de sentimiento en frases cortas en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.955.010 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el autor trunca el texto a 512 tokens en la evaluacion) |
| Tipos de cuantizacion | No disponible; pesos en safetensors (posible conversion a ONNX, GGUF u otros formatos con herramientas estandar) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un `DistilBERT` de tipo encoder-only con cabeza de clasificacion de secuencia para dos clases. DistilBERT se obtiene por destilacion del conocimiento de BERT-base conservando el 97 % del rendimiento con aproximadamente el 40 % menos de parametros; en este caso el backbone tiene 66,9 millones de parametros y una ventana nominal de 512 tokens (dato no confirmado en la informacion proporcionada). La tarea resuelta es clasificacion de sentimiento sobre el dataset `stanfordnlp/sst2`, compuesto por frases individuales de resenas de peliculas en ingles.

El ajuste es completo (todos los pesos del backbone se actualizan, a diferencia de las variantes LoRA del mismo estudio). Hiperparametros declarados: 3 epocas, learning rate 5e-05, batch size 16, optimizador Adam, semilla 42. El registro de entrenamiento muestra tres puntos de evaluacion: tras la epoca 1, accuracy 0,8922 y F1 0,8941 con validation loss 0,3084; tras la epoca 2, accuracy 0,8933 y F1 0,9001 con validation loss 0,3646; tras la epoca 3, accuracy 0,9002 y F1 0,9024 con validation loss 0,3829. El autor advierte de que el checkpoint guardado puede corresponder a una epoca anterior a la ultima. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa; no aplican en un encoder de clasificacion.

## Capacidades

- Clasificacion binaria de sentimiento (positivo/negativo) sobre frases cortas en ingles, con salida `LABEL_0` y `LABEL_1`.
- Puntuacion por lotes mediante `pipeline("text-classification")` de la libreria `transformers`.
- Compatible con Text Embeddings Inference (etiqueta `text-embeddings-inference`) y con endpoints compatibles del Hub.
- Objeto de estudio de robustez adversarial: permite medir degradacion ante perturbaciones de redaccion.
- No dispone de generacion de texto, razonamiento multi-paso, codigo, matematicas, vision, audio, tool calling ni capacidades de agente.
- Soporte multilingue: no; solo ingles.

## Casos de uso

- Clasificacion de opiniones en un corpus de resenas de peliculas en ingles: el modelo asigna polaridad a cada frase en milisegundos, con 89,2 % de accuracy declarada sobre SST-2 validacion, lo que permite procesar lotes grandes en CPU.
- Etiquetado previo (pre-anotacion) de datasets de analisis de sentimiento: se usa como etiquetador automatico de bajo coste para generar candidatos que luego se revisan manualmente.
- Filtro rapido de comentarios negativos en foros o resenas de productos de dominios proximos al cine: al tratarse de resenas de peliculas, la transferencia a otros dominios debe validarse empíricamente antes de usarla en produccion.
- Linea base de investigacion en robustez adversarial: sirve para comparar el efecto de ataques de sustitucion de palabras o parafraseo frente a variantes LoRA del mismo backbone, en linea con el estudio del autor (27 victorias de full fine-tuning, 26 de LoRA y 1 empate en 54 comparaciones).
- Componente de un sistema de monitoreo de reputacion offline: se integra en un pipeline de procesamiento batch con `transformers` o Text Embeddings Inference para calcular la proporcion de sentimiento negativo por dia.
- Evaluacion comparativa de tecnicas de ajuste: se emplea como referencia de quality (F1 0,8922–0,9024) frente a otras estrategias de PEFT sobre DistilBERT en SST-2.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Dataset / split | Metrica | Valor | Verificado |
|---|---|---|---|
| SST-2 validation | Accuracy | 0,8922 | No |
| SST-2 validation | Macro F1 | 0,8922 | No |

La model card anade un resultado de evaluacion propia medida en diciembre de 2026 sobre las 872 frases del split de validacion, con el texto truncado a 512 tokens: accuracy 89,2 % y Macro F1 0,892.

Registro de entrenamiento (por epoca):

| Epoca | Training loss | Validation loss | Accuracy | F1 |
|---|---|---|---|---|
| 1 | 0,1293 | 0,3084 | 0,8922 | 0,8941 |
| 2 | 0,0939 | 0,3646 | 0,8933 | 0,9001 |
| 3 | 0,0981 | 0,3829 | 0,9002 | 0,9024 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,27 GB en fp32 (66,9 M de parametros x 4 bytes), unos 0,14 GB en fp16 o bf16 y menos de 0,1 GB en cuantizacion int8. Con activaciones y memoria de trabajo, cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer sirve (RTX 3060, RTX 4090, incluso GTX 1650); tambien funciona en CPU sin problemas para lotes moderados. En entornos de servidor no necesita A100 ni H100.
- Cabe en GPU de consumo: si, con enorme margen; el limite practico es el ancho de banda de memoria y el tamaño de lote, no la VRAM.
- Opciones de despliegue: `transformers` con `pipeline`, Text Embeddings Inference (etiqueta oficial del Hub), y servidores compatibles con endpoints del Hub; la conversion a ONNX o a GGUF para llama.cpp es posible con herramientas estandar, aunque el autor no la documenta.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamaño, se espera del orden de unos pocos milisegundos por frase en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 val (Accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `asm3515/distilbert-base-uncased-sst2-full` | 66,9 M | No disponible (512 en evaluacion) | 0,8922 (declarada, no verificada) | Apache 2.0 | Hub de Hugging Face |
| `distilbert/distilbert-base-uncased` (sin afinar) | 66,9 M | 512 | No disponible | Apache 2.0 | Hub de Hugging Face |
| `distilbert/distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hub de Hugging Face |
| Variante LoRA del mismo backbone (estudio del autor) | 66,9 M + adaptadores | No disponible | No disponible | Apache 2.0 (segun propietario) | Repositorio del autor |

La comparativa se limita a modelos de la misma familia; no hay datos de benchmarks de las alternativas en la informacion proporcionada, por lo que no se puede establecer un ranking cuantitativo fiable.

## Limitaciones y advertencias

- Vulnerabilidad adversarial: el propio autor advierte de que el modelo puede ser enganado con cambios pequenos de redaccion. No debe usarse en escenarios donde un atacante pueda manipular el texto sin capas adicionales de defensa.
- Dominio estrecho: entrenado solo con frases de resenas de peliculas en ingles; el rendimiento cae fuera de ese dominio (resenas de productos, redes sociales, otros generos). No esta validado para otros idiomas.
- Riesgo de alucinacion: no aplica en sentido generativo (el modelo no produce texto libre), pero si puede asignar etiquetas erroneas con alta confianza sobre entradas fuera de distribucion.
- Sesgos: el autor indica que el modelo se construyo para investigacion y no se ha auditado por sesgos. Puede heredar sesgos de SST-2 y de BERT-base uncased.
- Licencia: Apache 2.0 permite uso comercial; sin embargo, la model card limita explicitamente su uso previsto a un contexto de investigacion y advierte de la falta de verificacion de robustez y sesgo para produccion.
- Checkpoint ambiguo: el autor indica que el modelo guardado puede corresponder a una epoca anterior a la ultima, por lo que las metricas finales (epoca 3) podrian no coincidir exactamente con el artefacto publicado.
- Etiquetas: la salida usa `LABEL_0` y `LABEL_1` sin nombres descriptivos; en produccion conviene mapearlas explicitamente (`LABEL_0` = negativo, `LABEL_1` = positivo).
- Sin datos de seguridad, robustez a entradas largas ni comportamiento con lotes de distintos tamanos: advertencia de produccion plausible, aunque no documentada en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asm3515/distilbert-base-uncased-sst2-full
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SST-2: https://huggingface.co/datasets/stanfordnlp/sst2
- Articulo IEEE SoutheastCon 2026: https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis en Purdue University: https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados en GitHub: https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Web personal del autor: https://www.theasmtheory.com
- GitHub del autor: https://github.com/Asm3515
- LinkedIn del autor: https://linkedin.com/in/ajinkyasmore
