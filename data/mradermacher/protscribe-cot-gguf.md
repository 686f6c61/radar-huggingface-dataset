# mradermacher/ProtScribe-CoT-GGUF

## Resumen

ProtScribe-CoT es un modelo de lenguaje especializado en diseno de proteinas y razonamiento cientifico, desarrollado originalmente por el usuario Hanlard y empaquetado en formato GGUF por mradermacher. Se trata de una adaptacion del modelo base Qwen3.5 (segun la etiqueta "qwen3.5" de la model card) orientada a tareas de ingenieria de proteinas con capacidad de razonamiento en cadena de pensamiento (chain-of-thought), lo que le permite descomponer problemas biologicos complejos en pasos intermedios antes de generar una respuesta final.

El modelo cuenta con 9.019.339.264 parametros totales (aproximadamente 9.000 millones), lo que lo situa en la categoria de modelos de tamano medio-grande, adecuado para despliegues en hardware de gama alta pero tambien viable en configuraciones cuantizadas sobre GPUs de consumo. Su relevancia actual radica en la interseccion entre modelos de lenguaje de proposito general y dominios cientificos especializados: el diseno computacional de proteinas es un area donde los LLM pueden asistir en la generacion de secuencias, la prediccion de propiedades y la exploracion de espacios de diseno.

Esta ficha describe la version cuantizada en GGUF publicada por mradermacher, que facilita la ejecucion del modelo mediante llama.cpp y herramientas compatibles, con un rango de cuantizaciones que va desde Q2_K (4,1 GB) hasta f16 (18,2 GB), permitiendo adaptar el modelo a distintos presupuestos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, segun etiquetas de la model card) |
| Parametros totales | 9.019.339.264 (~9,0 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; ademas mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base original estaria en safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que ProtScribe-CoT deriva de Qwen3.5, por lo que hereda la arquitectura transformer decoder-only propia de esa familia, con 9.019 millones de parametros. La model card etiqueta el modelo con "chain-of-thought" y "reasoning", lo que sugiere que ha sido ajustado para producir trazas de razonamiento intermedias antes de la respuesta final, un patron habitual en modelos entrenados con datos de tipo CoT (posiblemente mediante supervised fine-tuning sobre cadenas de razonamiento y, potencialmente, RLHF/DPO, aunque esto no se detalla en la informacion proporcionada). La presencia de archivos mmproj en el repositorio GGUF indica que el modelo base incorpora capacidad multimodal (vision), aunque no se especifica que tipo de entradas visuales maneja en el contexto de proteinas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni los detalles del proceso de alineacion. El modelo esta especializado en el dominio de diseno de proteinas ("protein-design", "protein-language-model", "protein-engineering"), lo que implica que probablemente fue ajustado sobre corpus de secuencias proteicas, literatura cientifica y datos de estructura/funcion, pero estos extremos no se confirman en la documentacion disponible.

## Capacidades

- Generacion de texto y razonamiento en cadena de pensamiento (chain-of-thought) para problemas cientificos y de diseno de proteinas.
- Diseno y analisis de proteinas: generacion de secuencias, evaluacion de propiedades y asistencia en tareas de ingenieria de proteinas.
- Razonamiento multi-paso orientado a descubrimiento cientifico ("scientific-discovery").
- Capacidad multimodal: el repositorio incluye archivos mmproj, lo que habilita entrada de imagenes en el modelo base (tipo y alcance no detallados).
- Soporte de conversacion multi-turno (etiqueta "conversational").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Idioma: principalmente ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.

## Casos de uso

- Diseno computacional de proteinas: el modelo puede generar y proponer secuencias de aminoacidos candidatas a partir de especificaciones funcionales o estructurales, sirviendo como primer paso en pipelines de diseno de proteinas antes de la validacion con herramientas especializadas (AlphaFold, Rosetta).
- Asistencia en ingenieria de proteinas: interpretacion de resultados experimentales y sugerencia de mutaciones dirigidas, aprovechando su ajuste especifico en el dominio y su capacidad de razonamiento paso a paso.
- Analisis de literatura cientifica: resumen y extraccion de relaciones entre secuencia, estructura y funcion a partir de articulos, gracias a su orientacion a descubrimiento cientifico.
- Razonamiento cientifico explicable: el modo chain-of-thought permite auditar el proceso de razonamiento del modelo en tareas de biologia computacional, util en entornos de investigacion donde la trazabilidad importa.
- Prototipado rapido en laboratorios con recursos limitados: las cuantizaciones Q4_K_M (5,8 GB) permiten ejecutar el modelo en una unica GPU de consumo, facilitando experimentos sin infraestructura de datacenter.
- Educacion y formacion: explicacion paso a paso de conceptos de diseno de proteinas y bioinformatica estructural en ingles.
- Integracion en asistentes conversacionales de dominio cientifico: su naturaleza conversacional y su compatibilidad con endpoints permiten desplegarlo como servicio de consulta para equipos de biologia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto):
  - Q2_K: ~4,1 GB de pesos, ~5-6 GB con contexto.
  - Q4_K_M: ~5,8 GB de pesos, ~7-8 GB con contexto.
  - Q8_0: ~9,7 GB de pesos, ~11-12 GB con contexto.
  - f16: ~18,2 GB de pesos, ~20-22 GB con contexto.
- GPU de consumo: cabe en RTX 3060 12 GB (Q4_K_M, Q5_K_M, Q6_K), RTX 4070/4080 (hasta Q8_0), RTX 4090 (f16 con margen).
- GPU profesionales: A100, H100 y L40S para despliegues de produccion con f16 y alta concurrencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| ProtScribe-CoT (este) | ~9,0 B | no disponible | Diseno de proteinas / CoT cientifico | apache-2.0 | GGUF, safetensors (base) |
| Qwen3.5 (base) | no disponible | no disponible | Proposito general | no disponible | safetensors |
| Alternativas especializadas en proteinas | no disponible | no disponible | Protein design | no disponible | no disponible |

No se dispone de informacion suficiente sobre modelos comparables especializados en diseno de proteinas con caracteristicas equiparables (tamano, contexto, licencia) en la documentacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de un modelo de proposito general, puede heredar sesgos de su corpus de entrenamiento.
- Riesgo de alucinacion: relevante en dominio cientifico; las secuencias o propiedades de proteinas generadas deben validarse con herramientas especializadas antes de cualquier uso experimental.
- Cobertura idiomatica limitada: la model card solo declara ingles, por lo que el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada: no se puede planificar el uso con documentos largos sin verificacion empirica.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5 y del modelo original Hanlard/ProtScribe-CoT.
- Es una cuantizacion estatica de terceros (mradermacher): no hay garantia de equivalencia exacta con el modelo original en safetensors; las cuantizaciones Q2_K y Q3_K_M pueden degradar la calidad.
- Ausencia de benchmarks publicados: no es posible evaluar su rendimiento relativo frente a alternativas sin pruebas propias.
- El modelo esta orientado a investigacion; no debe emplearse como sustituto de validacion experimental en entornos clinicos o industriales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/ProtScribe-CoT-GGUF
- Modelo base original: https://huggingface.co/Hanlard/ProtScribe-CoT
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#ProtScribe-CoT-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web del cuantizador: https://www.nethype.de/
