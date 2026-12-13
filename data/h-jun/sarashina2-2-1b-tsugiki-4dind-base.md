# h-jun/Sarashina2.2-1B-Tsugiki-4Dind-Base

## Resumen

Sarashina2.2-1B-Tsugiki-4Dind-Base es un modelo de lenguaje base hibrido desarrollado por el usuario independiente h-jun, obtenido mediante una tecnica que su autor denomina "architecture grafting" (injerto de arquitectura) sobre el modelo Sarashina2.2-1B de SB Intuitions. No se trata de un fine-tuning convencional (LoRA o SFT), sino de una transformacion estructural del modelo original que sustituye o combina componentes de atencion y de mezcla de expertos por modulos DeltaNet, MLA, MoE y Engram, segun los tags declarados en el repositorio.

El modelo cuenta con 1.007.991.005 parametros totales segun los pesos en safetensors (aproximadamente 1B), mantiene el soporte de japones e ingles del modelo base y se distribuye bajo licencia MIT. Su interes reside en que, segun la model card, supera al modelo profesor en perplejidad sobre Wiki-ja (9,40 frente a 11,40) y FineWeb-en (20,51 frente a 27,67), mantiene un 100% de acierto en NIAH-JA hasta 8K tokens con hasta un 25% menos de VRAM, y conserva aproximadamente entre el 82% y el 105% del rendimiento del profesor en benchmarks de conocimiento y sentido comun.

Es un modelo de nicho, experimental y de investigacion: el propio autor lo describe como un ejercicio personal ("solo queria construir mi propio LLM"). No obstante, su enfoque de injerto arquitectonico con preservacion de capacidades y reduccion de memoria lo hace relevante para quienes estudian tecnicas de modificacion estructural de transformers pequenos sin reentrenamiento completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida con injerto de arquitectura (architecture grafting); tags: deltanet, mla, moe, engram, hybrid-llm |
| Parametros totales | 1.007.991.005 |
| Parametros activos | no disponible |
| Longitud de contexto | 8K tokens verificados en NIAH-JA (extrapolacion 4x); contexto nativo del modelo base no confirmado en la informacion disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; repo de 2,0 GB) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (requiere trust_remote_code y custom_code) |

## Arquitectura y entrenamiento

El modelo parte de sbintuitions/sarashina2.2-1b y aplica el framework tsugiki-4Dind (variante "Best v2-Lite") para realizar una conversion estructural en lugar de un ajuste supervisado. Los tags del repositorio indican la presencia de componentes DeltaNet (atencion lineal con estado recurrente), MLA (Multi-head Latent Attention), capas MoE (mezcla de expertos) y Engram, ademas de una referencia a LightGBM que sugiere el uso de un modelo de arboles para alguna fase de seleccion, enrutamiento o calibracion dentro del pipeline de injerto. La model card no detalla la composicion exacta de capas ni el numero de tokens de entrenamiento empleados en la transformacion.

La innovacion declarada mas llamativa es la "inyeccion de conocimiento en 0 pasos" (0-Step), que segun la model card logra 5/5 aciertos con un coste de aproximadamente 1,2 ms y sin actualizacion de gradientes. No se especifica en la informacion disponible la metodologia exacta de este mecanismo ni los datos de entrenamiento (volumen de tokens, composicion del corpus, uso de RLHF o DPO). El modelo se presenta explicitamente como "Base", es decir, sin alineamiento conversacional posterior.

## Capacidades

- Generacion de texto autoregresiva en japones e ingles.
- Modelado de lenguaje base: la model card lo etiqueta como "Base", por lo que no incorpora alineamiento instruccional ni formato de chat.
- Razonamiento de sentido comun y conocimiento enciclopedico basico (evaluado en ARC-Easy, HellaSwag, Winogrande, MMLU y MMLU-Pro).
- Comprension lectora y QA en japones (JamC-QA, JCommonsenseQA).
- Recuperacion de informacion en contexto largo: 12/12 en NIAH-JA entre 1K y 8K tokens.
- Inyeccion de conocimiento en 0 pasos segun la model card (5/5, sin gradientes).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo base).
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking explicito: no disponible.

## Casos de uso

- Investigacion en injerto de arquitectura: servir como caso de estudio reproducible para analizar como sustituir componentes de atencion por DeltaNet o MLA en un transformer de 1B sin reentrenar desde cero, comparando perplejidad antes y despues.
- Experimentos de eficiencia de memoria: desplegar el modelo en entornos con VRAM limitada frente al modelo profesor, aprovechando la reduccion de hasta el 25% de VRAM reportada en NIAH, para tareas de evaluacion de contexto largo.
- Generacion de texto en japones: usar el modelo como base para tareas de continuacion de texto o perplejidad en corpus japoneses, donde supera al profesor (PPL 9,40 en Wiki-ja).
- Evaluacion comparativa de tecnicas de compresion estructural: integrarlo en pipelines de investigacion que comparan LoRA, pruning y grafting sobre el mismo modelo base, midiendo la tasa de retencion de capacidades.
- Prototipado de QA extractivo en japones: emplearlo como componente de un sistema de respuesta a preguntas sobre documentos, dado su rendimiento en JamC-QA y JCommonsenseQA, siempre con validacion humana por su naturaleza base.
- Banco de pruebas de inyeccion de conocimiento: reproducir el mecanismo 0-Step para estudiar actualizacion de hechos sin reentrenamiento, midiendo latencia (aprox. 1,2 ms) y tasa de acierto.
- Filtrado y clasificacion de texto bilingue ja/en: usar la perplejidad del modelo como señal para deteccion de texto anomalo o puntuacion de fluidez en corpus mixtos.

