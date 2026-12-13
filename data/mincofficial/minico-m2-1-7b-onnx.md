# Mincofficial/Minico-M2-1.7B-ONNX

## Resumen

Minico M2 1.7B es un modelo de razonamiento de 1.700 millones de parametros desarrollado por Mincofficial mediante ajuste fino (fine-tuning) sobre LFM3-1.7B de Liquid AI. Este repositorio concreto contiene la build ONNX cuantizada a 4 bits (q4f16) del modelo, pensada para ejecucion en navegador mediante WebGPU. El modelo base es de tipo transformer denso con 1.7B de parametros, orientado a tareas de razonamiento, codigo y matematicas con respuestas de hasta 16.000 tokens.

La relevancia de esta build radica en que permite ejecutar un modelo de razonamiento en el navegador sin infraestructura de servidor, usando el runtime ONNX y WebGPU. El autor indica que pasa las comprobaciones de navegador con modelo real (12-12) y que se usa en la demo publica del proyecto. La cuantizacion se realizo colocando los pesos finales de Minico M2 en el layout ONNX q4f16 oficial de Liquid AI (LFM3-1.7B-ONNX), con 153 de 286 tensores requantizados mediante el cuantizador de ONNX Runtime.

Segun la model card, el modelo base M2 obtiene una media de 75,4 frente a 73,4 de LFM3-1.7B en 8 benchmarks, diferencia dentro del intervalo de confianza (IC 95% de -0,3 a +4,3), por lo que el autor reconoce que el rendimiento global es equivalente y no demostrablemente superior. La mejora clara aparece en respuestas limitadas a 16k tokens (+4,7 puntos, 68,5 frente a 63,8), aunque parte de esa ganancia se atribuye a la prompt de esfuerzo de una linea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tune de LFM3-1.7B de Liquid AI) |
| Parametros totales | 1.7B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (q4f16 ONNX) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | ONNX (model_q4f16.onnx + model_q4f16.onnx_data), tokenizer.json, chat_template.jinja |

## Arquitectura y entrenamiento

El modelo base Minico M2 es un fine-tune de LFM3-1.7B de Liquid AI, un transformer denso de 1.7B parametros. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens usados ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. El autor menciona que el entrenamiento de M2 anade una reduccion de tokens adicional sobre la que ya consigue la prompt de esfuerzo: 0,854x por la prompt y 0,915x adicional por el entrenamiento.

La build ONNX se genero a partir de los pesos finales de Minico M2 (model.safetensors con SHA-256 5e566ba81d545b59109aecde3a83afee4a93f52a424dbe66f8decc6ecb58adc8), insertados en el layout q4f16 oficial de LiquidAI/LFM3-1.7B-ONNX en la revision 57c125dfa29f2d39157e280b1d1f7480b8736d8d. Los nodos del grafo son identicos a los de Liquid AI; 153 de 286 tensores difieren del LFM3-1.7B original y se requantizaron con el cuantizador de ONNX Runtime. En una comprobacion en CPU sobre 1.920 tokens, esta build obtiene KL 0,1287 y el mismo token superior el 90,4% de las veces frente a Minico M2 en precision completa; la build q4f16 de Liquid AI frente a LFM3-1.7B completo obtiene 0,0957 y 89,4% en la misma prueba.

## Capacidades

- Generacion de texto conversacional y razonamiento de varios pasos, con modo de esfuerzo configurable mediante prompt.
- Razonamiento matematico y resolucion de problemas (evaluado en MATH-500 y AIME).
- Generacion y evaluacion de codigo (evaluado en HumanEval+ y LiveCodeBench).
- Seguimiento de instrucciones (evaluado en IFEval e IFBench).
- Conocimiento general y razonamiento experto (evaluado en MMLU-Pro y GPQA).
- Capacidad de mantener respuestas de hasta 16.000 tokens en tareas de razonamiento.
- Ejecucion en navegador mediante WebGPU y ONNX Runtime.
- No se documenta soporte de tool calling, function calling, vision, audio ni capacidades de agente multi-paso en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Demo interactiva en navegador: la build esta disenada para ejecutarse en WebGPU en el navegador del usuario, lo que permite ofrecer una demo publica de razonamiento sin coste de servidor, como hace el sitio del proyecto.
- Asistente de razonamiento en local para desarrolladores: al ser un modelo de 1.7B cuantizado a 4 bits (repo de 1,4 GB), puede integrarse en aplicaciones de escritorio o web que necesiten推理 sin conexion.
- Generacion de codigo asistida en entornos con recursos limitados: el modelo base se evaluo en HumanEval+ y LiveCodeBench, por lo que puede emplearse en autocompletado o explicacion de codigo donde no sea viable desplegar modelos mayores.
- Resolucion de problemas matematicos paso a paso: adecuado para herramientas educativas que necesiten cadenas de razonamiento acotadas a 16k tokens, donde el modelo base muestra su mayor ventaja.
- Filtrado y clasificacion de texto con instrucciones: el modelo base se evaluo en IFEval e IFBench, lo que lo hace util para tareas de seguimiento de instrucciones en pipelines ligeros.
- Prototipado rapido de aplicaciones de IA generativa: al ejecutarse en navegador con ONNX, permite validar flujos de texto generativo sin montar infraestructura de GPU.
- Evaluacion de tecnicas de cuantizacion: el repositorio documenta metricas de divergencia KL y coincidencia de token superior, lo que lo convierte en un caso de estudio para comparar builds cuantizadas.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo base Minico M2 en precision completa, no a esta build ONNX de 4 bits, que segun el autor no formo parte del test de benchmarks. La model card no desglosa los valores por benchmark en esta pagina; solo se indican los agregados. Los datos disponibles son:

