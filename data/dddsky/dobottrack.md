# dddsky/dobottrack

## Resumen

DobotTrack es un modelo vision-language-action (VLA) orientado al seguimiento de personas en entornos encarnados (embodied person tracking). Desarrollado por el equipo Dobot (autores Shengjun Deng, Yinghan Zhang, Chengrui Wei y colaboradores), parte del modelo base InternVL3-1B y le añade un cabezal de segmentación SAM2 y un compresor de historial condicionado al objetivo denominado Q-identity. Su función es recibir una descripción en lenguaje natural de la persona a seguir junto con una ventana temporal de observaciones RGB y predecir los futuros waypoints egocéntricos para el seguimiento.

La relevancia del modelo reside en su enfoque de "target grounding": combina supervisión de máscara y de bounding box con un mecanismo que selecciona los tokens históricos del objetivo a partir de las predicciones cacheadas de su caja, manteniendo los rasgos visuales densos solo en el fotograma actual. Esto reduce drásticamente el coste computacional del historial (de 256 a 16 tokens por fotograma histórico en la variante inglesa) sin perder la identidad del objetivo.

Se distribuyen dos checkpoints: uno en inglés (entrada RGB de 448×448, siete fotogramas históricos más el actual) y otro en chino (364×364, once fotogramas históricos más el actual). Ambos producen ocho waypoints futuros `(x, y, yaw)` en el marco egocéntrico actual. El modelo se publica como checkpoint PyTorch de inferencia de aproximadamente 1,05 GB, y requiere descargar por separado el base InternVL3-1B-hf y el checkpoint SAM2.1 Base+.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action sobre InternVL3-1B con compresor Q-identity y cabezal de máscara SAM2 |
| Parametros totales | no disponible (base InternVL3-1B; checkpoint de inferencia ~1,05 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de observación: 7 fotogramas históricos + actual en inglés; 11 + actual en chino) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés y chino (checkpoints separados) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.ckpt`, state dict de inferencia) + `config.yaml` |

## Arquitectura y entrenamiento

DobotTrack se construye sobre InternVL3-1B, un modelo vision-language transformer, al que se incorporan dos componentes adicionales: un compresor de historial condicionado al objetivo llamado Q-identity y un cabezal de segmentación basado en SAM2. El módulo Q-identity consta de 3 bloques con 512 canales ocultos y 8 cabezas de atención. La entrada visual se procesa a 448×448 en la variante inglesa y a 364×364 en la china. El historial se comprime de 256 a 16 tokens por fotograma histórico (inglés) o de 169 a 9 tokens (chino), con un stride histórico de 2, mientras que el fotograma actual conserva sus 256 (o 169) tokens visuales densos.

El orden de las task queries es máscara, caja y ocho queries de acción, lo que fuerza al modelo a localizar primero al objetivo (máscara y caja) antes de predecir la trayectoria. Las predicciones cacheadas de la caja del objetivo guían la selección de tokens históricos, de modo que el modelo mantiene la identidad del sujeto a lo largo de la ventana temporal. La salida son ocho waypoints futuros `(x, y, yaw)` en el marco egocéntrico actual. El entrenamiento combina supervisión de máscara y de bounding box sobre datos reales y simulados de seguimiento de personas; no se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Seguimiento de personas guiado por descripción en lenguaje natural: identifica y sigue a un objetivo descrito textualmente dentro de una secuencia de vídeo.
- Predicción de trayectorias egocéntricas: genera ocho waypoints futuros con posición y orientación `(x, y, yaw)`.
- Grounding visual: localización del objetivo mediante máscara (cabezal SAM2) y bounding box.
- Compresión de historial condicionada al objetivo: mantiene la identidad del sujeto a lo largo de la ventana temporal con un coste reducido de tokens.
- Procesamiento de ventanas temporales de vídeo RGB (7 u 11 fotogramas históricos más el actual según la variante).
- Soporte bilingüe mediante checkpoints separados en inglés y chino.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni otras capacidades de texto general.

## Casos de uso

- Robots de seguimiento de personas en interiores: el modelo recibe una descripción del objetivo ("la persona con chaqueta roja") y una secuencia RGB, y genera waypoints para que la base móvil mantenga la distancia de seguimiento. Su grounding por máscara y caja ayuda a no perder al objetivo entre otras personas.
- Asistencia a personas mayores o dependientes: un robot de acompañamiento puede seguir a un usuario concreto identificado por descripción, usando el historial comprimido para mantener la identidad aunque el sujeto se cruce con otras personas.
- Robots de servicio en retail y hostelería: seguimiento de un cliente concreto para guiarlo o atenderlo, aprovechando la ventana temporal de siete u once fotogramas para robustecer la identificación ante oclusiones puntuales.
- Investigación en navegación social: el modelo sirve como política de seguimiento evaluable en entornos simulados (el repositorio incluye un flujo de evaluación en Habitat), lo que facilita comparar variantes de compresión de historial y grounding.
- Despliegue en robots con cómputo limitado: al comprimir el historial a 16 (o 9) tokens por fotograma, la carga de atención sobre el historial se reduce, lo que hace viable la inferencia en plataformas embebidas con GPU modesta, siempre que se prepare por separado el base InternVL3-1B y SAM2.1.
- Entornos industriales o logísticos: seguimiento de un operario designado por descripción para que un AGV o brazo móvil mantenga una posición relativa segura, con la orientación `yaw` de los waypoints como señal de control.
- Adaptación a mercados de habla china: el checkpoint `zh/` permite instrucciones en chino con una ventana histórica más larga (once fotogramas), útil en despliegues donde los operarios interactúan en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El checkpoint de inferencia ocupa ~1,05 GB, pero requiere cargar además InternVL3-1B-hf y SAM2.1 Base+, por lo que el consumo real de VRAM es considerablemente mayor que el del solo checkpoint.
- GPU recomendadas: no disponible. Por el tamaño del base (1B) y del cabezal SAM2, es previsible que quepa en GPUs de consumo, pero no se confirma en la información proporcionada.
- Cabe en consumer GPU: no confirmado; no disponible.
- Opciones de despliegue: el repositorio de GitHub proporciona el código de inferencia y el flujo de evaluación en Habitat; se carga el `model.ckpt` con `config.yaml` y se apuntan las rutas de InternVL3-1B-hf y SAM2.1 en la configuración. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DobotTrack | base 1B + Q-identity + SAM2 | 7 u 11 fotogramas históricos + actual | Seguimiento de personas VLA | no disponible | Hugging Face (checkpoint PyTorch) |
| InternVL3-1B | 1B | no disponible | Vision-language general | no disponible en esta ficha | Hugging Face (OpenGVLab) |
| Alternativas VLA de seguimiento de personas | no disponible | no disponible | Seguimiento encarnado | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos competidores directos en seguimiento de personas con VLA, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- La licencia no está especificada en la información disponible; no debe asumirse uso comercial permitido sin consultar al autor.
- El checkpoint no incluye los pesos de InternVL3-1B-hf ni de SAM2.1 Base+; es necesario descargarlos y configurar sus rutas, lo que añade complejidad de despliegue.
- El modelo está especializado en seguimiento de personas; no es un modelo de propósito general y no se documentan capacidades de texto, código o matemáticas.
- Solo se distribuyen checkpoints en inglés y chino; no hay soporte documentado para el castellano ni otros idiomas.
- No se publican resultados de benchmarks, por lo que el rendimiento real frente a alternativas no puede verificarse con los datos disponibles.
- Riesgo de fallo del grounding ante descripciones ambiguas del objetivo o ante oclusiones prolongadas; la ventana histórica es limitada (7 u 11 fotogramas).
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad; conviene validar en el entorno de despliegue concreto antes de producción.
- La fecha de creación indicada (2026-11-09) y el identificador arXiv (2611.09041) deben tratarse con cautela; verificar la vigencia de los enlaces antes de citar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dddsky/dobottrack
- Checkpoint principal: https://huggingface.co/dddsky/dobottrack/blob/main/model.ckpt
- Configuración: https://huggingface.co/dddsky/dobottrack/blob/main/config.yaml
- Checkpoint chino: https://huggingface.co/dddsky/dobottrack/blob/main/zh/model.ckpt
- Configuración china: https://huggingface.co/dddsky/dobottrack/blob/main/zh/config.yaml
- Checksums: https://huggingface.co/dddsky/dobottrack/blob/main/SHA256SUMS
- Repositorio de código: https://github.com/Dobot-Team/dobot_track
- Página del proyecto: https://dobot-team.github.io/dobottrack-web/
- Paper en arXiv: https://arxiv.org/abs/2611.09041
- Modelo base InternVL3-1B-hf: https://huggingface.co/OpenGVLab/InternVL3-1B-hf
- Preparación del checkpoint SAM2: https://github.com/facebookresearch/sam2/blob/main/checkpoints/download_ckpts.sh
