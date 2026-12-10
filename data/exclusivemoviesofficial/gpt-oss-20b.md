# ExclusiveMoviesOfficial/gpt-oss-20b

## Resumen

gpt-oss-20b es un modelo de lenguaje de pesos abiertos desarrollado por OpenAI, publicado originalmente bajo el identificador `openai/gpt-oss-20b` y redistribuido en este repositorio por ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD). Se trata de un transformer con arquitectura Mixture of Experts (MoE) de 20.914.757.184 parametros totales y aproximadamente 3.600 millones de parametros activos por token, disenado para tareas de razonamiento, uso agentico y generacion de texto con baja latencia en entornos locales o especializados.

El modelo se distribuye bajo licencia Apache 2.0 y esta cuantizado en MXFP4 sobre los pesos del MoE, lo que permite ejecutarlo en menos de 16 GB de memoria. Emplea el formato de respuesta "harmony" de OpenAI, requisito imprescindible para su correcto funcionamiento, y ofrece un nivel de esfuerzo de razonamiento configurable (bajo, medio, alto) junto con acceso completo a la cadena de pensamiento.

La relevancia actual del modelo radica en que combina pesos abiertos con licencia permisiva, capacidades de function calling, ejecucion de codigo Python y navegacion web, y un tamano que cabe en GPU de consumo, lo que lo convierte en una opcion practica para despliegues locales y prototipado sin dependencia de API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE) |
| Parametros totales | 20.914.757.184 (21B) |
| Parametros activos | 3.6B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (pesos del MoE, post-entrenamiento); 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

gpt-oss-20b es un transformer con capas Mixture of Experts: de los 21B parametros totales, solo 3.6B se activan por token, lo que reduce el coste computacional en inferencia manteniendo una capacidad de representacion elevada. Los pesos del MoE fueron cuantizados en MXFP4 durante la etapa de post-entrenamiento, y todas las evaluaciones publicadas por el autor original se realizaron con esa misma cuantizacion. El modelo fue entrenado sobre el formato de respuesta "harmony" de OpenAI, que estructura los turnos, las llamadas a herramientas y los canales de razonamiento; usarlo fuera de ese formato produce resultados incorrectos.

La model card original menciona acceso completo a la cadena de pensamiento (chain-of-thought) y un esfuerzo de razonamiento configurable en tres niveles (bajo, medio, alto). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El repositorio de ExclusiveMoviesOfficial es una copia byte a byte de los pesos de `openai/gpt-oss-20b` en la revision `6cee5e81ee83917806bbde320786a8fb61efebee`, verificado por sha256 sobre 16 archivos; no se ha entrenado, ajustado ni modificado nada en esta organizacion.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con cadena de pensamiento completa y esfuerzo configurable (bajo, medio, alto).
- Function calling nativo y salidas estructuradas (Structured Outputs).
- Capacidades agenticas: navegacion web y ejecucion de codigo Python.
- Generacion de codigo y matematicas (segun las capacidades declaradas por el autor original).
- Ajuste fino mediante parameter fine-tuning.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente de razonamiento local: ejecutar el modelo en una estacion de trabajo con GPU de consumo para tareas de analisis y explicacion paso a paso, aprovechando el esfuerzo de razonamiento configurable para ajustar latencia y profundidad.
- Agente con herramientas en produccion: integrar el function calling nativo y las salidas estructuradas en pipelines que requieran invocar APIs externas, bases de datos o servicios internos de forma fiable.
- Automatizacion de analisis de datos: usar la ejecucion de codigo Python para que el modelo genere y ejecute scripts de transformacion y calculo sobre datos del usuario.
- Generacion de codigo asistida: incorporar el modelo en editores o pipelines de CI/CD para sugerencias, revisiones y generacion de tests, con la ventaja de la licencia Apache 2.0 sin restricciones de copyleft.
- Prototipado y experimentacion: desplegar el modelo en entornos de desarrollo con menos de 16 GB de memoria para validar flujos agenticos antes de escalar al modelo mayor gpt-oss-120b.
- Investigacion sobre cadenas de pensamiento: al exponer el razonamiento completo, permite depurar y auditar como llega el modelo a sus conclusiones en tareas de logica o matematicas.
- Atencion al cliente automatizada: gestionar conversaciones multi-turno con contexto amplio, siempre que se respete el formato harmony en la capa de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card original remite a la revision del repositorio de origen para consultar las evaluaciones, pero no incluye cifras concretas de MMLU, HumanEval, GSM8K ni otras pruebas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 16 GB con la cuantizacion MXFP4 incluida en los pesos.
- GPU recomendadas: NVIDIA H100 o AMD MI300X para el modelo mayor (120b); para el 20b basta una GPU con 16 GB o mas, como RTX 4090, RTX 4080, A100 o L40S.
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB de VRAM (RTX 4090, RTX 4080, RTX 3090, entre otras).
- Opciones de despliegue: Transformers (pipeline y `transformers serve`), vLLM (version 0.10.1+gptoss con wheels especificos), PyTorch/Triton mediante las implementaciones de referencia del repositorio gpt-oss.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b | 21B | 3.6B | no disponible | Apache 2.0 | Pesos abiertos en Hugging Face |
| gpt-oss-120b | 117B | 5.1B | no disponible | Apache 2.0 | Pesos abiertos en Hugging Face |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada en la informacion disponible es con gpt-oss-120b, el modelo mayor de la misma familia, orientado a produccion y uso general con mayor razonamiento y que cabe en una sola GPU de 80 GB. No se dispone de datos de rendimiento comparado con otros modelos de la misma categoria.

## Limitaciones y advertencias

- El modelo debe usarse exclusivamente con el formato harmony; fuera de el no funciona correctamente.
- La cadena de pensamiento completa no esta pensada para mostrarse al usuario final.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas de error en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento homogeneo fuera del ingles.
- Longitud de contexto: no disponible, lo que impide planificar despliegues con ventanas largas.
- Este repositorio es una redistribucion no oficial: aunque los archivos son identicos al original, las garantias y el soporte corresponden al autor original (OpenAI), no al redistribuidor.
- Licencia Apache 2.0: permite uso comercial sin copyleft, pero conviene revisar los terminos de la licencia original y las politicas de uso de OpenAI para el modelo de origen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/gpt-oss-20b
- Repositorio original: https://huggingface.co/openai/gpt-oss-20b
- Model card original (paper): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Sitio del modelo: https://gpt-oss.com
- Guias (cookbook): https://cookbook.openai.com/topic/gpt-oss
- Repositorio de codigo: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Documento de procedencia del redistribuidor: https://huggingface.co/ExclusiveMoviesOfficial/gpt-oss-20b/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
