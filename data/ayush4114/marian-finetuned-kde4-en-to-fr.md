# Ayush4114/marian-finetuned-kde4-en-to-fr

## Resumen

marian-finetuned-kde4-en-to-fr es un modelo de traduccion automatica ingles-frances obtenido mediante fine-tuning del modelo Helsinki-NLP/opus-mt-en-fr sobre el conjunto de datos kde4. Lo publica el usuario Ayush4114 en Hugging Face y sigue el flujo de trabajo estandar de la libreria transformers con la clase MarianMT, un transformer encoder-decoder disenado especificamente para traduccion neuronal.

El modelo parte de la arquitectura Marian (variante eficiente de la familia transformer para translation) con 74.669.178 parametros totales, lo que lo situa en el rango de modelos compactos aptos para inferencia en CPU y GPU de consumo. El fine-tuning se realizo durante 3 epocas con un learning rate de 2e-05, batch de entrenamiento de 32 y precision mixta nativa AMP, y el autor declara una perdida de evaluacion de 0,8553 y un BLEU de 52,9783 sobre el conjunto de evaluacion.

Su relevancia es acotada: se trata de un ajuste fino de proposito general sobre un dataset especifico (kde4), con documentacion minima y sin datos publicados sobre composicion del corpus, cobertura linguistica o evaluaciones independientes. Resulta util como punto de partida reproducible para tareas de traduccion EN-FR en dominios proximos al corpus de entrenamiento, pero no debe considerarse un modelo de produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder para traduccion) |
| Parametros totales | 74.669.178 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | ingles y frances (por el modelo base opus-mt-en-fr); no disponible detalle oficial |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura MarianMT, un transformer encoder-decoder con atencion multi-cabeza estandar, pensado para translation secuencia a secuencia. Se inicializa desde Helsinki-NLP/opus-mt-en-fr y se ajusta con fine-tuning supervisado sobre el dataset kde4. Los hiperparametros declarados son: learning rate 2e-05, batch de entrenamiento 32, batch de evaluacion 64, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal, 3 epocas y precision mixta nativa AMP. El autor reporta un tiempo de preparacion del modelo de 0,0061 (unidad no especificada) y versiones de framework Transformers 5.22.1, PyTorch 2.14.1+cu130, Datasets 2.21.0 y Tokenizers 0.23.3.

No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset kde4 ni si hubo etapas de RLHF, DPO o decodificacion especulativa. Tampoco se detalla ninguna innovacion tecnica adicional mas alla del fine-tuning estandar sobre el checkpoint base.

## Capacidades

- Traduccion automatica de ingles a frances (direccion unica EN-FR).
- Generacion de texto secuencia a secuencia mediante la pipeline `translation` de transformers.
- Inferencia compatible con `text2text-generation` y con endpoints de Hugging Face (`endpoints_compatible`).
- Ajuste fino sobre dominio especifico (kde4), lo que puede mejorar la fidelidad en vocabulario y estilo proximos a ese corpus.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del par EN-FR.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Traduccion de documentacion tecnica EN-FR: el modelo traduce parrafos y secciones de manuales o guias, aprovechando el ajuste sobre un corpus especifico para mantener terminologia consistente.
- Localizacion de interfaces y cadenas de software: se puede integrar en pipelines de localizacion para traducir cadenas cortas y mensajes de UI del ingles al frances.
- Pre-traduccion asistida por humanos: se usa como primer paso en flujos de traduccion profesional, generando borradores que un revisor humano pule; el tamano compacto permite ejecutarlo en local.
- Procesamiento por lotes de correos o tickets: traduccion masiva de mensajes EN-FR en sistemas de atencion al cliente, con throughput alto gracias a los 74,7 M de parametros.
- Generacion de subtitulos o transcripciones traducidas: traduccion de lineas de texto EN a FR en herramientas de subtitulado, donde la direccion unica simplifica el pipeline.
- Investigacion y experimentacion: servir de linea base reproducible para comparar fine-tunings de MarianMT sobre otros datasets o dominios, dado que el autor publica hiperparametros y metricas de evaluacion.
- Prototipado rapido en entornos sin GPU: al ser un modelo pequeno, puede ejecutarse en CPU con latencias aceptables para pruebas y demos.

## Benchmarks y rendimiento

El autor declara los siguientes resultados sobre el conjunto de evaluacion (datos no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,8553 |
| BLEU | 52,9783 |
| Model preparation time | 0,0061 (unidad no especificada) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,3 GB solo para pesos (74,7 M de parametros), mas overhead de activaciones y tokenizer; en la practica cabe en cualquier GPU con 2 GB o mas.
- VRAM estimada en FP16/BF16: en torno a 0,15 GB para pesos, con overhead adicional.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 3060, RTX 4090, A100 y H100; el modelo no requiere GPU de datacenter.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer actuales e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (pipeline `translation`), vLLM (soporte de encoder-decoder segun version), TGI, y conversion a otros formatos si se requiere; llama.cpp y Ollama no soportan de forma nativa MarianMT en el momento de redactar esta ficha.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano del modelo se espera latencia de decenas de milisegundos por frase en GPU y de cientos de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ayush4114/marian-finetuned-kde4-en-to-fr | 74,7 M | no disponible | apache-2.0 | Fine-tuning de opus-mt-en-fr sobre kde4; BLEU 52,98 declarado por el autor |
| Helsinki-NLP/opus-mt-en-fr | no disponible | no disponible | apache-2.0 | Modelo base original; sin fine-tuning sobre kde4 |
| Helsinki-NLP/opus-mt-en-ROMANCE | no disponible | no disponible | apache-2.0 | Variante multi-destino hacia lenguas romanicas, incluido el frances |
| Facebook/m2m100_418M | 418 M | no disponible | MIT | Multilingue many-to-many; mayor tamano y cobertura linguistica |

No se dispone de comparaciones de rendimiento verificadas entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Documentacion minima: la model card indica "More information needed" en descripcion, usos previstos y datos de entrenamiento, lo que impide conocer la composicion exacta del corpus kde4.
- Direccion unica EN-FR: no soporta traduccion inversa ni otros pares linguisticos.
- Riesgo de alucinacion y omisiones en textos largos: como todo modelo de traduccion neuronal, puede omitir segmentos o introducir contenido no presente en el original, especialmente fuera del dominio de entrenamiento.
- Sesgos desconocidos: al no documentarse el dataset, no se pueden evaluar sesgos de genero, culturales o de dominio.
- Limitaciones de contexto: no se especifica la longitud maxima de secuencia; textos largos pueden requerir segmentacion manual.
- Sobreajuste al dominio kde4: el ajuste fino puede degradar el rendimiento en dominios alejados del corpus de entrenamiento respecto al modelo base.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; se recomienda validar con un conjunto de evaluacion propio antes de produccion.
- Metricas no verificadas: el BLEU de 52,9783 es declarado por el autor y no ha sido replicado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ayush4114/marian-finetuned-kde4-en-to-fr
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-fr
- Paper de MarianMT (referencia de la arquitectura): https://arxiv.org/abs/1804.00344
- Documentacion de transformers sobre traduccion: https://huggingface.co/docs/transformers/tasks/translation
- Dataset kde4 (referencia en la model card): no disponible enlace directo en la informacion proporcionada
