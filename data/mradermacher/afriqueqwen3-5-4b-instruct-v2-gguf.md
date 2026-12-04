# mradermacher/AfriqueQwen3.5-4B-Instruct-v2-GGUF

## Resumen

AfriqueQwen3.5-4B-Instruct-v2-GGUF es la distribucion en formato GGUF del modelo AfriqueQwen3.5-4B-Instruct-v1, desarrollado originalmente por el grupo McGill-NLP. Se trata de un modelo conversacional de aproximadamente 4.205 millones de parametros (4,2 mil millones) derivado de la familia Qwen3.5, ajustado para tareas de instruccion. La version que nos ocupa ha sido cuantizada y publicada por mradermacher, un conocido distribuidor de cuantizaciones GGUF para la comunidad de inferencia local.

El modelo resuelve el problema de ejecutar un LLM de 4B parametros en hardware de consumo mediante cuantizaciones que van desde 2,0 GB (Q2_K) hasta 8,5 GB (f16), lo que permite desplegarlo en GPUs de gama media e incluso en CPU. La relevancia actual radica en su licencia permisiva CC-BY-4.0 y en la disponibilidad de un proyector multimodal (mmproj), lo que sugiere capacidades de vision integradas.

La informacion publica disponible es limitada: la model card del repositorio GGUF se centra exclusivamente en los aspectos de cuantizacion y no detalla la arquitectura interna, los datos de entrenamiento ni los benchmarks del modelo base. Esta ficha refleja unicamente los datos verificables proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, detalles no disponibles) |
| Parametros totales | 4.205.751.296 (4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (segun la model card) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1, un ajuste de instruccion sobre la familia Qwen3.5 con 4,2 mil millones de parametros. La nomenclatura "Afrique" sugiere un enfoque en contextos o lenguas africanas, aunque la model card declara unicamente el idioma ingles. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o SFT en el ajuste de instruccion.

La innovacion tecnica documentada en este repositorio es la cuantizacion: mradermacher proporciona tanto cuantizaciones estaticas (este repo) como cuantizaciones ponderadas con imatrix (repositorio separado -i1-GGUF). La presencia de ficheros mmproj-Q8_0 y mmproj-f16 indica que el modelo base incorpora un codificador multimodal para procesamiento de imagenes, aunque no se detalla su arquitectura.

## Capacidades

- Generacion de texto conversacional en ingles (formato instruct).
- Procesamiento multimodal: los ficheros mmproj confirman soporte de entrada de imagenes, aunque no se documenta el alcance exacto.
- Ajuste para instrucciones y dialogos multi-turno (sufijo -Instruct).
- Inferencia local eficiente gracias a las cuantizaciones GGUF.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades de tool calling, agentes o razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado; el nombre "Afrique" sugiere posible cobertura adicional no confirmada.
- Modo thinking: no disponible.

## Casos de uso

- Asistentes conversacionales locales: el modelo puede ejecutarse en una GPU de consumo con cuantizacion Q4_K_M (2,8 GB), permitiendo chatbots privados sin conexion a la nube.
- Procesamiento de documentos con imagenes: gracias al proyector mmproj, puede integrarse en pipelines de extraccion de informacion de capturas, formularios o figuras.
- Prototipado rapido de aplicaciones LLM: su tamano de 4B y su licencia CC-BY-4.0 lo hacen adecuado para pruebas de concepto antes de escalar a modelos mayores.
- Despliegue en dispositivos de borde: las cuantizaciones Q2_K y Q3 permiten ejecucion en CPU o GPUs integradas con poca VRAM.
- Generacion de texto asistida en ingles: redaccion, resumen y reescritura en entornos donde no se requiere multilingue.
- Educacion e investigacion: modelo ligero para experimentos academicos sobre ajuste fino o evaluacion de cuantizaciones, dado su reducido coste computacional.
- Filtrado y clasificacion de contenido: con contexto suficiente (no documentado) podria usarse para moderacion o etiquetado en lotes mediante llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~2,0 GB
  - Q3_K_M: ~2,4 GB
  - Q4_K_M: ~2,8 GB
  - Q5_K_M: ~3,2 GB
  - Q6_K: ~3,6 GB
  - Q8_0: ~4,6 GB
  - f16: ~8,5 GB
- Sumar aproximadamente 0,1 GB adicionales si se usa el proyector multimodal (mmproj).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para cuantizaciones Q4/Q5 (GTX 1650, RTX 3050, RTX 4060); 6-8 GB para Q6/Q8 (RTX 3060, RTX 4060 Ti); f16 requiere 10-12 GB (RTX 3080, RTX 4070). Para servidores, A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU de consumo: si, en practicamente todas las GPUs modernas con 4 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| AfriqueQwen3.5-4B-Instruct-v2 (este) | 4,2 B | no disponible | CC-BY-4.0 | GGUF | Hugging Face |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens (segun documentacion publica de Meta) | Llama 3.2 Community License | safetensors, GGUF | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens (segun documentacion publica de Microsoft) | MIT | safetensors, GGUF | Hugging Face |

Nota: los datos de contexto y licencia de los modelos comparativos provienen de su documentacion publica habitual; el modelo objeto de esta ficha no publica su ventana de contexto, lo que impide una comparacion directa en ese aspecto.

## Limitaciones y advertencias

- La model card solo declara soporte de ingles; el uso en castellano u otros idiomas no esta garantizado y probablemente degrade la calidad.
- No se documentan sesgos conocidos, pero al ser un ajuste sobre Qwen3.5 hereda los sesgos del corpus de entrenamiento original, no auditados en esta publicacion.
- Riesgo de alucinacion inherente a modelos de 4B parametros; no se han publicado evaluaciones de factualidad.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero conviene verificar la licencia del modelo base (Qwen3.5) por posibles restricciones adicionales no reflejadas en este repo.
- La ausencia de datos sobre contexto, benchmarks y composicion del entrenamiento dificulta evaluar su idoneidad para produccion.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S, Q3_K_M) pueden degradar notablemente la coherencia; se recomienda Q4_K_M o superior para uso real.
- El repositorio ocupa 38,9 GB por incluir todas las variantes; descargar solo el fichero necesario.
- No hay informacion sobre el modo thinking ni sobre tool calling, por lo que no debe asumirse su soporte.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/AfriqueQwen3.5-4B-Instruct-v2-GGUF
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/AfriqueQwen3.5-4B-Instruct-v2-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#AfriqueQwen3.5-4B-Instruct-v2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
