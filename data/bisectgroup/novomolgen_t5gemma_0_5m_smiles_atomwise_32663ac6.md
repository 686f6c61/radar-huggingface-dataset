# bisectgroup/NovoMolGen_t5gemma_0_5m_smiles_atomwise_32663ac6

## Resumen

NovoMolGen_t5gemma_0_5m_smiles_atomwise_32663ac6 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, construido sobre la arquitectura t5gemma (una variante encoder-decoder derivada de Gemma adaptada a la libreria Transformers). Lo desarrolla bisectgroup y esta orientado a la generacion de moleculas representadas en notacion SMILES mediante un esquema de tokenizacion atomwise.

El modelo es extremadamente pequeno: los metadatos del Hub indican 485.248 parametros de pesos completos y una anchura de modelo (d_model) de 64, lo que lo situa en la categoria de modelos de investigacion para experimentacion con parametrizacion muP (maximal-update parameterization) y no como un modelo de proposito general. Su relevancia radica en que sirve como punto de partida para estudiar escalado de modelos quimicos bajo muP y para tareas de generacion molecular en entornos con recursos minimos.

La ficha se basa unicamente en los metadatos del Hub y en la model card disponible; no se han publicado resultados de benchmarks ni detalles de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo T5 sobre base Gemma) |
| Parametros totales | 485.248 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder de la familia T5 construida sobre componentes de Gemma. La anchura del modelo es d_model = 64, muy por debajo de la anchura base de muP (d_base = 384), lo que implica un factor de escala de lectura (logit_mult) de 384 / 64 = 6. Este factor es critico: los logits en crudo deben multiplicarse por 6 antes de aplicar softmax o la temperatura efectiva sera incorrecta.

El entrenamiento se realiza bajo parametrizacion muP (maximal-update parameterization), un marco que permite transferir hiperparametros optimos entre anchuras de modelo. El checkpoint esta especializado en generacion molecular con representacion SMILES y tokenizacion atomwise. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre si se aplico RLHF o DPO.

La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, y recomienda cargar el modelo mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado.

## Capacidades

- Generacion de moleculas en notacion SMILES con tokenizacion atomwise.
- Modelado de lenguaje quimico de dominio especifico (no es un modelo de lenguaje natural general).
- Compatible con la libreria Transformers y con endpoints (tag endpoints_compatible).
- Capacidad de ejecucion en entornos con recursos muy reducidos dado su tamano (menos de 0,5 millones de parametros).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica (dominio quimico).
- Modo de razonamiento (thinking), vision o audio: no disponible.

## Casos de uso

- Experimentacion con parametrizacion muP: el modelo sirve como punto de partida de anchura d_model = 64 para validar tecnicas de escalado de hiperparametros bajo muP antes de entrenar variantes mayores con d_base = 384. Su tamano minimo permite iterar rapidamente en una sola GPU.
- Generacion de moleculas candidatas en pipelines de descubrimiento temprano: el modelo puede muestrear SMILES validos como semilla para cribado virtual, siempre que se aplique el multiplicador de lectura muP correcto (logit_mult = 6) para no distorsionar la temperatura de muestreo.
- Prototipado de modelos de lenguaje quimico: util como baseline de referencia en investigacion sobre tokenizacion atomwise frente a tokenizacion por caracteres o por fragmentos, al ser un checkpoint pequeno y de carga rapida.
- Fine-tuning sobre datasets quimicos especificos: con menos de 0,5 millones de parametros, el ajuste fino completo es viable en GPUs consumer, lo que permite adaptar el modelo a familias de compuestos concretas (por ejemplo, farmacos o materiales) con presupuestos de computo minimos.
- Evaluacion de infraestructura de inferencia: su tamano reducido lo hace adecuado para probar pipelines de despliegue (Transformers, endpoints compatibles) y verificar la integracion del hook de escalado muP antes de pasar a checkpoints mayores.
- Educacion e investigacion reproducible: el checkpoint permite reproducir experimentos de escalado muP en quimica computacional sin requerir hardware de gran escala, facilitando la validacion de resultados por terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32), dado que el modelo tiene 485.248 parametros; en fp16/bf16 la huella de pesos es de aproximadamente 1 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (y tambien en CPU).
- Opciones de despliegue: Transformers (carga mediante `load_novomolgen` con el hook de escalado muP); despliegue via endpoints compatibles segun el tag endpoints_compatible. No se indica soporte especifico de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos sobre modelos comparables de la misma categoria (modelos de lenguaje quimico con tokenizacion atomwise bajo muP). Se indica "no disponible".

## Limitaciones y advertencias

- Riesgo critico de uso incorrecto: si se carga con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP (logit_mult = 384 / 64 = 6), la temperatura efectiva del muestreo sera incorrecta y las generaciones no seran fiables. Es obligatorio usar `load_novomolgen`.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; al ser un modelo de generacion de SMILES, existe el riesgo inherente de producir moleculas quimicamente invalidas o no sintetizables, aunque no se documenta en la model card.
- Limitaciones de contexto o idioma: la longitud de contexto no esta especificada; el modelo es de dominio quimico y no soporta lenguaje natural.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribucion y sin copyleft. No se documentan restricciones adicionales.
- Caveats para produccion: el checkpoint es un modelo preentrenado de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publicada de validacion en produccion ni benchmarks. No se recomienda su uso directo en produccion sin evaluacion previa.
- El tamano del repositorio aparece como 0.0 GB en los metadatos, lo que puede indicar que los pesos no estan subidos o que el reporte del Hub esta redondeado; conviene verificar la disponibilidad real de los ficheros safetensors antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_0_5m_smiles_atomwise_32663ac6
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
