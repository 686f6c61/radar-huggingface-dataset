# litert-community/Llama-4-Scout-17B-16E-Instruct

## Resumen

Llama-4-Scout-17B-16E-Instruct es la variante multimodal de tipo mixture-of-experts (MoE) de la familia Llama 4 desarrollada por Meta. El modelo combina 17 000 millones de parametros activos sobre un total de aproximadamente 109 000 millones, distribuidos en 16 expertos enrutados, y acepta entradas de texto e imagen. Esta publicacion concreta, alojada por la organizacion `litert-community`, no es el checkpoint original de Meta sino una conversion al formato LiteRT-LM (`.litertlm`) pensada para ejecucion en el runtime de Google AI Edge, lo que facilita su despliegue en entornos con recursos limitados y en dispositivos edge.

El interes de esta ficha radica en que ofrece el mismo modelo base que `meta-llama/Llama-4-Scout-17B-16E-Instruct`, pero empaquetado para el ecosistema LiteRT en lugar de safetensors o GGUF. El repositorio ocupa 188,5 GB, coherente con los pesos en precision alta del modelo completo, y el acceso esta restringido: es necesario aceptar la licencia Llama 4 en Hugging Face antes de descargarlo.

La relevancia actual viene de la combinacion de contexto largo, capacidades multimodales y una arquitectura MoE que reduce el coste de inferencia al activar solo una fraccion de los parametros por token. La contrapartida es que el modelo solo declara soporte para ingles en esta ficha y que la licencia Llama 4 impone condiciones especificas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) multimodal texto-imagen |
| Parametros totales | aproximadamente 109 000 millones (no confirmado en la informacion disponible) |
| Parametros activos | 17 000 millones (16 expertos enrutados) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; el repo contiene pesos LiteRT-LM, no se detallan variantes cuantizadas |
| Idiomas soportados | ingles (segun la ficha del repo) |
| Licencia | llama4 (Llama 4 Community License, acceso restringido) |
| Formato de pesos | LiteRT-LM (`.litertlm`), conversion del checkpoint original de Meta |

## Arquitectura y entrenamiento

El modelo es un transformer con capas de mezcla de expertos: 16 expertos por bloque con enrutamiento tipo top-k, de modo que cada token activa solo una parte de la red (17 000 millones de parametros activos sobre un total mucho mayor). Incorpora ademas un codificador visual para tareas image-text-to-text, lo que lo situa en la categoria de modelos multimodales nativos. La publicacion de `litert-community` es una conversion del checkpoint `meta-llama/Llama-4-Scout-17B-16E-Instruct` al formato LiteRT-LM, orientada al runtime LiteRT de Google AI Edge; no se documentan en esta ficha detalles sobre el dataset de entrenamiento, el numero de tokens vistos ni las etapas de RLHF o DPO, que corresponden al modelo original de Meta y no se reproducen aqui.

La innovacion tecnica relevante en esta publicacion es el empaquetado en `.litertlm`, que permite cargar el modelo en el runtime LiteRT sin depender de PyTorch ni de vLLM. Esto habilita despliegues en entornos con menos infraestructura, aunque el tamano del repositorio (188,5 GB) indica que los pesos se distribuyen en precision alta y que la conversion no reduce sustancialmente el peso en disco. No se detallan en la informacion disponible mecanismos adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento multi-turno en ingles.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y extraccion de informacion de capturas o documentos.
- Razonamiento y matematicas de nivel intermedio, heredado del modelo base Llama 4 Scout.
- Generacion de codigo, si bien no se documentan benchmarks especificos en esta publicacion.
- Soporte de tool calling y function calling segun las capacidades del modelo base (no verificado en esta conversion).
- Capacidades de agente y razonamiento multi-paso, sujetas a la implementacion del runtime LiteRT.
- Capacidades multilingues limitadas: la ficha declara solo ingles.
- Modo de razonamiento extendido (etiquetas think) segun el modelo base; no confirmado en esta conversion.

## Casos de uso

