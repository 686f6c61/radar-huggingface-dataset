# Hexa-Company/Hexa1-0.8B-Arabic-Instruct

## Resumen

Hexa1-0.8B-Arabic-Instruct es un modelo de generacion de texto en arabe desarrollado por Hexa-Company (el autor figura tambien como i0nlyaziz en la model card). Se trata de un ajuste fino mediante LoRA de Qwen/Qwen3.5-0.8B, con el adaptador fusionado en los pesos finales, orientado a instrucciones conversacionales en arabe estandar.

El modelo resuelve un nicho concreto: disponer de un modelo muy pequeno (0,8B de parametros) capaz de seguir instrucciones basicas en arabe, tarea en la que el modelo base presenta deficiencias notables segun la propia comparativa del autor. Es relevante para despliegues con recursos muy limitados, entornos sin GPU de gama alta o aplicaciones donde el bajo coste de inferencia prima sobre la calidad absoluta.

El modelo es experimental, solo acepta texto y fue publicado en diciembre de 2026. Su repo ocupa 1,5 GB y esta licenciado bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; etiqueta `qwen3_5_text` en Hugging Face) |
| Parametros totales | No disponible (el recuento no esta verificado y no debe inferirse del tamano del repo) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible de forma explicita; pesos en safetensors, convertible a formatos como GGUF o cuantizaciones de llama.cpp |
| Idiomas soportados | Arabe (`ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de la familia Qwen3.5 orientado a texto, y se ajusta mediante LoRA con rango r=16 aplicado a todas las capas lineales. Posteriormente, el adaptador LoRA se fusiona en los pesos del modelo base, de modo que el resultado final es un unico conjunto de pesos safetensors sin necesidad de cargar modulos adicionales.

Los datos de entrenamiento provienen del conjunto arbml/CIDAR, complementado con ejemplos cortos orientados a que el modelo aprenda su propia identidad (nombre y modelo base). No se han documentado datos sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales. La configuracion de entrenamiento reportada es de 3 epocas, tamano de lote 16 y tasa de aprendizaje 2e-4.

## Capacidades

- Generacion de texto y respuestas conversacionales en arabe.
- Seguimiento basico de instrucciones breves (preguntas factuales, explicaciones de dos frases, redaccion de mensajes).
- Resolucion de problemas aritmeticos simples con pasos intermedios (por ejemplo, calculo de costes multiplicando cantidad por precio).
- Analisis gramatical elemental (el autor muestra un ejemplo de `i'rab` o analisis sintactico correcto frente al fallo del modelo base).
- Modelo solo texto: no soporta vision, audio ni otras modalidades.
- No se documenta soporte de tool calling, function calling, comportamiento de agentes, razonamiento multi-paso, modo thinking ni capacidades multilingues fuera del arabe.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en arabe: el modelo permite arrancar una demo local sin GPU de gama alta, sirviendo de base para validar flujos conversacionales antes de escalar a un modelo mayor.
- Clasificacion o etiquetado de texto arabe en pipelines ligeros: con 0,8B de parametros puede desplegarse en CPU o GPU de consumo para tareas simples de extraccion o generacion de respuestas cortas.
- Educacion basica y ejercicios escolares en arabe: el autor muestra correccion de ejercicios de analisis sintactico y aritmetica simple, escenarios plausibles en aplicaciones educativas de bajo coste.
- Entornos sin conectividad o con recursos limitados (edge computing): al ser un modelo pequeno, puede integrarse en dispositivos locales que requieran procesar texto arabe sin depender de APIs externas.
- Generacion de respuestas de FAQ: para preguntas frecuentes con respuestas cortas en arabe estandar, como datos geograficos o identidades, el modelo puede responder de forma directa tras un ajuste adicional.
- Experimentacion academica y de investigacion: util como linea base para estudiar el impacto de LoRA en modelos pequenos aplicados a arabe, o para comparar con el modelo base en tareas de ajuste fino.
- Uso como componente en sistemas mas grandes: puede actuar como generador auxiliar de textos breves (resumenes de una o dos frases, borradores de mensajes) dentro de un pipeline supervisado por un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor incluye una comparativa cualitativa de seis preguntas entre Qwen3.5-0.8B y Hexa-1-0.8B, evaluada manualmente por el propio autor, en la que el modelo ajustado responde correctamente en la mayoria de casos donde el base falla (por ejemplo, capital de Irak, analisis sintactico basico o presentacion de identidad). El autor advierte explicitamente que la muestra es pequena y no demuestra superioridad general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial, ya que el recuento de parametros no esta verificado. Como referencia, un modelo de la familia 0,8B suele caber en GPUs de consumo (RTX 3060, RTX 4060, RTX 4090) en precision completa o cuantizada; en cuantizacion de 4 bits cabria incluso en mecanismos de inferencia en CPU.
- GPU recomendadas: no disponibles en la model card. Para este tamano, GPUs de consumo (RTX 3060 en adelante) son suficientes; GPUs de datacenter como A100 o H100 son innecesarias.
- Cabe en GPU de consumo: si, previsiblemente en el rango de 8 GB de VRAM o menos en cuantizacion, aunque no hay datos oficiales confirmados.
- Opciones de despliegue: el ejemplo de uso utiliza `transformers` con `pipeline`. Al estar los pesos en safetensors y la etiqueta ser `qwen3_5_text`, es previsible conversiones a GGUF para llama.cpp u Ollama, y despliegue en vLLM o TGI si la arquitectura Qwen3.5 esta soportada por esas herramientas; no hay documentacion oficial confirmando estas opciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hexa1-0.8B-Arabic-Instruct | No disponible (familia 0,8B) | No disponible | Evaluacion cualitativa de 6 preguntas; sin benchmarks estandar | Apache 2.0 | Hugging Face, 61 descargas, 1 like |
| Qwen/Qwen3.5-0.8B (modelo base) | No disponible (familia 0,8B) | No disponible | Modelo base; el autor reporta fallos en varias tareas de arabe | No disponible en la informacion proporcionada | Hugging Face |
| Otros modelos arabes de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con otros modelos arabes de tamano comparable.

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor advierte explicitamente de que el modelo puede aportar datos incorrectos y repetirse; deben verificarse las respuestas importantes.
- Redaccion de mensajes debil: la generacion de textos como cartas o mensajes de disculpa resulta poco natural segun la propia model card.
- No ha sido evaluado en benchmarks estandar, ni en dialectos arabes, ni en aspectos de seguridad.
- No debe utilizarse para decisiones medicas, legales o financieras.
- Capacidad multilingue limitada al arabe; no se ha documentado comportamiento en otros idiomas.
- El recuento de parametros no esta verificado y no debe usarse para inferir requisitos de VRAM.
- Modelo experimental y con muy pocas descargas (61) y likes (1), lo que sugiere un ecosistema de soporte muy limitado.
- Licencia Apache 2.0: permite uso comercial, pero al ser un ajuste de Qwen3.5-0.8B conviene verificar las condiciones de la licencia del modelo base.
- Longitud de contexto no documentada, lo que impide planificar aplicaciones con conversaciones largas.

## Enlaces

- Hugging Face: https://huggingface.co/Hexa-Company/Hexa1-0.8B-Arabic-Instruct
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/arbml/CIDAR
- Autor en Hugging Face: https://huggingface.co/i0nlyaziz
- Organizacion en Hugging Face: https://huggingface.co/HexaAiCompany
