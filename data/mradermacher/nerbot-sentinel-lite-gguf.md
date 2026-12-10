# mradermacher/nerbot-sentinel-lite-GGUF

## Resumen

Nerbot Sentinel Lite es un modelo de lenguaje orientado a ciberseguridad y razonamiento, desarrollado por el colectivo nerdados y distribuido en formato GGUF por mradermacher. Se presenta como un modelo multimodal con capacidades de razonamiento explicito (modo thinking) y etiquetado dentro de la familia "gemma-4", lo que sugiere una base arquitectonica derivada de la familia Gemma, aunque la model card no lo confirma de forma explicita. Cuenta con aproximadamente 4.630 millones de parametros totales, lo que lo situa en el segmento de modelos compactos aptos para despliegue en hardware de consumo.

El modelo se distribuye bajo la licencia nerdados-community-license y soporta cuatro idiomas: ingles, portugues, castellano y frances. Su enfoque declarado en ciberseguridad ("sentinel") y su soporte multimodal lo orientan a tareas de analisis de contenido, clasificacion de riesgos y asistencia en flujos de trabajo de seguridad, si bien la informacion publica disponible es muy limitada y no incluye detalles sobre el dataset de entrenamiento ni resultados de evaluacion.

La relevancia de esta ficha radica en documentar de forma rigurosa lo que se sabe y lo que no se sabe del modelo, dado que la model card original es escasa y el repositorio GGUF no aporta informacion adicional mas alla de los artefactos de cuantizacion. Cualquier evaluacion en produccion deberia acompanarse de pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card menciona "gemma-4" en tags, sin confirmacion arquitectonica) |
| Parametros totales | 4.628.569.635 (~4,63 mil millones) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; ademas mmproj-f16 y mmproj-Q8_0 para el componente multimodal |
| Idiomas soportados | Ingles (en), portugues (pt), castellano (es), frances (fr) |
| Licencia | nerdados-community-license (licencia "other", con enlace a LICENSE en el repo base) |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en formato transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Los tags de la model card incluyen "gemma-4", "multimodal" y "thinking", lo que apunta a una base derivada de la familia Gemma con un componente de proyeccion multimodal (los archivos mmproj en el repo GGUF confirman la presencia de un encoder o proyector para entradas no textuales). No se especifica si emplea atencion lineal, decodificacion especulativa ni otras innovaciones.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. La unica referencia al proceso de cuantizacion es que mradermacher ha generado cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) y que no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion. El repo base es nerdados/nerbot-sentinel-lite, del que este repositorio es una conversion a GGUF.

## Capacidades

- Generacion de texto y razonamiento: el tag "reasoning" y "thinking" sugiere soporte de modo de razonamiento explicito con etiquetas think, aunque no se detalla su funcionamiento.
- Capacidades multimodales: la presencia de archivos mmproj indica soporte de entrada de imagenes (o al menos de un proyector multimodal), si bien no se especifica que modalidades exactas cubre.
- Enfoque en ciberseguridad: el tag "cybersecurity" y el nombre "sentinel" apuntan a un ajuste orientado a tareas de seguridad, sin que se documenten las tareas concretas.
- Multilinguismo: soporte declarado de ingles, portugues, castellano y frances.
- Compatibilidad con vLLM: el tag "vllm" sugiere que el modelo base puede servirse con este motor, aunque no se detalla la configuracion.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible de forma explicita, aunque el modo thinking podria habilitarlo.
- Capacidades de audio o vision detalladas: no disponible.

## Casos de uso

