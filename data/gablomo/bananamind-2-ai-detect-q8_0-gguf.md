# GabloMo/BananaMind-2-AI-Detect-Q8_0-GGUF

## Resumen

BananaMind-2-AI-Detect-Q8_0-GGUF es la version cuantizada en formato GGUF (Q8_0) del modelo BananaMind/BananaMind-2-AI-Detect, un modelo de lenguaje causal de tipo base orientado a la deteccion de texto generado por IA. Lo publica el usuario GabloMo en Hugging Face a partir del checkpoint original de la organizacion BananaMind, y la conversion se ha realizado con llama.cpp a traves del espacio GGUF-my-repo de ggml.ai. El modelo cuenta con 752.393.024 parametros (aproximadamente 752 millones) y un repositorio de 0,8 GB en su version cuantizada.

Su relevancia practica radica en que permite desplegar localmente un clasificador/generador especializado en deteccion de texto sintetico sin necesidad de GPU de gran capacidad, gracias a la cuantizacion Q8_0 y al soporte de llama.cpp. El modelo esta entrenado sobre el dataset liamdugan/raid (RAID, un benchmark de deteccion de texto generado por IA) y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial. Los metadatos indican que deriva de una arquitectura personalizada con codigo propio (custom-code, trust-remote-code) y que esta etiquetado con la referencia qwen3.5, aunque la model card no detalla la arquitectura interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM de arquitectura personalizada (custom-architecture); etiquetado con referencia qwen3.5, detalles internos no disponibles |
| Parametros totales | 752.393.024 (~752 M) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF); el checkpoint original en safetensors esta disponible en el repo base |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0); el modelo base en safetensors/PyTorch |

## Arquitectura y entrenamiento

El modelo es un language model causal de tipo base con arquitectura personalizada (etiquetas custom-code, trust-remote-code y custom-architecture), lo que implica que su carga requiere codigo propio del autor y no una configuracion estandar de transformers. Los metadatos lo asocian a qwen3.5, pero la model card no especifica la arquitectura concreta (transformer denso, atencion lineal, etc.), el numero de capas, la dimension de los estados ocultos ni la longitud de contexto nativa. Tampoco se documenta el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

La informacion disponible indica que el entrenamiento utiliza el dataset liamdugan/raid, un corpus de referencia para la deteccion de texto generado por IA que incluye texto humano y texto producido por distintos modelos de lenguaje en multiples dominios. El modelo esta etiquetado como base-model y ai-detection, por lo que su proposito principal es servir de base para tareas de discriminacion entre texto humano y texto sintetico. La version publicada aqui es unicamente una conversion a GGUF Q8_0 realizada con llama.cpp mediante el espacio GGUF-my-repo de ggml.ai, sin cambios en los pesos respecto al checkpoint original.

## Capacidades

- Generacion de texto autoregresiva en ingles como modelo causal de tipo base.
- Deteccion de texto generado por IA (ai-text-detection), tarea principal declarada en las etiquetas del modelo.
- Clasificacion o puntuacion de texto humano frente a texto sintetico, aprovechando el entrenamiento sobre el dataset RAID.
- Ejecucion local mediante llama.cpp (CLI y servidor) gracias al formato GGUF.
- Compatibilidad con endpoints de Hugging Face (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue no disponible: solo se declara ingles.

## Casos de uso

- Moderacion de contenido en plataformas: el modelo puede puntuar articulos, comentarios o resenas para estimar la probabilidad de que hayan sido generados por IA, integrándose en un pipeline de moderacion que marque contenido sospechoso para revision humana.
- Verificacion de originalidad en entornos academicos: como filtro preliminar para detectar trabajos o ensayos potencialmente generados por modelos de lenguaje, combinado con revision humana dado que la deteccion automatica no es concluyente.
- Auditoria de contenidos editoriales: medios y agencias pueden usar el modelo para revisar si textos recibidos de colaboradores o proveedores muestran senales de generacion sintetica antes de su publicacion.
- Filtrado de datos de entrenamiento: equipos de datos pueden emplear el modelo para limpiar corpus y reducir la proporcion de texto generado por IA en datasets propios, un problema creciente en la recoleccion de datos web.
- Analisis forense de comunicaciones: en investigaciones sobre campanas de spam o desinformacion, el modelo puede ayudar a caracterizar si los textos analizados proceden de generacion automatizada.
- Despliegue en entornos con recursos limitados: al ser un modelo de ~752 M de parametros en Q8_0 (~0,8 GB), puede ejecutarse en portatiles, equipos de sobremesa sin GPU dedicada o servidores modestos mediante llama-server, lo que facilita prototipos y pruebas locales de deteccion de IA.
- Investigacion sobre deteccion de texto sintetico: como punto de partida para experimentos reproducibles sobre RAID y para comparar tecnicas de deteccion en un modelo abierto y ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8-1,0 GB para los pesos en Q8_0; con overhead de contexto y buffers de llama.cpp, del orden de 1,5-2 GB en total.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; el modelo cabe sin problemas en RTX 3050, RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque estas ultimas son sobredimensionadas para un modelo de este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server), Ollama (a partir del GGUF), y cualquier runtime compatible con GGUF. El checkpoint original en safetensors requiere transformers con trust-remote-code.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo (~752 M en Q8_0) se espera inferencia muy rapida en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se situa en la categoria de modelos ligeros de ~750 M de parametros orientados a clasificacion/deteccion de texto, pero no hay cifras verificables para comparar con alternativas concretas.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BananaMind-2-AI-Detect-Q8_0-GGUF | ~752 M | No disponible | Deteccion de texto IA | Apache 2.0 | GGUF en Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre RAID (dataset en ingles), es probable que herede sesgos del corpus, pero no hay analisis publicado.
- Riesgo de alucinacion: al ser un modelo causal de tipo base, puede generar texto plausible pero incorrecto si se usa como generador; su uso previsto es la deteccion, no la generacion fiable.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles y la longitud de contexto no esta documentada, lo que dificulta planificar el procesamiento de documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al requerir trust-remote-code y codigo personalizado conviene revisar el codigo del autor antes de desplegarlo en produccion.
- Caveats para produccion: la deteccion de texto generado por IA tiene tasas de falsos positivos y falsos negativos no despreciables y no debe usarse como unica evidencia en decisiones academicas o legales; la model card no aporta metricas de precision, recall ni calibracion.
- La cuantizacion Q8_0 introduce una perdida minima pero no nula respecto al checkpoint original; para maxima fidelidad conviene usar el modelo base en safetensors.
- El modelo tiene muy pocas descargas (278) y 0 likes en el momento de la consulta, lo que indica poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/GabloMo/BananaMind-2-AI-Detect-Q8_0-GGUF
- Modelo base: https://huggingface.co/BananaMind/BananaMind-2-AI-Detect
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Dataset RAID: https://huggingface.co/datasets/liamdugan/raid
