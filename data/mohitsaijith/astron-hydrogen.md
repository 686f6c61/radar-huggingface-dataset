# mohitsaijith/Astron-Hydrogen

## Resumen

Astron Hydrogen es un modelo multimodal de 4.000 millones de parametros desarrollado por el usuario mohitsaijith, obtenido mediante ajuste supervisado (SFT) sobre el modelo base google/gemma-3-4b-it. El ajuste se realizo con trazas de razonamiento curadas y destiladas de modelos NVIDIA Nemotron (Ultra, Super y Nano), filtradas para reducir alucinaciones. El resultado es un modelo que conserva las capacidades nativas de vision de la arquitectura Gemma 3 y anade cadenas de razonamiento paso a paso.

Su relevancia radica en que combina razonamiento explicito con entrada imagen-texto en un tamano de 4B parametros, lo que permite inferencia local de baja latencia en GPU de consumo y hardware de borde. Ademas, al mantener la arquitectura Gemma 3, los proyectores de vision `mmproj` en formato GGUF funcionan directamente en llama.cpp y runners compatibles, lo que facilita su despliegue cuantizado sin perder el razonamiento encadenado.

El modelo se publica bajo licencia Apache 2.0 (sujeta a los terminos de uso de Gemma), con fecha de creacion en diciembre de 2026 y sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Gemma 3 (image-text-to-text) |
| Parametros totales | 4B (4.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (se menciona Q4_K_M como ejemplo); bfloat16 en transformers |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (sujeta a Gemma Terms of Use) |
| Formato de pesos | safetensors, GGUF (con soporte mmproj) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-3-4b-it, un transformer multimodal de 4B parametros con capacidad nativa de procesamiento de imagen y texto. Sobre esa base se aplico un ajuste supervisado (SFT) utilizando trazas de razonamiento destiladas de modelos NVIDIA Nemotron (Ultra, Super y Nano), filtradas especificamente para eliminar alucinaciones. No se indica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La innovacion principal es la preservacion de las capacidades de vision de Gemma 3 mientras se incorpora razonamiento encadenado paso a paso. El modelo mantiene compatibilidad con los proyectores de vision `mmproj` de Gemma 3 4B, de modo que en llama.cpp y runners compatibles se puede ejecutar razonamiento visual con pesos cuantizados. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa en la informacion proporcionada.

## Capacidades

- Generacion de texto con razonamiento paso a paso (cadenas de pensamiento).
- Razonamiento multimodal: interpretacion de imagenes combinada con texto (image-text-to-text).
- Capacidades matematicas y de resolucion de problemas, orientadas por las trazas de razonamiento destiladas.
- Compatibilidad con `mmproj` en llama.cpp para inferencia visual cuantizada.
- Ajuste optimizado para razonamiento; no incluye plantillas nativas de tool calling ni function calling en esta version.
- Soporte multilingue limitado al ingles (idioma declarado: en).
- Modo think mediante etiquetas think en las trazas de razonamiento.

## Casos de uso

- Razonamiento visual local en hardware de consumo: el modelo puede analizar imagenes y explicar su razonamiento paso a paso usando llama-mtmd-cli con pesos GGUF cuantizados y el archivo mmproj de Gemma 3 4B, lo que permite desplegarlo en portatiles con GPU modesta.
- Asistencia educativa en matematicas y fisica: la cadena de razonamiento explicita lo hace adecuado para resolver problemas como calculos de velocidad, proporciones o ecuaciones mostrando los pasos intermedios, util en tutores automatizados.
- Analisis de documentos con imagenes: al combinar vision y razonamiento, puede procesar capturas de tablas, diagramas o graficos y justificar la interpretacion de los datos extraidos.
- Prototipado de agentes de razonamiento en investigacion: sirve como modelo ligero para experimentar con destilacion de trazas de razonamiento y evaluar el impacto del filtrado de alucinaciones en modelos pequenos.
- Inferencia en el borde (edge computing): con 4B parametros y cuantizacion Q4_K_M, es viable en dispositivos con VRAM limitada para tareas de clasificacion visual con justificacion.
- Generacion de explicaciones tecnicas a partir de imagenes: por ejemplo, describir el estado de un componente en una fotografia y detallar el diagnostico paso a paso en entornos de mantenimiento.
- Evaluacion comparativa de tecnicas de destilacion: investigadores pueden compararlo con el Gemma 3 4B IT original para medir la mejora en razonamiento y el coste en capacidades generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en bfloat16 (4B parametros mas activaciones y el procesador de vision); en torno a 2,5-3 GB con cuantizacion GGUF Q4_K_M.
- GPU recomendadas: A100, H100 o L40S para servidor; RTX 4090, RTX 3090 o RTX 4080 para estaciones de trabajo.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM o mas usando cuantizacion Q4_K_M; en bfloat16 requiere al menos 10-12 GB para margen de contexto.
- Opciones de despliegue: transformers (Python, con Gemma3ForConditionalGeneration y AutoProcessor), llama.cpp (llama-mtmd-cli con mmproj para vision), runners GGUF compatibles. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Astron Hydrogen | 4B | no disponible | si (mmproj) | apache-2.0 | Razonamiento destilado de Nemotron sobre Gemma 3 4B IT |
| google/gemma-3-4b-it | 4B | no disponible | si | Gemma Terms of Use | Modelo base original, sin destilacion de razonamiento |
| Qwen2.5-VL-3B | 3B | no disponible | si | Apache 2.0 (segun familia Qwen2.5) | Alternativa multimodal pequena de Alibaba |
| Llama 3.2 3B | 3B | no disponible | no | Llama Community License | Solo texto, sin vision |

La comparativa se limita a caracteristicas conocidas de los modelos base; no hay datos de benchmarks publicados para Astron Hydrogen que permitan comparar rendimiento numerico.

## Limitaciones y advertencias

- Al ser un modelo de 4B parametros, el razonamiento matematico multi-paso complejo y las consultas factuales de nicho pueden producir errores ocasionales, segun reconoce el autor.
- El ajuste se centro en razonamiento puro; no incluye plantillas nativas de tool calling ni function calling, lo que limita su uso directo en pipelines de agentes que dependan de esas capacidades.
- Solo soporta ingles de forma declarada; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a modelos de este tamano, mitigado parcialmente por el filtrado de las trazas de entrenamiento pero no eliminado.
- La licencia Apache 2.0 esta sujeta a los terminos de uso de Gemma del modelo base, por lo que el uso comercial debe verificar el cumplimiento de dichos terminos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria ni evaluaciones independientes publicadas.
- No se dispone de informacion sobre la longitud de contexto efectiva ni sobre sesgos especificos documentados.

## Enlaces

- Hugging Face: https://huggingface.co/mohitsaijith/Astron-Hydrogen
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Repositorio llama.cpp (referenciado para inferencia GGUF con mmproj): https://github.com/ggml-org/llama.cpp
