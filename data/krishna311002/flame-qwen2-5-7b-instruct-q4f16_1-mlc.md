# Krishna311002/FLaME-Qwen2.5-7B-Instruct-q4f16_1-MLC

## Resumen

FLaME-Qwen2.5-7B-Instruct es un ajuste fino de Qwen/Qwen2.5-7B-Instruct desarrollado por Sai Krishna Ghanta y Ramviyas Parasuraman (HERO Lab, Universidad de Georgia) para el proyecto FLaME (Grounding Large Language Models for Embodied Reasoning of Spatial Processes, aceptado en AAAI 2027). El modelo resuelve el bucle de herramientas de la página web y el playground del proyecto: lee el estado del robot, el grafo de escena y los descriptores textuales de la creencia WiFi, y devuelve en cada paso una única accion JSON (sensar una region, ir a una habitacion u objeto, consultar la creencia o dar la respuesta final).

El repositorio publicado contiene el build cuantizado en 4 bits (q4f16_1) para WebLLM, pensado para ejecutarse en el navegador del playground; los pesos bf16 fusionados se publican en un repositorio hermano. La relevancia actual reside en que demuestra un caso de razonamiento espacial encarnado (embodied reasoning) con datos exclusivamente simulados y un modelo de 7B, alcanzando precisiones del 85-91% en los splits de evaluacion frente al 28-53% del modelo base con el mismo bucle de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con ajuste fino LoRA fusionado |
| Parametros totales | 7B (heredados del modelo base Qwen/Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso secuencias de hasta 4.096 tokens |
| Tipos de cuantizacion | q4f16_1 (4 bits, WebLLM); los pesos bf16 fusionados se publican en el repositorio hermano |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Build MLC/WebLLM (q4f16_1); pesos bf16 fusionados en el repositorio hermano para transformers o vLLM |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros. Sobre el se aplico un ajuste fino con LoRA de rango 64, alpha 128 y dropout 0,05 en todas las capas lineales, con tasa de aprendizaje 2e-4, 1.600 pasos y secuencias de hasta 4.096 tokens; posteriormente el adaptador se fusiono en los pesos base. Los datos de entrenamiento consisten en 60.000 pasos de episodios del bucle de herramientas resueltos por una politica experta sobre 300 casas de entrenamiento de FLaME-Sim (100 por nivel de complejidad). Solo se emplean datos simulados: el laboratorio del equipo y todas las casas de test de FLaME-Sim quedan fuera del entrenamiento.

El modelo no es el FLaME completo del articulo: este repositorio implementa unicamente el modelo de lenguaje del bucle de herramientas de la web, mientras que el sistema del paper incorpora ademas tokens de memoria espacial jerarquica y un modelo contrafactual a traves de un adaptador. La innovacion destacable esta en el formato de salida: el modelo aprende a producir acciones JSON estructuradas en un bucle de razonamiento multi-paso con observaciones parciales e inciertas de intensidad de senal WiFi.

## Capacidades

- Razonamiento espacial encarnado: interpreta el estado del robot, el grafo de escena y descriptores textuales de creencia WiFi para responder preguntas sobre procesos espaciales.
- Salida estructurada en JSON: en cada paso devuelve una accion (sensar una region, ir a una habitacion u objeto, consultar la creencia o dar la respuesta final), lo que permite integrarlo en un bucle de herramientas determinista.
- Razonamiento multi-paso con observaciones parciales: gestiona incertidumbre derivada de mediciones WiFi incompletas o ruidosas.
- Cobertura de tipos de pregunta: descriptivas, espaciales, cuantitativas, de incertidumbre, de fisica y contrafactuales, ademas de preguntas sobre el grafo de escena, comandos de navegacion y preguntas que las mediciones WiFi no pueden responder.
- Razonamiento con evidencia fija (fixed-evidence reasoning): en el laboratorio del equipo responde a partir de las mediciones ya recogidas, sin lanzar nuevas capturas.
- Capacidades generales heredadas de Qwen2.5-7B-Instruct (generacion de texto en ingles, codigo, matematicas) no estan documentadas en la model card para esta version ajustada.

## Casos de uso

- Bucle de agentes roboticos en simulacion: el modelo actua como politica de lenguaje que decide la siguiente accion del robot (sensar, navegar, consultar creencia o responder) dentro de un entorno de simulacion de casas, integrandose en el codigo de episodios de FLaME.
- Razonamiento espacial con senales inalambricas: dado un grafo de escena y mediciones de intensidad WiFi, el modelo responde preguntas cuantitativas y de incertidumbre sobre la ubicacion o el estado de objetos, un escenario util para investigacion en localizacion indoor.
- Demostracion interactiva en navegador: el build q4f16_1 para WebLLM permite ejecutar el modelo completamente en cliente en el playground de FLaME sin servidor GPU, adecuado para demos publicas y reproduccion de resultados.
- Preguntas contrafactuales y de fisica: el modelo responde a preguntas del tipo "que pasaria si" sobre procesos espaciales, aprovechable en evaluacion de razonamiento de modelos sobre escenas simuladas.
- Generacion de comandos de navegacion: el modelo traduce instrucciones en lenguaje natural a acciones de navegacion hacia habitaciones u objetos del grafo de escena, util como modulo de planificacion de alto nivel en robots simulados.
- Investigacion en grounding de LLM: sirve como referencia reproducible (datos, codigo y pesos publicos) para estudiar como el ajuste fino con datos simulados mejora el razonamiento espacial frente al modelo base (91% frente a 53% en test-ood).

## Benchmarks y rendimiento

Evaluacion en bucle cerrado con el codigo de episodios de la web y decodificacion greedy. Precision en porcentaje:

| Split | Fine-tuned | Base, mismo bucle | Base, prompt del paper | Politica experta |
|---|---|---|---|---|
| test-ood: 3 casas FLaME-Sim no vistas (240 preguntas) | 91 | 53 | 33 | 91 |
| test-id: laboratorio y 6 casas no vistas (240) | 85 | 40 | 28 | 85 |
| site-lab: preguntas del playground sobre el laboratorio (83) | 91 | 38 | 26 | 98 |
| test-free: laboratorio y 3 casas no vistas, nueva formulacion (240) | 81 | 35 | 29 | 83 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el build q4f16_1 ocupa 4,3 GB en el repositorio y esta pensado para ejecutarse en navegador via WebLLM (WebGPU). Los pesos bf16 fusionados de un modelo de 7B requieren aproximadamente 14-16 GB de VRAM en precision completa.
- GPU recomendadas: no disponibles en la informacion proporcionada. El repositorio bf16 menciona compatibilidad con transformers y vLLM, lo que permite desplegarlo en GPU de datacenter (A100, H100) o consumer de gama alta.
- GPU consumer: el build q4f16_1 de WebLLM esta disenado para GPUs con soporte WebGPU en el navegador; no se especifican modelos concretos.
- Opciones de despliegue: WebLLM (build q4f16_1, navegador), transformers o vLLM (pesos bf16 del repositorio hermano).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLaME-Qwen2.5-7B-Instruct (este) | 7B | No disponible (entrenado con 4.096 tokens) | 81-91% en los cuatro splits | Apache 2.0 | Hugging Face (build WebLLM y bf16) |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | No disponible en la informacion | 35-53% con el mismo bucle de herramientas | Apache 2.0 | Hugging Face |
| FLaME completo del paper | No disponible | No disponible | Incluye memoria espacial jerarquica y modelo contrafactual; no comparable directamente | No disponible | Codigo en GitHub |

No se dispone de datos de otros modelos de 7B especializados en razonamiento espacial encarnado en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con casas simuladas de FLaME-Sim y respuestas sobre intensidad de senal WiFi; el rendimiento fuera de ese dominio no esta garantizado.
- Espera el formato de prompt y el conjunto de acciones exactos de la web de FLaME (archivo `website/src/engine/agent.js`); usarlo con otro formato degrada la salida.
- Solo soporta ingles.
- No es el FLaME completo del articulo: carece de los tokens de memoria espacial jerarquica y del modelo contrafactual con adaptador.
- Riesgo de alucinacion en preguntas que las mediciones WiFi no pueden responder; el modelo esta entrenado para reconocer ese caso, pero no hay evaluacion especifica de falsos positivos.
- La evaluacion se realizo con decodificacion greedy y codigo de episodios propio; los numeros pueden variar con otra configuracion de inferencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion reciente sin validacion independiente.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct impone sus propios terminos que conviene revisar.

## Enlaces

- Hugging Face (build WebLLM): https://huggingface.co/Krishna311002/FLaME-Qwen2.5-7B-Instruct-q4f16_1-MLC
- Pagina del proyecto: https://herolab-uga.github.io/FLAME/
- Codigo: https://github.com/herolab-uga/FLAME
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
