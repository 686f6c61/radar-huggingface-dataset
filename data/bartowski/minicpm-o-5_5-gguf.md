# bartowski/MiniCPM-o-5_5-GGUF

## Resumen

MiniCPM-o-5_5 es un modelo omni-modal de la familia MiniCPM-o desarrollado por OpenBMB (openbmb), distribuido en este repositorio como cuantizaciones GGUF generadas por bartowski. Se trata de un modelo nativo de agente omni-modal full-duplex construido sobre una arquitectura de mezcla de expertos (MoE) de 35B-A3B, orientado a percibir vídeo y audio en directo mientras ve, escucha, habla y llama a herramientas en tiempo real.

Esta publicación concreta incluye únicamente el modelo de texto y la torre de imagen; no incorpora la entrada de audio, la salida de voz ni el modo full-duplex en tiempo real que describe la model card original. El vídeo se maneja como fotogramas muestreados, sin la fusión temporal nativa del modelo.

El interés práctico de esta versión radica en que permite ejecutar un MoE multimodal de 36B parámetros en hardware local mediante llama.cpp, con cuantizaciones desde IQ4_XS (19,89 GB) hasta bf16 (69,38 GB), lo que facilita su integración en pipelines de visión-lenguaje sin depender de infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal texto-imagen; 35B-A3B segun la model card, checkpoint origen de 36B |
| Parametros totales | 34.659.988.096 (segun metadatos del Hub); 36B segun la model card |
| Parametros activos | No disponible (la model card indica nomenclatura A3B, sin desglose detallado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_K_L, Q4_1, Q5_K_S, Q5_K_M, Q6_K_S, Q6_K, Q6_K_L, Q8_0, bf16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion con llama.cpp b13816 e imatrix) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con 35B parametros totales y, segun la nomenclatura de la model card, aproximadamente 3B activos por token. En esta distribucion GGUF se combinan el modelo de texto y la torre de imagen (proyectada mediante el fichero mmproj), lo que habilita la tarea image-text-to-text. La model card del modelo original lo describe como un agente omni-modal full-duplex, aunque esta cuantizacion no conserva las partes de audio y habla.

La cuantizacion se ha realizado con llama.cpp release b13816 empleando una matriz de importancia (imatrix) generada para este modelo, y se ofrece un formato bf16 completo de 69,38 GB como referencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplicaron tecnicas de RLHF o DPO, ni detalles de innovaciones como decodificacion especulativa (la model card indica explicitamente que no la admite). El formato de prompt emplea las etiquetas estándar `<|im_start|>`/`<|im_end|>` con etiquetas think para el razonamiento y un esquema XML específico para la llamada a herramientas.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think).
- Comprension de imagenes mediante la torre de imagen incluida (requiere el fichero mmproj).
- Entrada de video como fotogramas muestreados, sin fusión temporal nativa.
- Llamada a herramientas (tool calling / function calling) con un formato XML especifico (`<tool_call>`, `<function=...></function>`).
- Comportamiento de agente omni-agent y razonamiento multi-paso.
- Multilingue limitado a ingles y chino.
- No incluye entrada de audio, salida de voz ni modo full-duplex en tiempo real en esta version.
- No soporta decodificacion especulativa (segun la model card).

## Casos de uso

- Asistente de imagen a texto en local: desplegar el modelo con llama.cpp y mmproj para describir, clasificar o extraer informacion de imagenes sin enviar datos a la nube, gracias a las cuantizaciones Q4_K_M (21,14 GB) o IQ4_XS (19,89 GB).
- Agente de escritorio con llamada a herramientas: el modelo puede invocar funciones externas (APIs, consultas de datos) mediante el formato XML documentado, adecuado para automatizar tareas de escritorio y back-office.
- Analisis de video por muestreo de fotogramas: procesar grabaciones de vigilancia o documentos con video extrayendo fotogramas clave y consultandolos al modelo en una pipeline por lotes.
- Atencion al cliente multilingue (ingles/chino): conversaciones en contexto largo con gestion de herramientas para consultar pedidos o tickets, desplegado con Ollama o llama.cpp en servidores propios.
- Revision de capturas de pantalla y documentacion tecnica: interpretar capturas de UI, diagramas o formularios escaneados en flujos automatizados de QA o extraccion de datos.
- Prototipado de agentes con modo de pensamiento: usar las etiquetas think para inspeccionar el razonamiento intermedio en tareas de planificacion y depuracion de pipelines.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (pesos): 19,89 GB con IQ4_XS; 21,14 GB con Q4_K_M; 25,19 GB con Q5_K_M; 30,74 GB con Q6_K; 36,90 GB con Q8_0; 69,38 GB con bf16. Añadir margen para la KV cache, el fichero mmproj y el overhead del runtime.
- GPU recomendadas: A100 40GB o H100 80GB para Q6_K, Q8_0 y bf16; RTX 4090 (24 GB) para IQ4_XS, Q4_K_M y Q4_K_L.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con cuantizaciones Q4 (Q4_K_M, Q4_K_L, IQ4_XS, Q4_K_S); en 32 GB también Q5_K_M y Q6_K_S.
- Opciones de despliegue: llama.cpp (motor de cuantizacion), Ollama y cualquier runtime compatible con GGUF; la uncion con el fichero mmproj es necesaria para entrada de imagen.
- Latencia y throughput: no disponibles.
- Aviso: la model card recomienda no usar decodificacion especulativa con este modelo (no soportada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| MiniCPM-o-5_5 (esta cuantizacion GGUF) | ~34,7B totales (MoE) | No disponible | Apache 2.0 | GGUF, local via llama.cpp | No disponible |
| openbmb/MiniCPM-o-5_5 (original) | 36B (MoE 35B-A3B) | No disponible | Apache 2.0 | Pesos completos en Hugging Face | No disponible |
| Otras cuantizaciones GGUF de la misma familia | No disponible | No disponible | Apache 2.0 | GGUF | No disponible |

No se dispone en la informacion proporcionada de datos de modelos competidores (por ejemplo, otros omni-modales MoE) para una comparativa numerica.

## Limitaciones y advertencias

- Esta version omite entrada de audio, salida de voz y modo full-duplex: no apta para casos de uso de voz en tiempo real.
- El video se procesa como fotogramas muestreados, sin la fusión temporal nativa del modelo original.
- Idiomas limitados a ingles y chino; el castellano no esta soportado oficialmente.
- No soporta decodificacion especulativa.
- Riesgo de alucinacion inherente en modelos generativos; requerira validacion en tareas criticas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de la cuantizacion.
- La cuantizacion imatrix introduce perdida de precision; Q4_K_M es el compromiso recomendado, mientras que IQ4_XS o Q4_K_S sacrifican calidad por tamaño.
- Sesgos no documentados en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/MiniCPM-o-5_5-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Fichero Q4_K_M recomendado: https://huggingface.co/bartowski/MiniCPM-o-5_5-GGUF/blob/main/MiniCPM-o-5_5-Q4_K_M.gguf
- Directorio bf16: https://huggingface.co/bartowski/MiniCPM-o-5_5-GGUF/tree/main/MiniCPM-o-5_5-bf16
- llama.cpp (release b13816): https://github.com/ggml-org/llama.cpp/releases/tag/b13816