| Metrica | Minico M2 (completo) | LFM3-1.7B | Notas |
|---|---|---|---|
| Media en 8 benchmarks | 75,4 | 73,4 | IC 95% de -0,3 a +4,3; equivalente |
| Run con respuestas de 16k/8k tokens | 68,5 | 63,8 | IC 95% de +2,2 a +7,5 |
| LFM3-1.7B con prompt de esfuerzo de M2 | 75,5 | 68,2 (run 16k/8k) | La prompt explica parte de la ganancia |
| Ahorro de tokens (prompt) | 0,854x | — | 15 de 22 puntos de ahorro |
| Ahorro de tokens (entrenamiento M2) | 0,915x adicional | — | Sobre la prompt |
| KL (build ONNX 4 bits vs M2 completo) | 0,1287 | — | Comprobacion CPU sobre 1.920 tokens |
| Coincidencia token superior (build ONNX) | 90,4% | — | Frente a M2 completo |
| KL (q4f16 Liquid AI vs LFM3-1.7B) | — | 0,0957 | Referencia de Liquid AI |
| Coincidencia token superior (q4f16 Liquid AI) | — | 89,4% | Referencia de Liquid AI |

Los 8 benchmarks empleados son AIME, GPQA, HumanEval+, IFBench, IFEval, LiveCodeBench, MATH-500 y MMLU-Pro. El autor indica que M2 obtuvo resultados inferiores en MATH-500 y MMLU-Pro, pero los valores concretos no se detallan en esta pagina.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 1,4 GB, por lo que la inferencia en 4 bits requiere aproximadamente 1,5-2 GB de memoria, aunque no se publica una cifra oficial.
- GPU recomendadas: no disponible en la informacion proporcionada. La build esta orientada a WebGPU en navegador, lo que implica ejecucion en GPU del cliente.
- Cabe en GPU de consumo: si, por el tamano de 1,4 GB del repo; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime con WebGPU (caso documentado); el autor indica que la carga con Transformers.js no ha sido probada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se documenta una comprobacion en CPU sobre 1.920 tokens con las metricas de divergencia KL y coincidencia de token superior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minico M2 1.7B (esta build ONNX) | 1.7B | no disponible | Media 75,4 en 8 benchmarks (modelo completo) | LFM Open License v1.0 | ONNX en HF |
| LFM3-1.7B (Liquid AI) | 1.7B | no disponible | Media 73,4 en 8 benchmarks | LFM Open License v1.0 | Pesos completos y ONNX q4f16 en HF |
| LFM3-1.7B-ONNX q4f16 (Liquid AI) | 1.7B | no disponible | KL 0,0957 y 89,4% de coincidencia frente a LFM3 completo | LFM Open License v1.0 | ONNX en HF |

No se dispone de datos de otros modelos comparables de 1.7B en la informacion proporcionada.

## Limitaciones y advertencias

- Sin mensaje de sistema, esta build de 4 bits a veces se identifica como "LFM by Liquid AI" (5 de 10 intentos en la prueba de navegador); el autor recomienda anadir el mensaje de sistema "You are Minico M2, a language model made by Mincofficial." para corregirlo.
- La cuantizacion a 4 bits introduce divergencia respecto al modelo completo: KL 0,1287 y 90,4% de coincidencia de token superior, ligeramente peor que la build q4f16 de Liquid AI (0,0957 y 89,4%).
- La build ONNX no formo parte del test de benchmarks, por lo que los resultados publicados corresponden al modelo completo.
- La ventaja del modelo base sobre LFM3-1.7B no es estadisticamente concluyente en la media global (IC 95% cruza cero) y parte de la mejora se atribuye a la prompt de esfuerzo.
- La licencia LFM Open License v1.0 prohibe el uso comercial a empresas con ingresos anuales de 10 millones de dolares o mas.
- Al compartir el modelo es obligatorio incluir el fichero LICENSE y los avisos de MODIFICATIONS.md.
- Riesgo de alucinacion: no documentado explicitamente, pero inherente a modelos de este tamano.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- La carga con Transformers.js no ha sido probada, lo que limita la portabilidad fuera del stack ONNX Runtime + WebGPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mincofficial/Minico-M2-1.7B-ONNX
- Modelo base en Hugging Face: https://huggingface.co/Mincofficial/Minico-M2-1.7B
- Sitio del proyecto: https://minico.mincoffical.codes
- Demo en navegador: https://minico.mincoffical.codes/try/
- Layout ONNX de referencia de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B-ONNX (revision 57c125dfa29f2d39157e280b1d1f7480b8736d8d)
