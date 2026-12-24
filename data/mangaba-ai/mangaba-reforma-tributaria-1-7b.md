# mangaba-ai/Mangaba-Reforma-Tributaria-1.7B

## Resumen

Mangaba-Reforma-Tributaria-1.7B es un adaptador LoRA publicado por mangaba-ai sobre el modelo base mlx-community/Qwen3-1.7B-4bit (derivado de Qwen3-1.7B). Esta especializado en la reforma tributaria del consumo en Brasil, es decir, en la Enmienda Constitucional 132/2023, la Ley Complementaria 214/2025, el IBS (Impuesto sobre Bienes y Servicios), la CBS (Contribucion sobre Bienes y Servicios) y el Impuesto Selectivo. El adaptador responde en portugues y cita la norma y el articulo que fundamentan cada respuesta.

El modelo sustituye a la version anterior de la misma linea, mangaba-reforma-tributaria-2b, construida sobre Gemma 2 2B. Segun la model card, la nueva version mejora la identificacion del articulo correcto del 52,2 % al 56,5 % y la de la norma correcta del 55,1 % al 60,9 %, sobre un conjunto de 69 preguntas de prueba fuera del entrenamiento comunes a ambos modelos. El interes practico reside en que ofrece respuestas trazables a citas normativas concretas con un modelo de 1,7B parametros que puede ejecutarse en un ordenador de sobremesa con Apple Silicon.

