# hletrd/Ling-3.2-flash-Uncensored-GGUF

## Resumen

Ling-3.2-flash-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo Ling-3.2-flash-Uncensored, una variante "abliterated" y sin censura del modelo base Ling-3.2-flash de inclusionAI. Lo publica el usuario hletrd en Hugging Face y esta pensado para su uso con llama.cpp y entornos compatibles con GGUF (endpoints compatibles), orientado a generacion de texto conversacional.

El modelo original es un transformer de tipo Mixture of Experts (MoE) con 563.946.483.520 parametros totales segun los metadatos del Hub, lo que lo situa en la categoria de modelos MoE de gran escala. La variante Uncensored elimina parcialmente los mecanismos de rechazo del modelo base mediante tecnicas de abliteration, de modo que responde a un rango mas amplio de peticiones que la version original.

Su relevancia practica reside en que ofrece una version ejecutable localmente (GGUF cuantizado, con imatrix) de un modelo MoE de gran tamano, bajo licencia MIT, lo que facilita experimentacion e integracion en pipelines propios sin depender de APIs propietarias. No obstante, el repositorio esta restringido (gated) y el tamano del repo es de 2618,7 GB, lo que implica un coste de almacenamiento y descarga considerable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 563.946.483.520 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

Ling-3.2-flash es un modelo basado en arquitectura Mixture of Experts (MoE), segun las etiquetas del repositorio y el recuento de parametros de los metadatos (mas de 563.000 millones de parametros totales). La variante publicada por hletrd es una version "abliterated" del modelo original de inclusionAI, un proceso de modificacion de pesos que busca atenuar las direcciones de activacion asociadas a comportamientos de rechazo, dando lugar a un modelo "uncensored".

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens procesados, la composicion de los datos ni los metodos de alineacion empleados (RLHF, DPO u otros) en la informacion proporcionada. La cuantizacion GGUF se ha generado empleando imatrix (importance matrix), una tecnica que mejora la fidelidad de la cuantizacion en modelos MoE al ponderar los pesos segun su impacto en las activaciones.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y generacion de contenido general propio del modelo base Ling-3.2-flash (capacidades especificas no detalladas en la informacion disponible).
- Ejecucion local mediante llama.cpp y entornos compatibles con GGUF y endpoints.
- Comportamiento sin censura parcial gracias a la abliteration, con menor tasa de rechazos en peticiones que el modelo base rechazaria.
- Capacidades multilingues y de tool calling: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el efecto de la abliteration comparando respuestas del modelo uncensored frente al original de inclusionAI.
- Evaluacion de cuantizaciones MoE: el uso de imatrix y GGUF permite medir la degradacion de calidad al cuantizar modelos de 563.000 millones de parametros y comparar niveles de cuantizacion.
- Generacion de texto creativo sin restricciones de rechazo: escritura de ficcion, guiones o contenido que modelos altamente alineados suelen rechazar.
- Pruebas de red teaming y evaluacion de robustez: analisis de como un modelo sin filtros de rechazo responde a peticiones adversarias en entornos controlados.
- Despliegue local con llama.cpp: integracion en servidores propios con endpoints compatibles para prototipos de inferencia sin depender de servicios en la nube.
- Base para fine-tuning experimental: servir como punto de partida para ajustes posteriores en dominios concretos, aprovechando la licencia MIT para uso comercial.
- Benchmarking de infraestructura: evaluar throughput y latencia de modelos MoE masivos cuantizados en hardware propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en detalle; con 563.946.483.520 parametros totales, el modelo completo en precision reducida requiere cientos de GB de memoria, por lo que la inferencia practica depende de cuantizaciones agresivas y, probablemente, de descarga/offloading de expertos.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el volumen de parametros hace improbable la ejecucion completa en una unica GPU de consumo.
- Opciones de despliegue: llama.cpp (libreria declarada) y endpoints compatibles con GGUF; vLLM, Ollama o TGI no se indican en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Ling-3.2-flash-Uncensored-GGUF | 563.946.483.520 | no disponible | MIT | GGUF | gated en Hugging Face |
| hletrd/Ling-3.2-flash-Uncensored | no disponible | no disponible | no disponible | pesos completos | Hugging Face |
| inclusionAI/Ling-3.2-flash | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Los datos de rendimiento de esta comparativa son no disponibles; solo se dispone de los metadatos del repositorio cuantizado.

## Limitaciones y advertencias

- La abliteration elimina mecanismos de rechazo: el modelo puede generar contenido sensible, sesgado o inapropiado sin filtros, lo que supone un riesgo en aplicaciones orientadas al publico.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad para esta variante ni para el modelo base en la informacion disponible.
- Sin datos de idiomas ni de contexto: se desconoce el soporte real multilingue y la ventana de contexto efectiva tras la cuantizacion.
- Al ser una cuantizacion GGUF, puede existir degradacion de calidad respecto al modelo original en precision completa, especialmente en niveles de cuantizacion bajos.
- Repositorio gated: requiere aceptar condiciones en Hugging Face antes del acceso, lo que puede afectar a automatizaciones y pipelines de CI/CD.
- Tamano del repo de 2618,7 GB: el almacenamiento y la descarga suponen un coste relevante y pueden no ser viables en infraestructura limitada.
- Licencia MIT: permite uso comercial, pero el usuario debe asumir la responsabilidad legal y etica del contenido generado sin filtros.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-GGUF
- Modelo base (Uncensored): https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.2-flash
