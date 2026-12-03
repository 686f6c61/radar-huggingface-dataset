# mradermacher/krishi-grounded-2b-GGUF

## Resumen

krishi-grounded-2b-GGUF es la distribucion en formato GGUF del modelo krishi-grounded-2b, un modelo de lenguaje de aproximadamente 1.880 millones de parametros desarrollado por Nandish-s y cuantizado por mradermacher. El modelo esta especializado en el dominio agricola de la India, con enfasis en generacion fundamentada (grounded generation) y reduccion de alucinaciones, y esta afinado mediante LoRA sobre un modelo base de 2B. Soporta ingles e hindi como idiomas principales.

La relevancia de este modelo reside en su enfoque en fidelidad y fundamentacion (faithfulness): esta disenado para responder a partir de contexto proporcionado, lo que lo hace adecuado para aplicaciones de asistencia agricola donde la precision factual es critica. Al estar distribuido en GGUF, puede ejecutarse en hardware de consumo mediante llama.cpp u Ollama, lo que facilita su despliegue en entornos con recursos limitados.

Esta ficha documenta la version cuantizada GGUF publicada por mradermacher, que incluye un conjunto de cuantizaciones estaticas (desde Q2_K hasta f16) y suplementos multimodales (mmproj), lo que sugiere capacidades de vision en el modelo base. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer afinado con LoRA; arquitectura base no especificada) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj Q8_0 y f16 |
| Idiomas soportados | ingles (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. El modelo se presenta como un ajuste LoRA (adaptacion) sobre Nandish-s/krishi-grounded-2b, orientado a generacion fundamentada y fidelidad en el dominio agricola. Los tags indican el uso de LoRA y "adaption", lo que sugiere un proceso de ajuste fino supervisado sobre el modelo base de 2B.

No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La presencia de archivos mmproj en las cuantizaciones indica que el modelo base incorpora componentes multimodales (vision), aunque no se detalla su arquitectura. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles e hindi.
- Generacion fundamentada (grounded generation): respuestas basadas en contexto proporcionado.
- Reduccion de alucinaciones y enfasis en fidelidad (faithfulness).
- Capacidades multimodales (vision) inferidas por la presencia de archivos mmproj en las cuantizaciones.
- Dominio especializado en agricultura de la India.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Asistencia agricola en hindi: el modelo puede responder consultas de agricultores indios en hindi sobre practicas de cultivo, aprovechando su ajuste especifico en el dominio agricola.
- Sistemas de preguntas y respuestas fundamentadas: al estar entrenado para generacion fundamentada, es adecuado para responder a partir de documentos tecnicos agricolas proporcionados como contexto, reduciendo el riesgo de alucinacion.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (1,4 GB) permiten ejecutar el modelo en portatiles y dispositivos de gama media mediante llama.cpp u Ollama.
- Aplicaciones de extension agricola offline: al caber en hardware de consumo, puede desplegarse en zonas rurales con conectividad limitada.
- Chatbot de consulta sobre cultivos y plagas: con contexto fundamentado, puede integrarse en portales de informacion agricola para resolver dudas frecuentes.
- Filtrado y resumen de documentacion agricola: el modelo puede procesar textos tecnicos y generar resumenes en ingles o hindi.
- Prototipado rapido de asistentes de dominio: su tamano reducido y licencia Apache 2.0 facilitan experimentacion y desarrollo de productos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB (Q2_K) hasta 3,9 GB (f16), segun la cuantizacion.
- Cuantizaciones recomendadas: Q4_K_M (1,4 GB) y Q4_K_S (1,3 GB), marcadas como "fast, recommended" por el autor.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060 o superiores para cuantizaciones altas.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al estar especializado en agricultura de la India, puede tener sesgos regionales.
- Riesgo de alucinacion: aunque el modelo esta disenado para reducir alucinaciones mediante generacion fundamentada, persiste el riesgo, especialmente fuera del dominio agricola.
- Limitaciones de idioma: solo se documentan ingles e hindi; el rendimiento en otros idiomas no esta garantizado.
- Limitaciones de contexto: la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- Caveat para produccion: el modelo es pequeno (1,88 B) y especializado; no es adecuado para tareas generales de razonamiento complejo o codigo.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) pueden degradar notablemente la fidelidad del modelo.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/krishi-grounded-2b-GGUF
- Modelo base: https://huggingface.co/Nandish-s/krishi-grounded-2b
- Pagina de resumen del modelo: https://hf.tst.eu/model#krishi-grounded-2b-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
