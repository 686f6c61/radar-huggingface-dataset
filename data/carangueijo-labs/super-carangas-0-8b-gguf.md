# Carangueijo-Labs/Super-Carangas-0.8B-GGUF

## Resumen

Super-Carangas-0.8B-GGUF es la distribucion en formato GGUF del modelo base Super-Carangas-0.8B, desarrollado por Carangueijo-Labs. Se trata de un modelo conversacional pequeno, con 752.393.024 parametros (aproximadamente 0,8B), pensado para ejecucion local en dispositivos con recursos limitados: telefonos moviles, portatiles y equipos de escritorio sin GPU dedicada. El modelo esta orientado al portugues de Brasil (pt-br) y al ingles.

La relevancia de esta publicacion radica en que ofrece cuantizaciones oficiales listas para usar con llama.cpp, Ollama, LM Studio y runtimes moviles como PocketPal, Layla o MLC. El repositorio incluye dos variantes: Q4_K_M (489 MB), recomendada para uso diario en movil y portatil, y Q8_0 (774 MB), con calidad casi identica a BF16. La licencia Apache-2.0 permite uso comercial sin restricciones significativas.

Al tratarse de un modelo de menos de mil millones de parametros, su utilidad principal es la inferencia en el borde (edge), prototipado rapido y tareas conversacionales sencillas en portugues, no el razonamiento complejo ni el codigo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 752.393.024 (~0,8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (489 MB), Q8_0 (774 MB) |
| Idiomas soportados | Portugues (pt, pt-br), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (base en safetensors segun el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Super-Carangas-0.8B: no se especifica si es un transformer decoder-only, ni el numero de capas, dimensiones de atencion o tipo de tokenizador. Tampoco se publican datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico verificable es el tamano de pesos (752.393.024 parametros) y que el modelo se distribuye en GGUF, lo que implica compatibilidad con el formato de llama.cpp y sus derivados. El modelo base esta etiquetado como conversacional y multilingue (pt/en). Cualquier afirmacion sobre innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, mezcla de expertos) no esta respaldada por la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil e ingles.
- Soporte de conversaciones multi-turno (etiqueta `conversational` en el Hub).
- Ejecucion local en llama.cpp, Ollama y LM Studio.
- Compatibilidad con runtimes moviles (PocketPal, Layla, MLC) gracias a las cuantizaciones Q4_K_M y Q8_0.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Asistente conversacional en movil sin conexion: con la cuantizacion Q4_K_M (489 MB) el modelo cabe en la memoria de un telefono de gama media y puede atender conversaciones basicas en portugues mediante PocketPal o Layla, sin enviar datos a la nube.
- Prototipado rapido de chatbots en portugues: un desarrollador puede levantar un endpoint local con `ollama run hf.co/Carangueijo-Labs/Super-Carangas-0.8B-GGUF:Q4_K_M` en minutos para validar flujos conversacionales antes de invertir en un modelo mayor.
- Generacion de texto auxiliar en aplicaciones de escritorio: tareas como resumenes cortos, reescritura de frases o respuestas sugeridas en portugues, ejecutadas en CPU con llama.cpp sin GPU dedicada.
- Educacion y experimentacion: modelo de bajo coste para aprender a desplegar LLM con llama.cpp, comparar cuantizaciones Q4_K_M frente a Q8_0 y medir el impacto en calidad y latencia.
- Filtrado o clasificacion ligera de texto en portugues: dado su tamano reducido, puede usarse como primera etapa para etiquetar o enrutar mensajes antes de pasar a un modelo mayor.
- Inferencia en el borde en entornos sin red: escenarios de campo, kioscos o dispositivos embebidos donde se requiere un modelo conversacional en portugues y no hay conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,5 GB con Q4_K_M y 0,8 GB con Q8_0, mas el overhead del runtime (tipicamente 0,2-0,5 GB adicionales).
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090) puede ejecutarlo con holgura, pero no es necesario.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM; tambien en CPU y en telefonos moviles.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ...:Q4_K_M -cnv`), Ollama (`ollama run hf.co/...`), LM Studio, PocketPal, Layla y MLC.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se situa en la categoria de LLM sub-1B para ejecucion local, pero no es posible establecer comparaciones cuantitativas rigurosas con alternativas como Qwen2.5-0.5B, SmolLM2-360M o Gemma-2-2B sin datos de rendimiento publicados.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| Super-Carangas-0.8B | 752M | no disponible | Apache-2.0 | Si (Q4_K_M, Q8_0) |
| Alternativas sub-1B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar orientado a portugues de Brasil, el comportamiento en otras variantes del portugues o en ingles puede ser desigual.
- Riesgo de alucinacion: elevado en un modelo de 0,8B; no es adecuado para tareas que requieran precision factual sin verificacion.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada; el soporte se limita a portugues e ingles, sin cobertura documentada de castellano ni de otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: no hay benchmarks publicados, el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y la model card es minima (solo tabla de cuantizaciones e instrucciones de ejecucion). No se documenta soporte de tool calling, agentes ni contexto largo, por lo que no se recomienda para pipelines de produccion que dependan de esas capacidades.
- La informacion sobre arquitectura, entrenamiento y contexto es inexistente en la documentacion disponible; cualquier evaluacion tecnica profunda requiere consultar el modelo base o contactar con el autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Carangueijo-Labs/Super-Carangas-0.8B-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Super-Carangas-0.8B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
