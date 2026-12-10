# con-cord/GRPO-std-sft-agreed-no-ref

## Resumen

GRPO-std-sft-agreed-no-ref es un ajuste fino (fine-tuning) del modelo multimodal google/gemma-3-4b-it, desarrollado por el usuario con-cord en el marco del proyecto de investigacion ANR-MALADES. El modelo esta especializado en el ambito medico y se ha entrenado sobre el dataset DiagTrace, orientado a tareas de diagnostico conversacional a partir de imagenes y texto. Su proposito es servir como variante de referencia dentro de un estudio comparativo sobre tecnicas de optimizacion con GRPO (Group Relative Policy Optimization) aplicadas a modelos medicos.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de 4.300 millones de parametros derivado de Gemma 3, con capacidad de entrada image-text-to-text y licencia Apache 2.0; por otro, su propia model card lo describe explicitamente como la version "estandar" de GRPO, sin mecanismo de optimizacion consciente del desacuerdo (disagreement-aware). Es decir, se trata de una linea base de investigacion, no de un modelo pensado para produccion clinica.

El modelo tiene un numero reducido de descargas (14) y ningun "like" en el momento de la consulta, lo que confirma su caracter experimental y su orientacion a un equipo de investigacion concreto. La informacion publica disponible es muy escasa: la model card se limita a una frase y a metadatos, por lo que muchos parametros tecnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Gemma 3 (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (heredada de gemma-3-4b-it, valor no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, fr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-it, un transformer multimodal de la familia Gemma 3 que acepta entradas de imagen y texto y genera texto. Sobre esa base se aplico un ajuste fino supervisado (SFT) seguido de optimizacion con GRPO estandar, segun se deduce del nombre del repositorio ("std-sft" y "GRPO"). La model card indica de forma explicita que se trata de GRPO ordinal estandar, "sin un mecanismo de optimizacion explicito consciente del desacuerdo", lo que sugiere que el autor compara esta variante con otras que si incorporan dicho mecanismo.

El dataset de entrenamiento es ANR-MALADES/DiagTrace, de dominio medico. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron fases adicionales de RLHF o DPO mas alla del SFT y el GRPO mencionados. Tampoco se documentan innovaciones tecnicas propias mas alla del uso de GRPO como algoritmo de optimizacion por refuerzo.

## Capacidades

- Generacion de texto conversacional en ingles y frances.
- Procesamiento de entradas multimodal image-text-to-text, heredado de Gemma 3.
- Razonamiento y respuesta en contextos de diagnostico medico, dado el dataset de entrenamiento DiagTrace.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues limitadas a en y fr segun los metadatos.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion.
- Capacidades de audio: no disponibles.

## Casos de uso

- Linea base de investigacion en RL para modelos medicos: el modelo sirve como referencia "estandar" frente a variantes con optimizacion consciente del desacuerdo, permitiendo medir el impacto de dicha tecnica en tareas de diagnostico.
- Evaluacion de diagnostico asistido por imagen: al heredar la entrada image-text-to-text de Gemma 3, puede emplearse en experimentos donde se proporciona una imagen clinica junto con una descripcion textual y se solicita una hipotesis diagnostica.
- Generacion de dialogos medicos sinteticos: util para ampliar corpus conversacionales en ingles y frances dentro de entornos de investigacion controlados.
- Analisis comparativo de tecnicas de ajuste fino: su configuracion concreta (SFT + GRPO estandar) permite aislar el efecto del algoritmo de refuerzo en el rendimiento final.
- Prototipado de asistentes clinicos conversacionales: con 4.300 millones de parametros puede desplegarse en hardware modesto para pruebas de concepto, siempre fuera de uso clinico real.
- Investigacion en sesgos y robustez: al ser un modelo pequeno y abierto, facilita experimentos reproducibles sobre alucinacion y sesgo en dominio sanitario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (bf16/fp16) el modelo de 4.300 millones de parametros requiere aproximadamente 8,6 GB solo para los pesos, mas memoria para el procesador de vision y el KV cache; en cuantizacion de 8 bits rondaria los 4,5 GB y en 4 bits unos 2,5 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: A100 o H100 para experimentacion a gran escala; RTX 4090, RTX 3090 o L40S para inferencia en bf16 con margen suficiente.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 y en tarjetas de 8 GB con cuantizacion, siempre que se generen los pesos cuantizados.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente en el repositorio) y endpoints compatibles; vLLM, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GRPO-std-sft-agreed-no-ref | 4.300 millones | no disponible | image-text-to-text | apache-2.0 | Hugging Face, 14 descargas |
| google/gemma-3-4b-it | 4.300 millones (aprox.) | no disponible en esta ficha | image-text-to-text | Gemma license | Hugging Face, ampliamente distribuido |
| Modelos medicos de ~4B basados en Gemma | variable | no disponible | texto o multimodal | variable | variable |

La comparacion cuantitativa con alternativas no es posible con la informacion disponible, ya que no se han publicado benchmarks ni se detallan las variantes con las que el autor compara esta linea base.

## Limitaciones y advertencias

- Modelo de investigacion: la propia model card lo define como una variante estandar sin mecanismo consciente del desacuerdo, por lo que no debe interpretarse como el mejor resultado del estudio.
- No apto para uso clinico: no hay validacion regulatoria, ni benchmarks publicados, ni documentacion sobre seguridad en diagnostico medico.
- Riesgo de alucinacion elevado en dominio sanitario, especialmente al no documentarse el proceso de alineacion mas alla de SFT y GRPO.
- Sesgos desconocidos: no se documenta la composicion del dataset DiagTrace ni la demografia de los datos, por lo que no pueden evaluarse sesgos de poblacion.
- Cobertura limitada de idiomas: solo ingles y frances segun los metadatos, lo que excluye el castellano.
- Contexto maximo no confirmado: aunque herede la arquitectura de Gemma 3, la informacion disponible no especifica la ventana efectiva tras el ajuste fino.
- Licencia Apache 2.0 permisiva para uso comercial, pero el uso clinico real queda fuera del alcance previsto del modelo.
- Escasa traccion comunitaria (14 descargas, 0 likes) y documentacion minima, lo que dificulta la reproducibilidad y el soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/con-cord/GRPO-std-sft-agreed-no-ref
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/ANR-MALADES/DiagTrace
- Proyecto ANR-MALADES: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
