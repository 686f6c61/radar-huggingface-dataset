# jakejharris/jspark3

## Resumen

JSpark3 es una receta de despliegue y un conjunto de pesos cuantizados para el modelo multimodal GLM-5.3-Flash de Z.ai (zai-org), publicada por el usuario jakejharris. No se trata de un modelo entrenado desde cero, sino de una distribución optimizada para servir GLM-5.3-Flash sobre tres nodos NVIDIA DGX Spark, con un motor de inferencia propio y pesos derivados del modelo base. La model card se centra en métricas de throughput y latencia del sistema de servicio más que en capacidades del modelo.

El paquete incluye pesos en formato EXL3 (correspondientes a la versión v1.8.x, conservados para rollback) y una receta de arranque que, en la versión v2.0.2, descarga pesos MLX de 4 bits desde el repositorio TensorFold/GLM-5.3-Flash-MLX-4bit-MTP, verifica su integridad mediante SHA-256 y los reparte entre los tres DGX Spark. Incorpora decodificación especulativa con un modelo draft, lo que explica las ganancias de rendimiento declaradas respecto a versiones anteriores.

El modelo base es un transformer multimodal de tipo imagen-texto con 87.811.157.118 parámetros (según los safetensors del repositorio), pensado para generación de texto, código y razonamiento sobre entradas visuales. La relevancia actual de JSpark3 radica en que documenta un caso real de despliegue multi-nodo en hardware compacto, con cifras concretas de tok/s, y en que introduce una licencia propia (shapleymcg-license-1.0) que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto); detalles internos del modelo base no disponibles |
| Parametros totales | 87.811.157.118 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se documentan pruebas con prompts de 64K tokens) |
| Tipos de cuantizacion | EXL3 (v1.8.x) y MLX 4 bits (v2.0.2) |
| Idiomas soportados | en, zh |
| Licencia | shapleymcg-license-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors, EXL3, MLX 4 bits |
| Modelo base | zai-org/GLM-5.3-Flash |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 175,7 GB |
| Hardware de referencia | 3 x NVIDIA DGX Spark |
| Version documentada | v2.0.2 (metricas de la v2.0.1) |

## Arquitectura y entrenamiento

JSpark3 no aporta entrenamiento propio: hereda los pesos de GLM-5.3-Flash y su relación con el modelo base es de cuantización. La arquitectura subyacente es un transformer multimodal que acepta imágenes y texto, pero la model card no detalla el número de capas, el mecanismo de atención, la composición del dataset ni si hubo RLHF o DPO. Tampoco se indica el número de tokens de entrenamiento ni innovaciones del modelo base como atención lineal o decodificación especulativa nativa.

La innovación técnica de esta distribución está en el sistema de servicio. El motor propio reparte los pesos entre tres DGX Spark y emplea decodificación especulativa con un modelo draft (etiqueta "dflash") para acelerar la generación. La versión v2.0.2 sustituye los pesos EXL3 por pesos MLX de 4 bits descargados de un repositorio público, con verificación de cada archivo contra una lista SHA-256 fijada, y los fragmenta en la máquina del usuario. La model card advierte que las comparaciones entre versiones no son estrictamente equivalentes: v1.8.4 se ejecutó con razonamiento desactivado y v2.0.1 con esfuerzo de razonamiento bajo.

## Capacidades

- Generación de texto y prosa en inglés y chino, con soporte limitado a esos dos idiomas según los metadatos.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text), lo que permite consultas sobre imágenes.
- Generación de código, con métricas específicas de decodificación para código en la model card.
- Razonamiento configurable mediante niveles de esfuerzo (reasoning effort), con modo desactivado y modo bajo documentados.
- Decodificación especulativa con modelo draft, que acelera la generación sin cambiar la distribución objetivo.
- Compatibilidad declarada con endpoints (etiqueta "endpoints_compatible").
- Capacidad de ejecución distribuida en tres nodos con reparto de pesos.
- No se documentan tool calling, function calling ni soporte explícito de agentes multi-paso en la información disponible.

## Casos de uso

- Servicio de código asistido en equipo pequeño: el sistema alcanza 91,3 tok/s en decodificación de código con los pesos base y el modelo draft, suficiente para autocompletado interactivo y revisión de parches en un flujo de desarrollo interno.
- Generación de documentación técnica a partir de capturas o diagramas: al ser un modelo imagen-texto, puede recibir una imagen de arquitectura y producir una descripción textual en inglés o chino.
- Procesamiento de prompts largos en lote: con 2.124 tok/s de prefill en frío para un prompt de 64K tokens, resulta adecuado para tareas de resumen o extracción sobre documentos extensos enviados de una vez.
- Atención a cuatro clientes simultáneos: la métrica de 113,4 tok/s agregados con cuatro agentes y límite de 256 tokens por agente indica viabilidad para un servicio interno de baja concurrencia.
- Despliegue en laboratorio con hardware compacto: tres DGX Spark permiten servir un modelo de 87,8 mil millones de parámetros sin recurrir a un clúster de GPUs de centro de datos.
- Evaluación comparativa de motores de inferencia: la receta incluye el benchmark RigMark y cifras de versiones anteriores, útil para medir el impacto de la decodificación especulativa en un entorno reproducible.
- Rollback controlado en producción: la carpeta v1.8.x-exl3 conserva los pesos anteriores, lo que facilita volver a una versión estable si la actualización falla.

