# Asaad0090/Llama-3.2-3B-Instruct-roleplay-tuned

## Resumen

Llama-3.2-3B-Instruct-roleplay-tuned es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct desarrollado por el usuario Asaad0090. Su objetivo es especializar el modelo base en escritura creativa y roleplay conversacional, refinando el estilo de redaccion sin sacrificar las capacidades fundacionales del modelo original. El autor lo presenta como un intento de hacer viable el roleplay local en hardware modesto.

El ajuste se ha realizado mediante LoRA sobre el modelo instruct de Meta, utilizando aproximadamente 5 millones de tokens de datos de roleplay de alta calidad procedentes del dataset ChaoticNeutrals/Gryphes-Sonnet3.5-Charcard-Roleplay-Heavy_Filtering. El autor declara mejoras en calidad de escritura, reduccion de "slop" (texto generico y repetitivo), mejor puntuacion y un tamano reducido que permite ejecucion en hardware de consumo.

Es relevante por su enfoque en un nicho concreto (roleplay y ficcion interactiva) sobre una base pequena de 3B parametros, lo que lo hace accesible para inferencia local. No obstante, se trata de un modelo experimental, sin descargas ni validacion comunitaria en el momento de la ficha, y con las limitaciones inherentes a su tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino con LoRA |
| Parametros totales | 3B (modelo base); alcance del recuento sin verificar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Llama 3.2 3B Instruct; el autor no la especifica) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors y GGUF (cuantizaciones incluidas en el repo) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 3B parametros, un transformer decoder-only con atencion por grupos (GQA) y tokenizador BPE de Llama 3. El ajuste se realizo mediante LoRA (Low-Rank Adaptation) sobre el checkpoint instruct de Meta, segun indican las etiquetas del repositorio. El autor no detalla hiperparametros de entrenamiento, rango del adaptador ni numero de pasos.

Los datos de entrenamiento proceden del dataset ChaoticNeutrals/Gryphes-Sonnet3.5-Charcard-Roleplay-Heavy_Filtering, con aproximadamente 5 millones de tokens de roleplay de alta calidad. El autor afirma que el ajuste preserva las capacidades fundacionales del modelo base mientras refina el estilo de escritura. No se menciona el uso de RLHF ni DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El autor incluye cuantizaciones GGUF en el propio repositorio junto a los pesos safetensors.

## Capacidades

- Generacion de texto conversacional orientada a roleplay y ficcion interactiva.
- Escritura creativa: narrativa, dialogos y descripciones de personajes.
- Mejora declarada de puntuacion y reduccion de texto generico repetitivo ("slop").
- Conservacion de las capacidades del modelo instruct base (instrucciones generales, respuesta a preguntas).
- Soporte multilingue limitado al ingles segun la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Roleplay local en hardware de consumo: el modelo cabe en GPUs de gama media con cuantizaciones Q4_K_M o Q5_K_M, permitiendo sesiones de chat de personaje en equipos sin aceleradores profesionales.
- Escritura de ficcion asistida: generacion de dialogos y escenas narrativas con un estilo refinado respecto al modelo base, util para autores que borradorizan en local.
- Prototipado de videojuegos narrativos: integracion en motores de dialogo para NPCs con personalidad, gracias a su tamano reducido y baja latencia esperada en cuantizacion.
- Chatbots de entretenimiento: despliegue de asistentes conversacionales con personajes definidos mediante system prompt, sin coste de API.
- Experimentacion e investigacion en ajuste fino: sirve como referencia de fine-tune LoRA sobre Llama 3.2 3B para estudiar el efecto del ajuste en estilo sin cambiar la arquitectura.
- Educacion y demos de IA generativa: ejecucion en portatiles o entornos con recursos limitados para mostrar generacion de texto creativo en tiempo real.
- Generacion de contenido para comunidades de rol escrito: asistencia en partidas de rol por texto donde se requiere coherencia de personaje y estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta valoraciones cualitativas (mejor escritura, menos slop, mejor puntuacion) sin metricas numericas ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor no proporciona cifras; como referencia orientativa para un modelo de 3B, la cuantizacion Q4_K_M suele requerir del orden de 2-3 GB y BF16 en torno a 6-7 GB, aunque estas cifras no estan confirmadas en la model card.
- GPU recomendadas: no especificadas por el autor. Por tamano, el modelo es apto para GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores en cuantizaciones bajas.
- Cabe en GPU de consumo: si, segun el propio autor, que declara el objetivo de "hacer posible el roleplay local en cualquier hardware".
- Opciones de despliegue: llama.cpp y Ollama para los GGUF incluidos; vLLM o TGI para los pesos safetensors; tambien transformers con la libreria de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-roleplay-tuned | 3B | no disponible | Roleplay / escritura creativa | llama3.2 | Hugging Face (repo propio, 0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128K (modelo base oficial) | Instrucciones generales | llama3.2 | Hugging Face (oficial) |
| Mistral-7B-Instruct | 7B | 32K (segun version) | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | 32K (segun version) | Instrucciones generales y multilingue | Apache 2.0 | Hugging Face |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; no hay datos de rendimiento del modelo ajustado que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Es un modelo de 3B parametros: el propio autor advierte que, pese al ajuste, sigue siendo pequeno y su calidad de roleplay es limitada frente a modelos mayores.
- Solo soporta ingles; no se ha entrenado ni validado para castellano.
- Modelo experimental, sin descargas ni validacion de la comunidad en el momento de la ficha; la calidad real no esta contrastada.
- Riesgo de alucinacion y de deriva de personaje en conversaciones largas, comun en modelos de este tamano.
- Sesgos heredados del modelo base Llama 3.2 y del dataset de roleplay empleado, no evaluados por el autor.
- Licencia Llama 3.2 Community License: permite uso comercial con condiciones (incluida la denominacion "Llama" y restricciones para entidades con mas de 700 millones de usuarios mensuales); conviene revisar el texto completo antes de produccion.
- No hay informacion sobre la longitud de contexto efectiva tras el ajuste ni sobre el comportamiento con prompts largos.
- El recuento de parametros del repositorio esta sin verificar y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Asaad0090/Llama-3.2-3B-Instruct-roleplay-tuned
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/ChaoticNeutrals/Gryphes-Sonnet3.5-Charcard-Roleplay-Heavy_Filtering
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
