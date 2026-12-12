# AndrPixel/agentica-org_DeepCoder-1.5B-Preview-GGUF-mirror

## Resumen

Este repositorio no es un modelo original, sino un espejo no oficial (mirror) del archivo cuantizado `agentica-org_DeepCoder-1.5B-Preview-Q4_K_M.gguf` publicado por bartowski. El modelo subyacente, DeepCoder-1.5B-Preview, es un modelo de lenguaje de 1.777 millones de parametros (aproximadamente 1,5B en denominacion comercial) orientado a generacion de codigo y razonamiento, desarrollado por agentica-org. Este espejo lo publica el usuario AndrPixel con licencia MIT.

El contenido es una copia byte a byte del archivo original en la revision `ea501cd265c00ceba066ed21a08228090a676e51`, con SHA-256 verificado (`9ddd89eddf8d56b1c16317932af56dc59b49ca2beec735d1332f5a3e0f225714`). El repositorio tiene un tamano de 1,1 GB y contiene unicamente la cuantizacion Q4_K_M en formato GGUF, generada con imatrix.

Su relevancia es limitada: se trata de un artefacto de distribucion para pruebas de infraestructura (segun la propia model card, para testear una aplicacion de servidor de IA), no de una publicacion de referencia. Para uso en produccion conviene acudir al repositorio original de agentica-org o al de bartowski, que incluyen el resto de cuantizaciones y la documentacion completa del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de agentica-org; no se detalla en la informacion proporcionada) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, generada con imatrix); el espejo solo incluye esta variante |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base DeepCoder-1.5B-Preview en la documentacion proporcionada: no se detalla si es un transformer denso, su esquema de atencion ni la composicion del dataset de entrenamiento. El nombre y el tamano (1,5B) sugieren un modelo denso de escala pequena orientado a tareas de codigo, pero no hay confirmacion en los datos disponibles.

Lo unico verificable es el proceso de cuantizacion: el archivo Q4_K_M fue generado por bartowski empleando tecnicas de imatrix (importance matrix), un metodo que calibra los pesos de cuantizacion con datos de ejemplo para reducir la perdida de calidad respecto a una cuantizacion Q4_K_M estandar. El espejo no modifica el archivo en ningun byte; el SHA-256 coincide con el original.

## Capacidades

- Generacion de texto y codigo: el modelo esta orientado, por su denominacion (DeepCoder), a tareas de programacion.
- Razonamiento multi-paso: no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Conversacional: la etiqueta `conversational` del repositorio indica que el formato GGUF soporta plantillas de chat, pero no se detalla el formato exacto.

## Casos de uso

- Evaluacion de infraestructura de inferencia: el proposito declarado del espejo es probar la aplicacion "Mi servidor con IA"; sirve para validar pipelines de carga de GGUF, plantillas de chat y endpoints compatibles sin depender del repositorio original.
- Pruebas de integracion con llama.cpp u Ollama: al ser un unico archivo Q4_K_M de 1,1 GB, permite verificar rapidamente el flujo de descarga, carga y generacion en entornos de desarrollo.
- Generacion de codigo en local con recursos limitados: un modelo de 1,5B cuantizado a Q4 cabe en GPUs de consumo y puede emplearse para autocompletado o generacion de fragmentos de codigo en entornos sin conectividad.
- Prototipado de asistentes de programacion: util para construir demos de asistentes de codigo antes de migrar a un modelo mayor o a la version oficial.
- Validacion de checksums y procedencia: el repositorio documenta el SHA-256 y un `provenance.json`, lo que permite auditar la cadena de custodia del artefacto en entornos con requisitos de trazabilidad.
- Educacion e investigacion: como ejemplo de cuantizacion con imatrix y de practicas de espejado de artefactos en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 1,1 GB en disco; la VRAM necesaria ronda los 1,5-2 GB incluyendo contexto y buffers de la KV cache (estimacion, no dato oficial).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas como RTX 3050, RTX 4060, GTX 1660 o superiores son suficientes.
- Cabe en GPU de consumo: si, en practicamente toda la gama actual y en muchas integradas con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no son la via natural para este formato, aunque existen conversiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepCoder-1.5B-Preview (este espejo) | 1,777B | no disponible | MIT | GGUF Q4_K_M | Espejo no oficial de una unica cuantizacion |
| DeepCoder-1.5B-Preview (bartowski) | 1,777B | no disponible | MIT | Multiples GGUF | Repositorio original de cuantizaciones, con documentacion |
| DeepCoder-1.5B-Preview (agentica-org) | 1,777B | no disponible | MIT | safetensors | Publicacion oficial del modelo |
| Alternativas de ~1,5B orientadas a codigo | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- Es un espejo no oficial: el autor del repositorio no es el desarrollador del modelo ni el propietario de los derechos; cualquier incidencia debe reportarse contra el repositorio original.
- Solo contiene una cuantizacion (Q4_K_M): no hay variantes Q2, Q3, Q5, Q6, Q8 ni FP16, lo que limita el ajuste fino de calidad frente a recursos.
- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales en safetensors; para evaluaciones de calidad rigurosas debe usarse el modelo sin cuantizar.
- Sin datos de benchmarks ni de arquitectura: no es posible estimar su rendimiento relativo con rigor a partir de esta ficha.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano, especialmente en tareas de razonamiento complejo o contextos largos; no cuantificado en la informacion disponible.
- Sesgos: no documentados.
- Idiomas: no documentados; no se garantiza un rendimiento adecuado en castellano.
- Licencia MIT: permite uso comercial y modificacion, pero al tratarse de un espejo conviene verificar la licencia en el repositorio original antes de redistribuir.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Espejo en Hugging Face: https://huggingface.co/AndrPixel/agentica-org_DeepCoder-1.5B-Preview-GGUF-mirror
- Repositorio original de cuantizaciones (bartowski): https://huggingface.co/bartowski/agentica-org_DeepCoder-1.5B-Preview-GGUF
- Repositorio oficial del modelo (agentica-org): https://huggingface.co/agentica-org/DeepCoder-1.5B-Preview