## Benchmarks y rendimiento

Datos reportados en la model card (modelo profesor frente a Tsugiki-4Dind-Base):

| Metrica | Sarashina2.2-1B (profesor) | Tsugiki-4Dind-Base | Retencion / comparativa |
|---|---:|---:|---:|
| Wiki-ja PPL (↓) | 11,40 | 9,40 | -2,00 (mejora) |
| FineWeb-en PPL (↓) | 27,67 | 20,51 | -7,16 (mejora) |
| PPL geometrica japonesa (↓) | 19,86 | 18,90 | -0,96 (mejora) |
| NIAH-JA (1K-8K) | 12/12 (100%) | 12/12 (100%) | igual, VRAM hasta -25% |
| ARC-Easy (200) | 35,0% | 37,0% | +2,0 pt (105,7%) |
| MMLU (400) | 31,25% | 29,75% | 95,2% |
| Winogrande (200) | 57,0% | 53,5% | 93,9% |
| HellaSwag (200) | 39,0% | 35,5% | 91,0% |
| MMLU-Pro (300, 10 opciones) | 13,33% | 11,67% | 87,5% |
| ARC-Challenge (200) | 30,0% | 26,0% | 86,7% |
| JamC-QA (300, JP) | 35,00% | 28,67% | 81,9% |
| JCommonsenseQA (300, JP) | 74,7% | 60,7% | 81,3% |
| 0-Step inyeccion de conocimiento | N/A | 5/5 (100%) | aprox. 1,2 ms, sin gradientes |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.007.991.005 parametros, en bfloat16 los pesos ocupan aproximadamente 2,0 GB, y la VRAM total depende de la longitud de contexto y del backend.
- El repositorio ocupa 2,0 GB, coherente con pesos en bfloat16 sin cuantizar.
- GPU recomendadas: no especificadas en la model card; por tamano, cualquier GPU con al menos 4-6 GB de VRAM libre deberia poder cargar los pesos en bf16, aunque la model card no confirma cifras.
- Cabe en GPU de consumo: previsiblemente si (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090), aunque no hay confirmacion oficial en la informacion disponible.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unico metodo documentado en la model card); vLLM, llama.cpp, Ollama y TGI no estan confirmados y probablemente requieran adaptaciones por el codigo personalizado.
- Latencia y throughput: no disponibles, salvo el dato de 1,2 ms para la inyeccion de conocimiento 0-Step.
- La model card reporta una reduccion de VRAM de hasta el 25% frente al modelo profesor en la prueba NIAH.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Sarashina2.2-1B-Tsugiki-4Dind-Base | 1,008B | 8K verificado en NIAH | MIT | Injerto arquitectonico, modelo base, requiere trust_remote_code |
| sbintuitions/sarashina2.2-1b (profesor) | no disponible en la informacion | no disponible | no disponible en la informacion | Modelo original japones de SB Intuitions; peor PPL y mas VRAM segun la model card |
| Alternativas de 1B con licencia permisiva (p. ej. TinyLlama, Qwen2.5-1.5B) | ~1-1,5B | 2K-32K segun modelo | Apache-2.0 / otras | No comparadas en la model card; datos no disponibles en esta ficha |

No se dispone de comparaciones directas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no esta ajustado para seguir instrucciones ni para formato de chat; su uso conversacional directo producira resultados pobres.
- Rendimiento inferior al profesor en varios benchmarks: MMLU-Pro (87,5% de retencion), ARC-Challenge (86,7%), JamC-QA (81,9%) y JCommonsenseQA (81,3%), con caidas notables en conocimiento y sentido comun en japones.
- Riesgo de alucinacion: al ser un modelo base de 1B, la generacion de hechos es poco fiable; no debe usarse en produccion sin verificacion.
- Idiomas limitados a japones e ingles; no hay evidencia de soporte para castellano.
- Requiere `trust_remote_code=True` y codigo personalizado (`custom_code`), lo que implica ejecutar codigo del autor y complica la auditoria y el despliegue en entornos regulados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.
- La model card no documenta el dataset de entrenamiento, el proceso de injerto ni la metodologia del mecanismo 0-Step, lo que limita la reproducibilidad.
- Benchmarks con muestras pequenas (200-400 ejemplos), por lo que las diferencias de pocos puntos porcentuales pueden no ser estadisticamente significativas.
- Licencia MIT permite uso comercial, pero la ausencia de garantias y de documentacion tecnica hace desaconsejable su uso en produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/h-jun/Sarashina2.2-1B-Tsugiki-4Dind-Base
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-1b
- Paper, blog, repositorio o demo del framework tsugiki-4Dind: no disponibles en la informacion proporcionada.
