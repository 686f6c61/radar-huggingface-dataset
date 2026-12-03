# mradermacher/SpireMind-Defect-2B-SFT-GGUF

## Resumen

SpireMind-Defect-2B-SFT-GGUF es la version cuantizada en formato GGUF del modelo yutengz/SpireMind-Defect-2B-SFT, un modelo de aproximadamente 1.880 millones de parametros especializado en toma de decisiones dentro del videojuego Slay the Spire 2. La cuantizacion la firma mradermacher, un perfil conocido por publicar versiones GGUF de modelos de terceros para su uso con llama.cpp y herramientas compatibles. El modelo base se asocia a la familia Qwen3.5 segun las etiquetas de la model card original, aunque la informacion disponible no detalla la arquitectura exacta.

El modelo esta entrenado mediante destilacion (distillation) para tareas de decision-making en el contexto del juego, lo que lo aleja de un modelo de proposito general y lo orienta a un dominio muy concreto. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales, y su tamano reducido lo hace viable en hardware de consumo. El repositorio incluye cuantizaciones estaticas en multiples niveles (de Q2_K a f16) y ficheros mmproj para un componente multimodal.

La relevancia de esta ficha radica en que se trata de un ejemplo de modelo pequeno y especializado, distribuido en un formato que facilita su despliegue local, pero con una documentacion tecnica muy escasa: la model card del cuantizador se limita a listar los ficheros y no aporta detalles sobre arquitectura, entrenamiento o rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta qwen3.5 en la model card) |
| Parametros totales | 1.881.825.088 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Las etiquetas de la model card mencionan "qwen3.5", lo que sugiere que el modelo deriva de la familia Qwen 3.5, pero no se confirma el tipo de transformer ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. El modelo base se distribuye en safetensors (transformers), y esta version es una conversion a GGUF realizada por mradermacher con cuantizaciones estaticas.

En cuanto al entrenamiento, la etiqueta "distillation" indica que el modelo fue destilado, presumiblemente a partir de un modelo mayor, para tareas de decision-making en Slay the Spire 2. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card del cuantizador no aporta informacion sobre el proceso de entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional (pipeline conversational segun los tags).
- Toma de decisiones orientada al dominio del juego Slay the Spire 2.
- Razonamiento multi-paso implicito en la seleccion de acciones de juego (segun la etiqueta game-ai).
- Soporte multimodal parcial: el repositorio incluye ficheros mmproj, lo que sugiere un componente de vision o proyeccion multimodal, aunque no se detalla su alcance.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible de forma explicita.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: no disponible.

## Casos de uso

- Agente de decision en Slay the Spire 2: el modelo puede evaluar el estado de una partida y seleccionar cartas, rutas o acciones de combate, aprovechando su entrenamiento especifico en el dominio del juego.
- Simulacion de jugadores para testing de balance: integrado en un entorno de simulacion, el modelo puede actuar como jugador automatizado para generar trazas de partidas y detectar desequilibrios en el diseno.
- Investigacion en destilacion de modelos pequenos: sirve como caso de estudio de como un modelo de 1.880 millones de parametros se especializa en una tarea concreta mediante distillation.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones Q4_K_M y Q5_K_M (1,4-1,5 GB), puede ejecutarse en equipos con GPU modestas o incluso en CPU mediante llama.cpp.
- Generacion de datos sinteticos de partidas: el modelo puede producir secuencias de decisiones etiquetadas para alimentar otros entrenamientos o sistemas de recomendacion dentro del juego.
- Prototipado rapido de asistentes de dominio acotado: como ejemplo de modelo pequeno y ligero para tareas de decision en entornos con estado, sirve de base para experimentos con otros juegos o dominios similares.
- Educacion y demos de IA para videojuegos: su tamano reducido y su licencia permisiva lo hacen util en talleres y demostraciones de IA aplicada a juegos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB con Q2_K, 1,4 GB con Q4_K_M, 2,1 GB con Q8_0 y 3,9 GB con f16 (sin contar el contexto ni el componente mmproj).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060 o superiores para Q8_0 y f16.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. El tag "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SpireMind-Defect-2B-SFT-GGUF | 1.881.825.088 | no disponible | apache-2.0 | GGUF | Especializado en Slay the Spire 2 |
| Qwen2.5-1.5B-Instruct | ~1.500 millones | 32.768 tokens (segun documentacion publica de Qwen) | apache-2.0 | safetensors, GGUF | Proposito general, multilingue |
| TinyLlama-1.1B | ~1.100 millones | 2.048 tokens (segun documentacion publica) | apache-2.0 | safetensors, GGUF | Proposito general, solo ingles |

La comparativa es orientativa: los modelos alternativos son de proposito general, mientras que SpireMind-Defect esta especializado en un dominio concreto. No se dispone de datos de rendimiento comparables para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar entrenado en un dominio de juego, puede presentar sesgos derivados de la estrategia de los datos de entrenamiento.
- Riesgo de alucinacion: presente como en cualquier modelo generativo, aunque el dominio acotado puede reducirlo en tareas de decision.
- Limitaciones de contexto o idioma: solo ingles segun la model card; la longitud de contexto no se documenta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento originales.
- Caveat para produccion: la documentacion tecnica es muy escasa; no hay benchmarks, ni detalles de arquitectura, ni garantias de calidad. No se recomienda su uso en produccion sin una evaluacion propia.
- El componente multimodal (mmproj) no esta documentado en cuanto a capacidades reales.
- El modelo esta disenado para un videojuego concreto; su transferencia a otros dominios es dudosa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/SpireMind-Defect-2B-SFT-GGUF
- Modelo base: https://huggingface.co/yutengz/SpireMind-Defect-2B-SFT
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#SpireMind-Defect-2B-SFT-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
