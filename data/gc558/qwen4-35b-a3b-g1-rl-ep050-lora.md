# gc558/Qwen4-35B-A3B-G1-RL-ep050-LoRA

## Resumen

Qwen4-35B-A3B-G1-RL-ep050-LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario gc558 sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen 4. El adaptador se ha entrenado mediante aprendizaje por refuerzo en línea (esquema CISPO con score centering, TIS=2.0 y normalizacion 1/L de la media de trayectoria) sobre entornos de escritorio reales de OSWorld a resolucion 1920x1080. Su proposito concreto es actuar como agente GUI: interpretar pantallas y ejecutar acciones de raton y teclado para completar tareas de escritorio.

El punto de partida del entrenamiento es un checkpoint SFT de la epoca 0.50 del mismo modelo base. El adaptador tiene rango 16, alpha 32, se aplica sobre todas las capas lineales del bloque MoE (`all_linear_moe`) y ocupa aproximadamente 3.7 GB en el repositorio. Se han ejecutado 7 pasos de optimizador en linea repartidos en 2 olas, con 16 tareas y G=8 por paso, beta_KL=0.01, lr=1e-5 y adam_beta2=0.98.

La relevancia practica del adaptador radica en sus resultados sobre el benchmark oficial OSWorld-328: alcanza un 52.13% (171/328 tareas), lo que supone +3.96 puntos porcentuales frente al baseline SFT ep0.25 y +0.91 puntos frente al SFT ep0.50 del mismo motor. Ademas, mantiene un 69.11% en dominios OOD no entrenados, lo que indica ausencia de olvido fuera de dominio con solo 7 pasos de RL. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre el modelo base Qwen/Qwen4-35B-A3B, con adaptador LoRA PEFT |
| Parametros totales | 35B en el modelo base (no se especifica el numero exacto de parametros del adaptador) |
| Parametros activos | 3B en el modelo base (segun el sufijo A3B de Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos safetensors en precision de entrenamiento; no se listan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), libreria peft |
| Rango y alpha del LoRA | r=16, alpha=32, aplicado a `all_linear_moe` |
| Tamano del repositorio | 3.7 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Metodo de entrenamiento | RL en linea CISPO + Score Centering + TIS=2.0 + normalizacion 1/L |
| Hiperparametros | lr=1e-5, beta_KL=0.01, adam_beta2=0.98, 7 pasos, 2 olas, 16 tareas x G=8 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. El LoRA se ha configurado con rango 16 y alpha 32 sobre todas las capas lineales de los bloques MoE (`all_linear_moe`), lo que permite ajustar el modelo para la tarea de agente GUI sin modificar los pesos base.

El entrenamiento combina un checkpoint SFT de la epoca 0.50 (`W0`, mismo motor) con 7 pasos de optimizador en linea repartidos en dos olas, cada ola con 16 tareas y G=8 rollouts por tarea. La perdida de RL usa CISPO con score centering, una temperatura de importancia muestral TIS=2.0 y normalizacion 1/L de la media de trayectoria. El coeficiente de KL respecto a la politica de referencia es beta_KL=0.01, con learning rate 1e-5 y adam_beta2=0.98. Las interacciones se recogen sobre entornos de escritorio OSWorld reales a 1920x1080, de modo que el adaptador aprende directamente sobre trazas de acciones GUI.

## Capacidades

- Generacion de acciones de agente GUI sobre entornos de escritorio tipo OSWorld: clics, escritura, navegacion y manejo de ventanas a 1920x1080.
- Razonamiento multi-paso orientado a tareas de escritorio, con trayectorias de accion encadenadas (se infiere del pipeline reinforcement-learning y del entrenamiento por rollouts G=8).
- Capacidad de parseo estructurado de la salida, con un 100% de parse valid reportado en los tres checkpoints evaluados.
- Generalizacion fuera de dominio: 69.11% en 123 tareas OOD repartidas en seis dominios no entrenados (chrome, gimp, os, vlc, vs_code y otros).
- Capacidad heredada del modelo base Qwen4-35B-A3B (generacion de texto, codigo, etc.), aunque la model card no detalla estas capacidades para el adaptador.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Automatizacion de tareas de escritorio en entornos virtualizados: el adaptador puede pilotar sesiones OSWorld a 1920x1080 para completar flujos de trabajo como abrir aplicaciones, editar archivos o configurar ajustes del sistema, con un 52.13% de exito en OSWorld-328.
- Agentes GUI para pruebas de regresion de aplicaciones de escritorio: se puede integrar el adaptador en pipelines que ejecutan tareas de usuario sinteticas y comparan el estado final de la GUI, usando el 100% de parse valid como garantia de que las acciones se interpretan sin errores de formato.
- Asistentes de escritorio para tareas administrativas repetitivas: el modelo puede encadenar acciones sobre Chrome, GIMP o VS Code (dominios donde el checkpoint reporta 51.2%, 87.5% y 66.7% respectivamente en el conjunto OOD), siendo util en automatizacion de procesos internos.
- Investigacion en aprendizaje por refuerzo para agentes: el adaptador y su configuracion (CISPO, score centering, TIS=2.0) sirven como referencia reproducible para estudiar el efecto de pocos pasos de RL en linea sobre un modelo MoE, con codigo disponible en el repositorio G1.
- Evaluacion comparativa de adaptadores LoRA sobre Qwen4-35B-A3B: al ser un adaptador PEFT de 3.7 GB, se puede cargar junto al modelo base para comparar con otros checkpoints (ep0.25, ep0.50) en la misma harness de evaluacion.
- Despliegue de agentes de bajo coste computacional: al activar solo 3B parametros por token del modelo base MoE, el sistema completo puede ejecutarse en una GPU de gama alta de consumo si se cuantiza el modelo base (no se proporcionan datos de latencia ni VRAM en la model card).
- Base para fine-tuning adicional en dominios GUI especificos: el adaptador ofrece un punto de partida ya entrenado en OSWorld que puede seguir ajustandose con LoRA adicional sobre tareas propias.

