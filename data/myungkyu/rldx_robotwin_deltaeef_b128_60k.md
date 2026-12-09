# Myungkyu/rldx_robotwin_deltaeef_b128_60k

## Resumen

rldx_robotwin_deltaeef_b128_60k es un modelo de vision-lenguaje-accion (VLA) para robótica, publicado por el usuario Myungkyu en Hugging Face. Se trata de un ajuste fino del modelo base RLWRLD/RLDX-1-PT sobre el conjunto de datos RoboTwin 2.0, y su propósito declarado es servir como baseline "vanilla" de referencia para la configuración de co-entrenamiento del leaderboard de RoboTwin 2.0. No es, por tanto, un modelo de propósito general, sino un punto de comparación reproducible para investigación en manipulación robótica.

El modelo recibe tres vistas de cámara (cabeza y muñecas izquierda y derecha), un estado articular de 14 dimensiones y una instrucción de tarea en lenguaje natural, y produce como salida objetivos articulares absolutos de 14 dimensiones. Internamente emplea la arquitectura RLDX-1-PT, con una longitud de vídeo de 4 y stride 2, y un horizonte de acción de 50 pasos.

Con unos 6.900 millones de parámetros y un repositorio de 13,8 GB en formato safetensors, es relevante ahora porque establece una referencia pública y verificable para quienes trabajan en políticas VLA sobre RoboTwin 2.0, un benchmark de manipulación bimanual con Aloha-AgileX. Su licencia no está declarada, lo que condiciona su uso fuera del ámbito de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RLDX-1-PT (modelo vision-lenguaje-acción; longitud de vídeo 4, stride 2, tres vistas de cámara, horizonte de acción 50) |
| Parámetros totales | 6.912.896.320 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | RLWRLD/RLDX-1-PT |
| Conjunto de datos de ajuste | TianxingChen/RoboTwin2.0 |
| Entradas | imágenes de cabeza y muñecas izquierda/derecha, estado articular de 14 dimensiones, instrucción de tarea |
| Salidas | objetivos articulares absolutos de 14 dimensiones |
| Tamaño del repositorio | 13,8 GB |

## Arquitectura y entrenamiento

El modelo parte de RLWRLD/RLDX-1-PT, un backbone VLA que procesa secuencias de vídeo (longitud 4, stride 2) junto con tres vistas de cámara y una instrucción textual, y genera acciones con un horizonte de 50 pasos. El ajuste fino se realizó sobre RoboTwin 2.0 en la configuración de co-entrenamiento del leaderboard (50 tareas, 50 episodios demo_clean por tarea, plataforma Aloha-AgileX, exportación oficial de LeRobot). El código utilizado corresponde al repositorio RLWRLD/RLDX en la revisión myungkyu/jitter-patch 21f674b4.

El entrenamiento empleó un optimizador con batch de 128 durante 60.000 pasos, y el checkpoint publicado es el final, sin estado del optimizador. Se aplicaron dos técnicas de regularización destacables: enmascaramiento de ruido en la dimensión de padding (action_noise_mask_dim=14) y dropout de estado con probabilidad 0,5. Las configuraciones referencian el backbone y el tokenizer del modelo base mediante su identificador de Hub, por lo que la reproducibilidad depende de la disponibilidad de RLWRLD/RLDX-1-PT. No se detalla en la información disponible la composición exacta del dataset, el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de acciones robóticas de manipulación bimanual: produce objetivos articulares absolutos de 14 dimensiones a partir de observaciones visuales y estado articular.
- Control visomotor guiado por lenguaje: interpreta instrucciones de tarea en lenguaje natural para seleccionar el comportamiento.
- Percepción multi-cámara: integra simultáneamente vistas de cabeza y de ambas muñecas.
- Planificación de horizonte medio: genera secuencias de acción de hasta 50 pasos por inferencia.
- Ejecución sobre la plataforma Aloha-AgileX en el entorno RoboTwin 2.0.
- Capacidad de co-entrenamiento multitarea: el ajuste cubre 50 tareas del benchmark.
- No se dispone de información sobre soporte de tool calling, razonamiento multi-paso genérico, capacidades multilingües ni modos especiales como thinking o audio.

