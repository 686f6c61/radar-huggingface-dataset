# iphands/radio-lex-nano-lora-0101

## Resumen

radio-lex-nano-lora-0101 es un modelo de reconocimiento automático del habla (ASR) especializado en transcripción de comunicaciones de radio bidireccional en inglés, orientado a repetidores GMRS. Lo desarrolla el usuario de Hugging Face iphands como un fine-tuning mediante LoRA del modelo Cohere Transcribe 2 Nano de Cohere Labs (456 millones de parámetros). El adaptador LoRA ya está fusionado en los pesos, por lo que se distribuye como un modelo completo que no requiere PEFT.

El problema que resuelve es la baja precisión de los modelos ASR genéricos sobre audio de radio: canales ruidosos, voces entrecortadas, indicativos (callsigns) y jerga propia de las emisiones. Frente al modelo base sin ajustar, reduce la tasa de error de palabras de un 18,2 % a un 11,6 % en el conjunto de prueba del autor y recupera 43 de 49 indicativos frente a 28 del stock.

Es relevante porque demuestra que un ajuste LoRA de rango 32 sobre un modelo pequeño de 456 millones de parámetros puede desplegarse en CPU sin Python ni PyTorch (mediante el motor en Rust cling-eng, a 36 veces tiempo real en un Xeon de 10 núcleos de 2013), lo que lo hace viable en hardware modesto para aficionados y estaciones de radio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Cohere Transcribe 2, encoder-decoder de secuencia a secuencia; detalles de capas no disponibles) |
| Parametros totales | 456 millones (pesos del modelo base; adaptador LoRA de rango 32 fusionado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en tokens; el audio superior a 35 segundos se divide automaticamente |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Cohere Transcribe 2 Nano (456 millones de pesos) y aplica un ajuste LoRA de rango 32 entrenado durante tres rondas con tasa de aprendizaje 1e-4. En cada ronda, la mitad de los clips se degradaron deliberadamente con siseo añadido, desvanecimiento y cortes breves para mejorar la robustez ante condiciones de radio reales. El adaptador está fusionado en los pesos finales, de modo que la inferencia se realiza con `AutoModelForSpeechSeq2Seq` de transformers sin necesidad de cargar PEFT.

Los datos de entrenamiento consisten en 652 horas de llamadas de radio transcritas automáticamente por un modelo mayor, radio-lex-lora-1230, no por anotación humana. Esto implica que el modelo aprendió de las transcripciones (y los errores) de otro modelo. Solo se emplearon llamadas claras. Las grabaciones y transcripciones no se han publicado. El autor indica que no se midió la calidad de las marcas de tiempo por palabra ni se probaron otros idiomas distintos del inglés.

## Capacidades

- Transcripción de voz a texto en inglés especializada en audio de radio bidireccional (GMRS y repetidores).
- Segmentación automática de audio de más de 35 segundos.
- Salida en texto plano o en JSON con marca de tiempo por palabra y nivel de confianza (a través de cling-eng).
- Procesamiento por lotes de múltiples grabaciones para mayor velocidad.
- Ejecución en CPU sin Python ni PyTorch mediante cling-eng (Rust) o en GPU mediante transformers.
- Reconocimiento de indicativos (callsigns) con notable mejora frente al modelo base.
- No soporta tool calling, agentes, visión ni audio en tiempo real más allá del procesamiento por lotes; no se documentan capacidades multilingües.

## Casos de uso

- Transcripción de archivos de repetidores GMRS para registro y auditoría: el modelo convierte grabaciones almacenadas en texto con marcas de tiempo y confianza por palabra, útil para revisar tráfico histórico sin intervención manual.
- Monitorización de canales poco activos: el modelo mantiene buenos resultados en canales silenciosos (5,8 % de tasa de error de palabras), lo que permite transcribir grabaciones largas con poco tráfico sin perder fragmentos.
- Sistemas de radioaficionado con presupuesto de hardware limitado: al ejecutarse en CPU a 36 veces tiempo real en un Xeon antiguo, un ordenador modesto puede transcribir emisiones en diferido sin GPU.
- Investigación sobre ASR en condiciones adversas: sirve como referencia de fine-tuning LoRA para dominios con ruido, desvanecimiento y cortes, comparando contra el modelo base sin ajustar.
- Preprocesado de corpus de radio para entrenamiento posterior: las transcripciones generadas pueden alimentar bases de datos de texto de radio, aunque el propio autor advierte que conviene revisar los indicativos.
- Transcripción de reuniones o comunicaciones por radio en entornos industriales o de seguridad que usan canales tipo GMRS, siempre que no haya riesgo para personas (el autor lo desaconseja para despacho de emergencias).

## Benchmarks y rendimiento

Resultados de tasa de error de palabras (WER, menor es mejor) sobre 102 llamadas corregidas a mano y no usadas en entrenamiento:

| Modelo | Todas las llamadas | Llamadas normales | Llamadas difíciles | Canales silenciosos | Indicativos encontrados (de 49) | Indicativos erróneos |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2 (stock) | 8,5 % | 5,6 % | 12,4 % | 8,2 % | 36 | 7 |
| Cohere Transcribe 2 Nano (stock) | 18,2 % | 10,4 % | 30,1 % | 18,3 % | 28 | 8 |
| radio-lex-lora-1230 | 9,2 % | 4,5 % | 17,1 % | 5,8 % | 43 | 11 |
| radio-lex-nano-0101 | 12,3 % | 5,1 % | 25,0 % | 8,2 % | 44 | 6 |
| radio-lex-nano-lora-0101 (este modelo) | 11,6 % | 5,5 % | 23,1 % | 5,8 % | 43 | 7 |

Composición del conjunto de prueba: 45 llamadas normales, 35 difíciles (tres modelos de voz anteriores discrepaban en gran parte del texto), 15 de canales silenciosos y 7 adicionales, 6 de ellos sin voz. El autor advierte que es una prueba pequeña y que las llamadas provienen de los mismos repetidores que los datos de entrenamiento.

## Requisitos de hardware

- Memoria: aproximadamente 2 GB de RAM y 1 GB de disco según la model card (tamaño del repositorio: 0,9 GB).
- CPU: funciona sin GPU; el autor midió 36 veces tiempo real en un Xeon de 10 núcleos de 2013 con cling-eng.
- GPU: no se especifican modelos recomendados; en GPU se usa transformers con `device_map="auto"`, que asigna el modelo a la GPU disponible.
- Cabida en GPU de consumo: no se documenta, pero con 456 millones de parámetros el modelo es pequeño y debería caber en GPUs de consumo; no hay datos medidos.
- Opciones de despliegue: cling-eng (Rust, preferido en CPU), transformers 5.27.0 o superior con torch y audio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 36 veces tiempo real en CPU (Xeon de 2013); los modelos Nano corrieron unas 4 veces más rápido que el modelo de 2B en las pruebas del autor. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | WER (todas las llamadas) | Licencia | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2 Nano (stock) | 456 M | Audio > 35 s se divide | 18,2 % | Apache 2.0 | Base sin ajustar; 28 indicativos encontrados |
| Cohere Transcribe 2 (stock) | no disponible | no disponible | 8,5 % | Apache 2.0 | Modelo mayor; mejor WER pero no ajustado a radio |
| radio-lex-lora-1230 | 2 B (según la model card) | no disponible | 9,2 % | no disponible | Mejor en llamadas difíciles; unas 4 veces más lento que los Nano |
| radio-lex-nano-0101 | 456 M | no disponible | 12,3 % | no disponible | Entrenó todos los pesos; el autor no distingue cuál es mejor entre ambos Nano |
| radio-lex-nano-lora-0101 | 456 M | Audio > 35 s se divide | 11,6 % | Apache 2.0 | Este modelo; ajuste LoRA fusionado |

## Limitaciones y advertencias

- Los indicativos pueden escribirse mal o inventarse; el autor recomienda comprobarlos antes de confiar en ellos.
- Al entrenarse con llamadas reales, pueden aparecer nombres e indicativos reales en la salida.
- Las llamadas ruidosas o entrecortadas siguen siendo difíciles (23,1 % de WER en llamadas difíciles).
- Solo se entrenó y probó con llamadas de radio en inglés; no se han probado otros idiomas.
- La prueba es pequeña (102 llamadas) y procede de los mismos repetidores que el entrenamiento, por lo que se esperan peores resultados en otros sistemas de radio.
- El entrenamiento usó transcripciones generadas por otro modelo (radio-lex-lora-1230), no corregidas por personas, por lo que hereda sus errores.
- No debe usarse donde un error pueda causar daño, como despacho de emergencias.
- No se ha medido la calidad de las marcas de tiempo por palabra.
- Licencia Apache 2.0, igual que el modelo base; el autor aclara que no es un producto de Cohere.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iphands/radio-lex-nano-lora-0101
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo mayor de la familia: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Motor en Rust cling-eng: https://github.com/iphands/cling-eng
- Guía de la CLI hf: https://huggingface.co/docs/huggingface_hub/guides/cli
