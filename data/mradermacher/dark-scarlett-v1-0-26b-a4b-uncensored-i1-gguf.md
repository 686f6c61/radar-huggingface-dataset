# mradermacher/Dark-Scarlett-v1.0-26B-A4B-Uncensored-i1-GGUF

## Resumen

Dark-Scarlett-v1.0-26B-A4B-Uncensored-i1-GGUF es una cuantizacion en formato GGUF del modelo Dark-Scarlett-v1.0-26B-A4B-Uncensored, publicado por el usuario mradermacher. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) de 25.233.142.046 parametros totales (aproximadamente 26B), derivado de la familia Gemma (la etiqueta del repositorio indica "gemma4") y con modificaciones de tipo "abliterated", "decensored" y "heretic", es decir, intervenciones orientadas a eliminar o reducir los mecanismos de rechazo y censura del modelo original.

El modelo base es rakshazi/Dark-Scarlett-v1.0-26B-A4B-Uncensored, y esta version concreta es una cuantizacion con imatrix (importance matrix) generada por mradermacher, que ofrece un amplio abanico de niveles de cuantizacion desde IQ1_S (8,4 GB) hasta Q6_K. El nombre "A4B" sugiere 4 mil millones de parametros activos por token, coherente con un diseno MoE disperso.

La relevancia de esta ficha radica en que documenta un modelo especializado en generacion de texto conversacional, role-play (RP) y contenido para adultos (ERP), sin las restricciones de alineamiento habituales, y distribuido bajo licencia Apache 2.0. El repositorio acumula 7007 descargas y esta pensado para despliegue local mediante llama.cpp y derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Gemma (tag "gemma4"); transformer disperso |
| Parametros totales | 25.233.142.046 (aproximadamente 26B) |
| Parametros activos | aproximadamente 4B (según el sufijo "A4B" del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (entre otras) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla el proceso de entrenamiento del modelo base, mas alla de que se trata de un modelo MoE de la familia Gemma con aproximadamente 26B de parametros totales y, presumiblemente, unos 4B activos por token (segun el sufijo "A4B"). Las etiquetas del repositorio indican que ha sido sometido a tecnicas de "abliteration", "decensoring" y "heretic", que consisten en la modificacion de los pesos o de las capas de atencion para suprimir la direccion de rechazo aprendida durante el alineamiento (RLHF/DPO), de modo que el modelo deja de negarse a responder ante determinados prompts.

Esta version concreta es una cuantizacion GGUF con importance matrix (imatrix) generada por mradermacher, que calcula una matriz de importancias a partir de datos de calibracion para asignar mas precision a los pesos mas relevantes. El repositorio incluye el fichero imatrix (0,2 GB) para que otros usuarios puedan generar sus propias cuantizaciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de RLHF/DPO aplicadas en el modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a role-play (RP) y contenido para adultos (ERP), segun las etiquetas del repositorio.
- Modelo "uncensored", "decensored", "abliterated" y "heretic": no aplica los rechazos tipicos del alineamiento de seguridad.
- Capacidad multimodal potencial: la model card indica "This is a vision model - mmproj files (if any) will be in the static repository", aunque los ficheros mmproj no se confirman en el repositorio dinamico.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: limitadas al ingles ("en").
- Capacidad especial de "thinking mode": no documentada.

## Casos de uso

- Role-play conversacional de larga duracion: el modelo esta disenado para mantener personajes y contextos narrativos a lo largo de multiples turnos, lo que lo hace adecuado para aplicaciones de entretenimiento conversacional y ficcion interactiva.
- Generacion de ficcion para adultos: su condicion de modelo "uncensored" permite generar narrativa explicita sin los bloqueos de seguridad habituales, util en plataformas de contenido creativo para adultos con las salvaguardas legales correspondientes.
- Prototipado de asistentes sin restricciones: investigadores que estudian el comportamiento de modelos sin alineamiento pueden usar esta variante para comparar respuestas frente a modelos censurados.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones IQ2/IQ3 (entre 9 y 14 GB), puede ejecutarse en GPUs consumer con 12-16 GB de VRAM mediante llama.cpp, sin depender de servicios en la nube.
- Experimentacion con tecnicas de abliteration: sirve como caso de estudio para analizar como las intervenciones sobre los pesos afectan a la coherencia, la calidad del texto y la tasa de rechazo.
- Generacion de dialogos para videojuegos o narrativa ramificada: su enfasis en RP y conversacion lo hace util para motores de dialogo de personajes no jugadores (NPC) en entornos controlados.
- Fine-tuning posterior: al estar bajo licencia Apache 2.0 y en formato GGUF, puede servir de base para ajustes con LoRA en flujos de trabajo de llama.cpp, aunque la cuantizacion limita el reentrenamiento directo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamanos de fichero del repositorio):
  - i1-IQ1_S: 8,4 GB
  - i1-IQ2_M: 10,5 GB
  - i1-IQ3_S: 12,3 GB
  - i1-IQ4_XS: 14,0 GB
  - i1-Q4_K_M: 16,9 GB
  - i1-Q5_K_M: aproximadamente 19-20 GB (no listado explicitamente en el fragmento, pero coherente con la progresion)
  - i1-Q6_K: no disponible en el fragmento
