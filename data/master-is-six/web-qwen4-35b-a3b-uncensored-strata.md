# master-is-six/Web-Qwen4-35B-A3B-Uncensored-Strata

## Resumen

Web-Qwen4-35B-A3B-Uncensored-Strata es un modelo derivado del Qwen4-35B-A3B de Alibaba, publicado por el usuario master-is-six en Hugging Face. Se presenta como un ajuste orientado a tareas de agente web, generacion de frontend (HTML, CSS, WebGL, Three.js) y codigo de interfaz de usuario, con un proceso de post-entrenamiento propio y una variante "uncensored" que relaja los filtros de rechazo del modelo base. El modelo hereda la arquitectura MoE del Qwen4-35B-A3B, aunque los pesos safetensors disponibles en el repositorio suman 20.480.395.008 parametros, un dato que no coincide con la nomenclatura "35B-A3B" del nombre.

El repositorio se distribuye principalmente en formato GGUF bajo la libreria "strata", lo que sugiere un enfoque de inferencia local optimizada. Declara capacidades multimodales (pipeline image-text-to-text) y soporte de multi-token prediction (MTP), ademas de estar etiquetado como modelo de referencia mejorada. Su relevancia actual es limitada: cuenta con cero descargas y cero likes, esta restringido mediante gate y no dispone de documentacion tecnica publica verificable.

La licencia declarada es Apache 2.0, lo que en principio permitiria uso comercial, pero la ausencia de model card detallada, benchmarks y datos de entrenamiento hace que cualquier evaluacion de produccion deba tratarse con cautela y verificacion empirica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) derivada de Qwen4-35B-A3B; detalles no disponibles |
| Parametros totales | 20.480.395.008 (segun safetensors); la nomenclatura indica 35B |
| Parametros activos | no disponible (el nombre sugiere A3B, es decir, ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio distribuye cuantizaciones en este formato); niveles concretos no disponibles |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte del Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) segun la nomenclatura del nombre, y ha sido sometido a un post-entrenamiento por parte de master-is-six sobre una variante previa denominada Web-Qwen4-35B-A3B-Uncensored. Las etiquetas indican especializacion en agente web, frontend, WebGL, Three.js, coding y UI, ademas de soporte multimodal (image-text-to-text) y multi-token prediction (MTP).

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni los detalles del proceso de "uncensoring". Tampoco hay documentacion sobre innovaciones tecnicas concretas mas alla de las heredadas del modelo base. Todo lo relativo al pipeline de post-entrenamiento debe considerarse no disponible.

## Capacidades

- Generacion de texto y codigo orientado a frontend: HTML, CSS, JavaScript y frameworks de interfaz.
- Generacion de escenas y shaders WebGL y Three.js, segun las etiquetas del repositorio.
- Razonamiento multi-paso orientado a tareas de agente web (web-agent).
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text).
- Multi-token prediction (MTP) como mecanismo de decodificacion.
- Soporte multilingue limitado a ingles y chino.
- Modo "uncensored": menor tendencia al rechazo en comparacion con el modelo base, sin documentacion de como se logro.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Generacion de interfaces web a partir de descripciones: el modelo puede producir markup y estilos para prototipos de UI, aprovechando su especializacion declarada en frontend y coding.
- Creacion de escenas 3D interactivas: generacion de codigo Three.js y shaders WebGL para demos y prototipos de visualizacion en navegador.
- Agentes de automatizacion web: el etiquetado web-agent sugiere uso en flujos de navegacion y extraccion guiada, aunque requiere validacion empirica por falta de benchmarks.
- Asistente de desarrollo en local: al distribuirse en GGUF, puede desplegarse con llama.cpp u Ollama en estaciones de trabajo para autocompletado y generacion de codigo de UI.
- Prototipado multimodal: al aceptar entrada imagen-texto, puede emplearse para describir capturas de interfaz y proponer cambios de maquetacion.
- Experimentacion en investigacion sobre alineacion: la variante "uncensored" permite estudiar el comportamiento del modelo sin filtros de rechazo en entornos controlados.
- Generacion bilingue ingles-chino para documentacion tecnica de producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 20.480 millones de parametros en safetensors, la inferencia en fp16 requeriria del orden de 40 GB o mas, y en cuantizaciones GGUF de 4 bits podria situarse en torno a 12-15 GB, aunque son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponibles. Por tamano, un despliegue en precision completa requeriria A100 80 GB o H100; las cuantizaciones GGUF podrian caber en RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU de consumo: probablemente en cuantizaciones GGUF agresivas, sin confirmar.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; vLLM y TGI solo si se confirma compatibilidad con los pesos safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored-Strata | 20,48B (safetensors) | no disponible | Apache 2.0 | Gate en HF, 0 descargas | Derivado especializado en web/frontend |
| Qwen4-35B-A3B (base) | 35B nominales, MoE | no disponible | Apache 2.0 | Publico en HF | Modelo original de Alibaba |
| Web-Qwen4-35B-A3B-Uncensored | no disponible | no disponible | Apache 2.0 | Publico en HF | Variante previa del mismo autor |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de model card, benchmarks y documentacion de entrenamiento: imposible verificar las capacidades declaradas.
- La variante "uncensored" implica un mayor riesgo de generar contenido inapropiado, ofensivo o danino; no se documenta el metodo de relajacion de filtros.
- Riesgo elevado de alucinacion en tareas de codigo y agentes web sin validacion empirica.
- Discrepancia entre el nombre (35B-A3B) y los parametros reales en safetensors (20,48B): conviene verificar la configuracion antes de desplegar.
- Soporte idiomatico limitado a ingles y chino; el castellano no esta declarado.
- Repositorio con gate: requiere aceptar condiciones y disponibilidad restringida.
- Cero descargas y cero likes: sin validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante "uncensored" exige revision legal y de cumplimiento propia.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante previa: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
