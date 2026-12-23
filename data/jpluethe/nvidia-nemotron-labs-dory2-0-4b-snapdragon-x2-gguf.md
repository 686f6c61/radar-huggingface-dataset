# Jpluethe/NVIDIA-Nemotron-Labs-Dory2.0-4B-Snapdragon-X2-GGUF

## Resumen

Nemotron Labs Dory 2.0 4B es un modelo de lenguaje de 4.000 millones de parametros desarrollado por NVIDIA, publicado en su checkpoint base en precision BF16 bajo la referencia `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`. La ficha que nos ocupa no es el modelo original, sino una pagina de proyecto de cuantizacion GGUF independiente creada por el usuario Jpluethe, orientada a ejecutar el modelo en portatiles con Snapdragon X2 bajo Linux ARM64.

Es importante senalar que, en el momento de la consulta, esta pagina no contiene ficheros de modelo: se trata de un anuncio de proyecto con un plan de evaluacion pendiente. El objetivo declarado es comparar precision y latencia de cuantizaciones GGUF con uno a cuatro bucles frente al checkpoint BF16 de NVIDIA.

Su relevancia radica en el interes creciente por ejecutar modelos de 4B en hardware ARM de consumo (portatiles Snapdragon X2 con NPU/CPU ARM64), donde el ecosistema GGUF y llama.cpp permite inferencia local sin GPU dedicada. La licencia del modelo base es OpenMDW 1.1, mientras que el codigo y la documentacion originales del proyecto usan MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: transformer, segun nomenclatura Nemotron; no confirmado en la informacion) |
| Parametros totales | 4B (segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el proyecto planea cuantizaciones GGUF; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (modelo base y pesos cuantizados); MIT para codigo y documentacion del proyecto |
| Formato de pesos | GGUF (planificado; aun sin ficheros publicados) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Por el nombre y la familia (Nemotron Labs Dory 2.0 4B) se trata de un modelo de lenguaje de 4.000 millones de parametros distribuido por NVIDIA en BF16. No se han proporcionado datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas especificas.

El proyecto de cuantizacion de Jpluethe se centra en generar versiones GGUF para Snapdragon X2 y evaluar el impacto de "uno a cuatro bucles" en precision y latencia frente al checkpoint BF16. No se especifica que significa exactamente "loops" en este contexto (posiblemente iteraciones de decodificacion especulativa o pasadas de refinamiento), por lo que debe tratarse como un detalle experimental no confirmado.

## Capacidades

- Generacion de texto en el modelo base (capacidades concretas no documentadas en esta pagina).
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Ejecucion local en hardware ARM64 (Snapdragon X2) mediante GGUF, objetivo declarado del proyecto.

## Casos de uso

- Inferencia local en portatiles Snapdragon X2: el proyecto busca ofrecer una via para ejecutar un modelo de 4B en CPU/NPU ARM64 bajo Linux sin GPU dedicada, usando el formato GGUF.
- Evaluacion comparativa de cuantizaciones: servir como banco de pruebas para medir precision y latencia de GGUF frente al checkpoint BF16 en un mismo hardware.
- Desarrollo de pipelines de IA en el borde (edge): un modelo de 4B cuantizado puede integrarse en aplicaciones de escritorio con requisitos de privacidad, manteniendo los datos en local.
- Prototipado de asistentes de texto offline: generacion de resumenes, borradores o respuestas en aplicaciones de escritorio sin conexion.
- Investigacion sobre rendimiento ARM64: estudio del comportamiento de llama.cpp y GGUF en arquitecturas ARM de consumo.
- Educacion y experimentacion: entorno de bajo coste para probar modelos de NVIDIA en hardware no tradicional.
- Nota: estos casos son potenciales; al no haber ficheros publicados ni benchmarks, no hay validacion empirica disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el primer experimento comparara precision y latencia con uno a cuatro bucles frente al checkpoint BF16 de NVIDIA, pero no aporta cifras.

## Requisitos de hardware

- VRAM estimada: no disponible. Para un modelo de 4B en GGUF, las estimaciones habituales serian aproximadamente 2,5-3 GB en Q4_K_M y 4-5 GB en Q8_0, pero son estimaciones genericas no confirmadas para este modelo.
- GPU recomendadas: no disponible; el proyecto apunta a Snapdragon X2 (ARM64) en lugar de GPU dedicada.
- Compatibilidad con GPU de consumo: no confirmada; el foco declarado es CPU/NPU ARM64.
- Opciones de despliegue: llama.cpp y el ecosistema GGUF (Ollama, LM Studio) serian las vias naturales, aunque no se confirman en la informacion.
- Latencia y throughput: no disponibles; forman parte del plan de evaluacion pendiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron Labs Dory 2.0 4B (base BF16) | 4B | no disponible | openmdw-1.1 | Disponible en Hugging Face (nvidia) |
| Esta pagina GGUF (Jpluethe) | 4B | no disponible | openmdw-1.1 (pesos), MIT (codigo) | Sin ficheros publicados |
| Alternativas de 4B comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- La pagina no contiene ficheros de modelo: no es utilizable en produccion ni en pruebas en el momento de la consulta.
- No hay benchmarks, evaluaciones de precision ni datos de latencia publicados.
- La arquitectura, contexto, idiomas y capacidades del modelo base no estan documentados en esta pagina.
- El termino "loops" del plan experimental no esta definido; su interpretacion es incierta.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Licencia: el modelo base y los pesos cuantizados estan bajo OpenMDW 1.1; conviene revisar sus terminos antes de uso comercial. El codigo y la documentacion del proyecto usan MIT.
- El proyecto es independiente de NVIDIA y no cuenta con validacion oficial del fabricante.

## Enlaces

- Pagina del proyecto en Hugging Face: https://huggingface.co/Jpluethe/NVIDIA-Nemotron-Labs-Dory2.0-4B-Snapdragon-X2-GGUF
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Repositorio GitHub del proyecto: https://github.com/JLuethe/X2-NVIDIA-Nemotron-Labs-Dory2.0
