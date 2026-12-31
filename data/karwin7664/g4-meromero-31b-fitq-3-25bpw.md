# karwin7664/G4-MeroMero-31B-FITQ-3.25bpw

## Resumen
G4-MeroMero-31B-FITQ-3.25bpw es un checkpoint cuantizado del modelo zerofata/G4-MeroMero-31B, publicado por karwin7664 el 13 de diciembre de 2026 y actualizado el 30 de diciembre de ese mismo año. Se trata de una conversión automática al formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) realizada en el EPYC2 FITQ Model Factory, con una tasa efectiva de 3,25 bits por peso (bpw) que comprime el modelo de 31.000 millones de parámetros hasta un repositorio de 15,4 GB. La motivación principal es hacer viable el despliegue de un modelo de 31B en una GPU de 24 GiB de VRAM, algo imposible con pesos en FP16 o BF16.

La ficha técnica apenas documenta las características del modelo original: los idiomas no están disponibles, no se publica información sobre arquitectura interna, datos de entrenamiento ni ventana de contexto más allá de la mención a 128k en la tabla de conversión. La cuantización FITQ usa cuantización en celosía (trellis quantization) con interoperabilidad declarada entre CUDA sm_70+, sm_80+ y Metal, mediante los motores del ecosistema CUDAXceed.

El interés actual radica en la combinación de tamaño (31B), presupuesto de VRAM (24 GiB con KV cache en q8) y contexto objetivo de 128k, lo que lo posiciona como candidato para ejecución local en RTX 4090, RTX 3090 o A5000/A6000, siempre que el usuario adopte la cadena de herramientas específica del ecosistema Xceed.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible |
| Parámetros totales | 31B (según el nombre del modelo) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 128k (objetivo indicado en la tabla de conversión) |
| Tipos de cuantización | FITQ 1.0, 3,25 bpw (trellis quantization); KV cache en q8 |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | FITQ 1.0 (`.fitq`) |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura del modelo base zerofata/G4-MeroMero-31B: no se especifica si es un transformer denso, MoE, SSM ni arquitectura híbrida, ni el número exacto de capas, dimensiones o cabezas de atención. Tampoco se documenta el tamaño del dataset de entrenamiento, la composición de los datos, ni si se aplicaron etapas de RLHF, DPO u otras técnicas de alineación. La etiqueta "gemma4" sugiere que el checkpoint base parte de la familia Gemma 4, pero no hay más información al respecto en la documentación disponible.

La innovación destacable de este checkpoint es la propia cuantización FITQ 1.0, definida como Fewest-Instruction Trellis Quantization. Según la model card, permite una tasa efectiva de 3,25 bpw manteniendo compatibilidad de hardware entre CUDA sm_70+ (Volta), sm_80+ (Ampere), arquitecturas posteriores (Turing, Ada, Hopper, Blackwell) y Metal. La conversión fue verificada con `fitq verify PASS` y un SHA-256 que aparece en el fichero SHA256SUMS.txt del repositorio. No se documentan técnicas de decodificación especulativa ni atención lineal.

## Capacidades
- Generación de texto y uso conversacional: la etiqueta del pipeline es text-generation y el modelo está etiquetado como conversational.
- Razonamiento y código: no documentado explícitamente en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (etiqueta de idiomas vacía).
- Modo thinking o etiquetas think: no se menciona en la documentación.
- Capacidad de ejecución en contexto largo: 128k como objetivo indicado en la conversión FITQ.