## Casos de uso

- Baseline de referencia en investigación VLA: sirve para comparar nuevas políticas sobre RoboTwin 2.0 con un punto de partida público y reproducible, dado que su configuración de entrenamiento está documentada.
- Reproducción de experimentos del leaderboard: al especificar tareas, número de episodios y exportación de datos, permite replicar la configuración de co-entrenamiento y validar resultados de terceros.
- Evaluación de manipulación bimanual: adecuado para probar políticas sobre Aloha-AgileX en tareas que requieren coordinación de dos brazos y percepción de múltiples cámaras.
- Estudio de técnicas de regularización: el uso de enmascaramiento de ruido en la dimensión de padding y dropout de estado 0,5 lo convierte en un caso práctico para analizar su efecto en el entrenamiento de políticas VLA.
- Ajuste fino posterior sobre dominios propios: al estar construido sobre RLDX-1-PT y documentar el pipeline de datos, puede reutilizarse como inicialización para tareas de manipulación específicas.
- Docencia y divulgación en robótica: su naturaleza de baseline y su tamaño moderado (unos 6.900 millones de parámetros) facilitan explicar el flujo completo de un modelo VLA, desde la percepción multimodal hasta la acción.
- Validación de pipelines de exportación LeRobot: útil para verificar la integración entre el formato de datos de RoboTwin 2.0 y el cargador del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 6.900 millones de parámetros en safetensors ocupa aproximadamente 13,8 GB en precisión de 16 bits, a lo que hay que sumar el coste del codificador visual y de las tres vistas de cámara.
- GPU recomendadas: no disponible. Por tamaño, sería necesario al menos una GPU con 24 GB o más para cargar los pesos en 16 bits, aunque el requisito real depende de los componentes visuales no documentados.
- Cabe en GPU de consumo: previsiblemente en modelos con 24 GB o más (por ejemplo, RTX 3090 o RTX 4090) si se aplica cuantización, aunque no hay confirmación en la información disponible.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; el modelo está orientado a inferencia robótica mediante el código de RLWRLD/RLDX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rldx_robotwin_deltaeef_b128_60k | 6.912.896.320 | no disponible | VLA para RoboTwin 2.0 | no disponible | Hugging Face |
| RLWRLD/RLDX-1-PT | no disponible | no disponible | VLA base | no disponible | Hugging Face |
| Otros baselines de RoboTwin 2.0 | no disponible | no disponible | VLA para RoboTwin 2.0 | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican los términos de uso, lo que impide confirmar si se permite el uso comercial. Debe contactarse con el autor antes de cualquier despliegue productivo.
- Modelo de investigación: es un baseline de leaderboard, no un sistema listo para producción; su evaluación se limita al entorno RoboTwin 2.0 y la plataforma Aloha-AgileX.
- Dependencia del modelo base: las configuraciones referencian RLWRLD/RLDX-1-PT por identificador de Hub, de modo que la reproducibilidad depende de que ese repositorio siga disponible.
- Checkpoint sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde el punto final.
- Dominio restringido: entrenado sobre 50 tareas y 50 episodios demo_clean por tarea, por lo que la generalización a escenarios, objetos o morfologías distintas no está garantizada.
- Riesgo de sobreajuste a las condiciones del benchmark: el uso de datos demo_clean puede reducir la robustez frente a variaciones de iluminación, textura o posicionamiento.
- Idiomas y sesgos: no hay información disponible sobre el comportamiento multilingüe ni sobre sesgos en las instrucciones de tarea.
- Riesgo de alucinación en la generación de acciones: como todo modelo generativo de políticas, puede producir trayectorias no válidas ante observaciones fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Myungkyu/rldx_robotwin_deltaeef_b128_60k
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1-PT
- Dataset de ajuste: https://huggingface.co/datasets/TianxingChen/RoboTwin2.0
- Repositorio de código (referenciado en la model card): RLWRLD/RLDX, revisión myungkyu/jitter-patch 21f674b4
