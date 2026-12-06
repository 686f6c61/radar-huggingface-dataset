# aichatdiy/Chimera-v1.1

## Resumen

Chimera v1.1 es un ajuste fino (fine-tuning) orientado a las emociones y al roleplay sobre un modelo base de la familia Qwen, con 27.320.698.256 parametros totales segun los pesos en safetensors del repositorio. Lo publica el usuario aichatdiy (autor identificado como Shrike en la model card) bajo licencia Apache 2.0 y lo distribuye principalmente en formato GGUF para su carga directa en llama.cpp y LM Studio. La model card lo describe como una iteracion de la version v1.0 que pule la coherencia emocional y la estabilidad en conversaciones largas, pensada para charla cotidiana, inspiracion para escritura y escenarios de interpretacion de personajes.

El modelo se etiqueta como "chinese" y "roleplay", lo que situa su enfoque principal en el mercado de habla china y en el uso conversacional inmersivo mas que en tareas de razonamiento tecnico o codigo. No se documentan en la informacion disponible ni la longitud de contexto, ni el numero de tokens de entrenamiento, ni la composicion del dataset de ajuste. El pipeline no esta declarado en Hugging Face y los idiomas soportados figuran como no disponibles.

Por su tamano (27B) y su empaquetado en GGUF, Chimera v1.1 se posiciona en la franja de modelos densos de gran formato que requieren cuantizacion agresiva para caber en hardware de consumo, y que en produccion se sirven mejor en GPU con suficiente VRAM o mediante llama.cpp en CPU/GPU mixto. Su relevancia actual radica en la demanda de modelos especializados en conversacion afectiva y roleplay con licencia permisiva, aunque la escasez de datos tecnicos publicados limita su evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen; detalles no disponibles) |
| Parametros totales | 27.320.698.256 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en varias cuantizaciones (bf16 "full" y versiones cuantizadas; lista exacta no disponible) |
| Idiomas soportados | no disponible (etiquetado como "chinese") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 39,8 GB; incluye `Chimera-v1.1-bf16.gguf`) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un ajuste fino sobre un modelo Qwen de aproximadamente 27B parametros, empaquetado en GGUF. No se especifica si el ajuste empleo RLHF, DPO u otra tecnica de alineacion, ni el volumen de tokens de entrenamiento o la composicion del dataset. La model card menciona que la version v1.1 mejora la coherencia emocional y la estabilidad en dialogos largos respecto a v1.0, lo que sugiere un entrenamiento centrado en conversacion multi-turno y consistencia de personaje, pero no aporta cifras.

No se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o arquitecturas hibridas. El unico detalle de inferencia aportado es la recomendacion de usar temperature entre 0.9 y 1.0 para obtener una expresion emocional mas natural, lo que apunta a un ajuste orientado a la variabilidad creativa del texto mas que a la precision determinista.

## Capacidades

- Generacion de texto conversacional con enfasis en expresion emocional y coherencia afectiva.
- Roleplay e interpretacion de personajes, incluyendo mantenimiento de persona a lo largo de dialogos.
- Charla cotidiana multi-turno (segun la model card, con estabilidad mejorada en conversaciones largas).
- Asistencia para escritura creativa e inspiracion narrativa.
- Soporte principal del chino (etiqueta "chinese"); el alcance multilingue no esta documentado.
- Carga directa en llama.cpp y LM Studio sin componentes adicionales.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Roleplay conversacional: el modelo esta ajustado especificamente para interpretar personajes y mantener una persona coherente en sesiones largas, con temperature alta (0.9-1.0) para maximizar la naturalidad emocional.
- Companero de charla en chino: para aplicaciones de chat cotidiano en lengua china donde se prioriza un tono afectivo y cercano sobre la precision factual.
- Inspiracion para escritura: generacion de dialogos, escenas y borradores narrativos donde la variabilidad creativa es deseable.
- Prototipado local de asistentes conversacionales: al distribuirse en GGUF, se puede desplegar en llama.cpp o LM Studio en estaciones de trabajo sin infraestructura cloud.
- Simulacion de personajes para juegos de texto o narrativa interactiva: la estabilidad en dialogos largos documentada en v1.1 encaja con sesiones de rol prolongadas.
- Experimentacion en investigacion de IA afectiva: como punto de partida para estudiar coherencia emocional en modelos de 27B con licencia Apache 2.0.
- Fine-tuning posterior: la licencia permisiva y el formato abierto permiten reajustar el modelo para dominios conversacionales especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16 el modelo ronda los 54 GB de pesos (27,3B parametros x 2 bytes); en cuantizacion Q8 aproximadamente 29 GB; en Q4_K_M alrededor de 16-17 GB. El repo ocupa 39,8 GB, coherente con pesos bf16 mas cuantizaciones.
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; RTX 4090 (24 GB) o A6000 (48 GB) para cuantizaciones Q4-Q8.
- Cabe en GPU de consumo: si, en cuantizaciones Q4 o inferiores en tarjetas de 16-24 GB (RTX 4080, 4090, 3090); en bf16 no cabe en consumer.
- Opciones de despliegue: llama.cpp y LM Studio (soporte explicito en la model card); Ollama y servidores compatibles con GGUF como alternativas habituales. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Chimera v1.1 | 27,3B | no disponible | Apache 2.0 | GGUF | Roleplay / emocional (chino) |
| Qwen2.5-32B-Instruct | 32,5B | 128K (segun version) | Apache 2.0 | safetensors, GGUF | Instrucciones generales |
| Gemma 2 27B IT | 27B | 8K | Gemma license | safetensors, GGUF | Instrucciones generales |
| Yi-34B-Chat | 34B | 4K-200K (segun variante) | Apache 2.0 | safetensors, GGUF | Chat general |

La comparativa se basa en categorias de tamano y licencia; no hay datos de benchmarks de Chimera v1.1 que permitan una comparacion de rendimiento cuantitativa. Los datos de los modelos alternativos corresponden a sus especificaciones publicas habituales.

## Limitaciones y advertencias

- Ausencia de benchmarks publicados: no es posible validar su calidad frente a alternativas sin evaluacion propia.
- Riesgo de alucinacion: como todo modelo generativo, especialmente con temperature alta (0.9-1.0 recomendada), puede producir contenido facticamente incorrecto.
- Enfoque estrecho: el ajuste esta orientado a roleplay y conversacion emocional; su rendimiento en codigo, matematicas o tareas tecnicas no esta documentado y probablemente sea inferior al del modelo base sin ajustar.
- Idioma: la etiqueta "chinese" sugiere un sesgo fuerte hacia el chino; el soporte de castellano no esta garantizado ni documentado.
- Contexto desconocido: no se publica la longitud de ventana, lo que dificulta planificar conversaciones largas o procesamiento de documentos.
- Sesgos: no se documentan evaluaciones de sesgo; un modelo de roleplay puede reproducir estereotipos presentes en los datos de ajuste.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribucion y las condiciones del modelo base Qwen subyacente.
- Datos incompletos: el pipeline no esta declarado y los idiomas figuran como no disponibles, lo que complica la integracion en pipelines automatizados.

## Enlaces

- Hugging Face: https://huggingface.co/aichatdiy/Chimera-v1.1
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
