# fansic04/craftax-cl-at-qwen-policies

## Resumen

`fansic04/craftax-cl-at-qwen-policies` es un conjunto de checkpoints de politicas de aprendizaje por refuerzo entrenadas para el entorno Craftax, un benchmark de agentes basado en el juego Crafter. El autor, fansic04, entrena tres arquitecturas pequenas desde cero (GPT-2, H-Net y un modelo hibrido) sobre 26.321 ejemplos de demostraciones generadas con Qwen3-8B, donde el profesor recibio una sugerencia de planificador basada en observaciones que los estudiantes no ven.

El objetivo es estudiar tokenizacion adaptativa y aprendizaje por imitacion seguido de ajuste con PPO en un dominio de control con observaciones estructuradas (mapa, objetivo, inventario y estado). El repositorio ocupa 0,2 GB y contiene pesos en formato PyTorch personalizado, no un modelo de lenguaje generalista.

Su relevancia es acotada: se trata de un artefacto de investigacion reproducible para comparar arquitecturas de politica bajo un mismo presupuesto de entrenamiento (8 epocas de preentrenamiento y 24.576 pasos de entorno por ejecucion de PPO), no de un modelo desplegable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (BPE de 2.048 tokens), H-Net (modelo por bytes con celdas de mapa separadas) y modelo hibrido; politicas de RL |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada estructurada: mapa, objetivo, inventario y estado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch personalizados (.pt) |

## Arquitectura y entrenamiento

Se comparan tres familias de politica: GPT-2 con vocabulario BPE de 2.048 tokens, un modelo H-Net que procesa bytes y mantiene separadas las celdas del mapa aprendiendo fronteras fuera del mapa, y una variante hibrida. El preentrenamiento se realiza por imitacion sobre 26.321 ejemplos del split de entrenamiento del dataset `fansic04/craftax-cl-at`. GPT-2 se entrena durante 8 epocas; H-Net y el hibrido durante dos etapas de 8 epocas cada una.

Posteriormente se aplica PPO con 24.576 pasos de entorno por ejecucion. Las dos ejecuciones hibridas parten de la misma politica preentrenada; la tercera variante de PPO anade una perdida de frontera con coeficiente 0,03 y ratio objetivo 4. La ejecucion independiente de PPO sobre H-Net se incluye como comparacion adicional. El profesor Qwen3-8B recibio una sugerencia de planificador durante la recoleccion de datos, mientras que los estudiantes solo observan mapa, objetivo, inventario y estado.

## Capacidades

- Generacion de acciones de politica en el entorno Craftax a partir de observaciones estructuradas.
- Aprendizaje por imitacion de demostraciones generadas por Qwen3-8B.
- Ajuste fino con PPO sobre el entorno.
- Tokenizacion adaptativa en las variantes H-Net e hibrida (fronteras aprendidas fuera del mapa).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica como capacidad general; el modelo actua como politica de un solo entorno.
- Capacidades multilingues: no; solo ingles en los metadatos.
- Modo de pensamiento, vision o audio: no disponible.

## Casos de uso

- Investigacion en aprendizaje por imitacion desde profesores LLM: usar los checkpoints como linea base para medir cuanto de la capacidad del profesor Qwen3-8B se transfiere a politicas pequenas entrenadas sin la sugerencia del planificador.
- Estudio de tokenizacion adaptativa: comparar GPT-2 con BPE de 2.048 tokens frente a H-Net por bytes y el modelo hibrido en la misma tarea, aislando el efecto de la representacion de las celdas del mapa.
- Evaluacion de ajuste con PPO: reproducir las ejecuciones de 24.576 pasos de entorno y medir el cambio en objetivos cumplidos (por ejemplo, de 25/30 en `gpt2-pre.pt` a 22/30 en `gpt2-ppo.pt`).
- Analisis de perdidas auxiliares: emplear la variante `hybrid-ppo-ratio.pt` (perdida de frontera con coeficiente 0,03 y ratio objetivo 4) para estudiar el efecto de regularizar fronteras en el rendimiento (66/100 frente a 73/100 de `hybrid-ppo.pt`).
- Reproducibilidad de experimentos: ejecutar `scripts/artifacts.py qwen-weights` y `scripts/evaluate.py heldout_post5_hnet --saved` con el codigo del proyecto para validar los resultados publicados.
- Comparacion entre series: contrastar esta serie (demostraciones Qwen) con la serie GPT-OSS del mismo autor, que usa demostraciones distintas y un presupuesto de PPO mayor, siempre comparando dentro de cada serie.

