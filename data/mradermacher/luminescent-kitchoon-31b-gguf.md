# mradermacher/Luminescent-Kitchoon-31B-GGUF

## Resumen

Luminescent-Kitchoon-31B-GGUF es la version cuantizada en formato GGUF del modelo Luminescent-Kitchoon-31B, desarrollado por Cyclone-Labs y cuantizado por mradermacher. Se trata de un merge de modelos orientado a roleplay, narrativa (storytelling) y contenido para adultos (nsfw), construido sobre una arquitectura transformer densa de aproximadamente 30.700 millones de parametros. El modelo base esta publicado bajo licencia Apache 2.0 y esta etiquetado para uso conversacional en ingles.

La relevancia de esta publicacion radica en que ofrece el modelo en una amplia gama de cuantizaciones GGUF (desde Q2_K hasta Q8_0, ademas de variantes IQ4_XS y ficheros mmproj multimodales), lo que permite ejecutarlo en hardware de consumo y en entornos de despliegue basados en llama.cpp. Con 2.252 descargas acumuladas, es una opcion practica para quienes necesitan un modelo de 31B especializado en generacion creativa sin depender de infraestructura de GPU de datacenter.

Al tratarse de un merge de modelos sin model card tecnica detallada, no se dispone de informacion sobre datos de entrenamiento, composicion del dataset ni resultados de benchmarks. El repositorio ocupa 213,9 GB en total debido a la multiplicidad de cuantizaciones incluidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de merge de modelos) |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base |
| Tamano del repo | 213,9 GB |
| Modelo base | Cyclone-Labs/Luminescent-Kitchoon-31B |
| Cuantizador | mradermacher |
| Fecha de creacion | 2026-12-10 |

## Arquitectura y entrenamiento

El modelo es un merge de modelos (tag "merge" en la model card) construido por Cyclone-Labs sobre una arquitectura transformer densa de aproximadamente 30,7 mil millones de parametros. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o fine-tuning supervisado en el proceso de creacion del merge. La model card del repositorio cuantizado no incluye detalles tecnicos sobre la arquitectura interna, las capas de atencion ni innovaciones como decodificacion especulativa o atencion lineal.

La version aqui descrita es una cuantizacion estatica realizada por mradermacher mediante llama.cpp, con cuantizaciones de tipo K-quant e IQ-quant. Se ofrecen tambien ficheros mmproj (multi-modal supplement) en Q8_0 y f16, lo que sugiere que el modelo base podria tener capacidades multimodales (vision), aunque no se detalla en la informacion disponible. Existe ademas una version con cuantizaciones ponderadas/imatrix en el repositorio Luminescent-Kitchoon-31B-i1-GGUF.

## Capacidades

- Generacion de texto conversacional y narrativo, con especial enfasis en roleplay y storytelling segun los tags del modelo.
- Generacion de contenido para adultos (nsfw), etiquetado explicitamente en la model card.
- Conversacion multi-turno (tag "conversational").
- Posible soporte multimodal (vision) por la presencia de ficheros mmproj, aunque no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (thinking mode, audio): no disponible en la informacion.

## Casos de uso

- Roleplay conversacional: el modelo esta disenado especificamente para mantener personajes y conversaciones multi-turno con coherencia narrativa, adecuado para plataformas de entretenimiento conversacional.
- Generacion de ficcion y narrativa: util para escritores que necesitan generar borradores de relatos, dialogos o tramas con un modelo de 31B ejecutable localmente.
- Prototipado de chatbots de personaje: su naturaleza de merge orientado a roleplay lo hace idoneo para construir asistentes con personalidad definida en entornos de prueba.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (18,8 GB) y Q5_K_M (21,9 GB) permiten ejecutarlo en GPUs con 24 GB de VRAM, facilitando pruebas sin infraestructura cloud.
- Investigacion sobre merges de modelos: sirve como caso de estudio para analizar el comportamiento de modelos fusionados en tareas creativas.
- Generacion de contenido para adultos en entornos controlados: su etiqueta nsfw lo hace adecuado para aplicaciones de ficcion para adultos, siempre con las salvaguardas legales y eticas correspondientes.
- Experimentacion con cuantizaciones: la amplia gama de cuantizaciones permite comparar calidad y rendimiento entre Q2_K y Q8_0 en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion:
  - Q2_K: ~12,0 GB
  - Q3_K_S: ~13,9 GB
  - Q3_K_M: ~15,4 GB
  - Q3_K_L: ~16,7 GB
  - IQ4_XS: ~17,0 GB
  - Q4_K_S: ~17,9 GB
  - Q4_K_M: ~18,8 GB
  - Q5_K_S: ~21,4 GB
  - Q5_K_M: ~21,9 GB
  - Q6_K: ~25,3 GB
  - Q8_0: ~32,7 GB
- GPU recomendadas: para Q4_K_M y Q5_K_M, GPUs con 24 GB de VRAM (RTX 3090, RTX 4090, A10G). Para Q6_K y Q8_0, se requiere A100 40GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q5_K_M con GPUs de 16-24 GB (RTX 4080, RTX 4090, RTX 3090). Las cuantizaciones Q6_K y Q8_0 requieren 32 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. Los ficheros mmproj permiten despliegue multimodal si el runtime lo soporta.
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de contexto que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Contenido nsfw: el modelo esta etiquetado como "not-for-all-audiences" y orientado a contenido para adultos; no es adecuado para aplicaciones dirigidas a menores ni para entornos sin las salvaguardas oportunas.
- Solo ingles declarado: no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Riesgo de alucinacion: al ser un merge sin model card tecnica detallada, no hay informacion sobre mitigaciones de alucinacion; se recomienda validacion humana en produccion.
- Sesgos conocidos: no disponible en la informacion.
- Limitaciones de contexto: no disponible; se desconoce la ventana de contexto maxima soportada.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado (especialmente nsfw) puede estar sujeto a restricciones legales segun la jurisdiccion y la plataforma de despliegue.
- Ausencia de benchmarks: no hay evidencia publicada de calidad o rendimiento frente a alternativas, lo que dificulta la evaluacion objetiva.
- Modelo base sin documentacion tecnica: al ser un merge, la trazabilidad de los datos de entrenamiento es limitada.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Luminescent-Kitchoon-31B-GGUF
- Modelo base: https://huggingface.co/Cyclone-Labs/Luminescent-Kitchoon-31B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Luminescent-Kitchoon-31B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Luminescent-Kitchoon-31B-GGUF
- Preguntas frecuentes y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
