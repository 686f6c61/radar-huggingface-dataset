# HexaAiCompany/Hexa-1-4B-Arabic-Thinking

## Resumen

Hexa-1-4B-Arabic-Thinking es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-4B, desarrollado por HexaAiCompany, orientado a razonamiento en árabe. Se trata de un modelo experimental de generacion de texto (solo texto) que piensa antes de responder y cuyo objetivo es realizar ese razonamiento interno predominantemente en arabe, algo que el modelo base no hace de forma natural.

La relevancia de este modelo radica en que aborda un problema concreto: el modelo base genera su cadena de razonamiento mayoritariamente en ingles aunque responda en arabe. Segun los datos publicados por el autor, en una muestra de 200 problemas de matematicas de nivel escolar, la proporcion de razonamiento en arabe pasa del 16% en Qwen3.5-4B al 98% en este ajuste, manteniendo el formato de respuesta en arabe.

El modelo tiene aproximadamente 4.000 millones de parametros (indicado en el nombre y en el modelo base del que deriva), esta licenciado bajo Apache 2.0 y se distribuye en formato safetensors para la libreria transformers. El modo de razonamiento esta activado por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B (no se detalla la configuracion interna en la informacion disponible) |
| Parametros totales | Aproximadamente 4.000 millones (segun modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | No aplica (no indicado como MoE) |
| Longitud de contexto | No disponible (en las pruebas se limito a 4096 tokens por pregunta) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye como un ajuste fino LoRA (r=16, hasta 1 epoch, batch size 4, learning rate 5e-05) sobre Qwen/Qwen3.5-4B, con los pesos del LoRA fusionados en los pesos finales. El proceso de entrenamiento busca que la cadena de pensamiento del modelo se realice en arabe antes de responder. No se detallan en la informacion disponible innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal.

Los datos de entrenamiento provienen del dataset AdaMLLab/smolkalam-arabic-conversational-sft, compuesto por ejemplos traducidos automaticamente, filtrando aquellos cuyo razonamiento fuese mayoritariamente en arabe. Entre las fuentes de datos se citan OpenThoughts3_50K, smoltalk_multilingual8_Qwen3_32B_think, aya_dataset_Qwen3_32B_think, multi_turn_reasoning_if_think, smoltalk_systemchats_Qwen3_32B_think, smoltalk_everyday_convs_reasoning_Qwen3_32B_think, s1k_1.1_think y smoltalk_smollm3_smol_magpie_ultra_no_think. Ademas, se incluyen ejemplos cortos que ensenan al modelo su propio nombre. No se indica en la información disponible si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso en arabe.
- Modo de razonamiento activado por defecto; se puede desactivar con enable_thinking=False para respuestas directas.
- Resolucion de problemas de matematicas elementales con razonamiento en arabe.
- Razonamiento logico y exclusion de inferencias invalidas.
- Conversacion multi-turno.
- Identificacion de su propia identidad (nombre y modelo base).
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Tutoria escolar en arabe: el modelo explica paso a paso la resolucion de problemas de aritmetica y algebra, con el razonamiento interno en arabe para que el estudiante pueda seguir el proceso.
- Asistencia conversacional en arabe: adecuado para chatbots y agentes conversacionales autoalojados que atienden en arabe y donde se valora que el razonamiento interno este en el mismo idioma.
- Generacion de contenido educativo: creacion de explicaciones y ejercicios de matematicas y logica destinados a plataformas araboparlantes.
- Evaluacion de modelos de razonamiento en arabe: uso como referencia en investigaciones sobre razonamiento en idiomas de bajos recursos, gracias a su modo de pensamiento configurable.
- Integracion en flujos de transformers: despliegue desde la propia libreria de Hugging Face con etiquetas de thinking para obtener trazas de razonamiento auditables.
- Educacion sobre limites logicos: aplicaciones que ensenan a distinguir razonamientos validos de inferencias erroneas, como en el ejemplo de silogistica incluido en la model card.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor corresponden a una comparativa sobre 200 problemas de matematicas de nivel escolar del split de test de Omartificial-Intelligence-Space/Arabic-gsm8k-v2 (no usado en entrenamiento), con un limite de 4096 tokens por pregunta:

| Metrica | Qwen3.5-4B | Hexa-1-4B-Arabic-Thinking |
|---|---|---|
| Respuestas finales correctas | 75,0% | 64,5% |
| Terminadas dentro del limite | 79,0% | 72,5% |
| Longitud media (tokens) | 2182 | 1509 |
| Proporcion de arabe en el razonamiento | 16% | 98% |

El propio autor advierte de que una respuesta sin terminar cuenta como incorrecta, y que con esta muestra una diferencia de unos 7 puntos o menos puede deberse al azar. No se han publicado resultados de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Dado el tamano de aproximadamente 4.000 millones de parametros, se requieren recursos compatibles con un modelo de esa escala, pero no se ofrecen cifras verificadas.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; no se dispone de cifras de VRAM para confirmarlo.
- Opciones de despliegue: transformers (libreria indicada en la model card); no se documentan otras opciones como vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamano del repositorio: 8,4 GB.

## Comparativa con modelos similares

La informacion disponible permite comparar unicamente con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Rendimiento (200 problemas matematicos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B (base) | Aproximadamente 4.000 millones | No disponible | 75,0% correctas; 16% de razonamiento en arabe | No indicada en la informacion disponible | Hugging Face |
| Hexa-1-4B-Arabic-Thinking | Aproximadamente 4.000 millones | No disponible | 64,5% correctas; 98% de razonamiento en arabe | Apache 2.0 | Hugging Face |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El razonamiento del modelo puede contener errores y resultar convincente sin ser correcto; hay que verificar los resultados importantes.
- No ha sido evaluado en materia de seguridad.
- No debe usarse para decisiones medicas, legales o financieras.
- En la comparativa publicada rinde por debajo del modelo base en respuestas finales correctas (64,5% frente a 75,0%) y en porcentaje de respuestas terminadas dentro del limite (72,5% frente a 79,0%).
- El modelo esta orientado exclusivamente al arabe; no se documenta soporte para otros idiomas.
- El dataset SmolKalam combina varios datasets de origen con sus propias licencias, lo que puede afectar a la redistribucion o al uso comercial.
- El modo de razonamiento activado por defecto puede aumentar el coste en tokens y la latencia; se desactiva con enable_thinking=False.
- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HexaAiCompany/Hexa-1-4B-Arabic-Thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/AdaMLLab/smolkalam-arabic-conversational-sft
- Dataset de evaluacion: https://huggingface.co/datasets/Omartificial-Intelligence-Space/Arabic-gsm8k-v2