## Benchmarks y rendimiento

Resultados publicados en la model card (objetivos cumplidos):

| Checkpoint | Politica | Objetivos / 30 | Objetivos / 100 |
|---|---|---:|---:|
| gpt2-pre.pt | GPT-2 | 25 | 74 |
| gpt2-ppo.pt | GPT-2 + PPO | 22 | 75 |
| hnet-pre.pt | H-Net | 23 | 78 |
| hnet-ppo.pt | H-Net + PPO | 22 | 76 |
| hybrid-pre.pt | Hibrido | 20 | 69 |
| hybrid-ppo.pt | Hibrido + PPO | 22 | 73 |
| hybrid-ppo-ratio.pt | Hibrido + PPO + ratio | 22 | 66 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 0,2 GB, por lo que los checkpoints individuales son pequenos y caben con holgura en GPU consumer.
- GPU recomendadas: no disponible; al tratarse de politicas pequenas, cualquier GPU con soporte PyTorch es suficiente.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna; no se especifican modelos concretos.
- Opciones de despliegue: carga directa con PyTorch mediante el codigo del proyecto (`scripts/artifacts.py`, `scripts/evaluate.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| craftax-cl-at-qwen-policies (esta ficha) | no disponible | no disponible | 20-25/30 y 66-78/100 objetivos | no disponible | Hugging Face, checkpoints PyTorch |
| craftax-cl-at-policies (serie GPT-OSS del mismo autor) | no disponible | no disponible | no disponible en la informacion | no disponible | Hugging Face |
| Politicas base de Craftax / Crafter | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con otras politicas de Craftax no esta disponible en la informacion proporcionada. El autor advierte que las series Qwen y GPT-OSS usan demostraciones distintas y presupuestos de PPO diferentes, por lo que solo deben compararse politicas dentro de la misma serie.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica en el sentido habitual; el modelo produce acciones, no texto libre. El riesgo relevante es de politicas suboptimas o fragiles fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: solo ingles en los metadatos; las observaciones son estructuradas y no hay ventana de contexto textual documentada.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede asumir uso comercial permitido.
- Caveats para produccion: son checkpoints PyTorch personalizados que requieren el codigo del proyecto para cargarse; el autor recomienda cargar solo ficheros de confianza. El profesor Qwen3-8B recibio una sugerencia de planificador que los estudiantes no ven, lo que limita la comparabilidad con otros entrenamientos. Los resultados de PPO no mejoran de forma consistente al preentrenamiento en objetivos/30 (por ejemplo, GPT-2 baja de 25 a 22). El informe completo esta en ruso, lo que puede dificultar la revision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fansic04/craftax-cl-at-qwen-policies
- Dataset: https://huggingface.co/datasets/fansic04/craftax-cl-at
- Serie GPT-OSS: https://huggingface.co/fansic04/craftax-cl-at-policies
- Codigo del proyecto: https://github.com/AnastasiayA26/CL-AT-Craftax
- Instrucciones de artefactos: https://github.com/AnastasiayA26/CL-AT-Craftax/blob/main/ARTIFACTS.md#qwen
- Informe completo (en ruso): https://github.com/AnastasiayA26/CL-AT-Craftax/blob/main/REPORT.md
