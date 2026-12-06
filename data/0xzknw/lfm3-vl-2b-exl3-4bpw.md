# 0xzknw/LFM3-VL-2B-EXL3-4bpw

## Resumen

LFM3-VL-2B-EXL3-4bpw es una cuantizacion en formato EXL3 a 4 bits por peso (4bpw) del modelo multimodal LiquidAI/LFM3-VL-2B, desarrollado originalmente por Liquid AI. El checkpoint lo publica el usuario 0xzknw, autor tambien de MLXL3, una aplicacion de inferencia para Apple Silicon basada en Rust, MLX y Metal. El objetivo del artefacto es permitir ejecutar un modelo de vision-lenguaje en equipos de consumo, en particular Macs con chip de Apple, reduciendo el peso del repositorio a 1,9 GB.

El modelo base pertenece a la familia LFM3 de Liquid AI, orientada a tareas de imagen-a-texto y conversacion. Esta variante concreta no es un modelo nuevo ni un reentrenamiento: es una conversion de pesos a un formato propietario de ExLlamaV3 (EXL3 MCG) que requiere un runtime compatible, como MLXL3, y no puede cargarse con librerias estandar como transformers o llama.cpp. El safetensors del repositorio es un checkpoint EXL3, no pesos BF16 convencionales.

Es relevante ahora por dos motivos: demuestra el flujo de cuantizacion EXL3 aplicado a modelos multimodales pequenos y, al mismo tiempo, su propio autor advierte de que la cuantizacion de la torre de vision no fue calibrada, por lo que la variante no se recomienda para uso general. Es, por tanto, un artefacto experimental de interes para quien investigue el ecosistema EXL3 en Apple Silicon mas que una opcion de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia LFM3-VL), pesos cuantizados en formato EXL3 MCG |
| Parametros totales | 940.209.152 (segun safetensors del repo) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits por peso (4bpw), formato EXL3 MCG de ExLlamaV3 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (license: other) |
| Formato de pesos | safetensors con checkpoint EXL3 (no BF16 estandar) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia LFM3-VL de Liquid AI, disenado para la tarea image-text-to-text. La model card de esta variante no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esos datos corresponderian al modelo original y no se reproducen aqui. Lo unico documentado en este repositorio es el proceso de conversion.

La innovacion tecnica de este checkpoint es el formato EXL3 MCG de ExLlamaV3, un esquema de cuantizacion a 4bpw pensado para inferencia eficiente en hardware Apple. La conversion la realizo 0xzknw con las herramientas de ExLlamaV3. Segun la propia model card, la cuantizacion de la parte de vision no fue calibrada: sobre una imagen sintetica de validacion y 24 posiciones de texto, la KL multimodal muestreada fue de 0,300521 y la L2 relativa de las caracteristicas de vision de 0,342358. El autor califica estas cifras como comprobaciones numericas estrechas, no como puntuaciones de VQA.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base LFM3-VL.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el modelo acepta imagenes junto con instrucciones textuales.
- Razonamiento visual basico, sujeto a la perdida de fidelidad de la torre de vision por falta de calibracion.
- Servidor compatible con la API de OpenAI a traves de MLXL3, lo que habilita integracion con clientes existentes.
- Modo agente dentro de la aplicacion MLXL3, segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Pruebas de inferencia multimodal en Mac: cargar el checkpoint en MLXL3 para validar el flujo EXL3 MCG con un modelo de vision-lenguaje pequeno, sin necesidad de GPU dedicada.
- Desarrollo de prototipos de asistentes de imagen en Apple Silicon: usar el servidor compatible con OpenAI de MLXL3 para conectar clientes de chat que envien imagenes y reciban descripciones o respuestas.
- Evaluacion comparativa de cuantizaciones: medir la degradacion de la torre de vision frente al modelo BF16 original usando las metricas KL y L2 documentadas como referencia.
- Demostraciones locales sin conexion: el peso de 1,9 GB permite distribuir el modelo en un portatil y ejecutarlo de forma privada, util para talleres o pruebas de concepto.
- Investigacion sobre formatos de cuantizacion: servir como caso de estudio de EXL3 aplicado a modelos multimodales y de los riesgos de no calibrar la parte visual.
- Integracion en pipelines de agentes experimentales: aprovechar el modo agente de MLXL3 para encadenar pasos con entrada de imagen, siempre con validacion manual de resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye dos comprobaciones numericas de fidelidad de la cuantizacion, que no equivalen a puntuaciones de benchmark:

| Metrica | Valor |
|---|---|
| KL multimodal muestreada (1 imagen sintetica, 24 posiciones) | 0,300521 |
| L2 relativa de caracteristicas de vision | 0,342358 |

## Requisitos de hardware

- VRAM / memoria unificada estimada: el repositorio pesa 1,9 GB; la inferencia en 4bpw deberia caber en unos 2-3 GB de memoria, aunque no se documenta el overhead exacto del runtime.
- GPU recomendadas: no disponible; el destino declarado es Apple Silicon (Metal) mediante MLXL3.
- Compatibilidad con GPU de consumo: no se documenta soporte para GPUs NVIDIA o AMD; el runtime indicado es MLXL3 sobre Mac.
- Opciones de despliegue: MLXL3 (Rust, MLX y Metal) con servidor compatible con OpenAI. No es compatible con transformers, llama.cpp, Ollama, vLLM ni TGI al usar formato EXL3 MCG.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-EXL3-4bpw (este) | 940 M | no disponible | EXL3 4bpw | LFM Open License v1.0 | Vision sin calibrar; solo MLXL3 |
| LiquidAI/LFM3-VL-2B (base) | no disponible en la informacion | no disponible | BF16 safetensors | LFM Open License v1.0 | Modelo original de Liquid AI |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | LFM Open License v1.0 | No se documentan en la informacion |

No se dispone de datos de rendimiento comparado con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de la torre de vision no fue calibrada; el propio autor marca esta variante como no recomendada.
- Las metricas de fidelidad (KL 0,300521 y L2 0,342358) se obtuvieron sobre una unica imagen sintetica y 24 posiciones, por lo que son indicativas y no generalizables.
- El checkpoint es un formato EXL3 MCG que solo funciona con runtimes compatibles como MLXL3; no es cargable con herramientas estandar.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue especifico de esta variante.
- La licencia LFM Open License v1.0 impone condiciones propias; debe revisarse el fichero LICENSE y el aviso de modificacion (NOTICE) antes de cualquier uso comercial.
- Al ser una conversion de pesos, no aporta mejoras sobre el modelo base y puede degradar resultados respecto a este.
- Los enlaces historicos de la model card archivada pueden no resolver, ya que el repositorio multi-variante original fue retirado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xzknw/LFM3-VL-2B-EXL3-4bpw
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Aplicacion MLXL3: https://github.com/0xZKnw/mlxl3
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Perfil del autor: https://huggingface.co/0xzknw
- Liquid AI: https://huggingface.co/LiquidAI
