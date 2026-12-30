# karwin7664/Muse-Glimmer-1.5-30B-FITQ-3.5bpw

## Resumen

Muse-Glimmer-1.5-30B-FITQ-3.5bpw es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization) generado a partir del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, de 30.000 millones de parametros nominales. Lo publica el usuario karwin7664 en Hugging Face y esta pensado como una version "portable" que cabe en 20 GiB de VRAM con una tasa efectiva de 3,50 bits por peso y un tamano de archivo de 15,66 GB, manteniendo un contexto de 32k y KV cache en q8.

El proposito del checkpoint es facilitar la ejecucion del modelo base en GPU de gama profesional y consumer con al menos 20 GB de memoria, como la NVIDIA RTX A4500 (arquitectura Ampere, sm_86), sin necesidad de servidores de gran formato. El modelo base es de tipo image-text-to-text, es decir, admite entradas de imagen y texto y genera respuestas conversacionales, por lo que este derivado hereda esas capacidades multimodales.

Es relevante ahora porque muestra la viabilidad de cuantizaciones sub-4 bits sobre modelos de 30B multimodales con formato .fitq hardware-neutral, lo que permite desplegar modelos grandes en estaciones de trabajo modestas usando los motores del ecosistema CUDAXceed. La licencia es Apache-2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; se desconoce si es transformer denso, MoE o hibrido) |
| Parametros totales | 30.000 millones (nominales); 2.772.159.744 parametros de pesos completos reportados en metadatos del Hub |
| Parametros activos | No disponible |
| Longitud de contexto | 32k (configuracion objetivo del checkpoint) |
| Tipos de cuantizacion | FITQ 1.0, tasa efectiva 3,50 bpw (trellis quantization); KV cache en q8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | FITQ 1.0 (.fitq), cuantizado con verificacion de integridad SHA-256; tambien etiquetado como GGUF en los tags del Hub |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B: no se especifica si es un transformer denso, un Mixture-of-Experts o un modelo hibrido, ni el numero de capas, dimensiones de atencion o mecanismos de atencion empleados. Lo unico confirmado es que se trata de un modelo multimodal de tipo image-text-to-text con pipeline conversacional.

