# Merge1234/Low

## Resumen
Merge1234/Low es un adapter LoRA de tipo PEFT para generacion de imagen texto-a-imagen e imagen-a-imagen, derivado del modelo base black-forest-labs/flux-3-image-klein-base. Lo publica el usuario Merge1234 en Hugging Face y esta pensado para inyectar un concepto visual concreto —identificado por el token de activacion "lpsq" en el ejemplo de validacion— sobre el modelo base sin reentrenar el codificador de texto.

El entrenamiento usa SimpleTuner con prediccion flow matching, LoRA de rango 32 y alfa 32, sobre un dataset muy pequeno de 48 imagenes a 512x512 (0,26 megapixeles) con repeticiones y datos sinteticos de regularizacion. El resultado es un adaptador ligero: el repositorio ocupa 0,5 GB y solo se cargan los pesos LoRA junto al modelo base.

Su relevancia es acotada pero util como ejemplo de flujo de trabajo LoRA sobre la familia Flux 3: permite personalizar un modelo de difusion grande con recursos modestos (una sola GPU, batch efectivo de 2, 2400 pasos). La licencia es "other" y el modelo base pertenece a Black Forest Labs, por lo que las condiciones de uso dependen de la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo de difusion Flux 3 Image; prediccion flow matching, scheduler FlowMatchEulerDiscreteScheduler |
| Parametros totales | No disponible (adaptador LoRA de rango 32; el modelo base no declara parametros en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El entrenamiento fue en BF16 puro; la model card sugiere cuantizacion opcional qint8 con optimum.quanto en el transformer |
| Idiomas soportados | No disponible (los prompts del ejemplo estan en ingles) |
| Licencia | other |
| Formato de pesos | Pesos LoRA en formato diffusers/PEFT; repositorio de 0,5 GB en la libreria diffusers |

## Arquitectura y entrenamiento
El adaptador se ha entrenado sobre black-forest-labs/flux-3-image-klein-base, un modelo de generacion de imagen de la familia Flux 3. La arquitectura concreta del modelo base (transformer de difusion, parametros, atencion) no se detalla en la informacion disponible. El entrenamiento emplea flow matching como tipo de prediccion, scheduler FlowMatchEulerDiscreteScheduler y el pipeline Flux3ImagePipeline del paquete SimpleTuner.

Los hiperparametros registrados son: 2400 pasos de entrenamiento, learning rate 1e-4 con schedule constant_with_warmup y 25 pasos de warmup, max grad norm 1.0, batch efectivo 2 con micro-batch 2 y acumulacion 1, una sola GPU, gradient checkpointing activado, optimizador adamw_bf16, precision BF16 en parametros entrenables y base en "no_change", dropout de captions al 0 %. El LoRA tiene rango 32, alfa 32, dropout 0 y modo standard. No se menciona uso de RLHF ni DPO; tampoco innovaciones tecnicas adicionales.

El dataset de entrenamiento "training-512" contiene solo 48 imagenes a 512x512 con 99 repeticiones, sin cropping. Se complementa con tres conjuntos de regularizacion sintetica de 834 imagenes cada uno (resoluciones 512x512, 512x384 y 512x672) con 3 repeticiones. El codificador de texto no se entreno y debe reutilizarse del modelo base.

## Capacidades
- Generacion de imagen texto-a-imagen condicionada por prompt, con el token de activacion "lpsq" para el concepto entrenado.
- Generacion en modo no condicional (prompt en blanco), segun el widget de la model card.
- Imagen-a-imagen, segun las etiquetas del repositorio.
- Soporte de prompt negativo (negative_prompt vacio en el ejemplo).
- Integracion directa con la libreria diffusers mediante Flux3ImagePipeline y carga de pesos LoRA con load_lora_weights.
- Dependencia del codificador de texto del modelo base, reutilizable sin readaptacion.
- Salida validada a 512x512 píxeles; otras resoluciones no estan documentadas en la informacion disponible.
- Cuantizacion opcional con optimum.quanto (qint8) del transformer para reducir VRAM.
- No se documentan capacidades de tool calling, agentes, razonamiento ni multilingues propias del adaptador.

## Casos de uso
- Prototipado de estilos o conceptos en generacion de imagen: un equipo puede aplicar este LoRA sobre flux-3-image-klein-base para explorar un concepto visual concreto sin reentrenar el modelo completo, cargando los 0,5 GB de pesos junto al pipeline base.
- Personalizacion rapida con recursos limitados: el entrenamiento se hizo con una GPU y batch efectivo de 2 en 2400 pasos, lo que sirve como plantilla reproducible para adaptar conceptos propios con SimpleTuner.
- Generacion de elementos graficos aislados: el prompt validado produce una letra mayuscula aislada sobre fondo blanco, un caso util para crear variantes de logotipos, letras o iconos con fondo limpio.
- Modo no condicional para explorar el espacio de salida del adaptador antes de definir prompts especificos, util en investigacion sobre sesgos del fine-tuning.
- Estudio de efectos de regularizacion sintetica: los tres conjuntos de 834 imagenes sinteticas permiten analizar como la regularizacion a distintas proporciones (512x512, 512x384, 512x672) afecta a la retencion del concepto.
- Generacion imagen-a-imagen en pipelines artisticos: las etiquetas indican soporte image-to-image, aprovechable para transformar bocetos o imagenes existentes hacia el concepto entrenado.
- Experiencias educativas y demos: el ejemplo de inferencia con diffusers y SimpleTuner sirve para mostrar el flujo completo de entrenamiento e inference de un LoRA sobre un modelo Flux 3.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. No se incluyen metricas cuantitativas (FID, CLIP score, similitud de concepto ni comparaciones automaticas); solo se documenta una configuracion de validacion cualitativa con CFG 3.5, CFG Rescale 0.0, 50 pasos, sampler FlowMatchEulerDiscreteScheduler, semilla 42 y resolucion 512x512.

## Requisitos de hardware
- VRAM para inferencia: no se proporciona una cifra; depende del modelo base flux-3-image-klein-base, cuya huella de VRAM no esta documentada en la informacion disponible. El adaptador LoRA anade un coste minimo (0,5 GB de pesos).
- La model card indica entrenamiento con una sola GPU y BF16, y ofrece cuantizacion qint8 del transformer con optimum.quanto para ahorrar VRAM.
- GPU recomendadas: no disponibles en la informacion; el codigo de ejemplo usa CUDA como primera opcion, con soporte de MPS en Apple y CPU como ultimo recurso.
- Cabe en GPU de consumo: no disponible; sin datos del modelo base no puede confirmarse.
- Opciones de despliegue: pipeline Flux3ImagePipeline de SimpleTuner como DiffusionPipeline, carga con load_lora_weights en diffusers; el widget y la tag "inference: true" indican soporte en el Inference API de Hugging Face. No se indican opciones como vLLM, Ollama o llama.cpp, que no son aplicables a un modelo de difusion.
- Latencia y throughput: no disponibles; la configuracion de validacion usa 50 pasos de inferencia a 512x512, sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Merge1234/Low | LoRA PEFT (diffusers) | flux-3-image-klein-base | 48 imagenes + 3 conjuntos de regularizacion de 834 imagenes; 2400 pasos; rango 32 | other | Hugging Face, 60 descargas, 1 like |
| black-forest-labs/flux-3-image-klein-base | Modelo base de difusion | Propio | No disponible | No disponible en la informacion | Hugging Face (citado como modelo base) |
| Otros LoRA de la familia Flux 3 | LoRA PEFT | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks, parametros ni contexto del modelo base en la informacion proporcionada, por lo que no es posible comparar rendimiento cuantitativo con alternativas.

## Limitaciones y advertencias
- Licencia "other": las condiciones exactas de uso comercial no estan especificadas en la informacion disponible; es imprescindible revisar la licencia del modelo base black-forest-labs/flux-3-image-klein-base y la del adaptador antes de produccion.
- La etiqueta "not-for-all-adversaries" ("not-for-all-audiences") indica contenido potencialmente sensible o no apto para todas las audiencias; el adaptador puede generar material inapropiado sin filtros externos.
- El dataset de entrenamiento es muy pequeno (48 imagenes a 512x512) con 99 repeticiones, lo que aumenta el riesgo de sobreajuste y de degradar la calidad fuera del concepto entrenado.
- El adaptador esta ligado al token "lpsq": sin ese token en el prompt, el concepto no se activa; con el, el output puede desviarse del esperado.
- Resolucion de entrenamiento y validacion fijas en 512x512; el comportamiento a resoluciones mayores o aspect ratios distintos no esta documentado.
- Riesgo de alucinacion visual y artefactos propios de los modelos de difusion; no hay metricas publicadas que cuantifiquen la fidelidad.
- El codificador de texto no se entreno, por lo que la comprension de prompts depende enteramente del modelo base.
- El repositorio tiene solo 0,5 GB; los archivos de pesos LoRA concretos y su formato exacto no se detallan en la model card.
- No se conocen sesgos especificos documentados; el modelo hereda los sesgos de su base y del dataset, que no se describe en detalle.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Merge1234/Low
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- SimpleTuner: https://github.com/bghira/SimpleTuner
- Diffusers: https://huggingface.co/docs/diffusers
