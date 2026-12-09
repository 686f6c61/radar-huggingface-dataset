# minjunglee27/connectailab-rl-highj-v2

## Resumen

connectailab-rl-highj-v2 es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por Minjung Lee (Highj) en el laboratorio CONNECT AI LAB. No es un modelo de lenguaje generalista, sino un modelo de decision autonoma para simulacion de negocio: aprende a elegir acciones dentro del simulador CONNECT TYCOON, un entorno tipo gymnasium donde un agente gestiona una empresa virtual y debe maximizar beneficio, mantener la satisfaccion del cliente y minimizar incidentes de riesgo.

El modelo se obtiene destilando trayectorias de una politica profesora entrenada con PPO que alcanzo 11,76 millones de KRW de beneficio mensual. Sobre esas trayectorias se aplica aprendizaje supervisado (SFT) y posteriormente un ajuste por preferencias (DPO) sobre el modelo Qwen de 0,8 mil millones de parametros. El resultado es un adaptador que, dado un estado del simulador y un conjunto de opciones, selecciona la decision mas rentable y segura.

Su relevancia actual es doble: por un lado, demuestra que un modelo pequeno (0,8B) puede convertirse en un agente de decision especializado mediante RL y destilacion; por otro, reporta una validacion fuera del simulador sobre 713 transacciones reales de tarjeta, con un 70,6 % de perdidas evitadas en 177 casos de fraude, lo que lo acerca al dominio de deteccion de fraude en pagos (FDS). Es un modelo de investigacion y experimentacion, no un producto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-0.8B) con adaptador LoRA (PEFT) |
| Parametros totales | 0,8 mil millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene pesos safetensors del adaptador) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de Qwen con 0,8 mil millones de parametros, sobre el que se entrena un adaptador LoRA. El proceso de entrenamiento tiene tres fases: primero, una politica profesora entrenada con PPO en el simulador CONNECT TYCOON alcanza 11,76 millones de KRW de beneficio mensual; segundo, esa politica genera un conjunto de problemas por rollouts, alterando las opciones en cada punto de decision y puntuando las trayectorias futuras; tercero, se realiza SFT sobre las mejores opciones y despues un ajuste RL/DPO que estandariza las diferencias de recompensa entre el conjunto completo de opciones para reforzar las decisiones con mayor rentabilidad y estabilidad a largo plazo.

El conjunto de datos consta de 4.082 problemas de entrenamiento, 832 de validacion y 840 de test, todos ellos de la distribucion `general` (empresas basadas en datos publicos). La innovacion principal no esta en la arquitectura, sino en el pipeline de destilacion de una politica RL a un modelo de lenguaje mediante un formato de eleccion entre opciones, lo que permite que un modelo de 0,8B replique decisiones de una politica PPO mas compleja.

## Capacidades

- Seleccion de decisiones entre opciones discretas en un entorno de simulacion de negocio (CONNECT TYCOON).
- Razonamiento de decision multi-paso orientado a objetivos economicos: beneficio, satisfaccion del cliente y control de riesgo.
- Deteccion de fraude en transacciones de tarjeta (FDS) en fase de evaluacion, con 145 de 177 casos de fraude detectados sobre 713 transacciones reales.
- Capacidad multilingue limitada a coreano e ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes genericos fuera del simulador ni de razonamiento multi-step abierto.
- No se documentan capacidades de vision, audio ni modo de pensamiento (thinking mode).

## Casos de uso

- Simulacion de gestion empresarial: el modelo actua como agente de decision dentro de CONNECT TYCOON, eligiendo acciones mes a mes para maximizar beneficio con satisfaccion alta y riesgo controlado; es su caso de uso nativo y el unico validado de forma directa.
- Investigacion en destilacion de politicas RL: sirve como referencia para estudiar como se transfiere una politica PPO a un modelo de lenguaje pequeno mediante SFT + DPO, comparando la curva de aprendizaje con la politica profesora.
- Prototipado de sistemas de deteccion de fraude: dado un conjunto de transacciones etiquetadas, el modelo puede evaluarse como clasificador de decision binaria (legitima/fraudulenta) en un entorno controlado, con la advertencia de que los resultados reportados son de un unico conjunto de 713 transacciones.
- Entornos de evaluacion tipo gymnasium: el adaptador puede integrarse en pipelines de RL donde el agente deba emitir decisiones discretas a partir de un estado textual, como banco de pruebas para comparar politicas.
- Educacion y divulgacion: el repositorio incluye un notebook de Colab y material en video, por lo que el modelo sirve para demostrar el ciclo completo de RL + SFT + DPO en un caso de negocio comprensible.
- Investigacion sobre robustez de decisiones economicas: permite analizar como un modelo pequeno equilibra recompensas en conflicto (beneficio frente a satisfaccion frente a riesgo) y estudiar sesgos en la politica aprendida.