- GPU recomendadas: para cuantizaciones IQ2/IQ3, GPUs consumer con 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080); para Q4_K_M en adelante, 16-24 GB (RTX 4090, RTX 3090); para Q5/Q6, A100 40 GB o H100 si se busca margen para contexto largo.
- Cabe en GPU consumer: si, en cuantizaciones IQ1 a IQ4 (8,4-14 GB) en GPUs de 12-16 GB; las cuantizaciones Q5/Q6 requieren 20 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. El repositorio incluye el fichero imatrix para generar cuantizaciones propias.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con aproximadamente 4B parametros activos, se espera un throughput superior al de un modelo denso de 26B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dark-Scarlett-v1.0-26B-A4B-Uncensored-i1-GGUF | 25,2B totales, aproximadamente 4B activos | no disponible | apache-2.0 | GGUF | Modelo uncensored/abliterated, solo ingles |
| Dark-Scarlett-v1.0-26B-A4B-Uncensored (base) | 25,2B totales, aproximadamente 4B activos | no disponible | apache-2.0 | safetensors | Version sin cuantizar del mismo modelo |
| Dark-Scarlett-v1.0-26B-A4B-Uncensored-GGUF (static) | 25,2B totales, aproximadamente 4B activos | no disponible | apache-2.0 | GGUF | Cuantizaciones estaticas del mismo modelo, con posibles ficheros mmproj |

No se dispone de datos de benchmarks ni de comparaciones de rendimiento con otros modelos uncensored de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": no aplica las salvaguardas de seguridad habituales, por lo que puede generar contenido danino, ilegal o eticamente problematico. No es apto para despliegues publicos sin filtros adicionales.
- Riesgo elevado de alucinacion: las intervenciones de abliteration pueden degradar la coherencia y la fidelidad factual del modelo.
- Solo soporta ingles; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Longitud de contexto no documentada; se desconoce si soporta ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales sobre material para adultos, difamacion o propiedad intelectual; la responsabilidad recae en el desplegador.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- La cuantizacion introduce perdida de calidad adicional, especialmente en los niveles IQ1 e IQ2 (el propio autor los describe como "for the desperate").
- El tag "vision model" de la model card no se confirma con ficheros mmproj en el repositorio dinamico; verificar en el repositorio estatico antes de asumir capacidades multimodales.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/Dark-Scarlett-v1.0-26B-A4B-Uncensored-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Dark-Scarlett-v1.0-26B-A4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/rakshazi/Dark-Scarlett-v1.0-26B-A4B-Uncensored
- Pagina de descargas del autor: https://hf.tst.eu/model#Dark-Scarlett-v1.0-26B-A4B-Uncensored-i1-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