El checkpoint publicado no es un modelo entrenado de cero, sino un derivado cuantizado producido por el "EPYC2 FITQ Model Factory" mediante FITQ 1.0 (Fewest-Instruction Trellis Quantization), una tecnica de cuantizacion en trellis con 3,50 bits por peso efectivos y verificacion automatica (`fitq verify PASS`, SHA-256 `53568e8a86cc1bf7cc6422d3...`). No se informa de datos de entrenamiento, numero de tokens, composicion del dataset, ni de fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Procesamiento de entradas de imagen combinadas con texto (image-text-to-text), con generacion de respuestas sobre el contenido visual.
- Formato de cuantizacion hardware-neutral compatible con CUDA sm_70+, sm_80+, sm_86 y Apple Metal segun la especificacion FITQ 1.0.
- KV cache en q8, orientado a ahorrar VRAM manteniendo contexto de 32k.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no listados en la ficha del Hub).
- Modo thinking o capacidades de audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de imagenes en estaciones de trabajo con 20 GB de VRAM: el checkpoint permite cargar un modelo multimodal de 30B con 32k de contexto en tarjetas como la RTX A4500, habilitando descripcion de imagenes, respuesta a preguntas visuales y extraccion de informacion de documentos escaneados sin infraestructura de servidor.
- Asistentes conversacionales de larga duracion: con 32k de contexto y KV cache en q8, se pueden mantener sesiones extensas con historial prolongado para atencion al cliente o asistentes de productividad, reduciendo la perdida de memoria de la conversacion.
- Revision de material visual en pipelines de datos: el modelo puede integrarse en flujos que reciben imagenes (capturas, graficos, diagramas) y producen descripciones o etiquetas en texto, gracias a su capacidad image-text-to-text.
- Despliegue en laboratorios con GPU Ampere (sm_86) sin acceso a A100/H100: al ser un formato portable, los equipos con RTX 30, A100 o RTX A4500 pueden ejecutar el mismo checkpoint sin reconvertir, lo que simplifica la reproducibilidad experimental.
- Prototipado de aplicaciones multimodales con privacidad local: al ejecutarse en una GPU local con 20 GiB, permite procesar imagenes sensibles (medicas, legales, documentacion interna) sin enviar datos a servicios en la nube.
- Investigacion sobre cuantizacion sub-4 bits: el checkpoint sirve como objeto de estudio para evaluar la degradacion de calidad de FITQ a 3,50 bpw frente al modelo base de 30B, incluyendo el impacto de la verificacion de integridad y del KV cache q8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 20 GiB como presupuesto objetivo del checkpoint, con archivo de pesos de 15,66 GB y KV cache en q8 para 32k de contexto.
- GPU de referencia: NVIDIA RTX A4500 20GB (sm_86, Ampere), segun la propia ficha.
- Otras GPU compatibles: arquitecturas CUDA sm_70+ (Volta V100), sm_80+ (A100, RTX 30), sm_89 (RTX 40, L40S), sm_90a (H100 SXM5/PCIe/NVL, H200, GH200) y Blackwell (B200, B300, RTX PRO 6000, RTX 50, DGX Spark), segun los forks de CUDAXceed listados por el autor.
- Apple Metal: soportado segun la especificacion FITQ 1.0 para plataformas hardware-neutral.
- Caben en consumer GPU: si el requisito es 20 GiB de VRAM, encaja en tarjetas consumer de 20 GB o mas, como la RTX 4090 (24 GB) si el motor soporta FITQ; no encaja en tarjetas de 16 GB o menos.
- Opciones de despliegue: motores del ecosistema CUDAXceed (CUDAXceed como hub unificado, y los forks AmpereXceed-Dense, VoltaXceed-Dense, TuringXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense); tambien aparece la libreria "fitq" en el Hub y el tag "gguf". No se indica soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-FITQ-3.5bpw | 30B nominales | 32k | FITQ 1.0, 3,50 bpw | Apache-2.0 | Hugging Face, motor CUDAXceed |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B nominales | No disponible | Sin cuantizar (pesos completos) | Apache-2.0 | Hugging Face |
| Otros derivados cuantizados del mismo base | No disponible | No disponible | No disponible | Apache-2.0 | No disponible |

No se dispone de informacion sobre modelos comparables de otros autores de la misma categoria (multimodales de ~30B cuantizados a <4 bits) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo base no documenta sesgos en la informacion proporcionada.
- Riesgo de alucinacion: no se reportan evaluaciones de fidelidad; como cualquier modelo generativo multimodal, puede producir descripciones o respuestas incorrectas sobre imagenes y texto.
- La cuantizacion a 3,50 bpw introduce perdida de calidad frente al modelo base, aunque no se han publicado metricas que cuantifiquen esa degradacion.
- Longitud de contexto: el checkpoint esta configurado para 32k, por encima del cual no hay garantia de rendimiento.
- Idiomas: no listados; no se puede confirmar el soporte multilingue ni el rendimiento en castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; el checkpoint hereda la licencia del modelo base, y su ficha exige preservar los terminos originales en el archivo LICENSE.
- Dependencia de un ecosistema de inferencia propio (CUDAXceed / FITQ): el formato .fitq no es estandar de la comunidad, por lo que no podra cargarse directamente en vLLM, llama.cpp u Ollama salvo que exista soporte no documentado.
- El modelo base tiene 30B nominales pero los metadatos del Hub reportan 2.772.159.744 parametros de pesos completos, discrepancia que conviene verificar antes de dimensionar despliegues.
- Repositorio con 0 likes y 227 descargas en el momento de la consulta: ecosistema pequeno, sin comunidad de validacion.
- El autor publica los motores de inferencia y el cuantizador en sus propios repositorios; conviene auditar el codigo antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-FITQ-3.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Hub de inferencia CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y setup de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Fork AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Fork VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Fork TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Forks completos: https://github.com/wjsghk7664/VoltaXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/HopperXceed, https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Especificacion FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