El modelo es de uso general para generacion de texto en portugues, con un enfoque muy estrecho en derecho tributario brasileno. La licencia declarada es Apache-2.0, heredada del modelo base Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA (rank 16, 16 capas) |
| Parametros totales | 1,7B en el modelo base; tamano del adaptador LoRA no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Base en 4 bits (mlx-community/Qwen3-1.7B-4bit); otras cuantizaciones no disponibles |
| Idiomas soportados | Portugues (pt, pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (libreria mlx); safetensors, GGUF u otros no disponibles |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3-1.7B, un transformer decoder-only de 1,7B parametros. El ajuste fino se realizo con LoRA de rank 16 aplicado a 16 capas, con tasa de aprendizaje 1e-4 y 600 iteraciones, ejecutado en MLX sobre un Mac mini con chip M4. El modelo base empleado durante el entrenamiento y la inferencia es la version cuantizada a 4 bits de mlx-community.

Los datos de entrenamiento provienen del dataset mangaba-ai/reforma-tributaria-instruct, construido por Mangaba AI a partir de los textos oficiales de la EC 132/2023 y la LC 214/2025 obtenidos del Planalto y de los portales de datos abiertos de la Camara y del Senado de Brasil. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La evaluacion se realizo sobre 69 preguntas de test fuera del conjunto de entrenamiento, midiendo dos metricas: porcentaje de respuestas que citan el articulo correcto y porcentaje que citan la norma correcta.

## Capacidades

- Generacion de texto en portugues de Brasil con citas normativas (norma y articulo) en las respuestas.
- Consultas sobre la EC 132/2023, la LC 214/2025, el IBS, la CBS y el Impuesto Selectivo.
- Razonamiento basico sobre articulado legal y localizacion de disposiciones concretas.
- Hereda del base las capacidades generales de Qwen3-1.7B (generacion, razonamiento y codigo basicos), aunque el ajuste esta orientado exclusivamente al ambito tributario.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de pensamiento (etiquetas think de Qwen3): no documentado para este adaptador.

## Casos de uso

- Asistencia a contables y gestores fiscales: el modelo responde consultas sobre que articulo de la LC 214/2025 regula un supuesto concreto (por ejemplo, la alicuota de referencia del IBS) y devuelve la cita normativa, lo que reduce el tiempo de busqueda en el texto legal.
- Formacion interna en despachos y empresas: permite generar explicaciones breves de los nuevos tributos (IBS, CBS, Impuesto Selectivo) con referencia a la norma, utiles como material de onboarding.
- Soporte en atencion al contribuyente: integrado en un chatbot, puede responder dudas frecuentes sobre la reforma citando la base legal, siempre con supervision humana en produccion.
- Preprocesamiento documental en pipelines de compliance: clasificar y anotar consultas o documentos tributarios con la norma aplicable como etiqueta auxiliar.
- Desarrollo de aplicaciones fiscales: como componente en herramientas de ERP o software contable para autocompletar referencias normativas durante la redaccion de notas o informes.
- Investigacion academica y analisis normativo: prototipo rapido para explorar preguntas sobre la reforma sin depender de servicios en la nube, ejecutandose localmente en un Mac con Apple Silicon.
- Despliegue on-premises en Brasil: al caber en un Mac mini M4 y estar pensado para ejecucion local, encaja en escenarios con requisitos de soberania de datos.

## Benchmarks y rendimiento

La model card reporta dos metricas sobre 69 preguntas de prueba fuera del entrenamiento, comparando con la version anterior de la linea:

| Modelo base | Articulo correcto | Norma correcta |
|---|---|---|
| Version anterior (Gemma 2 2B) | 52,2 % | 55,1 % |
| Esta version (Qwen3 1.7B) | 56,5 % | 60,9 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base esta cuantizado a 4 bits, por lo que el peso de los parametros ronda los 1 GB aproximadamente; el adaptador LoRA anade una cantidad marginal. No se proporciona una cifra oficial de VRAM en la model card.
- GPU recomendadas: el entrenamiento y la inferencia documentados se realizaron en un Mac mini con chip M4 mediante MLX. No se documentan GPU NVIDIA u otras.
- Compatibilidad con GPU de consumo: al estar en formato MLX, la ejecucion esta orientada a Apple Silicon (M1/M2/M3/M4). El uso en GPU NVIDIA o AMD no esta documentado.
- Opciones de despliegue: mlx-lm (documentado en la model card con el comando `mlx_lm.generate`). vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (articulo / norma correcta) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mangaba-Reforma-Tributaria-1.7B | 1,7B (base Qwen3) | No disponible | 56,5 % / 60,9 % | Apache-2.0 | Hugging Face (adaptador MLX) |
| mangaba-reforma-tributaria-2b | 2B (base Gemma 2) | No disponible | 52,2 % / 55,1 % | No disponible | Hugging Face |
| Qwen3-1.7B (base) | 1,7B | No disponible | No especializado en reforma tributaria | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos especializados en legislacion tributaria brasilena para una comparativa adicional.

## Limitaciones y advertencias

- Riesgo de alucinacion: siendo un modelo de 1,7B, puede generar citas de articulos o normas inexistentes o incorrectas. Las respuestas deben validarse contra el texto oficial antes de usarse en contextos profesionales.
- Ambito muy restringido: el ajuste solo cubre la reforma tributaria del consumo en Brasil; fuera de ese dominio el rendimiento sera el del base Qwen3-1.7B, sin ventaja alguna.
- Idioma: el adaptador solo declara soporte de portugues; el uso en castellano u otros idiomas no esta garantizado.
- Sesgos y errores: los datos derivan exclusivamente de fuentes oficiales brasilenas (EC 132/2023, LC 214/2025), por lo que no refleja interpretaciones jurisprudenciales ni doctrina posterior.
- Contexto: no se especifica la ventana de contexto efectiva del adaptador; consultas largas con multiples articulos pueden degradar la precision.
- Licencia y propiedad intelectual: aunque la etiqueta declara Apache-2.0, la model card afirma que el ajuste y los pesos resultantes son propiedad intelectual de Mangaba AI (con titularidad pendiente de cesion a la sociedad en constitucion). Conviene revisar estos terminos antes de un uso comercial.
- Formato: los pesos estan en formato MLX, lo que limita el despliegue a entornos Apple Silicon salvo conversion no documentada.
- Repo con tamano de 0.0 GB y 0 descargas en el momento de la consulta: proyecto muy reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Reforma-Tributaria-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/mangaba-ai/reforma-tributaria-instruct
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base cuantizado: https://huggingface.co/mlx-community/Qwen3-1.7B-4bit
- Coleccion de ajustes finos en portugues de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-ajustes-finos-em-portugues-6b0c19c6fb054100327464ed
- Pagina de Mangaba AI: https://mangaba.ia.br
- Perfil de mangaba-ai en Hugging Face: https://huggingface.co/mangaba-ai
