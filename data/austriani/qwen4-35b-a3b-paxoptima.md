# Austriani/Qwen4-35B-A3B-PaxOptima

## Resumen

Qwen4-35B-A3B-PaxOptima es una cuantizacion GGUF de Qwen4-35B-A3B, el modelo base desarrollado por el equipo Qwen (Alibaba). El autor identificado como Austriani publica esta variante optimizada para el runtime ik_llama.cpp, con cuantizaciones de tipo IQK/Trellis y calibracion mediante imatrix, orientadas a preservar la calidad del modelo original con un coste de memoria reducido. Se distribuye bajo licencia Apache 2.0 y esta pensada para inferencia local y en servidores con GPUs de gama alta.

El modelo base emplea una arquitectura hibrida que combina atencion lineal (Gated DeltaNet) con atencion dispersa, un Mixture-of-Experts de 256 expertos (8 enrutados mas uno compartido), embedding de n-gramas, conexiones residuales con compuerta y decodificacion especulativa multi-token (MTP). Con 35B parametros totales y aproximadamente 3B activos por token, ofrece una ventana de contexto de hasta 1M tokens, lo que lo situa en la categoria de modelos long-context de gran escala con coste de computo por token contenido.

La relevancia de esta ficha radica en que PaxOptima es una publicacion reciente (diciembre de 2026) sin descargas ni interacciones registradas, cuyo valor practico depende de la fidelidad de la cuantizacion respecto al modelo base. Es un artefacto de despliegue, no un modelo entrenado desde cero: hereda las capacidades y limitaciones de Qwen4-35B-A3B y anade el trabajo de cuantizacion del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal (Gated DeltaNet) y atencion dispersa, MoE |
| Parametros totales | 35B (segun denominacion del modelo) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1M tokens (segun tags del modelo) |
| Tipos de cuantizacion | IQK / Trellis quant con imatrix (variantes concretas no disponibles) |
| Idiomas soportados | Ingles, chino, ruso, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para ik_llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen4-35B-A3B es un transformer hibrido que sustituye parte de las capas de atencion completa por atencion lineal basada en Gated DeltaNet, combinada con mecanismos de atencion dispersa para manejar secuencias largas con coste subcuadratico. El bloque de mezcla de expertos contiene 256 expertos, de los cuales se activan 8 enrutados mas un experto compartido por token, lo que da lugar a unos 3B parametros activos sobre un total de 35B. Incorpora ademas embedding de n-gramas, conexiones residuales con compuerta y cabeceras de prediccion multi-token (MTP) para decodificacion especulativa.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base dentro de los datos proporcionados. El artefacto PaxOptima no anade entrenamiento: es una conversion a GGUF con cuantizacion calibrada por imatrix y ajuste de tipos IQK/Trellis para el runtime ik_llama.cpp. El autor declara el objetivo de "KLD-leader", es decir, minimizar la divergencia KL respecto a los pesos originales en precision completa, aunque no se aportan mediciones que lo respalden en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Capacidades multilingues en ingles, chino y ruso, con soporte adicional declarado como multilingue.
- Razonamiento de multiples pasos y tareas de agente, segun las capacidades del modelo base.
- Soporte de tool calling y function calling heredado de Qwen4-35B-A3B (no verificado en la model card de esta variante).
- Decodificacion especulativa multi-token (MTP) para acelerar la generacion.
- Procesamiento de documentos largos y recuperacion de informacion en contextos extensos gracias a la ventana de 1M tokens.
- No se declaran capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Analisis de repositorios y documentacion extensa: con 1M tokens de contexto, el modelo puede ingerir bases de codigo completas o manuales tecnicos y responder preguntas cruzadas sin fragmentacion.
- Atencion al cliente automatizada: la ventana larga permite mantener historiales de conversacion y bases de conocimiento en el mismo contexto, reduciendo la perdida de informacion entre turnos.
- Generacion de codigo en produccion: el soporte de tool calling del modelo base permite integrarlo en pipelines de CI/CD para revision de parches, generacion de tests y explicacion de errores.
- Procesamiento de documentacion legal o financiera: la combinacion de contexto largo y capacidades multilingues facilita el analisis de contratos y expedientes en ingles, chino y ruso.
- Despliegue local en estaciones de trabajo con GPU de gama alta: al ser GGUF para ik_llama.cpp, permite ejecutar el modelo en hardware propio con cuantizaciones de bajo bit y calibracion imatrix.
- Investigacion sobre cuantizacion: sirve como referencia para estudiar la degradacion de calidad de tecnicas IQK/Trellis frente al modelo base en tareas de razonamiento y generacion larga.
- Asistentes de investigacion con corpus masivos: la ventana de 1M tokens permite cargar articulos, notas y transcripciones completas en una sola sesion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; para un modelo de 35B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 20-24 GB y las de 2-3 bits en torno a 12-16 GB, aunque estas cifras son estimaciones generales y no estan confirmadas para esta variante.
- GPU recomendadas: no especificadas por el autor; por tamano, cabria esperar A100 40/80 GB, H100 o RTX 4090 para cuantizaciones bajas.
- Cabe en GPU de consumo: probable en RTX 4090 y posiblemente en GPUs de 24 GB con cuantizaciones agresivas, sin confirmacion oficial.
- Opciones de despliegue: ik_llama.cpp es el runtime declarado; llama.cpp y Ollama podrian ser compatibles con GGUF estandar, sin verificar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-PaxOptima | 35B (3B activos) | 1M | Apache 2.0 | GGUF | Cuantizacion de Qwen4-35B-A3B para ik_llama.cpp |
| Qwen4-35B-A3B (base) | 35B (3B activos) | 1M | Apache 2.0 | safetensors | Modelo original en precision completa |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Artefacto de cuantizacion: la calidad final depende de la fidelidad de los tipos IQK/Trellis; el autor no publica mediciones de divergencia KL que respalden la afirmacion de "KLD-leader".
- Sin descargas ni validacion de la comunidad: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia externa de su comportamiento.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones especificas para esta variante.
- Cobertura idiomatica limitada: los idiomas declarados son ingles, chino y ruso; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B y de los pesos derivados.
- Compatibilidad de runtime: esta optimizado para ik_llama.cpp; otros runtimes pueden no soportar los tipos de cuantizacion empleados.
- Contexto de 1M tokens: la ventana larga no garantiza recuperacion fiable de informacion en posiciones lejanas; conviene validar con pruebas propias.
- Fecha de publicacion futura respecto a la mayoria de referencias: tratarse de un modelo de diciembre de 2026 limita la disponibilidad de documentacion y comparativas independientes.

## Enlaces

- Hugging Face: https://huggingface.co/Austriani/Qwen4-35B-A3B-PaxOptima
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
