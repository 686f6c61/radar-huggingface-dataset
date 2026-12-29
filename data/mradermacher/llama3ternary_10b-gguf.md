# mradermacher/Llama3Ternary_10b-GGUF

## Resumen

Llama3Ternary_10b-GGUF es la version cuantizada en formato GGUF del modelo CMSManhattan/Llama3Ternary_10b, un modelo de lenguaje de 9.640.873.984 parametros basado en Llama 3 y entrenado con pesos ternarios (esquema BitNet 1.58-bit). La cuantizacion la ha realizado mradermacher, manteniendo el modelo en dos variantes de empaquetado ternario compatibles con llama.cpp: TQ1_0 y TQ2_0.

El modelo resuelve el problema del coste de memoria en inferencia: al almacenar los pesos en ternario, la variante TQ1_0 ocupa 2,6 GB y la TQ2_0 ocupa 3,0 GB, frente a los aproximadamente 19 GB que ocuparian los pesos en FP16 de un modelo de casi 10.000 millones de parametros. Esto permite ejecutar un modelo de esta escala en hardware de consumo modesto.

Es relevante porque el modelo base requiere una solicitud de acceso manual con revision humana en Hugging Face (formulario con empresa, pais, hardware previsto y uso planificado), y esta cuantizacion sirve como puente para desarrolladores que trabajan con el ecosistema GGUF, aunque la distribucion sigue sujeta a la licencia Llama 3. El modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 3 con pesos ternarios (BitNet, 1.58-bit); detalles internos no disponibles |
| Parametros totales | 9.640.873.984 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TQ1_0 (2,6 GB, empaquetado ternario compacto) y TQ2_0 (3,0 GB, empaquetado ternario mas rapido) |
| Idiomas soportados | ingles (en) |
| Licencia | llama3 (license: other, con enlace a la licencia de Llama 3) |
| Formato de pesos | GGUF (repo de 5,5 GB; cuantizacion estatica por mradermacher) |

## Arquitectura y entrenamiento

El modelo base esta basado en la familia Llama 3 con cuantizacion ternaria nativa (esquema 1.58-bit de BitNet), segun los tags del modelo y del repositorio. Los parametros totales ascienden a 9.640.873.984. La model card disponible no documenta datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, por lo que esos datos no estan disponibles.

La innovacion tecnica principal es el uso de pesos ternarios (-1, 0, +1) en lugar de los pesos de precision reducida convencionales, lo que reduce drasticamente la huella de memoria. La cuantizacion realizada por mradermacher es estatica, con tipos TQ1_0 y TQ2_0, y la model card indica que no hay cuantizaciones imatrix/weighted disponibles en el momento de la ultima revision (readme_rev: 1). No consta informacion sobre decodificacion especulativa, atencion lineal u otras optimizaciones de inferencia en el material proporcionado.

## Capacidades

- Generacion de texto en ingles, con pipeline text-generation.
- Uso conversacional (tag conversational en el repositorio).
- Compatible con endpoints (tag endpoints_compatible).
- Capacidad de razonamiento, codigo o matematicas: no documentada en la model card disponible. La cuantizacion hereda las capacidades del modelo base CMSManhattan/Llama3Ternary_10b, pero no se detallan.
- Tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: solo ingles declarado; no hay evidencia de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local en hardware de consumo: gracias a los 2,6 GB de TQ1_0 o 3,0 GB de TQ2_0, el modelo puede cargarse en portatiles con GPU integrada o en CPU con llama.cpp, algo inviable con un modelo de ~10B en FP16.
- Despliegue en servidores de baja memoria: en contenedores o instancias con poca RAM/VRAM, el modelo permite servir generacion de texto en ingles con una huella reducida y sin necesidad de GPU de gama alta.
- Prototipado de aplicaciones conversacionales en ingles: el tag conversational y el pipeline text-generation lo hacen adecuado para generacion de respuestas en chat basicas antes de escalar a modelos mayores.
- Evaluacion comparativa de cuantizaciones ternarias: permite a desarrolladores comparar TQ1_0 frente a TQ2_0 en calidad y velocidad para decidir el equilibrio tamano/throughput en su despliegue.
- Integracion en pipelines compatibles con endpoints: el tag endpoints_compatible facilita incorporarlo como backend de generacion en arquitecturas de servicio existentes.
- Investigacion sobre modelos ternarios: con 729 descargas y un repo de 5,5 GB, es un recurso util para estudiar el comportamiento de modelos 1.58-bit en tareas de texto en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,6 GB para TQ1_0 y 3,0 GB para TQ2_0 solo en pesos; se debe adicionar memoria para la ventana de contexto, no cuantificada en la model card.
- GPU recomendadas: no hay recomendaciones oficiales en la informacion disponible. Por huella, deberia poder ejecutarse en GPU consumer.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con al menos 4-6 GB de VRAM (por ejemplo, RTX 3050/3060 en adelante); no hay validacion oficial indicada.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp; tambien se referencia Ollama y otros runners GGUF. La libreria declarada es transformers. Opciones como vLLM o TGI no estan documentadas para este repositorio.
- Latencia y throughput: no disponibles. La model card indica que TQ2_0 es un empaquetado ternario "mas rapido" que TQ1_0, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama3Ternary_10b-GGUF (este) | 9.640.873.984 | no disponible | GGUF (TQ1_0, TQ2_0) | llama3 | Repo publico; acceso al modelo base con revision manual |
| CMSManhattan/Llama3Ternary_10b (base) | 9.640.873.984 (según modelo derivado) | no disponible | pesos transformers | llama3 | Requiere solicitud de acceso aprobada manualmente |
| Alternativas de ~10B en GGUF convencional | no disponible | no disponible | GGUF | variable | no disponible |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La cuantizacion ternaria puede reducir la calidad respecto al modelo base en FP/BF16; no hay benchmarks publicados que lo cuantifiquen.
- La model card no documenta la longitud de contexto, el protocolo de entrenamiento ni datos de alineacion (RLHF/DPO), lo que dificulta evaluar fiabilidad en tareas complejas.
- Riesgo de alucinacion: inherente a modelos de lenguaje de esta escala; no hay evaluaciones publicadas.
- Licencia llama3: el uso comercial y la redistribucion estan sujetos a los terminos de la licencia de Llama 3 y a la politica de acceso (solicitud con revision manual del modelo base). No se garantiza acceso sin aprobacion.
- Las cuantizaciones son estaticas; la model card indica que no hay cuantizaciones imatrix/weighted de mradermacher en el momento de la revision.
- Repositorio con muy baja popularidad (1 like, 729 descargas); no hay comunidad que valide su comportamiento en produccion.
- Para produccion se recomienda validar la calidad de las cuantizaciones TQ1_0/TQ2_0 frente al modelo base antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Llama3Ternary_10b-GGUF
- Modelo base: https://huggingface.co/CMSManhattan/Llama3Ternary_10b
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Llama3Ternary_10b-GGUF
- Licencia Llama 3: https://www.llama.com/llama3/license/
- Guia de cuantizaciones GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de cuantizaciones de baja calidad: https://www.nethype.de/huggingface_embed/quantpplgraph.png
