# flintglass/PrismCSS-4B-GGUF

## Resumen

PrismCSS-4B-GGUF es la distribucion en formato GGUF del modelo PrismCSS-4B, desarrollado por el usuario flintglass y afinado especificamente para la generacion y validacion de selectores CSS en tareas de scraping web y automatizacion con Playwright. El modelo parte de una base de 4.205.751.296 parametros (aproximadamente 4,2 B) y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de este modelo radica en su especializacion: en lugar de ser un modelo generalista, esta orientado a un dominio tecnico concreto (CSS, selectores, HTML y Playwright) y reporta un 77,60 % de All-3-DOM Pass@1 en el corpus PrismCSS-Hard-Corpus, con un 99,40 % de CSS valido. La version GGUF esta pensada para ejecucion local con llama.cpp y Ollama, lo que facilita su despliegue en entornos sin GPU de gran capacidad.

El repositorio ocupa 2,7 GB e incluye una unica cuantizacion Q4_K_M de 2,55 GB, lo que lo hace apto para equipos de consumo. El modelo esta etiquetado unicamente en ingles y su pipeline es text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base PrismCSS-4B: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o mecanismos de atencion utilizados. Tampoco se indica la longitud de contexto soportada ni el numero de tokens de entrenamiento.

El modelo fue afinado sobre el dataset flintglass/PrismCSS-Hard-Corpus, un corpus orientado a tareas de generacion de selectores CSS sobre estructuras HTML y escenarios de Playwright. La model card reporta una mejora de +45,40 puntos en All-3-DOM Pass@1 respecto al modelo base, alcanzando 77,60 %, y un 99,40 % de CSS valido. No se documenta si el entrenamiento incluyo RLHF, DPO u otras tecnicas de alineacion, ni si se emplearon tecnicas de decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto orientada a dominios tecnicos de desarrollo web.
- Generacion y validacion de selectores CSS para scraping y automatizacion.
- Manejo de estructuras HTML y contexto de Playwright.
- Generacion de codigo orientado a extraccion de datos en paginas web.
- Capacidad conversacional (etiqueta conversational en metadatos).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Scraping web automatizado con Playwright: el modelo puede generar selectores CSS validos para localizar elementos en paginas HTML, reduciendo el trabajo manual de inspeccion del DOM en pipelines de extraccion de datos.
- Generacion de selectores robustos en entornos cambiantes: con un 99,40 % de CSS valido reportado, es adecuado para generar selectores que se integren en scripts de automatizacion de navegador sin fallos sintacticos.
- Automatizacion de pruebas end-to-end: puede asistir en la generacion de localizadores CSS para frameworks de testing sobre Playwright, acelerando la escritura de pruebas.
- Extraccion de datos estructurados desde HTML: el modelo puede producir expresiones de seleccion para alimentar procesos de parsing y transformacion de contenido web.
- Asistencia a desarrolladores en tareas de front-end: generacion de selectores para estilos o consultas sobre el DOM en flujos de desarrollo.
- Despliegue local en entornos con recursos limitados: al estar cuantizado en Q4_K_M (2,55 GB), puede ejecutarse en portatiles y estaciones de trabajo sin GPU dedicada mediante Ollama o llama.cpp, integrándose en herramientas internas de scraping.
- Generacion de codigo de automatizacion web en pipelines de CI/CD: puede integrarse como paso de generacion de selectores en flujos automatizados de validacion de paginas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| All-3-DOM Pass@1 (PrismCSS-Hard-Corpus) | 77,60 % | +45,40 pts respecto al modelo base |
| CSS valido | 99,40 % | no disponible comparativa |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,55 GB para la cuantizacion Q4_K_M (tamano del archivo), mas overhead de contexto y runtime; se estima un rango de 3-4 GB en funcion de la longitud de contexto.
- GPU recomendadas: no se especifican en la informacion proporcionada; por tamano, cualquier GPU con 4 GB o mas de VRAM es suficiente.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060 y superiores).
- Opciones de despliegue: Ollama (`ollama run hf.co/flintglass/PrismCSS-4B-GGUF:Q4_K_M`), llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCSS-4B-GGUF | 4,2 B | no disponible | 77,60 % All-3-DOM Pass@1 | Apache-2.0 | Hugging Face |
| PrismCSS-4B (base) | 4,2 B | no disponible | 32,20 % All-3-DOM Pass@1 (inferido de +45,40 pts) | Apache-2.0 | Hugging Face |
| Alternativas generalistas de ~4 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; como modelo de generacion de codigo, puede producir selectores sintacticamente validos pero semanticamente incorrectos para el DOM objetivo.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta especificada, lo que impide garantizar el manejo de documentos HTML extensos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion; el modelo esta especializado en CSS/scraping y no debe emplearse como modelo generalista. La model card no documenta arquitectura, contexto ni datos de entrenamiento detallados, lo que limita la evaluacion de riesgos.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/PrismCSS-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismCSS-4B
- Dataset: https://huggingface.co/datasets/flintglass/PrismCSS-Hard-Corpus
