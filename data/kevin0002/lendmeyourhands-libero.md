# kevin0002/LendMeYourHands-libero

## Resumen

Lend Me Your Hands — LIBERO es un world-action model (WAM) para robótica de manipulación, desarrollado por Kaiwen Song y colaboradores (Universidad de Ciencia y Tecnología de China y afiliados, segun la cita del paper) y publicado por el usuario kevin0002 en Hugging Face. El modelo parte de un preentrenamiento solo con datos egocéntricos (`LendMeYourHands-pretrain`, 90.000 pasos) y se somete a un post-entrenamiento especifico sobre el benchmark LIBERO (21.700 pasos), lo que lo convierte en un policy/world model especializado en tareas de manipulación robótica dentro de ese entorno.

La relevancia del trabajo radica en su hipótesis central: demostrar que un world-action model puede preentrenarse exclusivamente con video egocéntrico humano (anotaciones de OpenAoE y Gen-HumanEgo) y transferirse despues a manipulación robótica real mediante fine-tuning. El repositorio ocupa 12,4 GB e incluye los pesos (`libero_plus_ego90k_step21700.pt`) y las estadísticas de normalización de estados y acciones (`norm_stats.json`).

No se dispone de datos sobre arquitectura interna, número de parámetros, longitud de contexto ni idiomas en la información proporcionada; la model card se limita a describir el pipeline de post-entrenamiento y los artefactos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (WAM); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades linguisticas declaradas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), cargable mediante `wam.training.checkpoint.load_wam_checkpoint` |
| Tamano del repositorio | 12,4 GB |
| Modelo base | `kevin0002/LendMeYourHands-pretrain` |
| Pipeline | robotics |
| Pasos de post-entrenamiento | 21.700 (config `configs/posttrain/libero.yaml`) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia de world-action models (WAM), una categoria que combina la prediccion del estado futuro del entorno con la generacion de acciones de control. La model card no detalla la arquitectura concreta (transformer, difusion, hibrida, etc.), por lo que este dato queda como no disponible.

El entrenamiento se estructura en dos fases. La primera es un preentrenamiento de 90.000 pasos exclusivamente con datos egocéntricos humanos, procesados a partir de OpenAoE y Gen-HumanEgo (publicados en el dataset `LendMeYourHands-data`). La segunda fase es un post-entrenamiento de 21.700 pasos sobre LIBERO, configurado en `configs/posttrain/libero.yaml`, que adapta el modelo preentrenado a tareas de manipulación robótica en ese benchmark. El checkpoint resultante se denomina `libero_plus_ego90k_step21700.pt`, lo que sugiere que se seleccionó el paso 21.700 del post-entrenamiento sobre el backbone preentrenado a 90.000 pasos. No se especifica si hubo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Control robótico de manipulación en el entorno LIBERO: generacion de acciones a partir de observaciones y estados del robot.
- Prediccion de estados futuros del entorno (componente world model), util para planificacion y evaluacion de politicas.
- Evaluacion declarada en LIBERO, LIBERO-Plus y LIBERO-PRO, lo que indica capacidad de generalizacion a variantes del benchmark con perturbaciones.
- Transferencia desde preentrenamiento egocéntrico humano a manipulación robótica, gracias al post-entrenamiento especifico.
- No se declaran capacidades de generacion de texto, codigo, vision general, tool calling, agentes conversacionales ni multilingüismo.

## Casos de uso

- Evaluacion de politicas de manipulación en LIBERO: el modelo sirve como referencia para comparar metodos de world-action modeling en tareas estandarizadas de manipulacion de objetos, dado que se publica con pesos y estadisticas de normalizacion listos para cargar.
- Investigacion en preentrenamiento egocéntrico: permite reproducir y extender el resultado principal del paper (preentrenar solo con video egocéntrico humano y transferir a robot) usando el checkpoint `LendMeYourHands-pretrain` como punto de partida.
- Estudio de generalizacion con LIBERO-Plus y LIBERO-PRO: el modelo esta evaluado en variantes con perturbaciones, por lo que es util para medir robustez frente a cambios de iluminacion, texturas o posiciones de objetos.
- Base para fine-tuning en nuevos entornos robóticos: al estar bajo licencia MIT y con codigo publico en GitHub, un equipo puede partir de este checkpoint y adaptarlo a un benchmark o robot propio, siguiendo la misma receta de post-entrenamiento.
- Analisis de normalizacion de acciones: `norm_stats.json` documenta las estadisticas de estados y acciones de LIBERO, un recurso util para integrar el modelo en pipelines de control existentes.
- Comparacion de estrategias de preentrenamiento: al existir tambien una variante post-entrenada en RoboTwin 2.0 (`LendMeYourHands-robotwin`), el modelo permite comparar el efecto del dominio de post-entrenamiento sobre el mismo backbone preentrenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluacion en LIBERO, LIBERO-Plus y LIBERO-PRO, pero no incluye cifras de exito ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 12,4 GB, lo que da una cota inferior aproximada del espacio en disco necesario; la VRAM depende de la arquitectura interna, no declarada.
- GPU recomendadas: no disponibles. No se especifica si el modelo requiere GPU de datacenter (A100, H100) o puede ejecutarse en consumer (RTX 4090, etc.).
- Encaje en GPU consumer: no disponible.
- Opciones de despliegue: carga mediante `wam.training.checkpoint.load_wam_checkpoint` del repositorio de codigo `github.com/kevin2000A/LendMeYourHands`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de robótica de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card solo referencia las otras variantes de la misma familia: `LendMeYourHands-pretrain` (preentrenamiento egocéntrico, 90k pasos) y `LendMeYourHands-robotwin` (post-entrenado en RoboTwin 2.0). No se incluyen parametros, contexto, rendimiento ni licencia de esos modelos en la informacion disponible, salvo la licencia MIT declarada para este repositorio.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada. Al preentrenarse con video egocéntrico humano, es plausible que herede sesgos de los datasets OpenAoE y Gen-HumanEgo, pero no se documenta.
- Riesgo de alucinacion: no aplica en el sentido conversacional, pero un world model puede generar predicciones de estado irreales; no se reportan tasas de error.
- Limitaciones de contexto o idioma: no disponibles. El modelo no declara capacidades linguisticas.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial y modificacion, siempre que se conserve el aviso de copyright.
- Caveats para produccion: el modelo esta especializado en LIBERO y evaluado en variantes de ese benchmark; no hay evidencia declarada de rendimiento en robots reales ni en entornos fuera de LIBERO. La carga requiere el codigo del repositorio GitHub y el formato `.pt` propio, no formatos estandar como safetensors o GGUF. No se proporcionan instrucciones de cuantizacion ni requisitos de hardware, lo que complica la planificacion de despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion nula o muy reciente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevin0002/LendMeYourHands-libero
- Modelo base (preentrenamiento): https://huggingface.co/kevin0002/LendMeYourHands-pretrain
- Variante RoboTwin 2.0: https://huggingface.co/kevin0002/LendMeYourHands-robotwin
- Dataset: https://huggingface.co/datasets/kevin0002/LendMeYourHands-data
- Paper (arXiv): https://arxiv.org/abs/2612.15069
- Codigo: https://github.com/kevin2000A/LendMeYourHands
- Pagina del proyecto: https://kevin2000a.github.io/lend_me_your_hands/
