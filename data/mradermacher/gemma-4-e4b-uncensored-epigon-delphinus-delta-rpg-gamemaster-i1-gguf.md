# mradermacher/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-i1-GGUF

## Resumen
Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-i1-GGUF es una cuantizacion GGUF en formato imatrix (metodo i1) del modelo Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster, realizada por el usuario mradermacher. Se trata de un modelo derivado de la familia Gemma 4 (tamano E4B), ajustado para juegos de rol, escritura creativa, narracion tipo Game Master de juegos de mesa (TTRPG/D&D) y uso en clientes como SillyTavern, con soporte declarado de tool calling, vision y audio, y sin censura ("uncensored", "deslopped", tras una etapa DPO). El autor del modelo cuantizado publica el paquete en la libreria `transformers`/`gguf` con licencia Apache 2.0 y peso total declarado de 7.463.013.674 parametros.

Su relevancia radica en que permite ejecutar localmente, mediante llama.cpp u Ollama, una alternativa especializada en rol y escritura creativa con cuantizaciones desde ~3,4 GB (IQ1_S) hasta Q4_K_M en adelante, lo que baja las barreras de hardware frente al modelo base en precision completa. El repositorio incluye un archivo imatrix para reproducir cuantizaciones y remite a un repositorio "static" para los quants no imatrix y los ficheros mmproj del componente de vision.

La ficha describe el paquete GGUF publicado en Hugging Face; los datos de arquitectura interna, longitudes de contexto o composicion del dataset de entrenamiento no figuran en la informacion proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4, tamano E4B; no se detalla en la informacion) |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS y superiores (la model card menciona tambien Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q4_0, Q4_1) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); repo en transformers/gguf |

## Arquitectura y entrenamiento
La informacion disponible no describe la arquitectura interna del modelo base mas alla de su pertenencia a la familia Gemma 4 y del tamano E4B, ni de los detalles de su proceso de entrenamiento. Los tags de la model card indican que el modelo ha pasado por una etapa de DPO ("dpo") y una etapa de "deslopped" junto con ajustes orientados a "uncensored", roleplay, escritura creativa y narracion tipo Game Master (TTRPG/D&D). Tambien se declara soporte multimodal (vision y audio), sin especificar si las modalidades estan activas en los GGUF o requieren ficheros mmproj aparte (la model card indica que los mmproj se publican en el repositorio static cuando existan).