## Benchmarks y rendimiento

Los datos disponibles son métricas de throughput del sistema de servicio (RigMark), no benchmarks académicos de calidad. Se presentan tal cual, con la advertencia de la propia model card sobre la falta de equivalencia estricta entre versiones.

| Metrica | v2.0.1 | v1.8.4 |
|---|---|---|
| Decodificación de código (tok/s) | 91,3 | 61,1 |
| Decodificación de prosa (tok/s) | 51,6 | 31,5 |
| Prefill en frío, prompt de 64K (tok/s) | 2.124 | 1.505 |
| Cuatro agentes simultáneos, extremo a extremo (tok/s) | 113,4 | 86,6 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware de referencia: tres nodos NVIDIA DGX Spark, con reparto de pesos entre ellos.
- VRAM estimada: no disponible de forma desagregada; el repositorio ocupa 175,7 GB y los pesos MLX de 4 bits reducen la huella respecto a los EXL3 de la versión anterior.
- GPU recomendadas: DGX Spark (configuración validada por el autor). No se documenta compatibilidad con A100, H100 ni RTX 4090.
- GPU de consumo: no se indica que el modelo quepa en una GPU consumer; el diseño multi-nodo sugiere que no está pensado para ello.
- Opciones de despliegue: motor propio de la receta JSpark3, con decodificación especulativa y pesos MLX 4 bits. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 91,3 tok/s en código, 51,6 tok/s en prosa, 2.124 tok/s de prefill en frío con 64K y 113,4 tok/s agregados con cuatro agentes. La model card señala que v1.8.4 mostraba el primer texto visible antes en dos casos medidos (un 2 % en respuestas cortas de código y unos 0,10 s en prosa).
- Instalación: guía en INSTALL.md y problemas conocidos de arranque en docs/TROUBLESHOOTING.md del repositorio de GitHub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JSpark3 (esta ficha) | 87,8 B | no disponible | 91,3 tok/s código; 51,6 tok/s prosa (3 DGX Spark) | shapleymcg-license-1.0 | Hugging Face, 9 descargas |
| zai-org/GLM-5.3-Flash | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| TensorFold/GLM-5.3-Flash-MLX-4bit-MTP | derivado de GLM-5.3-Flash | no disponible | no disponible | no disponible | Hugging Face (pesos usados por v2.0.2) |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La licencia shapleymcg-license-1.0 es propia y está etiquetada como "other"; es imprescindible leer el archivo LICENSE antes de cualquier uso comercial, ya que no se detallan sus términos en la información disponible.
- El modelo solo declara soporte de inglés y chino; no hay evidencia de calidad en castellano.
- No se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) que permitan estimar la tasa de alucinación o el rendimiento en razonamiento.
- Las comparaciones de rendimiento entre versiones no son homogéneas: cambian el modelo, el nivel de esfuerzo de razonamiento y, en algunos casos, el tipo de pesos.
- La versión v2.0.2 no usa los archivos EXL3 del repositorio; descarga pesos de un tercero (TensorFold) y depende de una lista SHA-256 fijada, lo que introduce un riesgo de cadena de suministro si ese repositorio cambia o desaparece.
- El despliegue requiere tres nodos DGX Spark y un procedimiento de instalación con problemas conocidos documentados; no es un despliegue de una sola máquina.
- El modelo base es un derivado cuantizado: los errores de cuantización a 4 bits pueden degradar tareas sensibles a precisión numérica.
- La información sobre tool calling, agentes y contexto máximo no está disponible, lo que limita la planificación de arquitecturas agénticas.
- El número de descargas (9) y de likes (2) indica una adopción muy reducida y poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jakejharris/jspark3
- Carpeta de pesos v1.8.x EXL3: https://huggingface.co/jakejharris/jspark3/tree/main/v1.8.x-exl3
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Pesos MLX 4 bits usados por v2.0.2: https://huggingface.co/TensorFold/GLM-5.3-Flash-MLX-4bit-MTP/tree/76add2a341a1cd90ad0e86bb69839ea9c35827c6
- Repositorio GitHub: https://github.com/jakejharris/jspark3
- Guía de instalación v2.0.2: https://github.com/jakejharris/jspark3/blob/main/INSTALL.md
- Problemas conocidos de arranque: https://github.com/jakejharris/jspark3/blob/main/docs/TROUBLESHOOTING.md#v201-known-issues-and-hotfixes
- Release v2.0.2: https://github.com/jakejharris/jspark3/releases/tag/v2.0.2
- Release v2.0.1: https://github.com/jakejharris/jspark3/releases/tag/v2.0.1
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