## Benchmarks y rendimiento

| Modelo | Precision en test | Arrepentimiento (menor es mejor) | Beneficio mensual en simulador | Perdidas evitadas en FDS real |
|---|---|---|---|---|
| Qwen base (antes del entrenamiento) | 35,0 % | 2,40 | No disponible | No disponible |
| SFT | 78,5 % | 1,79 | No disponible | No disponible |
| connectailab-rl-highj-v2 | 75,1 % | 1,83 | 6,79 millones de KRW | 70,6 % (145/177) |

Datos adicionales reportados por el autor: satisfaccion del cliente del 97,0 % (`sat: 0.9695`), 13,0 incidentes de riesgo al mes (frente a 17,5 en v1, un 25,7 % menos) y beneficio mensual un 87,5 % superior al de v1 (3,62 millones de KRW). La politica profesora alcanza 11,76 millones de KRW al mes. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador LoRA sobre un modelo de 0,8B, la huella en precision FP16 ronda los 1,6 GB de pesos del modelo base mas el adaptador; en cuantizacion de 8 bits o 4 bits puede situarse por debajo de 1 GB, aunque no se han publicado mediciones oficiales.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para el modelo base en FP16; para entrenamiento o evaluacion por lotes se recomienda RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: el adaptador es compatible con la libreria PEFT; para inferencia se puede cargar con transformers + peft, y para servicio en produccion con vLLM o TGI una vez fusionado el adaptador con el modelo base. No se documenta soporte de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-highj-v2 | 0,8B (base) + LoRA | No disponible | Decision en simulador de negocio y FDS | Apache 2.0 | Hugging Face |
| connectailab-rl-highj-v1 | 0,8B (base) + LoRA | No disponible | Version anterior, mismo simulador | Apache 2.0 | Hugging Face |
| connectailab-rl-highj-v2-teacher | No disponible | No disponible | Politica profesora PPO (11,76M KRW/mes) | No disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B | 0,8B | No disponible | Modelo de lenguaje generalista | No disponible | Hugging Face |

No se dispone de comparaciones con modelos de decision de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo entrenado en un simulador: el propio autor advierte que no esta pensado para aplicarse directamente en entornos de negocio reales.
- La validacion FDS se realizo sobre un unico conjunto de 713 transacciones, por lo que la cifra del 70,6 % no debe generalizarse sin una evaluacion externa adicional.
- El modelo solo maneja coreano e ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- La precision en test (75,1 %) es inferior a la del modelo SFT (78,5 %), lo que indica que el ajuste DPO prioriza recompensa a largo plazo sobre exactitud puntual y puede degradar el rendimiento en tareas de clasificacion simple.
- Riesgo de alucinacion no documentado; al ser un modelo de seleccion entre opciones, el riesgo se concentra en elegir opciones suboptimas cuando el estado de entrada se aleja de la distribucion de entrenamiento.
- Sesgos conocidos: no documentados; el entrenamiento se limita a la distribucion `general` de empresas del simulador, lo que puede sesgar las decisiones hacia patrones de ese entorno.
- Licencia Apache 2.0 permite uso comercial, pero el autor no garantiza idoneidad para produccion y recomienda tratarlo como modelo de investigacion.
- No se documentan requisitos de contexto, cuantizaciones soportadas ni latencias, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minjunglee27/connectailab-rl-highj-v2
- Politica profesora: https://huggingface.co/minjunglee27/connectailab-rl-highj-v2-teacher
- Version anterior: https://huggingface.co/minjunglee27/connectailab-rl-highj-v1
- Repositorio CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Notebook de Colab: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/rl_decision_model_qwen_colab.ipynb
- Canal de YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- AI CITY BUILDERS: https://www.aicitybuilders.com/robot
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