- Analisis de contenido sospechoso en pipelines de seguridad: el modelo puede clasificar y resumir texto (correos, logs, alertas) en flujos de triaje, aprovechando su orientacion a ciberseguridad y su capacidad de razonamiento.
- Asistencia en respuesta a incidentes: con un contexto no documentado pero presumiblemente suficiente para conversaciones multi-turno, puede ayudar a redactar informes y resumir hallazgos de un incidente.
- Revision de configuraciones y politicas: dado su enfoque "sentinel", puede emplearse para revisar reglas de firewall, politicas de acceso o configuraciones en busca de incoherencias, siempre con supervision humana.
- Soporte multilingue en equipos de seguridad: al cubrir en, pt, es y fr, puede atender consultas y generar documentacion en los cuatro idiomas para equipos distribuidos.
- Procesamiento de capturas o documentacion con componente visual: el proyector multimodal permite, en principio, incorporar imagenes (por ejemplo, capturas de paneles o diagramas) en el analisis, aunque la funcionalidad concreta no esta documentada.
- Despliegue en entornos con hardware limitado: las cuantizaciones Q4_K_M (3,5 GB) y Q5_K_M (3,7 GB) permiten ejecutar el modelo en GPU de consumo o incluso en CPU, lo que facilita prototipos locales de asistencia en seguridad sin depender de la nube.
- Generacion de documentacion tecnica y resumenes: su tamano compacto y su soporte multilingue lo hacen util para tareas de resumen y redaccion en entornos con recursos restringidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~3,1 GB
  - Q4_K_M / Q4_K_S: ~3,5 GB
  - Q5_K_M / Q5_K_S: ~3,7 GB
  - Q6_K: ~3,9 GB
  - Q8_0: ~5,0 GB
  - f16: ~9,4 GB
  - Componente multimodal adicional: ~0,7 GB (mmproj-Q8_0) o ~1,1 GB (mmproj-f16)
- GPU recomendadas: para cuantizaciones Q4-Q5 basta una GPU de consumo con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 2070). Para f16 se recomienda una GPU con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080) o una A100/H100 si se busca throughput alto.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones Q4-Q5 con margen para contexto moderado.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM para el modelo base en formato transformers (segun el tag "vllm"); TGI no confirmado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a parametros, contexto y licencia. Se incluyen alternativas genericas de tamano similar; los datos de contexto y rendimiento de estas alternativas no se han verificado en la informacion proporcionada y se marcan como no disponibles cuando corresponde.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| nerbot-sentinel-lite | ~4,63 B | No disponible | nerdados-community-license | GGUF, transformers |
| Gemma 2 2B (referencia de familia) | ~2,6 B | No disponible en esta ficha | Gemma license | GGUF, transformers |
| Qwen2.5 3B (referencia de tamano) | ~3,1 B | No disponible en esta ficha | Apache 2.0 (segun version) | GGUF, transformers |
| Phi-3-mini (referencia de tamano) | ~3,8 B | No disponible en esta ficha | MIT | GGUF, transformers |

La comparativa es orientativa: no se han podido contrastar benchmarks ni contextos reales, y la licencia "nerdados-community-license" es menos conocida que las de los modelos citados, lo que anade incertidumbre para uso comercial.

## Limitaciones y advertencias

- Informacion publica muy escasa: la model card no documenta arquitectura, datos de entrenamiento, contexto ni evaluaciones, lo que impide validar sus capacidades declaradas.
- Riesgo de alucinacion: sin benchmarks ni documentacion de alineamiento, no puede descartarse un riesgo elevado de respuestas incorrectas, especialmente en dominios de seguridad donde los errores tienen consecuencias.
- Licencia restrictiva o poco clara: la nerdados-community-license es una licencia "other" con terminos no resumidos en esta ficha; debe revisarse el archivo LICENSE del repo base antes de cualquier uso comercial.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no es posible evaluar sesgos linguisticos, culturales o de dominio.
- Cobertura limitada de idiomas: solo se declaran en, pt, es y fr; otros idiomas pueden degradar el rendimiento.
- Componente multimodal sin documentar: se desconoce que tipos de imagen soporta y con que calidad.
- Modo thinking sin especificacion: no se detalla como se activa ni como afecta al consumo de tokens.
- Uso en produccion de seguridad: no debe desplegarse como unico mecanismo de decision en tareas criticas sin validacion humana y pruebas propias.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni de validacion externa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/nerbot-sentinel-lite-GGUF
- Modelo base: https://huggingface.co/nerdados/nerbot-sentinel-lite
- Pagina de descargas del autor: https://hf.tst.eu/model#nerbot-sentinel-lite-GGUF
- Repositorio de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- README de referencia sobre GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
