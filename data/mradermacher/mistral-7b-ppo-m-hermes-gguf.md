# mradermacher/mistral-7b-ppo-m-hermes-GGUF

## Resumen

mistral-7b-ppo-m-hermes-GGUF es la version cuantizada en formato GGUF del modelo HINT-lab/mistral-7b-ppo-m-hermes, publicada por el usuario mradermacher. El modelo original parte de la arquitectura Mistral-7B (7.241.748.480 parametros) y ha sido ajustado mediante PPO (Proximal Policy Optimization), una tecnica de aprendizaje por refuerzo con retroalimentacion humana, sobre el dataset Hermes. El resultado es un modelo conversacional orientado a instrucciones en ingles.

Esta publicacion concreta no aporta pesos nuevos: su valor esta en ofrecer los pesos originales en formato GGUF con multiples niveles de cuantizacion (desde Q2_K de 2,8 GB hasta f16 de 14,6 GB), lo que permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama u otros runners compatibles con GGUF. Es relevante para desarrolladores que quieran desplegar un modelo de 7B afinado con RLHF en local sin necesidad de GPU de datacenter.

La ficha se centra en la version cuantizada, pero los datos de arquitectura y entrenamiento provienen del modelo base HINT-lab/mistral-7b-ppo-m-hermes, ya que el repositorio GGUF no incluye model card tecnica propia mas alla de la tabla de cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral-7B) |
| Parametros totales | 7.241.748.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral-7B soporta 32.768 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 7B parametros derivado de Mistral-7B, con atencion de ventana deslizante y RoPE, segun la arquitectura estandar de la familia Mistral. Sobre esa base, HINT-lab aplico un ajuste mediante PPO (Proximal Policy Optimization), un algoritmo de aprendizaje por refuerzo que optimiza las respuestas del modelo contra una funcion de recompensa, presumiblemente derivada de preferencias humanas o de un reward model. El nombre "m-hermes" sugiere que el dataset de preferencias o el reward model esta relacionado con la familia Hermes de Nous Research.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset de PPO ni si se aplicaron etapas previas de SFT o DPO. Tampoco se especifican innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). La publicacion de mradermacher se limita a convertir los pesos originales a GGUF con cuantizacion estatica (quantize_version 2, output_tensor_quantised 1); no se han generado cuantizaciones con imatrix ni ponderadas segun la model card.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a seguir instrucciones.
- Razonamiento basico y respuesta a preguntas de conocimiento general (heredado de Mistral-7B).
- Generacion de codigo y matematicas a nivel de modelo de 7B, sin garantias de precision en tareas complejas.
- Ajuste por RLHF/PPO que, segun la convencion de la familia Hermes, busca mejorar la utilidad y el estilo de las respuestas.
- Soporte de conversaciones multi-turno mediante plantillas de chat (la plantilla exacta no se detalla en la informacion disponible).
- Capacidades multilingues limitadas: el modelo declara unicamente ingles.
- No se confirma soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Prototipado de asistentes conversacionales en local: gracias a las cuantizaciones Q4_K_M (4,5 GB) y Q5_K_M (5,2 GB), se puede desplegar en una GPU de consumo o incluso en CPU con llama.cpp para probar flujos de chat sin coste de API.
- Evaluacion de fine-tunes con RLHF: investigadores que quieran comparar el efecto de PPO sobre Mistral-7B pueden cargar la version f16 o Q8_0 y medir diferencias de estilo y utilidad frente al modelo base.
- Generacion de texto en ingles para entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen de la infraestructura del desarrollador, adecuado para borradores internos o clasificacion de textos no sensibles.
- Educacion y experimentacion: sirve como ejemplo practico de cadena Mistral-7B -> fine-tune PPO -> cuantizacion GGUF para cursos o talleres sobre despliegue de LLM.
- Chatbot de soporte de baja criticidad en ingles: con Q4_K_M y un contexto moderado, puede gestionar FAQ y respuestas guionizadas, siempre con supervision humana.
- Pruebas de integracion en pipelines de inferencia: util para validar compatibilidad con llama.cpp, Ollama o servidores compatibles con la API de OpenAI antes de migrar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~2,8 GB; Q3_K_M ~3,6 GB; IQ4_XS ~4,0 GB; Q4_K_M ~4,5 GB; Q5_K_M ~5,2 GB; Q6_K ~6,0 GB; Q8_0 ~7,8 GB; f16 ~14,6 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q8; A100/H100 solo necesarias para f16 con contextos largos o alto throughput.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas usando Q4_K_M o inferiores; Q8_0 requiere 10-12 GB; f16 requiere 16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa (requeririan los safetensors originales).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mistral-7b-ppo-m-hermes-GGUF | 7,24B | no disponible | no disponible | GGUF | Fine-tune PPO sobre Mistral-7B, solo ingles |
| Mistral-7B-Instruct-v0.2 (referencia) | 7,24B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Fine-tune SFT estandar, multilingue |
| Zephyr-7B-beta (referencia) | 7,24B | 32.768 tokens | MIT | safetensors, GGUF | Fine-tune DPO sobre Mistral-7B |
| OpenHermes-2.5-Mistral-7B (referencia) | 7,24B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Fine-tune SFT sobre dataset Hermes |

Los datos de las alternativas corresponden a la familia Mistral-7B y se incluyen como referencia de categoria; no se dispone de comparaciones de rendimiento directas con este fine-tune concreto.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; es imprescindible verificar la licencia del modelo base HINT-lab/mistral-7b-ppo-m-hermes antes de desplegarlo en produccion.
- Solo ingles declarado: el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Riesgo de alucinacion inherente a un modelo de 7B, especialmente en tareas de conocimiento factual y matematicas.
- No se han publicado benchmarks: no hay evidencia cuantitativa del efecto del ajuste PPO ni de su calidad frente a alternativas.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso real.
- No se confirma soporte de tool calling ni de agentes; asumir que no los soporta salvo verificacion empirica.
- El repositorio GGUF no incluye plantilla de chat ni instrucciones de uso especificas; hay que consultar el modelo base para el formato de prompt correcto.
- Sesgos conocidos: no documentados en la informacion disponible, pero heredados de los datos de entrenamiento de Mistral-7B y del dataset de preferencias usado en PPO.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/mistral-7b-ppo-m-hermes-GGUF
- Modelo base: https://huggingface.co/HINT-lab/mistral-7b-ppo-m-hermes
- Pagina de descargas del autor: https://hf.tst.eu/model#mistral-7b-ppo-m-hermes-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
