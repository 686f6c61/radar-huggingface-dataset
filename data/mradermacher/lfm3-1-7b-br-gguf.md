# mradermacher/LFM3-1.7B-BR-GGUF

## Resumen

LFM3-1.7B-BR-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo LFM3-1.7B-BR, un ajuste fino en portugues de Brasil del modelo Liquid Foundation Model 3 (LFM3) de Liquid AI, realizado por fabriciocarraro. Las cuantizaciones las produce mradermacher, un conocido proveedor de pesos GGUF para la comunidad. El modelo base pertenece a la familia LFM3 de Liquid AI, disenada para despliegue en el borde (edge) con arquitectura propietaria y licencia lfm1.0.

El modelo resuelve el problema de disponer de un LLM pequeno (1.728.801.600 parametros, aproximadamente 1,7 mil millones) especializado en portugues de Brasil, con capacidades declaradas de tool calling y razonamiento, y empaquetado en cuantizaciones que van desde Q2_K (0,9 GB) hasta f16 (3,6 GB). Esto lo hace apto para inferencia en CPU, GPUs de consumo y dispositivos con recursos limitados.

La relevancia actual radica en la combinacion de tres factores: un tamano que cabe en hardware modesto, un enfoque linguistico especifico para pt-BR y un formato GGUF compatible con llama.cpp y derivados (Ollama, LM Studio). El repositorio acumula 1.821 descargas desde su creacion el 27 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM3 de Liquid AI; requiere custom_code) |
| Parametros totales | 1.728.801.600 (aprox. 1,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | portugues (pt) e ingles (en) segun la model card |
| Licencia | lfm1.0 (licencia propia de Liquid AI, marcada como "other") |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la model card proporcionada. El modelo pertenece a la familia LFM3 de Liquid AI, cuyos modelos se etiquetan como "edge" y "liquid", y el repositorio requiere `custom_code` para cargarse con transformers, lo que indica que la arquitectura no es un transformer estandar y necesita implementacion propia. El numero exacto de capas, dimensiones ocultas, mecanismo de atencion y estrategia de entrenamiento no se detalla en la informacion disponible.

El ajuste fino en portugues de Brasil lo realiza fabriciocarraro sobre el LFM3 base. No se especifica en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similares. Las cuantizaciones de mradermacher son estaticas (no imatrix); existe una variante con cuantizaciones ponderadas/imatrix en el repositorio LFM3-1.7B-BR-i1-GGUF.

## Capacidades

- Generacion de texto conversacional en portugues de Brasil e ingles.
- Tool calling / function calling, segun las etiquetas del modelo.
- Razonamiento (reasoning), segun las etiquetas del modelo.
- Capacidades multilingues limitadas a pt y en declaradas.
- Orientado a despliegue en el borde (edge) por su tamano reducido.
- No se declaran capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en portugues de Brasil: el modelo puede gestionar dialogos multi-turno en pt-BR con un consumo de memoria reducido (1,2 GB en Q4_K_M), adecuado para chatbots ligeros en produccion.
- Tool calling en agentes ligeros: las etiquetas indican soporte de function calling, lo que permite integrarlo en pipelines de automatizacion que invocan APIs o funciones externas en entornos con recursos limitados.
- Despliegue en dispositivos de borde: con cuantizaciones desde 0,9 GB (Q2_K), puede ejecutarse en CPUs, mini-PCs o GPUs integradas para tareas de inferencia local sin conexion.
- Prototipado rapido y evaluacion: la disponibilidad de multiples cuantizaciones permite probar el modelo en un portatil antes de decidir su integracion en un sistema mayor.
- Generacion de texto y resumenes en pt-BR: util para procesar documentos o correos en portugues de Brasil en entornos con presupuesto de hardware bajo.
- Filtrado y clasificacion de contenido en portugues: su tamano permite desplegar multiples instancias en paralelo para tareas de moderacion o etiquetado a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB (Q2_K), 1,2 GB (Q4_K_M), 1,5 GB (Q6_K), 1,9 GB (Q8_0) y 3,6 GB (f16), sin contar el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060 o superiores para cuantizaciones altas con margen.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna e incluso en GPUs integradas para cuantizaciones Q2-Q4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base requiere transformers con custom_code.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-BR (este) | 1,7 B | no disponible | lfm1.0 | GGUF | Especializado pt-BR, tool calling |
| Modelos de ~1-2 B de la familia Qwen | ~1,5-2 B | no disponible | variable | safetensors/GGUF | Alternativa generica multilingue |
| Modelos de ~1-2 B de la familia Gemma | ~2 B | no disponible | Gemma license | safetensors/GGUF | Alternativa generica |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- La licencia lfm1.0 es una licencia propia de Liquid AI; es necesario revisar sus terminos antes de cualquier uso comercial, ya que puede imponer restricciones.
- El modelo esta especializado en portugues de Brasil e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a modelos de este tamano; no se han publicado evaluaciones de fidelidad.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- La longitud de contexto no se especifica, lo que limita la planificacion de aplicaciones con ventanas largas.
- Requiere `custom_code` en transformers para el modelo base; las cuantizaciones GGUF evitan esta dependencia pero dependen de la compatibilidad del runtime con la arquitectura LFM3.
- El repositorio tiene 0 likes y un volumen de descargas moderado; no hay evidencia de validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/LFM3-1.7B-BR-GGUF
- Modelo base: https://huggingface.co/fabriciocarraro/LFM3-1.7B-BR
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/LFM3-1.7B-BR-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#LFM3-1.7B-BR-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
