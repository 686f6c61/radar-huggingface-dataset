# eschatialabs/Deem-4B

## Resumen

Deem-4B es un modelo de lenguaje de 4.000 millones de parametros desarrollado por Eschatia Labs, un laboratorio de investigacion en IA de codigo abierto sin animo de lucro, especializado en clasificacion de texto, enrutamiento de decisiones y prediccion con probabilidades calibradas. Se construye como un ajuste fino (finetune) del modelo base internlm/Intern-Decision-4B y se distribuye bajo licencia Apache 2.0 en Hugging Face.

El modelo esta disenado para resolver un problema concreto: la toma de decisiones locales y seguras en tipos de aplicaciones donde se necesita elegir entre un conjunto cerrado de opciones etiquetadas (por ejemplo, asignar un ticket de soporte a un equipo, clasificar una incidencia o seleccionar la siguiente accion de un agente). A diferencia de los LLM generativos generales, Deem-4B devuelve probabilidades calibradas y soporta prediccion conformal y opciones de abstenerse, lo que permite integrarlo en pipelines donde la incertidumbre debe cuantificarse.

Su relevancia actual radica en que es un modelo pequeno (4B) orientado a ejecucion local y en dispositivo, con un build GGUF cuantizado Q4_K_M de 2,71 GB y un pico de RAM de 3,04 GB a contexto de 4k. La model card reporta un 94,7% de precision en decisiones en ingles (frente al 84,7% de Kev-4B) y un Brier score de 0,091, indicadores de una buena calibracion probabilistica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen 3.5 (tag qwen3_5), ajustado desde internlm/Intern-Decision-4B |
| Parametros totales | 4B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los ejemplos de despliegue usan 4k de contexto) |
| Tipos de cuantizacion | GGUF Q4_K_M (2,71 GB); pesos full-precision en safetensors en este repo |
| Idiomas soportados | Ingles (en), turco (tr), aleman (de). El modelo Deem-4B esta orientado a ingles; las variantes Karar-4B y Wahler-4B cubren turco y aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF disponible en eschatiaLabs/Deem-4B-GGUF |

## Arquitectura y entrenamiento

Deem-4B parte de internlm/Intern-Decision-4B como modelo base y se ajusta mediante finetune sobre el dataset mertkayacs/jevalt-data (tambien referenciado como eschatiaLabs/jevalt-data). La arquitectura subyacente corresponde a un transformer de la familia Qwen 3.5, segun las etiquetas del repositorio, con 4.000 millones de parametros totales.

El entrenamiento esta orientado a una tarea de decision estructurada: el modelo recibe un estado (situacion textual), una pregunta con opciones etiquetadas y criterios, y devuelve la opcion seleccionada junto con probabilidades por opcion. La model card menciona tecnicas de calibracion, prediccion conformal y soporte para opciones de abstenerse (abstain: true) y para un modo de razonamiento opcional (reasoning: on/off). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion reportada indica que el conjunto de test proviene del mismo pipeline de datos que el de entrenamiento, lo que debe tenerse en cuenta al interpretar las cifras.

## Capacidades

- Clasificacion de texto con probabilidades calibradas por opcion.
- Enrutamiento de decisiones (routing) entre un conjunto cerrado de acciones o etiquetas.
- Prediccion con incertidumbre y soporte de prediccion conformal.
- Opcion de abstenerse (unknown / abstain) cuando la confianza es baja.
- Preguntas de tipo si/no, de eleccion multiple y de puntuaciones ordenadas.
- Modo de razonamiento opcional (reasoning on/off) que genera una traza de razonamiento.
- Triage de tickets y asignacion a equipos o categorias.
- Integracion con el servidor JevAlt y la API Jev (endpoint /v1/systemone).
- Capacidad multimodal declarada por los tags (image-text-to-text), aunque la model card se centra en decisiones textuales.
- Soporte de tool calling y agentes: el modelo puede actuar como selector de acciones en un bucle de agente (integracion con localdive).
- Multilingue limitado: ingles como idioma principal de Deem-4B; turco y aleman mediante variantes especificas.

## Casos de uso

- Triage de tickets de soporte: el modelo recibe el texto del ticket y un conjunto de equipos con criterios (facturacion, soporte tecnico, ventas, cuenta) y devuelve la etiqueta mas probable con su probabilidad. La model card muestra el ejemplo de un cobro duplicado clasificado como Billing con score 0,947664.
- Enrutamiento de decisiones en agentes locales: integrado en localdive, el modelo recibe una lista corta de acciones etiquetadas y elige la siguiente en una sola pasada, lo que permite construir agentes que no dependen de APIs en la nube.
- Clasificacion de incidencias en produccion: con probabilidades calibradas y opcion de abstenerse, el modelo puede derivar automaticamente los casos de baja confianza a revision humana, reduciendo el riesgo de errores.
- Moderacion y etiquetado de contenido: clasificacion de textos en categorias predefinidas con umbral de confianza configurable.
- Automatizacion de flujos internos: seleccion de acciones en formularios, validaciones o procesos de negocio donde las opciones son finitas y conocidas.
- Ejecucion en dispositivo y entornos sin conexion: el build Q4_K_M (2,71 GB) con 3,04 GB de RAM a 4k permite desplegar el modelo en portatiles y equipos con recursos limitados.
- Evaluacion de riesgo y decision bajo incertidumbre: el soporte de prediccion conformal y Brier score permite usar el modelo en contextos donde se necesita una medida de la fiabilidad de cada prediccion.

