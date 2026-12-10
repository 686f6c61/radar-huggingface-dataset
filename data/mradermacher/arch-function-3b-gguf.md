# mradermacher/Arch-Function-3B-GGUF

## Resumen

Arch-Function-3B-GGUF es la versión cuantizada en formato GGUF del modelo Arch-Function-3B, desarrollado originalmente por Katanemo Labs. Se trata de un modelo de lenguaje de 3.085.938.688 parámetros (aproximadamente 3,1 mil millones) especializado en function calling, es decir, en la generación estructurada de llamadas a funciones y herramientas dentro de flujos de agentes y asistentes conversacionales. Esta variante GGUF ha sido producida por mradermacher, un conocido publicador de cuantizaciones, para permitir su ejecución en entornos con llama.cpp y herramientas compatibles.

El modelo base está orientado a tareas de invocación de funciones y razonamiento multi-paso, lo que lo hace relevante para pipelines de agentes que necesitan decidir qué herramienta invocar, con qué argumentos y en qué orden. Al estar disponible en múltiples niveles de cuantización (desde Q2_K hasta f16), puede desplegarse tanto en GPUs de consumo como en servidores, manteniendo un equilibrio entre tamaño y calidad.

La licencia es de tipo investigación (katanemo-research), lo que condiciona su uso comercial. El modelo está etiquetado únicamente para inglés y no se dispone de información pública sobre benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según modelo base; detalles no disponibles) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | katanemo-research (other) |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Arch-Function-3B en la documentación proporcionada. Por el tamaño de parámetros (3,1 mil millones) y la librería declarada (transformers), se trata de un transformer decoder-only de escala media, optimizado para tareas de function calling. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal del modelo base, según su propósito declarado, es su especialización en la generación de llamadas a funciones estructuradas, lo que sugiere un ajuste fino orientado a ese dominio. Esta variante GGUF no introduce cambios arquitectónicos: es una conversión y cuantización del modelo original realizada por mradermacher, con cuantizaciones estáticas (no imatrix; las versiones ponderadas/imatrix están en un repositorio separado).

## Capacidades

- Generación de llamadas a funciones (function calling) en formato estructurado.
- Razonamiento multi-paso orientado a la selección y encadenamiento de herramientas.
- Soporte de conversaciones multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integración en servicios de inferencia.
- Capacidad de ejecución local mediante llama.cpp y ecosistema GGUF.
- Idiomas: únicamente inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Agentes de automatización de tareas: el modelo puede decidir qué función invocar en cada paso de un flujo multi-paso, integrándose en orquestadores de agentes que requieran salidas estructuradas en JSON.
- Asistentes conversacionales con herramientas: en un chatbot de atención al cliente, el modelo selecciona la API adecuada (consulta de pedidos, gestión de devoluciones) y genera los argumentos correctos a partir del turno del usuario.
- Enrutamiento de intenciones en backends: dado un mensaje de usuario, el modelo clasifica la intención y emite la llamada a la función correspondiente, actuando como capa de enrutamiento ligera entre la interfaz y los microservicios.
- Automatización de flujos RPA: integrado en pipelines de automatización robótica de procesos, traduce instrucciones en lenguaje natural a invocaciones de funciones concretas sobre sistemas internos.
- Prototipado rápido en local: gracias a sus cuantizaciones de 1,4-3,4 GB, permite probar flujos de function calling en un portátil con llama.cpp antes de desplegar en producción.
- Extracción estructurada de datos: uso del modelo para convertir texto libre en llamadas a funciones que rellenan esquemas predefinidos, útil en pipelines de ingestión de documentos.
- Evaluación de agentes en investigación: su licencia de investigación y su tamaño reducido lo hacen adecuado para experimentos académicos sobre planificación y uso de herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB (Q2_K) hasta 3,4 GB (Q8_0); la versión f16 requiere unos 6,3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor throughput; A100/H100 no son necesarias por el tamaño del modelo, pero pueden usarse para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 4-8 GB de VRAM (Q4_K_M ocupa 2,0 GB).
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| Arch-Function-3B (esta ficha) | 3,1 B | no disponible | Function calling | katanemo-research | GGUF / safetensors |
| Modelos de function calling de ~3B de otros autores | ~3 B | no disponible | Function calling | variable | variable |
| Modelos generalistas de ~3B | ~3 B | no disponible | Propósito general | variable | variable |

No se dispone de datos de benchmarks ni de comparativas cuantitativas en la información proporcionada para establecer una comparación rigurosa con alternativas concretas.

## Limitaciones y advertencias

- Licencia katanemo-research: restringe el uso comercial; es necesario revisar los términos completos en el enlace de licencia del modelo base antes de cualquier despliegue en producción.
- Idioma: solo inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación: como todo modelo generativo, puede producir llamadas a funciones con argumentos incorrectos o inventar funciones no existentes; se recomienda validación estricta del esquema de salida.
- Contexto: no se ha publicado la longitud de contexto, lo que impide garantizar el manejo de conversaciones muy largas o documentos extensos.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Cuantizaciones agresivas (Q2_K, IQ3_XS) pueden degradar la calidad de las salidas estructuradas; para producción se recomienda Q4_K_M o superior.
- El repositorio ocupa 32,3 GB en total por incluir todas las cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Arch-Function-3B-GGUF
- Modelo base: https://huggingface.co/katanemo/Arch-Function-3B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Arch-Function-3B-i1-GGUF
- Licencia del modelo base: https://huggingface.co/katanemolabs/Arch-Function-3B/blob/main/LICENSE
- Página de descargas del autor: https://hf.tst.eu/model#Arch-Function-3B-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
