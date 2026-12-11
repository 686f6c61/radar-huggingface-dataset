# merterbak/Mert-Bilge-9B-Instruct-TR-GGUF

## Resumen

Mert-Bilge-9B-Instruct-TR-GGUF es la version cuantizada en formato GGUF del modelo instructivo Mert-Bilge-9B-Instruct-TR, un ajuste fino de tipo comunitario sobre Bilge-9B-Base, el modelo base desarrollado por TÜBİTAK BİLGEM (Turquía). El autor, merterbak, publica esta variante lista para ejecutarse localmente con llama.cpp, Ollama o LM Studio, lo que la hace accesible en hardware de consumo sin necesidad de infraestructura de servidores GPU. El modelo esta especializado exclusivamente en turco y orientado a conversacion e instrucciones.

El modelo cuenta con 9.031.693.312 parametros totales (aproximadamente 9B) y se distribuye en cinco niveles de cuantizacion que van desde Q4_K_M (5,5 GB) hasta BF16 (18,1 GB). La plantilla de chat es ChatML, con los tokens especiales de inicio y fin de turno incluidos en los propios archivos GGUF. El repositorio ocupa 47,1 GB en total.

Su relevancia actual radica en que ofrece una alternativa de inferencia local para turco con un tamano manejable en GPUs de consumo, algo poco comun en modelos de 9B especializados en un unico idioma. No obstante, se trata de un modelo con cero descargas en el momento de la consulta, licencia propia restrictiva y sin benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, derivado de Bilge-9B-Base) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (Bilge Community License) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Bilge-9B-Base mas alla de que se trata de un transformer de aproximadamente 9B parametros. El modelo original Mert-Bilge-9B-Instruct-TR es un ajuste fino instructivo sobre dicha base, y esta version GGUF es una conversion mediante llama.cpp del modelo instructivo, sin reentrenamiento adicional. La model card remite a la pagina del modelo base para consultar los detalles sobre datos de entrenamiento y metodo.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica informacion tecnica concreta es la plantilla de chat (ChatML con etiquetas de inicio y fin de turno) y los parametros de generacion recomendados: temperature=0.6, top_p=0.9 y repeat_penalty=1.0, con la advertencia de que valores superiores a 1.0 en la penalizacion por repeticion degradan las salidas de tablas y formulas.

## Capacidades

- Generacion de texto conversacional en turco, con formato instructivo y plantilla ChatML.
- Respuesta a instrucciones multi-turno dentro de la ventana de contexto configurada.
- Generacion de tablas y formulas (la model card advierte sobre su sensibilidad a la penalizacion por repeticion).
- Ejecucion local mediante llama.cpp, Ollama y LM Studio.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en Hugging Face).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al turco segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Asistente conversacional en turco para atencion al cliente: el modelo puede gestionar dialogos multi-turno con la plantilla ChatML y ejecutarse en local con llama-server, lo que permite desplegarlo sin depender de APIs externas y con control total sobre los datos.
- Generacion de contenido en turco para blogs y documentacion: con temperature=0.6 y top_p=0.9 se obtienen respuestas coherentes para redaccion asistida, aunque requiere revision humana por el riesgo de alucinacion.
- Prototipado rapido de aplicaciones de chat: al estar en GGUF, se integra en Ollama y LM Studio en minutos, lo que lo hace adecuado para validar ideas antes de invertir en infraestructura.
- Investigacion sobre modelos especializados en un solo idioma: sirve como caso de estudio de ajuste fino comunitario sobre una base institucional turca (BİLGEM), con cuantizaciones que permiten comparar el impacto de la precision en la calidad de salida.
- Procesamiento de texto en entornos con GPU de consumo: con Q4_K_M (5,5 GB) cabe en GPUs de 8 GB o mas, lo que permite tareas de resumen y reescritura de documentos en turco en estaciones de trabajo personales.
- Generacion de tablas y formulas tecnicas: la model card menciona expresamente este tipo de salida, por lo que puede emplearse para estructurar datos tabulares o expresiones matematicas en turco, manteniendo repeat_penalty en 1.0.
- Despliegue en entornos con requisitos de soberania de datos: al ejecutarse integramente en local y estar bajo una licencia especifica, encaja en escenarios donde los datos no pueden salir de la organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5 GB con Q4_K_M, 6,4 GB con Q5_K_M, 7,4 GB con Q6_K, 9,6 GB con Q8_0 y 18,1 GB con BF16 (tamanos de archivo; la VRAM real depende del contexto y del backend).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 para las cuantizaciones altas; A100 o H100 para BF16 y despliegues concurrentes.
- Cabe en GPU de consumo: si, con Q4_K_M en GPUs de 8 GB o mas; Q5_K_M y Q6_K requieren 8-12 GB; Q8_0 requiere 12-16 GB.
- Opciones de despliegue: llama.cpp (`llama-server -hf ... --jinja -c 8192`), Ollama (`ollama run hf.co/...`), LM Studio y cualquier herramienta compatible con GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Mert-Bilge-9B-Instruct-TR-GGUF | 9,03B | no disponible | turco | bilge-community-1.0 | GGUF |
| Modelos comparables de 9B en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos alternativos de la misma categoria en la documentacion proporcionada, por lo que no es posible establecer una comparativa con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en turco; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- No hay benchmarks publicados, por lo que no es posible evaluar su calidad frente a alternativas con datos objetivos.
- Riesgo de alucinacion inherente a los modelos generativos; requiere validacion humana en produccion.
- La licencia bilge-community-1.0 es una licencia propia con posibles restricciones de uso comercial; es imprescindible revisar LICENSE, NOTICE y TRADEMARK.md antes de un despliegue comercial.
- El modelo es un trabajo comunitario independiente y no esta afiliado a TÜBİTAK ni a TÜBİTAK BİLGEM, segun declara el propio autor.
- La penalizacion por repeticion superior a 1.0 degrada las salidas de tablas y formulas, lo que limita el ajuste fino de la generacion en esos casos.
- El repositorio registra cero descargas en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La longitud de contexto no esta documentada; el ejemplo oficial usa 8192 tokens, por lo que no debe asumirse una ventana mayor.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/merterbak/Mert-Bilge-9B-Instruct-TR-GGUF
- Modelo base instructivo: https://huggingface.co/merterbak/Mert-Bilge-9B-Instruct-TR
- Licencia Bilge: https://bilge.gov.tr/license
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia del modelo (archivo): https://huggingface.co/merterbak/Mert-Bilge-9B-Instruct-TR-GGUF/blob/main/LICENSE
- Aviso legal (archivo): https://huggingface.co/merterbak/Mert-Bilge-9B-Instruct-TR-GGUF/blob/main/NOTICE
- Marcas registradas (archivo): https://huggingface.co/merterbak/Mert-Bilge-9B-Instruct-TR-GGUF/blob/main/TRADEMARK.md
