# mangeelv/smollm2-135m-k8s-support

## Resumen

SmolLM2-135M Kubernetes support es un ajuste fino supervisado del modelo SmolLM2-135M-Instruct de HuggingFaceTB, publicado por el usuario mangeelv en el marco de un proyecto universitario. Se trata de un modelo de lenguaje de 134,5 millones de parametros construido sobre la arquitectura Llama, especializado en responder a un conjunto cerrado de 30 problemas de Kubernetes con un formato fijo de cuatro secciones: etiqueta de soporte, causa, comprobacion y solucion.

El ajuste se realizo mediante LoRA con rango 16, posteriormente fusionado en los pesos base, sobre un dataset sintetico de 240 ejemplos en ingles (30 problemas con 8 formulaciones cada uno). El autor reporta una evaluacion sobre 30 formulaciones reservadas de los mismos 30 problemas, con un resultado de 0/30 aciertos exactos en el modelo base frente a 30/30 en el modelo ajustado.

Su relevancia es acotada y muy especifica: no es un modelo de proposito general ni compite con modelos de mayor tamano, sino una demostracion de como un modelo de 135M puede memorizar y reproducir de forma fiable un catalogo cerrado de diagnosticos de Kubernetes cuando el dominio esta bien delimitado. Es util como ejemplo de ajuste fino eficiente en CPU y como componente de un sistema de soporte con alcance restringido, no como asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (base: SmolLM2-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base SmolLM2-135M-Instruct) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precision original) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-135M-Instruct, un transformer decoder-only de tipo Llama con 134,5 millones de parametros. Sobre esa base se aplico un ajuste fino supervisado con LoRA de rango 16, que posteriormente se fusiono en los pesos del modelo para producir un checkpoint unico en safetensors. El entrenamiento se ejecuto en CPU, con 6 epocas, tamano de lote 8 y tasa de aprendizaje 2e-3.

El dataset de entrenamiento es completamente sintetico: 240 ejemplos en ingles que cubren 30 problemas de Kubernetes, cada uno con 8 formulaciones distintas. El objetivo de entrenamiento es que el modelo emita siempre una respuesta con el formato fijo `[K8S-SUPPORT]`, seguido de los campos Cause, Check y Fix. La evaluacion reportada por el autor usa 30 formulaciones reservadas de esos mismos 30 problemas, lo que mide memorizacion y robustez ante variaciones de fraseo dentro del mismo catalogo, no generalizacion a problemas nuevos. No se documentan fases de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles con formato estructurado fijo para diagnosticos de Kubernetes.
- Identificacion de causa, comprobacion recomendada y solucion para un catalogo cerrado de 30 problemas.
- Robustez ante variaciones de fraseo de esos mismos problemas (8 formulaciones por problema en entrenamiento, 30 formulaciones reservadas en evaluacion).
- Respuesta a preguntas de soporte dentro del dominio definido por el dataset.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso mas alla del formato de cuatro secciones.
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Soporte de nivel 1 en un portal interno de Kubernetes: el modelo responde con causa, comprobacion y solucion a incidencias del catalogo de 30 problemas, lo que permite desviar consultas frecuentes antes de escalar a un ingeniero.
- Base de un clasificador de incidencias con formato garantizado: la estructura fija de la salida facilita el parseo automatico y la integracion en un sistema de ticketing.
- Demostracion docente de ajuste fino eficiente: sirve como ejemplo reproducible de LoRA fusionado sobre un modelo de 135M entrenado en CPU para un proyecto universitario.
- Chatbot de ayuda en linea de comandos: al ser un modelo de 0,5 GB, puede ejecutarse en local junto a kubectl para ofrecer sugerencias de diagnostico sin conexion.
- Pruebas de concepto de asistentes de dominio cerrado: permite validar pipelines de evaluacion exacta sobre un catalogo fijo antes de invertir en modelos mayores.
- Generacion de documentacion de runbooks: las respuestas con formato Cause/Check/Fix pueden volcarse directamente a fichas de procedimiento para el equipo de operaciones.
- Filtro previo en un sistema RAG: el modelo puede actuar como primer nivel para problemas conocidos y delegar en un modelo mayor los casos fuera de catalogo, siempre que se detecte la condicion de fuera de dominio.

## Benchmarks y rendimiento

| Metrica | Modelo base (SmolLM2-135M-Instruct) | Modelo ajustado |
|---|---|---|
| Aciertos exactos sobre 30 formulaciones reservadas | 0/30 | 30/30 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica reportada es la evaluacion exacta sobre el conjunto reservado del propio catalogo de 30 problemas.

## Requisitos de hardware

- VRAM estimada para inferencia en precision original (fp32/bf16): en torno a 0,5 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- Cabe en GPU consumer: RTX 3060, RTX 4060, RTX 4090 y practicamente cualquier GPU con 2 GB o mas de VRAM.
- Ejecucion en CPU viable: el propio autor entreno el ajuste en CPU, lo que indica que la inferencia en CPU es perfectamente asumible.
- Opciones de despliegue: transformers con safetensors, llama.cpp u Ollama si se convierte a GGUF, y vLLM o TGI para servir el checkpoint en formato original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M Kubernetes support | 134,5M | no disponible | Ajuste de dominio cerrado (30 problemas K8s) | apache-2.0 | Hugging Face |
| SmolLM2-135M-Instruct | 135M | no disponible en la informacion | Modelo generalista de instrucciones | apache-2.0 | Hugging Face |
| SmolLM2-360M-Instruct | 360M | no disponible en la informacion | Modelo generalista de instrucciones | apache-2.0 | Hugging Face |

La comparacion con alternativas de la misma categoria se limita al ecosistema SmolLM2, ya que el ajuste es especifico de dominio y no existen modelos publicos equivalentes centrados en este catalogo concreto de problemas de Kubernetes. Frente a SmolLM2-135M-Instruct, la diferencia medible es el 30/30 frente al 0/30 en el conjunto reservado, a costa de perder generalidad fuera del catalogo.

## Limitaciones y advertencias

- El modelo solo conoce los 30 problemas de Kubernetes del dataset de entrenamiento; cualquier consulta fuera de ese catalogo produce respuestas inventadas con el mismo formato, lo que puede inducir a error si no se filtra.
- La evaluacion mide memorizacion y robustez ante variaciones de fraseo de los mismos problemas, no generalizacion a incidencias nuevas.
- Riesgo elevado de alucinacion en consultas fuera de dominio, tal y como advierte el propio autor.
- Entrenado unicamente en ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Dataset sintetico de 240 ejemplos: no cubre la diversidad de entornos reales de Kubernetes (versiones, distribuciones, configuraciones).
- Licencia apache-2.0, que permite uso comercial, pero la calidad y la cobertura del modelo hacen desaconsejable su uso en produccion sin un mecanismo de deteccion de fuera de dominio.
- Modelo de 135M con conocimiento muy limitado fuera del formato entrenado; no debe usarse como asistente generalista.
- No se documentan sesgos especificos, pero al derivar de un modelo base entrenado con datos web puede heredar sesgos de ese corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangeelv/smollm2-135m-k8s-support
- Codigo del proyecto: https://github.com/mangelv011/proyecto-final-im
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
