# kataguru/Industry-Coder-27B-v2.0-GGUF

## Resumen

Industry-Coder-27B-v2.0-GGUF es una distribucion en formato GGUF del modelo Industry-Coder-27B-v2.0, publicado por el usuario kataguru en Hugging Face. Se trata de una adaptacion especializada en generacion de codigo orientada al ambito industrial, construida sobre el modelo base Qwen/Qwen3.8-27B, con 26.895.998.464 parametros totales (aproximadamente 26,9 mil millones). La version GGUF esta pensada para inferencia local en llama.cpp, LM Studio u Ollama.

El modelo esta marcado como **deprecated** por su propio autor. La model card indica que los ficheros de pesos de esta version han sido retirados para centrar el repositorio en las arquitecturas insignia actuales, y que ha sido sustituido por Industry-Coder-27B-v3.0, con mejoras en GPQA, LiveCodeBench v6, BFCL v4 y codificacion industrial PLC/CNC. Por tanto, esta ficha documenta un artefacto historico que no deberia emplearse en nuevos desarrollos.

La relevancia actual del modelo es limitada: se conserva como referencia para quienes ya lo integraron o para comparar con la version v3.0. Su licencia Apache 2.0 permite uso comercial, pero la retirada de pesos y la falta de soporte del autor desaconsejan su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.8-27B; pesos en GGUF) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repositorio GGUF, cuantizaciones concretas no listadas) |
| Idiomas soportados | fi, en, et, hu, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 60,6 GB |
| Pipeline declarado | image-text-to-text |
| Estado | deprecated (sustituido por v3.0) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la model card proporcionada. El modelo deriva del base Qwen/Qwen3.8-27B, por lo que hereda la arquitectura transformer de dicha familia, aunque no se especifican el tipo exacto de atencion, el numero de capas ni la configuracion de cabezas. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset de ajuste ni si se aplicaron tecnicas de RLHF, DPO o destilacion.

La unica innovacion tecnica explicitamente mencionada es la orientacion del ajuste hacia tareas de codigo industrial (PLC/CNC) y evaluaciones de codigo y agentes (LiveCodeBench v6, BFCL v4, GPQA) en la version sucesora v3.0. Para esta v2.0 no se aportan detalles adicionales sobre el proceso de entrenamiento ni sobre posibles tecnicas de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y codigo, con especializacion declarada en codigo industrial (PLC/CNC segun la model card de la version sucesora).
- Razonamiento y respuesta a preguntas de dominio cientifico-tecnico (referencia a GPQA en la version v3.0; para v2.0 no se detalla).
- Evaluacion de codigo en escenarios tipo LiveCodeBench (mencionado para v3.0).
- Soporte de function calling / tool calling segun BFCL (mencionado para v3.0; no confirmado para v2.0).
- Capacidades multilingues limitadas a finlandes, ingles, estonio, hungaro y turco.
- El pipeline declarado es image-text-to-text, lo que sugiere algun tipo de entrada multimodal, aunque no se detalla en la informacion disponible.
- No se documentan modos de razonamiento extendido (thinking mode), audio ni otras capacidades especiales para esta version.

## Casos de uso

- **Asistencia a desarrolladores de automatizacion industrial:** el modelo puede generar y revisar fragmentos de logica de control para PLC y codigo CNC, aprovechando su ajuste especifico en este dominio. Adecuado para prototipado de logica de maquina, aunque la retirada de pesos limita su uso continuado.
- **Generacion de codigo en pipelines locales:** al distribuirse en GGUF, puede ejecutarse en llama.cpp u Ollama dentro de entornos con requisitos de privacidad, sin enviar codigo a la nube. Util para equipos que procesan codigo propietario de plantas industriales.
- **Autocompletado y revision de codigo en IDE:** integrable como backend local en asistentes de editor para sugerencias de codigo y explicaciones, con la ventaja de no requerir conectividad externa.
- **Traduccion tecnica entre idiomas nordicos y turco:** su cobertura de fi, et, hu, tr y en permite asistir en documentacion tecnica multilingue para equipos industriales de esas regiones.
- **Evaluacion comparativa de modelos de codigo:** util como referencia historica para comparar con la v3.0 en tareas de codigo industrial y function calling, dado que el autor cita mejoras medibles en BFCL v4 y LiveCodeBench v6.
- **Prototipado de agentes con tool calling:** si se confirma el soporte de function calling heredado del base, podria emplearse en flujos de agente para consultar APIs de fabrica o bases de datos de mantenimiento, aunque la falta de soporte del autor lo hace arriesgado en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para la version v2.0. La model card unicamente menciona que la version v3.0 mejora en GPQA, LiveCodeBench v6, BFCL v4 y codificacion PLC/CNC, sin cifras concretas.

## Requisitos de hardware

- **VRAM estimada:** con ~26,9 B parametros, en cuantizacion Q4 se requieren aproximadamente 15-17 GB de VRAM; en Q8 en torno a 28-30 GB; en FP16 unos 54 GB. El repositorio ocupa 60,6 GB, lo que sugiere que incluye varias cuantizaciones.
- **GPU recomendadas:** A100 40/80 GB o H100 para FP16; RTX 4090 (24 GB) o RTX 3090 para Q4/Q5; GPUs con 16 GB solo para cuantizaciones bajas (Q3 o inferiores) con posible offloading.
- **Consumer GPU:** si cabe en RTX 4090 y RTX 3090 en cuantizaciones Q4, y en GPUs de 16 GB con cuantizaciones agresivas.
- **Despliegue:** llama.cpp, LM Studio, Ollama (formato GGUF). Para servidor, vLLM o TGI requeririan conversion desde GGUF o pesos originales, no incluidos en este repo.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| Industry-Coder-27B-v2.0 (este) | ~26,9 B | no disponible | Apache 2.0 | deprecated | Pesos retirados |
| Industry-Coder-27B-v3.0 | no disponible | no disponible | Apache 2.0 (presumible) | activo | Mejoras en GPQA, LiveCodeBench v6, BFCL v4, PLC/CNC |
| Qwen/Qwen3.8-27B (base) | ~27 B (presumible) | no disponible | no disponible | activo | Modelo base del que deriva |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- **Estado deprecated:** el autor ha retirado los pesos y recomienda migrar a la v3.0; no habra mantenimiento ni correcciones.
- **Riesgo de alucinacion:** no se documentan evaluaciones de fiabilidad ni tasas de alucinacion.
- **Cobertura idiomatica limitada:** solo fi, en, et, hu y tr; el castellano no esta declarado como soportado.
- **Contexto desconocido:** se desconoce la ventana de contexto, lo que impide planificar tareas de contexto largo.
- **Pipeline declarado incoherente:** figura image-text-to-text pero el repositorio es GGUF de un modelo de codigo; conviene verificar antes de asumir capacidades de vision.
- **Licencia:** Apache 2.0 permite uso comercial, pero la retirada de pesos y la falta de soporte hacen desaconsejable su uso en produccion.
- **Sin benchmarks publicados:** no es posible validar su calidad frente a alternativas con datos objetivos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kataguru/Industry-Coder-27B-v2.0-GGUF
- Version sucesora GGUF: https://huggingface.co/kataguru/Industry-Coder-27B-v3.0-GGUF
- Version sucesora NVFP4: https://huggingface.co/kataguru/Industry-Coder-27B-v3.0-NVFP4
- Perfil del autor: https://huggingface.co/kataguru
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
