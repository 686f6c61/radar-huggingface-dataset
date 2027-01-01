# maqia/NCM-R0.1-release

## Resumen

NCM R0.1 es una política de manipulación robótica desarrollada por maqia (Tomás Rodrigues y Pedro Rodrigues) y construida sobre Next-Concept Modeling (NCM), una técnica de Hazy Research y la Universidad de Stanford (Kumbong et al.). El modelo resuelve el problema de generar trayectorias de acción continuas para robots manipuladores decidiendo primero "dónde" (a nivel conceptual y grueso) y después "cómo" (a nivel fino), mediante la discretización de cada tramo de 10 acciones futuras en códigos discretos en cuatro niveles (1, 2, 5 y 10 códigos).

La política se compone de un codificador de imagen derivado de DINOv2-small afinado, una red auxiliar y el núcleo NCM, con 63.977.394 parámetros, más un tokenizador de acciones de 863.559 parámetros y un lector de texto de 32.100.096 parámetros. Su relevancia actual radica en que ocupa el primer puesto entre las 17 políticas entrenadas en el leaderboard oficial de LIBERO-MAX y el séptimo puesto entre 26 en LIBERO-Pro 2.0, siendo la mejor política con menos de mil millones de parámetros. Se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de manipulación robótica basada en Next-Concept Modeling (NCM): codificador de imagen DINOv2-small afinado, red auxiliar y núcleo NCM; tokenizador de acciones y lector de texto SigLIP |
| Parámetros totales | 63.977.394 (política: codificador de imagen, red auxiliar y núcleo NCM) + 863.559 (tokenizador de acciones) + 32.100.096 (lector de texto) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos y código); paper bajo CC BY 4.0 |
| Formato de pesos | PyTorch (.pt), features en .npz; verificación con SHA256SUMS |

## Arquitectura y entrenamiento

NCM R0.1 implementa Next-Concept Modeling, un enfoque de control robótico que descompone la predicción de acciones en una jerarquía de conceptos discretos de grueso a fino: cada tramo de 10 acciones futuras se codifica en cuatro niveles con 1, 2, 5 y 10 códigos respectivamente. La decisión de "dónde" se toma primero a nivel conceptual y después se resuelve el "cómo" con mayor granularidad, lo que estructura la generación de trayectorias. El sistema integra un codificador de imagen basado en DINOv2-small afinado, una red auxiliar, el núcleo NCM, un tokenizador de acciones cuyo decodificador convierte códigos en acciones y un lector de texto compacto con los ficheros de tokenizador de SigLIP.

El modelo se entrenó con demostraciones humanas de LIBERO y escenas adicionales generadas a partir de las tareas de LIBERO; no se empleó ningún caso de test de los benchmarks en el entrenamiento. El código y los datos de entrenamiento no se han publicado. No se dispone de información sobre número de tokens de entrenamiento, composición exacta del dataset ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de planes de acción para manipulación robótica: produce planes de acciones a partir de observaciones (imagen principal e imagen de muñeca) y estado del robot (posición del efector final en 3 dimensiones, orientación en eje-ángulo en 3 dimensiones y posiciones de las articulaciones del gripper en 2 dimensiones).
- Planificación jerárquica de grueso a fino mediante códigos discretos en cuatro niveles (1, 2, 5 y 10 códigos por tramo de 10 acciones).
- Condicionamiento por instrucciones en lenguaje natural mediante el lector de texto compacto y las características precomputadas de las 40 instrucciones de LIBERO.
- Ejecución de políticas de "plain acting" (PlainActing), con ejecución de 2 pasos por defecto según el ejemplo de uso.
- Integración en pipelines de robótica en PyTorch mediante el paquete `ncm_r01`.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Manipulación robótica en entornos tipo LIBERO: el modelo genera planes de acción a partir de imágenes y estado del robot para tareas como "put the black bowl on the plate", con un 96,2% en LIBERO (2.000 episodios).
- Investigación en aprendizaje por imitación y políticas jerárquicas: NCM permite estudiar la descomposición de decisiones de control en conceptos discretos de grueso a fino, útil para comparar frente a políticas de acción continua.
- Evaluación comparativa en benchmarks de robótica: sirve como referencia en LIBERO-MAX (68,9% en el conjunto de 8.000 pares tras el cambio) y LIBERO-Pro 2.0 (69,5% en test de diciembre de 2026) para políticas de menos de mil millones de parámetros.
- Prototipado de control de brazos robóticos con gripper: la interfaz de estado (posición 3D, orientación eje-ángulo 3D, dos articulaciones de gripper) encaja con brazos manipuladores de 6-7 grados de libertad con pinza.
- Experimentos de generalización ante cambios en la tarea: el rendimiento en LIBERO-MAX (83,0% sin cambio frente a 68,9% tras el cambio) permite analizar la robustez de la política a modificaciones del entorno.
- Base para entrenamiento o ajuste fino en nuevos conjuntos de tareas: al estar bajo Apache 2.0 y distribuirse en PyTorch, puede reutilizarse como punto de partida en proyectos de investigación con requisitos de licencia permisiva.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| LIBERO-MAX (8.000 pares) | 68,9% tras el cambio; 83,0% sin cambio | Plain acting; 1.º de 17 políticas entrenadas en el leaderboard oficial (dos agentes de programación LLM puntúan más alto) |
| LIBERO-Pro 2.0 test (diciembre de 2026) | 69,5% global | Plain acting + reglas en tiempo de ejecución no incluidas; 7.º de 26 en el leaderboard oficial; mejor política con menos de mil millones de parámetros |
| LIBERO (2.000 episodios) | 96,2% | Plain acting |
| LIBERO-Plus (10.030 episodios) | 89,9% | Redacción prevista (intended wording) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 0,4 GB, lo que sugiere que la política en precisión completa ocupa del orden de cientos de megabytes, pero no se publican cifras de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño (63,9 M de parámetros en la política y 32,1 M en el lector de texto) es plausible que quepa en GPU de consumo, pero no hay datos publicados.
- Opciones de despliegue: paquete Python `ncm_r01` sobre PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas detalladas con modelos concretos en la información disponible. El autor indica posiciones relativas en leaderboards: 1.º de 17 políticas entrenadas en LIBERO-MAX y 7.º de 26 en LIBERO-Pro 2.0, siendo la mejor política con menos de mil millones de parámetros. No se dispone de datos de parámetros, contexto ni licencia de las políticas comparadas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero el modelo puede generar planes de acción incorrectos ante escenas fuera de distribución; el deterioro observado en LIBERO-MAX (83,0% sin cambio frente a 68,9% tras el cambio) indica sensibilidad a modificaciones del entorno.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles; el condicionamiento textual se apoya en las 40 instrucciones de LIBERO y en el lector de texto compacto, por lo que el alcance lingüístico es limitado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y conservación de avisos (LICENSE y NOTICE); el paper se distribuye bajo CC BY 4.0.
- Caveats para producción: el código y los datos de entrenamiento no se han publicado; las imágenes deben ser uint8 (H, W, 3) rotadas 180 grados como en las demostraciones de LIBERO; los resultados de LIBERO-Pro 2.0 no incluyen las reglas en tiempo de ejecución; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/maqia/NCM-R0.1-release
- Paper (Zenodo, DOI): https://doi.org/10.5281/zenodo.25577921
- Código (GitHub): https://github.com/maqiaai-lab/NCM-R0.1
- Página del modelo: https://maqia.ai/research/ncm-r0-1/
- LIBERO-MAX: https://liberomax.github.io/
- LIBERO-Pro 2.0: https://racingemperor.github.io/LIBERO-Pro2.0/