## Benchmarks y rendimiento

| Metrica | Deem-4B | Kev-4B |
|---|---|---|
| Precision en decisiones en ingles (held-out) | 94,7% | 84,7% |
| Brier score | 0,091 | 0,256 |
| Planted instruction flips | 14,0% | 36,0% |
| Live test (4 de octubre de 2026) | 122/130 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores provienen de la evaluacion propia del autor sobre un conjunto de test generado por el mismo pipeline que los datos de entrenamiento.

## Requisitos de hardware

- VRAM/RAM para inferencia: el build Q4_K_M ocupa 2,71 GB en disco y consume un pico de 3,04 GB de RAM con contexto de 4k.
- Pesos full-precision: el repositorio de safetensors ocupa 9,4 GB, por lo que la inferencia en precision completa requiere aproximadamente esa cantidad de memoria mas el overhead de contexto.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, el modelo es compatible con GPUs consumer de gama media-alta y con GPUs de datacenter (A100, H100) para despliegues en lote.
- Cabe en GPU consumer: si, en tarjetas con al menos 4-6 GB de VRAM usando cuantizacion Q4_K_M; en precision completa se recomienda al menos 10-12 GB.
- Opciones de despliegue: llama.cpp (backend GGUF), servidor JevAlt (`jevalt serve`), Ollama (`ollama run mertkayacs/deem-4b`), backend Transformers (`jevalt serve --backend hf`), Docker Hub y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (decisiones EN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deem-4B | 4B | no disponible (ejemplos a 4k) | 94,7% | Apache 2.0 | Hugging Face, Ollama, LM Studio, Docker Hub |
| Kev-4B | no disponible | no disponible | 84,7% | no disponible | no disponible |
| Karar-4B | no disponible | no disponible | no disponible | no disponible | variante turca del mismo proyecto |
| Wahler-4B | no disponible | no disponible | no disponible | no disponible | variante alemana del mismo proyecto |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada. Las alternativas dentro del mismo proyecto (Kev-4B, Karar-4B, Wahler-4B) son las unicas referencias directas.

## Limitaciones y advertencias

- El conjunto de test proviene del mismo pipeline de datos que el entrenamiento, por lo que las cifras de precision pueden ser optimistas respecto a datos reales fuera de distribucion.
- El modelo esta orientado principalmente al ingles; para turco y aleman existen variantes separadas (Karar-4B y Wahler-4B), por lo que Deem-4B no debe usarse como modelo multilingue general.
- Riesgo de alucinacion en la traza de razonamiento cuando el modo reasoning esta activado; las probabilidades calibradas son la salida principal, no el texto generado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (internlm/Intern-Decision-4B) puede tener condiciones adicionales que deben verificarse antes de produccion.
- El modelo esta disenado para eleccion entre opciones cerradas; no es adecuado para generacion abierta de texto ni para tareas de razonamiento complejo sin opciones predefinidas.
- El tamano del repo (9,4 GB) y el numero de descargas (113 en el momento de la consulta) indican un proyecto joven; la documentacion y el ecosistema (JevAlt, JevOss, localdive) estan en desarrollo activo.
- No se dispone de informacion sobre sesgos demograficos o linguisticos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/eschatialabs/Deem-4B
- GGUF builds: https://huggingface.co/eschatialabs/Deem-4B-GGUF
- Pagina del proyecto: https://jevalt.mertkayacs.com/models/deem-4b/
- Repositorio GitHub JevAlt: https://github.com/mertkayacs/jevalt
- Demo Emberwick: https://emberwick.mertkayacs.com
- Dataset de entrenamiento: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Resultados de benchmark: https://huggingface.co/datasets/eschatialabs/jevalt-bench
- Evaluador JevOss: https://github.com/mertkayacs/jevoss
- Pagina de benchmarks: https://eschatialabs.com/benchmarks/jevalt-bench/
- Ollama: https://ollama.com/mertkayacs/deem-4b
- LM Studio: https://lmstudio.ai/mertkayaai/deem-4b
- Docker Hub: https://hub.docker.com/r/mertkayacs/deem-4b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Deem-4B
- Kaggle: https://www.kaggle.com/models/mertilovski/jevalt
- localdive: https://github.com/EschatiaLabs/localdive
- Sitio de localdive: https://localdive.mertkayacs.com
- Guia de ejecucion local: https://github.com/mertkayacs/jevalt/blob/main/docs/local.md
