# groupmanage/xd-edge-slm-v1

## Resumen

Edge Analyst SLM (identificador `groupmanage/xd-edge-slm-v1`) es un modelo de lenguaje pequeno (SLM) publicado por el usuario `groupmanage` en Hugging Face. Se trata de un ajuste fino del modelo base Qwen2.5, realizado con la tecnica QLoRA mediante la libreria Unsloth, y distribuido en formato GGUF con cuantizacion Q4_K_M. El modelo cuenta con 494.032.768 parametros totales (aproximadamente 494 millones), lo que lo situa en la gama de modelos ultraligeros aptos para dispositivos con recursos limitados.

La model card lo describe como un modelo bilingue (ingles e "Hinglish", es decir, una mezcla de hindi e ingles) orientado al analisis de archivos en dispositivo ("on-device file analysis"), la generacion de informes estructurados con formato no nulo, el razonamiento sobre directorios en modo offline y el enrutamiento de consultas semanticas simples. Su proposito declarado es funcionar como un asistente local para tareas de analisis de ficheros sin conexion.

La relevancia de este modelo reside en su enfoque de despliegue en el borde ("edge-ai"): un tamano inferior a 500 millones de parametros, cuantizacion Q4_K_M y licencia Apache 2.0 lo hacen candidato para integrarse en aplicaciones locales con requisitos minimos de hardware. No obstante, la informacion publicada es muy escasa: no hay datos de benchmarks, composicion del dataset de entrenamiento, ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basado en Qwen2.5) |
| Parametros totales | 494.032.768 (aprox. 494 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada) |
| Idiomas soportados | Ingles y Hinglish (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen2.5, un transformer decoder-only con atencion causal estandar, segun indican las etiquetas de la model card. El ajuste fino se realizo con Unsloth QLoRA, una tecnica de cuantizacion y adaptacion de bajo rango que reduce el coste de entrenamiento y permite afinar modelos sobre GPUs de consumo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO.

Tampoco se detallan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). La unica informacion sobre el proceso es que el objetivo del ajuste fue el analisis de archivos en dispositivo, el formateo de informes estructurados, el razonamiento sobre directorios offline y el enrutamiento de consultas semanticas.

## Capacidades

- Generacion de texto conversacional en ingles y Hinglish.
- Analisis de archivos en dispositivo ("on-device file analysis").
- Generacion de informes estructurados con formato de campos no nulos.
- Razonamiento sobre estructuras de directorios en modo offline.
- Enrutamiento de consultas semanticas simples ("plain-semantic query routing").
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas a ingles y Hinglish segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion.

## Casos de uso

- Analisis local de archivos: el modelo puede procesar el contenido de ficheros de texto en el propio dispositivo y resumir o extraer informacion sin enviar datos a la nube, gracias a su tamano reducido y su formato GGUF.
- Generacion de informes estructurados: su ajuste especifico para "formato de informe no nulo" lo hace adecuado para producir salidas tabulares o con campos obligatorios en herramientas de analisis de datos.
- Asistente offline para exploracion de directorios: puede razonar sobre la estructura de carpetas y responder consultas sobre la organizacion de ficheros en entornos sin conexion.
- Enrutamiento de consultas en aplicaciones de busqueda local: su capacidad de "query routing" semantico permite clasificar consultas de usuario y dirigirlas al componente adecuado dentro de una aplicacion.
- Prototipado rapido en entornos con hardware limitado: al ocupar menos de 0,5 GB en Q4_K_M, se puede desplegar en portatiles, Raspberry Pi o contenedores ligeros para pruebas de concepto.
- Atencion al cliente en ingles o Hinglish: puede gestionar conversaciones simples multi-turno en estos idiomas, aunque no hay datos sobre su calidad conversacional.
- Filtrado y clasificacion de texto en pipelines locales: utilizable como clasificador ligero de documentos o consultas dentro de flujos de procesamiento en el borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantizacion Q4_K_M (el repo completo ocupa 0,4 GB).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en dispositivos integrados.
- Opciones de despliegue: llama.cpp y Ollama son las opciones naturales al distribuirse en GGUF; tambien es posible usar otros runners compatibles con GGUF. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| groupmanage/xd-edge-slm-v1 | 494 M | no disponible | Apache 2.0 | GGUF Q4_K_M | Ajuste QLoRA de Qwen2.5 para analisis de archivos |
| Qwen2.5-0.5B (base) | 494 M | 32 768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo base sobre el que se ajusta; contexto y benchmarks publicados por Alibaba |
| Qwen2.5-1.5B | 1 540 M | 32 768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | safetensors, GGUF | Mayor capacidad, requiere mas recursos |

La comparacion con el modelo base Qwen2.5-0.5B es la mas directa: comparten tamano y licencia, pero el modelo ajustado no publica metricas de evaluacion, por lo que no es posible determinar si mejora al base en las tareas declaradas. Los datos de contexto y benchmarks del modelo base provienen de la documentacion publica de Qwen, no de la informacion proporcionada para este modelo.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada del rendimiento del ajuste fino.
- Informacion de entrenamiento opaca: se desconoce el dataset, el numero de tokens y si hubo alineacion (RLHF/DPO), lo que impide evaluar sesgos y calidad.
- Idiomas limitados: solo se declaran ingles y Hinglish; el castellano no esta soportado de forma explicita.
- Riesgo de alucinacion: como cualquier SLM de 494 M de parametros, la precision factua en tareas abiertas sera limitada.
- Contexto desconocido: no se especifica la ventana de contexto efectiva tras el ajuste.
- Popularidad nula: 0 descargas y 0 "likes" en el momento de la consulta, sin comunidad que valide su funcionamiento.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el autor no ofrece garantias ni soporte.
- Fecha de creacion futura en los metadatos (2026-12-03), lo que sugiere que los datos del repositorio pueden ser inconsistentes o generados automaticamente.

## Enlaces

- Hugging Face: https://huggingface.co/groupmanage/xd-edge-slm-v1
- Modelo base Qwen2.5 (referencia): https://huggingface.co/Qwen/Qwen2.5-0.5B
- Unsloth (libreria de ajuste fino): https://github.com/unslothai/unsloth
- llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
- Ollama (runtime GGUF): https://ollama.com
