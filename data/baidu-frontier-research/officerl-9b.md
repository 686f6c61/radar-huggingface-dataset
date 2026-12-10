# baidu-frontier-research/OfficeRL-9B

## Resumen

OfficeRL-9B es un agente multimodal especializado en la edicion de documentos de oficina (Excel, Word y PowerPoint), desarrollado por Baidu Frontier Research. Se construye mediante ajuste fino por aprendizaje por refuerzo sobre el modelo base Qwen/Qwen3.5-9B, empleando el algoritmo DPPO-TV y recompensas deterministas calculadas sobre el formato OOXML subyacente de los ficheros Office. El modelo resuelve el problema de automatizar tareas de edicion estructurada de documentos donde la salida debe ser un fichero binario valido y verificable, no texto libre.

La relevancia del modelo radica en su enfoque de verificacion: en lugar de recompensar similitud textual, el entrenamiento valida el resultado abriendo el fichero generado y comprobando propiedades estructurales del OOXML. Esto lo hace interesante para pipelines de automatizacion documental donde la correccion formal del fichero es critica.

El modelo tiene 9.409.813.744 parametros (aproximadamente 9,4 mil millones), es de tipo image-text-to-text (procesa entradas de imagen y texto) y se distribuye bajo licencia Apache-2.0 sujeta a los terminos del modelo base. El repositorio ocupa 18,8 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-9B (tag qwen3_5) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0, sujeta a los terminos de Qwen/Qwen3.5-9B |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con capacidad image-text-to-text. Sobre esa base se aplica un ajuste fino por aprendizaje por refuerzo con el algoritmo DPPO-TV (variante de DPO/PPO con control de temperatura, segun la nomenclatura del autor). El conjunto de entrenamiento es OfficeRL-500, formado por 525 tareas sinteticas que abarcan Excel, Word y PowerPoint. La innovacion principal es el uso de recompensas deterministas sobre OOXML: el entorno abre el fichero generado y verifica su estructura interna, de modo que la senal de recompensa no depende de un juez textual sino de la validez formal del documento producido.

El entrenamiento y la evaluacion se realizan en un sandbox Docker unificado (OfficeRL Docker sandbox). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de las 525 tareas, ni si se aplicaron fases adicionales de RLHF o DPO aparte del esquema DPPO-TV.

## Capacidades

- Edicion y generacion de hojas de calculo (Excel): manipulacion de celdas, formulas y estructura de libro.
- Edicion de documentos de texto (Word): generacion y modificacion de contenido estructurado.
- Edicion de presentaciones (PowerPoint): creacion y ajuste de diapositivas.
- Procesamiento multimodal image-text-to-text: acepta entradas de imagen junto con texto.
- Soporte de tool calling / function calling, con parser de herramientas qwen3_coder en vLLM.
- Razonamiento multi-paso orientado a agentes: ejecucion de tareas de edicion en varios pasos dentro de un entorno.
- Capacidades multilingues limitadas a ingles y chino.
- Salida verificable en formato OOXML, lo que permite validacion automatica del resultado.

## Casos de uso

- Automatizacion de informes financieros en Excel: el modelo recibe una plantilla y datos y genera el libro con formulas y estructura correctas, validables abriendo el OOXML resultante.
- Generacion de presentaciones a partir de un brief: produce ficheros PPTX con diapositivas estructuradas, util para equipos que necesitan borradores rapidos y verificables.
- Procesamiento por lotes de documentos Word: rellena plantillas contractuales o informes con contenido generado y estructura consistente.
- Agente de escritorio en pipelines internos: integrado via vLLM con tool calling, orquesta acciones sobre ficheros Office en un entorno controlado.
- Validacion y correccion de documentos existentes: dado un fichero con errores estructurales, el modelo puede regenerar una version valida.
- Extraccion y transcripcion desde imagenes a documentos Office: gracias a su entrada image-text-to-text, convierte capturas o imagenes de tablas en hojas de calculo editables.
- Evaluacion comparativa de agentes documentales: sirve como referencia en benchmarks de edicion Office (SpreadsheetBench, PPT-Eval, WordEval, OmegaUse-OfficeVal).

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados en el sandbox Docker de OfficeRL con temperature = 1.0 y top_p = 1.0:

| Modelo | SpreadsheetBench Verif. | PPT-Eval (exito / media) | WordEval | OmegaUse-OfficeVal (comp. / dim1) | OfficeRL-Val-96 (score / SR) |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B | 60,0% | 50,0% / 68,3 | 19,6% | 6,2% / 87,0% | 60,1 / 33,3% |
| Qwen3.5-9B (base) | 42,0% | 32,5% / 57,8 | 13,1% | 5,3% / 78,0% | 39,5 / 21,6% |
| OfficeRL-9B | 60,8% | 52,5% / 70,3 | 19,8% | 7,4% / 80,0% | 60,7 / 35,4% |

OfficeRL-9B supera a su modelo base en todas las metricas y alcanza o supera al modelo mayor Qwen3.5-35B-A3B en SpreadsheetBench Verif., PPT-Eval y WordEval, aunque queda por debajo en la dimension dim1 de OmegaUse-OfficeVal (80,0% frente a 87,0%).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan aproximadamente 18,8 GB en precision original; en cuantizacion de 8 bits rondaria los 9-10 GB y en 4 bits unos 5-6 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: A100 40 GB o H100 para servir en precision completa con vLLM; una RTX 4090 (24 GB) puede alojar los pesos en bf16 justo al limite, con margen escaso para cache KV.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas en bf16 con contexto corto, o en 16 GB con cuantizacion (no publicada oficialmente).
- Opciones de despliegue: vLLM con `--enable-auto-tool-choice --tool-call-parser qwen3_coder` (comando indicado por el autor); otras opciones como llama.cpp, Ollama o TGI no estan documentadas en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OfficeRL-9B | 9,4 mil M | no disponible | Agente de edicion Office multimodal | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (base) | ~9 mil M | no disponible | Modelo multimodal generalista | segun Qwen | Hugging Face |
| Qwen3.5-35B-A3B | 35 mil M (MoE) | no disponible | Modelo multimodal mayor | segun Qwen | Hugging Face |

Frente al base Qwen3.5-9B, OfficeRL-9B mejora de forma clara en tareas Office (de 42,0% a 60,8% en SpreadsheetBench Verif.). Frente al modelo mayor Qwen3.5-35B-A3B, iguala o supera en varias metricas con un tercio de los parametros, lo que lo hace mas economico de desplegar. No se dispone de comparacion con otros agentes Office especializados en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre solo 525 tareas sinteticas (OfficeRL-500), lo que puede limitar la generalizacion a formatos o flujos Office no representados.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en contenido generado dentro de los documentos, aunque la estructura OOXML sea valida.
- La validacion por recompensa OOXML garantiza correccion formal, no necesariamente correccion semantica del contenido.
- No se publican cuantizaciones oficiales ni datos de contexto maximo, lo que complica el despliegue optimizado.
- Licencia Apache-2.0 sujeta a los terminos del modelo base Qwen/Qwen3.5-9B; conviene revisar dichos terminos para uso comercial.
- Despliegue recomendado con vLLM y parser especifico; otras herramientas pueden requerir ajustes no documentados.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baidu-frontier-research/OfficeRL-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Codigo y sandbox: https://github.com/baidu-frontier-research/OfficeRL
- Paper: OfficeRL: Training Office-Editing Agents via Verified Task Synthesis (referenciado en la model card; sin URL directa en la informacion disponible)
