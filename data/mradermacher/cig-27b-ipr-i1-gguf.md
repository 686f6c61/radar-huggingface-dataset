# mradermacher/CIG-27B-IPR-i1-GGUF

## Resumen

CIG-27B-IPR-i1-GGUF es una cuantizacion en formato GGUF del modelo Pictor-27B, desarrollado originalmente por CodeImageGen y cuantizado por mradermacher. Se trata de un modelo especializado en generacion de imagenes basada en codigo (code-based-image-generation): en lugar de producir pixeles directamente, genera codigo JavaScript que, al ejecutarse, dibuja la imagen solicitada. Esta ficha cubre exclusivamente la distribucion cuantizada, no el modelo base original.

El modelo cuenta con 27.320.697.856 parametros (aproximadamente 27,3 mil millones) y esta publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las de dicha licencia. La cuantizacion incluye variantes con imatrix (importancia matrix) que mejoran la calidad respecto a las cuantizaciones estaticas, con tamanos que van desde 11,3 GB en i1-Q2_K hasta 22,5 GB en i1-Q6_K.

Su relevancia radica en el enfoque poco habitual de generar imagenes mediante codigo ejecutable en lugar de difusion sobre pixeles, lo que permite resultados deterministas, editables y reproducibles. El repo tiene 3316 descargas y esta etiquetado para text-to-image, con soporte unicamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Pictor-27B; tags indican transformers) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Pictor-27B mas alla de que se distribuye a traves de la libreria transformers y que su tarea es la generacion de imagenes basada en codigo. No se especifican el tipo de transformer, el numero de capas, la composicion del dataset de entrenamiento, el volumen de tokens ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Lo que si es caracteristico de este modelo es su paradigma de salida: genera codigo JavaScript (etiqueta `javascript` en el repo) que representa la imagen, en lugar de sintetizar pixeles mediante un decoder de difusion. La cuantizacion realizada por mradermacher emplea imatrix (matriz de importancia) para preservar la calidad en las variantes IQ, y se ofrece tambien una version estatica en el repo `CIG-27B-IPR-GGUF`.

## Capacidades

- Generacion de imagenes basada en codigo: produce codigo JavaScript que dibuja la imagen solicitada a partir de una descripcion textual.
- Text-to-image mediante representacion programatica, lo que permite imagenes deterministas y editables.
- Conversacional: el tag `conversational` sugiere soporte de interaccion multi-turno, aunque no se detalla su alcance.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia estandar.
- Idioma: unicamente ingles.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo thinking.

## Casos de uso

- Generacion de ilustraciones tecnicas reproducibles: el modelo produce codigo JavaScript que puede versionarse y regenerarse de forma determinista, util para documentacion tecnica donde la reproducibilidad importa.
- Creacion de graficos y diagramas programaticos: al generar codigo en lugar de pixeles, el resultado puede integrarse en pipelines web y modificarse a nivel de codigo.
- Prototipado rapido de assets visuales: equipos de frontend pueden obtener snippets JavaScript que renderizan imagenes sin depender de un servicio de difusion externo.
- Educacion y demostraciones de code-based image generation: sirve para ilustrar el paradigma de generar imagenes mediante codigo ejecutable.
- Automatizacion de contenido visual en entornos con requisitos de auditabilidad: el codigo generado es inspeccionable antes de ejecutarse, a diferencia de una imagen opaca.
- Investigacion sobre representaciones programaticas de imagenes: permite comparar este enfoque frente a modelos de difusion clasicos en tareas controladas.
- Despliegue en local con llama.cpp u Ollama: las cuantizaciones GGUF permiten ejecutar el modelo en hardware propio sin depender de APIs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: desde aproximadamente 11,3 GB (i1-Q2_K) hasta 22,5 GB (i1-Q6_K); la variante recomendada i1-Q4_K_M ocupa 17,1 GB.
- GPU recomendadas: no especificadas por el autor. Por tamano, las cuantizaciones bajas (Q2_K, Q3) podrian caber en GPUs consumer de 16 GB o mas; las medias y altas (Q4_K_M en adelante) requieren 24 GB o mas.
- Cabe en GPU consumer: las variantes Q2_K y Q3 son las mas viables en tarjetas de 12-16 GB con offloading parcial; las de 24 GB (por ejemplo, RTX 3090/4090) pueden alojar Q4_K_M y Q5.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| CIG-27B-IPR-i1-GGUF | 27,3 B | no disponible | GGUF | apache-2.0 | Generacion de imagenes mediante codigo JavaScript |
| Pictor-27B (base) | 27,3 B | no disponible | safetensors | apache-2.0 | Generacion de imagenes mediante codigo JavaScript |
| CIG-27B-IPR-GGUF (estatico) | 27,3 B | no disponible | GGUF | apache-2.0 | Misma tarea, cuantizacion estatica sin imatrix |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza calidad en otros idiomas.
- Es una cuantizacion: las variantes de baja precision (Q2, Q3) degradan la calidad respecto al modelo base en safetensors.
- No se dispone de informacion sobre sesgos del modelo base ni sobre su tasa de alucinacion.
- El modelo genera codigo JavaScript que debe ejecutarse para producir la imagen; implica riesgos de seguridad si el codigo se ejecuta sin sandbox en entornos de produccion.
- No se documentan la longitud de contexto ni los limites de la entrada, lo que dificulta planificar su uso en produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Pictor-27B por si anadiesen restricciones adicionales.
- El repo pesa 220,5 GB en total; descargar solo la variante de cuantizacion necesaria.

## Enlaces

- Modelo cuantizado: https://huggingface.co/mradermacher/CIG-27B-IPR-i1-GGUF
- Modelo base: https://huggingface.co/CodeImageGen/Pictor-27B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/CIG-27B-IPR-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#CIG-27B-IPR-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