## Casos de uso
- Inferencia local en GPU de 24 GiB: el checkpoint está dimensionado para caber en 24 GiB de VRAM con KV cache en q8, lo que permite ejecutar un modelo de 31B en una RTX 4090, RTX 3090 o A5000 sin recurrir a APIs externas.
- Procesamiento de documentos extensos: la ventana objetivo de 128k habilita tareas de resumen, extracción de información y preguntas sobre corpus largos en un solo paso, siempre que se respete el presupuesto de VRAM.
- Despliegue en entornos con GPU heterogénea: la portabilidad declarada entre CUDA sm_70+, sm_80+ y Metal permite servir el modelo tanto en flotas con V100/A100 como en estaciones con Apple Silicon.
- Prototipado de asistentes conversacionales: el etiquetado conversational y la generación de texto permiten integrarlo en chatbots multi-turno para pruebas internas.
- Evaluación comparativa de cuantizaciones: al ser un derivado automático con verificación de integridad, es útil como referencia para medir la degradación de calidad entre 3,25 bpw y versiones de mayor precisión.
- Despliegue en cloud GPU bajo demanda: la model card incluye enlaces a plantillas de despliegue 1-Click en Vast.ai y RunPod, lo que facilita pruebas puntuales sin infrastructura propia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: 24 GiB con KV cache en q8, según la tabla de conversión del autor. El tamaño de los pesos es de 15,36 GB.
- GPU recomendadas: cualquiera con sm_70 o superior (Volta en adelante). Para el presupuesto de 24 GiB encajan RTX 3090, RTX 4090, RTX A5000 y L40S.
- Cabida en consumer GPU: sí, en RTX 3090 y RTX 4090 (24 GiB). En GPUs de 16 GiB o menos no hay garantía con esta configuración de KV cache.
- Opciones de despliegue: motores del ecosistema CUDAXceed (CUDAXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed, VoltaXceed, TuringXceed), y herramientas fitq-Volta; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G4-MeroMero-31B-FITQ-3.25bpw | 31B | 128k (objetivo) | FITQ 3,25 bpw | Apache-2.0 | Hugging Face (296 descargas, 0 likes) |
| zerofata/G4-MeroMero-31B | 31B | No disponible | No cuantizado (formato original) | Apache-2.0 | Hugging Face, referencia del derivado |
| Modelos similares de la familia Gemma 4 | No disponible | No disponible | Variables | Apache-2.0 | No verificada en la documentación |

Mel cotejo con alternativas de misma talla depende de benchmarking externo que no está en la información suministrada.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la model card. Se recomienda auditoría propia del modelo base.
- Riesgo de alucinación: habitual en modelos generativos de este tamaño; no se publican tasas específicas.
- Limitaciones de contexto o idioma: la ventana de contexto y la lista de idiomas no están verificadas en la documentación; el objetivo de 128k procede de la tabla de conversión del autor.
- Restricciones de licencia: licencia Apache-2.0 heredada del modelo base, sin cláusulas adicionales documentadas. No obstante, conviene revisar la model card original de zerofata/G4-MeroMero-31B por si existe atribución o uso aceptable adicional.
- Dependencia de ecosistema: el checkpoint usa un formato propietario FITQ (`.fitq`) que no es estándar (no es GGUF, safetensors ni PyTorch estándar) y requiere los motores CUDAXceed o las herramientas fitq. Esto puede complicar la integración en infraestructuras con vLLM, TGI, Ollama o llama.cpp.
- Riesgo de cuantización agresiva: 3,25 bpw es una tasa muy baja; puede haber degradación de calidad frente al modelo original sin cuantizar. No se han publicado evaluaciones comparativas.
- Popularidad muy reducida: 296 descargas y 0 likes en el momento de la consulta; es un checkpoint poco validado por la comunidad.
- Modelo base no verificado en esta ficha: la ficha corresponde al rope quantizado, y las propiedades intrínsecas del modelo base zerofata/G4-MeroMero-31B no están disponibles.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/karwin7664/G4-MeroMero-31B-FITQ-3.25bpw
- Modelo base: https://huggingface.co/zerofata/G4-MeroMero-31B
- Hub unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador interactivo y configuración de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks de CUDAXceed: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FG4-MeroMero-31B-FITQ-3.25bpw
- Plantilla RunPod: https://runpod.io?ref=f5b5tjov
- Repositorio de plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Fork AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Fork VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Fork TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Herramienta de cuantización fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