El paquete de mradermacher es exclusivamente de cuantizacion: se aplica un metodo imatrix (i1) para reducir el impacto de calidad en int4/int3 y se ofrece el archivo imatrix completo (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. No se publica informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la politica de RLHF/DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto en ingles y conversacion multi-turno.
- Escritura creativa, narrativa interactiva y narracion tipo Game Master para TTRPG/J&D.
- Soporte declarado de tool calling y function calling.
- Integracion con clientes como SillyTavern para roleplay.
- Uso conversacional con personajes y control de rol (roleplay "uncensored" sin filtros).
- Capacidades multimodales declaradas en los tags: vision y audio (verificar disponibilidad en el GGUF).
- Disposicion a contenido sensible al estar marcado como "uncensored".
- Formato compatible con endpoints y con la libreria `transformers` (GGUF + transformers).

## Casos de uso
- Narracion de partidas de rol asistida por IA: el modelo actua como Game Master en partidas de TTRPG/D&D, respondiendo a acciones del jugador, manteniendo coherencia de personajes y estado del mundo. Es adecuado porque el ajuste original esta orientado especificamente a "open game master".
- Roleplay interactivo en SillyTavern o clientes equivalentes: se usa como motor de conversacion entre el usuario y personajes. Destaca por su declarado "uncensored", que reduce rechazos en personajes dificiles o narrativas adultas.
- Escritura creativa y generacion de relatos: el modelo produce prosa y dialogos para ficcion o guiones de partida, con soporte para continuacion de historias y expansiva.
- Prototipado de agentes conversacionales: gracias al soporte de tool calling, puede invocarse como agente con funciones externas (dados, inventario, cambios de estado en un servidor de juego).
- Evaluacion de politicas de contenido: al ser un modelo "uncensored", sirve para estudiar el comportamiento de modelos sin filtros en tareas de red-team y analisis de sesgos/seguridad.
- Educacion y demostraciones en laboratorio: su cuantizacion minima (~3,4 GB) permite desplegarlo en una GPU de consumo para clases, workshops o pruebas sin infraestructura de pago.
- Juegos independientes y prototipos: integrable como backend de texto para dialogos procedurales o narrativa dinamica en proyectos de bajo presupuesto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (orientativa, segun cuantizacion y peso de ~7,5B params): aproximadamente 3,5-4,5 GB para IQ1/IQ2, ~4,5-5,5 GB para Q3, ~5,5-6,5 GB para IQ4_XS/Q4_K_M y ~7-9 GB para Q5/Q6. Requiere anadir la VRAM del contexto (KV cache) que no se cuantifica aqui.
- GPU recomendadas: consumer (RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 24 GB) para todas las cuantizaciones Q3-Q4; A100/H100 no son necesarias y aportan margen para Q6 y contextos largos. En GPU con 8 GB como RTX 4060 conviene usar IQ3_S/IQ4_XS y limitar contexto.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB con holgura para Q4_K_M, y en GPUs de 8 GB con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp (binario del cliente), Ollama (importando el GGUF), llama-cpp-python, KLlamaServer, o endpoints compatibles con GGUF; tambien a traves de la libreria `transformers` si se convierte o se usa el modelo base. Para multimodal se necesita cargar los ficheros mmproj del repositorio static.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-i1-GGUF) | 7,46 B (metadatos) | no disponible | Apache 2.0 | GGUF i1 | Orientado a rol, escritura creativa, tool calling, multimodal |
| Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster (base) | no disponible (probablemente similar) | no disponible | Apache 2.0 | safetensors/transformers | Modelo original sin cuantizar |
| Gemma-4-E4B (familia oficial) | ~4 B activos (referencia) | no disponible | Gemma Terms | safetensors, GGUF | Necesita verificar licencia de la familia Gemma, no Apache 2.0 |
| Otros GGUF conversacionales de ~7B (p. ej. modelos Llama/Mistral i1 de mradermacher) | ~7 B | no disponible | variable | GGUF i1 | Alternativas no auditadas en la informacion disponible |

No hay datos de rendimiento comparativo en la informacion proporcionada, por lo que la comparativa se limita a especificaciones disponibles.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion; el modelo esta marcado como "uncensored" y "deslopped", por lo que cabe esperar sesgos y comportamientos no filtrados que deben evaluarse antes de usarlo en produccion.
- Riesgo de alucinacion: no hay benchmark ni evaluacion publicada; los modelos conversacionales de este tamano pueden generar contenido facticio en tareas tecnicas (codigo, matematicas, datos).
- Limitacion de contexto: no se publica longitud de contexto; conviene limitar a ventanas conservadoras y medir antes de fiar en produccion.
- Idioma: la model card declara solo ingles; el rendimiento en castellano no esta garantizado y puede degradarse sustancialmente.
- Restricciones de licencia: el paquete GGUF se publica bajo Apache 2.0, pero el modelo base pertenece a la familia Gemma 4; Habra que verificar los terminos del modelo original (especialmente si su licencia no es Apache 2.0) antes de un uso comercial.
- Multimodalidad: los tags indican vision y audio, pero la disponibilidad real en GGUF requiere ficheros mmproj (no incluidos en este repositorio i1, segun la model card) y su funcionamiento no esta documentado.
- Contenido sensible: por su etiqueta "uncensored", el modelo puede generar contenido ofensivo, sexual o violento; no es adecuado para productos orientados al publico general sin filtros adicionales ni moderacion.
- Produccion: no se dispone de informacion sobre throughput, cuantizacion optima por hardware, comportamiento con tool calling a gran escala ni pruebas de robustez.

## Enlaces
- Hugging Face (cuantizacion i1 GGUF): https://huggingface.co/mradermacher/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-i1-GGUF
- Hugging Face (quants estaticos y mmproj, segun model card): https://huggingface.co/mradermacher/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF
- Modelo base: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster
- Guia de uso de GGUF (referencia mencionada en la model card): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Listado de quants del autor: https://hf.tst.eu/model#Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-i1-GGUF