- Asistencia visual en movil o edge: el formato LiteRT-LM permite ejecutar el modelo en dispositivos con runtime LiteRT, respondiendo a preguntas sobre imagenes capturadas por la camara sin enviar datos a la nube.
- Procesamiento de documentos escaneados: el modelo puede recibir una imagen de factura o formulario y extraer campos estructurados en texto, aprovechando la entrada multimodal y el contexto largo del modelo base.
- Atencion al cliente multimodal: gestion de conversaciones multi-turno donde el usuario adjunta capturas de pantalla o fotos de productos, con respuestas en ingles.
- Generacion de codigo asistida en entornos locales: integracion en un IDE o pipeline de CI/CD mediante el runtime LiteRT, con la ventaja de que los pesos no requieren un stack PyTorch completo.
- Prototipado de agentes con tool calling: el modelo puede orquestar llamadas a funciones en flujos de automatizacion, siempre que el runtime LiteRT exponga la API correspondiente.
- Analisis de imagenes en investigacion: uso como modelo de referencia para comparar el rendimiento de la conversion LiteRT frente al checkpoint original en tareas de vision-lenguaje.
- Despliegue en entornos con GPU consumer: al ser MoE con 17 000 millones de parametros activos, la inferencia es mas asequible que la de un modelo denso del mismo tamano total, lo que facilita su uso en estaciones de trabajo con una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni metricas multimodales, y no se deben extrapolar los resultados del modelo original de Meta a esta conversion sin verificacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 188,5 GB, lo que sugiere pesos en precision alta (bf16/fp16) y requiere al menos esa cantidad de memoria o descarga en disco para cargar el modelo completo.
- GPU recomendadas: para carga completa en precision alta, se necesita un nodo multi-GPU (por ejemplo, varias A100 80 GB o H100 80 GB). No se documentan configuraciones oficiales.
- GPU consumer: no cabe en una RTX 4090 (24 GB) en precision completa. Seria necesario un proceso de cuantizacion no documentado en esta publicacion.
- Opciones de despliegue: runtime LiteRT-LM (Google AI Edge). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato `.litertlm`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Llama-4-Scout-17B-16E-Instruct (esta publicacion) | 17 000 M | no disponible | llama4 | LiteRT-LM | gated |
| meta-llama/Llama-4-Scout-17B-16E-Instruct | 17 000 M | no disponible | llama4 | safetensors | gated |
| Llama 3.3 70B Instruct | 70 000 M (denso) | no disponible | llama3.3 | safetensors, GGUF | abierto con licencia |
| Qwen2.5-VL-72B-Instruct | 72 000 M (denso) | no disponible | qwen | safetensors | abierto con licencia |

La comparativa se limita a datos de parametros y licencia, ya que no hay benchmarks publicados para esta conversion. Frente al checkpoint original de Meta, la diferencia principal es el formato (LiteRT-LM frente a safetensors) y el ecosistema de ejecucion, no la arquitectura.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar la licencia Llama 4 en Hugging Face antes de descargar el modelo.
- Licencia Llama 4 Community License: impone condiciones para uso comercial (umbral de usuarios activos mensuales, obligaciones de atribucion y restricciones de uso aceptable). Revisar el texto completo antes de desplegar en produccion.
- Idioma: la ficha declara solo ingles, por lo que el rendimiento en castellano no esta garantizado ni documentado.
- Alucinacion: como todo modelo generativo, puede producir informacion incorrecta, especialmente en tareas visuales con imagenes ambiguas o de baja calidad.
- Sesgos: no se documentan evaluaciones de sesgo en esta publicacion; se heredan los del modelo base de Meta.
- Formato propietario: el formato `.litertlm` limita la portabilidad a otros runtimes (vLLM, llama.cpp) y puede requerir herramientas especificas de Google AI Edge.
- Tamano: 188,5 GB de repositorio hacen inviable su ejecucion en hardware consumer sin cuantizacion adicional, que no esta documentada.
- Conversion no oficial: al ser una conversion de la comunidad, puede haber diferencias de comportamiento respecto al checkpoint original de Meta; conviene validar en el caso de uso concreto.
- Sin benchmarks: no hay datos publicados que permitan comparar el rendimiento de esta conversion con el modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Llama-4-Scout-17B-16E-Instruct
- Modelo base original: https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct
- Licencia Llama 4: https://llama.com/llama4/license/
- Runtime LiteRT (Google AI Edge): no disponible en la informacion proporcionada
- Paper de Llama 4: no disponible en la informacion proporcionada