## Benchmarks y rendimiento

Resultados oficiales de OSWorld-328 con T=0.0, top_p=1.0, G=1, seed=42 y 328/328 tareas validas:

| Checkpoint | Etapa | OSWorld-328 oficial | In-Domain (n=205) | OOD Held-Out (n=123) | Sealed test100 | Parse valid |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-G1-SFT-ep025-LoRA | SFT pre-RL (ep0.25) | 48.17% (158/328) | 37.56% | 65.85% | 54.00% | 100.00% |
| ep0.50 SFT (W0, mismo motor) | SFT pre-RL (ep0.50) | 51.22% (168/328) | 42.44% | 65.85% | 53.00% | 100.00% |
| Qwen4-35B-A3B-G1-RL-ep050-LoRA | RL MoE (7 pasos) | 52.13% (171/328) | 41.95% | 69.11% | 54.00% | 100.00% |

Desglose OOD por dominio del adaptador RL: chrome 51.2%, gimp 87.5%, os 89.5%, vlc 66.7%, vs_code 66.7%. Frente a un RL profundo de 9 olas, el adaptador mejora el rendimiento OOD en +8.13 pp (McNemar p = 0.0414).

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base Qwen4-35B-A3B: no disponible en la model card. Como referencia, un MoE de 35B totales y 3B activos en bf16 requiere aproximadamente 70 GB de VRAM solo para los pesos, por lo que el modelo base completo no cabe en una GPU de consumo sin cuantizacion.
- El adaptador LoRA ocupa 3.7 GB en disco adicionales sobre el modelo base.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del modelo base, serian necesarias GPU de clase A100 80 GB, H100 80 GB o multi-GPU para precision completa; opciones en BF16/FP8 en GPUs de centro de datos.
- Cabe en GPU de consumo (RTX 4090 24 GB, etc.) solo si se cuantiza el modelo base a 4 bits (GGUF o AWQ), escenario no documentado por el autor.
- Opciones de despliegue: libreria peft (carga del adaptador sobre el modelo base); vLLM, llama.cpp, Ollama o TGI no estan documentadas para este adaptador, aunque vLLM soporta LoRA sobre modelos compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OSWorld-328 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-G1-RL-ep050-LoRA | 35B (3B activos) + LoRA r=16 | no disponible | 52.13% | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen4-35B-A3B-G1-SFT-ep050-LoRA | 35B (3B activos) + LoRA | no disponible | 51.22% | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen4-35B-A3B-G1-SFT-ep025-LoRA | 35B (3B activos) + LoRA | no disponible | 48.17% | Apache 2.0 | Hugging Face (adaptador PEFT) |
| RL profundo de 9 olas (referencia en la model card) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados de modelos externos comparables (otros agentes GUI de la misma categoria) para establecer una comparativa mas amplia.

## Limitaciones y advertencias

- Es un adaptador LoRA sobre Qwen/Qwen4-35B-A3B: no puede usarse de forma aislada, requiere cargar el modelo base (35B totales, 3B activos).
- Los resultados de OSWorld-328 se han obtenido con T=0.0, top_p=1.0, G=1 y seed=42; la varianza entre semillas o temperaturas no esta documentada.
- Con un 52.13% de exito en OSWorld-328, cerca del 48% de las tareas evaluadas fallan; no es adecuado para automatizaciones de escritorio criticas sin supervision humana.
- Las capacidades multilingues y la longitud de contexto no estan documentadas en la model card.
- Riesgo de alucinacion de acciones o de estado de pantalla: el entrenamiento es sobre GUI real, pero no hay evaluacion especifica de robustez ante errores de percepcion.
- Sesgos: no se documentan sesgos conocidos del adaptador ni del modelo base en la informacion disponible.
- Licencia Apache 2.0 en el adaptador; conviene verificar la licencia del modelo base de forma independiente para uso comercial.
- Entrenado con 7 pasos de RL en linea sobre 16 tareas por ola; el autor reporta no olvido OOD, pero el numero de tareas es muy reducido, por lo que la generalizacion a dominios completamente nuevos debe validarse experimentalmente.
- Los datos de OOD cubren seis dominios (chrome, gimp, os, vlc, vs_code y otro no detallado); no hay garantias fuera de esos dominios.

## Enlaces

- Hugging Face: https://huggingface.co/gc558/Qwen4-35B-A3B-G1-RL-ep050-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de codigo y informe Stage 11: https://github.com/gcgarychen25/G1
