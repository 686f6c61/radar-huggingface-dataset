# ahmedberatt/triage-with-decision-model

## Resumen

`ahmedberatt/triage-with-decision-model` es un repositorio de pesos asociado al proyecto de código abierto [triage-with-decision-model](https://github.com/ahmedberatAI/triage-with-decision-model), orientado al análisis de vídeo de vigilancia y al triaje de eventos sobre hardware de borde (etiquetas `edge-ai`, `jetson`, `video-analytics`, `decision-model`). Lo publica el usuario de Hugging Face `ahmedberatt` con licencia Apache-2.0 y solo soporte declarado para inglés y turco.

Es importante entender que el repositorio no contiene un modelo único, sino tres artefactos de investigación muy distintos: una pequeña red de decisión en JSON (unos 700 parámetros por sitio, 33 entradas y 16 unidades ocultas con activación tanh), cinco checkpoints de predicción de fotogramas futuros basados en U-Net (estrategia de Liu et al., 2018) y un adaptador de tipo LoRA sobre el modelo GGUF `Lutr0/OpenChoice-v2-Compact-9B-GGUF`. Según la propia model card, el sistema final no requiere ninguno de estos pesos: utiliza el modelo base público en cuantización Q4_K_M (6,4 GB) junto con reglas y descripciones de sitio almacenadas en el repositorio.

Su relevancia es metodológica más que de producto: documenta una comparativa entre enfoques ligeros de decisión y un LLM de 9B para triaje de vídeo, con resultados medidos sobre tres conjuntos de datos públicos no vistos durante el entrenamiento. El repositorio ocupa 0,3 GB, no tiene descargas ni valoraciones en el momento de la consulta y se creó el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio compuesto: red de decision JSON (33 entradas, 16 unidades ocultas, tanh, ~700 parametros por sitio); U-Net de prediccion de fotograma futuro; adaptador LoRA sobre un LLM de 9B |
| Parametros totales | No disponible para el conjunto; ~700 parametros por sitio en `small_network/`; el modelo base asociado es de 9B |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo base recomendado se distribuye en GGUF Q4_K_M; no se declaran cuantizaciones propias para los pesos del repositorio |
| Idiomas soportados | Ingles (en) y turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON (red de decision), checkpoints de red neuronal para la U-Net (formato no especificado) y adaptador LoRA; el modelo base en GGUF |
| Tarea de pipeline | No disponible |
| Tamano del repositorio | 0,3 GB |
| Modelo base | `Lutr0/OpenChoice-v2-Compact-9B-GGUF` (relacion: adaptador) |

## Arquitectura y entrenamiento

El repositorio agrupa tres aproximaciones con propósitos distintos. En primer lugar, `small_network/` implementa una red de decisión de aproximadamente 700 parámetros por sitio, con 33 entradas, 16 unidades ocultas y activación tanh, serializada en JSON y entrenada exclusivamente con trayectorias simuladas; funciona como rival de referencia y obtiene el mejor F1 de evento medio (0,777) sobre los tres conjuntos de datos no tocados durante el entrenamiento. En segundo lugar, `frame_prediction/` contiene cinco checkpoints de una U-Net de predicción de fotograma futuro siguiendo el trabajo de Liu et al. (2018), repartidos entre ShanghaiTech, Avenue (dos particiones) y UCSD (dos particiones), con AUC de fotograma de 73,0 en ShanghaiTech y 87,2 en Avenue. En tercer lugar, `adapter_s4/` es un adaptador de tipo LoRA sobre el modelo de 9B, también entrenado con trayectorias simuladas.

El adaptador se presenta explícitamente como experimento: según la model card, no aportó mejora cuando la descripción del sitio se mantiene fija y no se utiliza en el sistema final. El sistema final emplea `OpenChoice v2 Compact 9B` en GGUF Q4_K_M (6,4 GB) sin entrenamiento adicional, combinado con reglas y descripciones de sitio en el repositorio (`kod/kurallar`, `kod/sozlesme`). No se especifican volúmenes de tokens, composición detallada de los datos de entrenamiento ni uso de RLHF o DPO.

En cuanto a atribución técnica, la model card indica que el adaptador deriva de OpenChoice v2 Compact 9B (Apache-2.0), Base Labs elephant-1 (MIT) y Qwen3.5-9B (Apache-2.0), y que las redes de predicción de fotograma se entrenaron con grabaciones sin eventos de ShanghaiTech Campus, CUHK Avenue y UCSD Pedestrian, cuyos conjuntos deben citarse al reutilizarse. También se declara el uso de Claude (Anthropic) en la elaboración del código, los experimentos y el texto.

## Capacidades

- Triaje de eventos sobre secuencias de vídeo de vigilancia mediante una red de decisión compacta entrenada con trayectorias simuladas.
- Predicción de fotograma futuro con U-Net para detectar anomalías o eventos mediante error de reconstrucción y AUC de fotograma.
- Selección del tipo de evento en escenarios similares a los vistos en entrenamiento; la model card advierte que la red pequeña solo conoce los tipos incluidos en su entrenamiento.
- Integración de un LLM de 9B del ecosistema Qwen (OpenChoice v2 Compact 9B) como componente de decisión en el repositorio del proyecto, distribuido en GGUF Q4_K_M.
- Soporte idiomático declarado en inglés y turco.
- No se declaran capacidades de tool calling, agentes, visión multimodal, audio ni modo de razonamiento explícito.
- Capacidad de comparación experimental: tres enfoques (red de decisión, U-Net de predicción de fotogramas y adaptador LoRA) evaluados sobre datos no vistos.

## Casos de uso

- Detección de anomalías en vídeo de vigilancia con hardware de borde: la red de decisión de ~700 parámetros por sitio permite evaluar eventos con un coste computacional mínimo en dispositivos Jetson, sin depender de un LLM para cada fotograma.
- Triaje asistido de alertas de cámara: la combinación de reglas y descripciones de sitio en `kod/kurallar` y `kod/sozlesme` con el modelo base de 9B permite clasificar eventos y filtrar falsos positivos antes de escalarlos a un operador humano.
- Investigación comparativa de métodos de decisión: el repositorio permite replicar la comparación entre una red compacta, una U-Net de predicción de fotograma y un adaptador LoRA sobre un LLM de 9B, con métricas reportadas (F1 de evento 0,777 y AUC de fotograma de 73,0 y 87,2).
- Predicción de fotogramas para detección temprana de anomalías: los cinco checkpoints entrenados en ShanghaiTech, Avenue y UCSD sirven como base para experimentos de detección por error de predicción en entornos académicos.
- Evaluación de adaptadores sobre modelos de 9B en dominio de decisión: `adapter_s4/` documenta un caso negativo relevante, útil para investigar cuándo el ajuste LoRA no aporta valor con una descripción de sitio fija.
- Prototipos de analítica de vídeo en inglés y turco: el soporte declarado de ambos idiomas encaja con despliegues en centros de control bilingües, siempre con supervisión humana.

## Benchmarks y rendimiento

Resultados declarados en la model card del repositorio:

| Metrica | Resultado | Modelo o artefacto | Conjunto de datos |
|---|---|---|---|
| F1 de evento (media en tres conjuntos) | 0,777 | `small_network/` (red de decision, ~700 parametros por sitio) | Tres conjuntos no vistos |
| AUC de fotograma | 73,0 | `frame_prediction/` (U-Net) | ShanghaiTech |
| AUC de fotograma | 87,2 | `frame_prediction/` (U-Net) | Avenue |
| AUC de fotograma | No disponible | `frame_prediction/` (U-Net) | UCSD |
| Contribucion del adaptador LoRA | Sin mejora con descripcion de sitio fija | `adapter_s4/` | Simulado |

No se han publicado en la informacion disponible resultados de benchmarks estandar de LLM (MMLU, HumanEval, GSM8K u otros similares) para el modelo base ni para el adaptador.

## Requisitos de hardware

- Modelo base recomendado: OpenChoice v2 Compact 9B en GGUF Q4_K_M con 6,4 GB de pesos; requiere aproximadamente 7-8 GB de VRAM o memoria unificada para inferencia, segun el margen de contexto y el backend.
- Red de decision `small_network/`: ~700 parámetros por sitio en JSON; se ejecuta en CPU e incluso en microcontroladores o GPUs integradas de Jetson sin carga apreciable.
- U-Net de predicción de fotogramas: requisitos no disponibles; por su naturaleza convolucional y resolución de entrada, el coste dominante será el de cómputo de GPU y no el de memoria de pesos.
- GPU recomendadas: no disponibles en la información proporcionada. Las etiquetas del repositorio apuntan a despliegue en dispositivos Jetson (borde).
- Opciones de despliegue del modelo base: cualquier runtime compatible con GGUF, como llama.cpp u Ollama; para el adaptador no se declara backend.
- Latencia y throughput: no disponibles.
- Adecuación a GPU de consumo: el modelo base en Q4_K_M (6,4 GB) cabe en GPU de consumo con 8 GB o más de VRAM; los demás artefactos no tienen requisitos publicados.

## Comparativa con modelos similares

| Modelo o artefacto | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Repositorio `triage-with-decision-model` (red de decision) | ~700 por sitio | No disponible | F1 de evento 0,777 | Apache-2.0 | Publicado en Hugging Face (0,3 GB) |
| Repositorio `triage-with-decision-model` (U-Net) | No disponible | No disponible | AUC 73,0 (ShanghaiTech), 87,2 (Avenue) | Apache-2.0 | Publicado en Hugging Face |
| Adaptador LoRA `adapter_s4` | No disponible (sobre base de 9B) | No disponible | Sin mejora frente a descripcion fija | Apache-2.0 | Publicado en Hugging Face |
| `Lutr0/OpenChoice-v2-Compact-9B-GGUF` (modelo base) | 9B | No disponible | No disponible | Apache-2.0 | Publicado en Hugging Face |
| Base Labs elephant-1 (citado como origen) | No disponible | No disponible | No disponible | MIT | Citado como base del adaptador |
| Qwen3.5-9B (citado como origen) | 9B | No disponible | No disponible | Apache-2.0 | Citado como base del adaptador |

No se dispone de datos suficientes para comparar con otros modelos de triaje de vídeo o de decisión de tamaño equivalente.

## Limitaciones y advertencias

- Ámbito restringido: las redes se han construido para investigación sobre cinco conjuntos públicos de vigilancia; no se han probado en otras cámaras ni en uso sin una persona en el bucle.
- La red de decisión pequeña solo conoce los tipos de evento incluidos en su entrenamiento; generalizará mal a categorías no vistas.
- El adaptador LoRA no se utiliza en el sistema final y no aportó mejora con una descripción de sitio fija; no debe asumirse que mejore resultados en producción.
- El sistema final depende de reglas y descripciones de sitio definidas manualmente en el repositorio, lo que implica mantenimiento humano por emplazamiento.
- El modelo base debe obtenerse por separado desde `Lutr0/OpenChoice-v2-Compact-9B-GGUF`; la página del repositorio no contiene por sí sola el sistema completo.
- Soporte declarado únicamente para inglés y turco; no hay cobertura documentada de otros idiomas.
- Al reutilizar los checkpoints de predicción de fotogramas deben citarse los conjuntos ShanghaiTech Campus, CUHK Avenue y UCSD Pedestrian.
- Riesgo de alucinación o de clasificación incorrecta en el componente LLM del sistema: no se documentan tasas de error ni evaluaciones de robustez.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: el repositorio declara Apache-2.0, sin cláusulas adicionales; el uso de las entradas de vídeo y de los conjuntos de datos citados queda sujeto a sus propias licencias y condiciones académicas.
- Estado del artefacto: nu
  publica desde el 29 de diciembre de 2026, con cero descargas y cero valoraciones, sin pipeline de inferencia definido en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmedberatt/triage-with-decision-model
- Repositorio del proyecto: https://github.com/ahmedberatAI/triage-with-decision-model
- Modelo base (OpenChoice v2 Compact 9B GGUF): https://huggingface.co/Lutr0/OpenChoice-v2-Compact-9B-GGUF
- Referencia citada para la U-Net de predicción de fotogramas: Liu et al., 2018 (sin enlace disponible en la información proporcionada)
- Conjuntos de datos citados: ShanghaiTech Campus, CUHK Avenue y UCSD Pedestrian (sin enlaces disponibles en la información proporcionada)
