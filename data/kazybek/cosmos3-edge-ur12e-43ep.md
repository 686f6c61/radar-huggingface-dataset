# Kazybek/cosmos3-edge-ur12e-43ep

## Resumen

Cosmos3-Edge UR12e 43ep es un adaptador LoRA de robótica construido sobre el modelo base `lerobot/Cosmos3-Edge`, un modelo de política visomotora orientado a control de robots manipuladores. Lo publica el usuario Kazybek en Hugging Face y está pensado para el robot UR12e (brazo Universal Robots), con datos de episodios domésticos etiquetados con incrementos articulares y estado absoluto del gripper. El repositorio incluye tanto los pesos del adaptador como los pesos base en el subdirectorio `base/`, lo que permite cargar el snapshot completo sin conexión.

El modelo se ha entrenado durante 800 pasos con un tamaño de lote de 2, lo que equivale a aproximadamente 0,15 épocas sobre 43 episodios y 10.392 fotogramas. La pérdida registrada al final del entrenamiento es de 2,198 total, con 0,058 en la componente de acción y 0,162 en la de vídeo. No se ha publicado ninguna evaluación en bucle cerrado: la única comprobación de inferencia se hizo con imágenes en blanco, por lo que no hay evidencia de rendimiento real en el robot.

Se trata, por tanto, de un artefacto de investigación preliminar y no de un modelo listo para producción. Su interés radica en documentar un flujo de ajuste fino con LeRobot sobre Cosmos3-Edge y en servir como punto de partida reproducible para quien quiera adaptar el modelo base a un brazo UR12e con su propio dataset. La licencia del adaptador es OpenMDW 1.1, y los pesos originales de Cosmos3-Edge mantienen esa misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Cosmos3-Edge (modelo visomotor de robótica, arquitectura exacta no disponible) |
| Parametros totales | no disponible (tamaño del repo: 9,2 GB, pesos base incluidos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (modelo orientado a acciones robóticas, no a texto) |
| Licencia | OpenMDW 1.1 (openmdw1.1-license) |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante LoRA sobre el modelo base `lerobot/Cosmos3-Edge`, un modelo de política para robótica integrado en el ecosistema LeRobot. No se dispone de detalles sobre la arquitectura interna del modelo base (tipo de transformer, mecanismo de atención, codificador visual o esquema de difusión de acciones), por lo que este apartado queda limitado a lo declarado en la model card.

El entrenamiento se realizó sobre 43 episodios de inicio doméstico con 10.392 fotogramas, procedentes del dataset `w3joe/reality-check-dataset` en el commit `39a058fa0a71ab0ae60dbdc14a83bab9e4964551`. Las etiquetas consisten en seis incrementos articulares más el valor absoluto del gripper; los incrementos superiores a 0,05 rad se excluyeron del dataset en lugar de recortarse. Se ejecutaron 800 pasos con tamaño de lote 2, lo que supone aproximadamente 0,15 épocas, y la pérdida final registrada fue de 2,198 total (0,058 en acción y 0,162 en vídeo). No se menciona uso de RLHF, DPO ni ninguna innovación técnica adicional.

## Capacidades

- Predicción de acciones robóticas: genera incrementos articulares para seis articulaciones y el estado absoluto del gripper a partir de observaciones visuales.
- Control visomotor de un brazo UR12e: el adaptador está ajustado específicamente para este robot y para tareas de inicio doméstico.
- Carga offline: el repositorio incluye los pesos base en `base/`, lo que permite desplegar el snapshot sin conexión a Hugging Face.
- Integración con LeRobot: el modelo se carga mediante la librería `lerobot`, con pipeline `robotics`.
- Sin capacidades de texto, visión general, tool calling, agentes ni multilingüismo declaradas: es un modelo de política robótica, no un modelo de lenguaje.
- No se declara modo de razonamiento, audio ni ninguna capacidad especial adicional.

## Casos de uso

- Investigación en ajuste fino de políticas visomotoras: sirve como ejemplo reproducible de cómo adaptar Cosmos3-Edge a un robot concreto con un dataset pequeño mediante LoRA, útil para equipos que quieran replicar el flujo con LeRobot.
- Prototipado de control para UR12e en laboratorio: el adaptador puede probarse en un banco de pruebas con el brazo real para medir la brecha entre la pérdida de entrenamiento y el comportamiento en bucle cerrado, aunque no hay garantías de éxito dada la ausencia de evaluación.
- Generación de datos sintéticos de acciones: las predicciones de incrementos articulares pueden usarse como referencia para comparar con trayectorias teleoperadas y detectar desviaciones del dataset.
- Estudio de exclusión de etiquetas anómalas: el criterio de descartar incrementos superiores a 0,05 rad en lugar de recortarlos es un caso práctico para analizar el impacto del filtrado en el entrenamiento de políticas.
- Base para experimentos de ablación: al ser un adaptador LoRA con hiperparámetros documentados (800 pasos, lote 2, 0,15 épocas), permite variar estos valores y comparar la pérdida de acción y de vídeo.
- Docencia y formación en robótica con aprendizaje profundo: el repositorio autocontenido y de tamaño moderado (9,2 GB) facilita demostraciones de carga, inferencia y evaluación de un modelo visomotor en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la puntuación en bucle cerrado es "None" y que la única comprobación de inferencia utilizó imágenes en blanco. No se trata de un envío medido a Reality Check.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 9,2 GB en safetensors, por lo que se necesita al menos esa cantidad de memoria para cargar el snapshot completo, más el overhead de la librería LeRobot y del adaptador LoRA.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del snapshot, una GPU con 16 GB o más de VRAM (por ejemplo, RTX 4090, A100, H100) es un punto de partida razonable, pero no está confirmado por el autor.
- ¿Cabe en GPU de consumo? Probablemente en tarjetas con 16 GB o más de VRAM, aunque no hay confirmación oficial ni requisitos documentados.
- Opciones de despliegue: LeRobot (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kazybek/cosmos3-edge-ur12e-43ep | no disponible (repo 9,2 GB) | no disponible | sin evaluación en bucle cerrado | OpenMDW 1.1 | Hugging Face |
| lerobot/Cosmos3-Edge (base) | no disponible | no disponible | no disponible en esta ficha | OpenMDW 1.1 | Hugging Face |
| Otras políticas visomotoras en LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento comparables para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de evaluación en bucle cerrado: la única prueba de inferencia usó imágenes en blanco, por lo que no hay evidencia de que el adaptador funcione en el robot real.
- Entrenamiento muy corto: 800 pasos y aproximadamente 0,15 épocas sobre 43 episodios es un régimen insuficiente para converger; la pérdida de acción de 0,058 no garantiza un comportamiento correcto.
- Dataset pequeño y específico: 43 episodios de inicio doméstico limitan la generalización a otras tareas, posiciones iniciales o entornos.
- Exclusión de incrementos mayores de 0,05 rad: el filtrado elimina movimientos rápidos del dataset, lo que puede sesgar la política hacia acciones lentas y limitar su rango dinámico.
- Riesgo de alucinación en el sentido de predicciones de acción no fundamentadas: al no haber validación, las salidas pueden ser incoherentes con el estado real del robot.
- Sin datos sobre sesgos, idiomas ni limitaciones de contexto: no disponibles.
- Licencia OpenMDW 1.1: es una licencia de tipo "other" con términos específicos; debe revisarse en el enlace oficial antes de cualquier uso comercial. Los pesos base de Cosmos3-Edge conservan la misma licencia.
- No es un envío medido a Reality Check: el autor lo declara explícitamente, por lo que no debe citarse como resultado validado.
- Uso en producción desaconsejado sin una evaluación exhaustiva previa en el robot objetivo y con protocolos de seguridad para brazos UR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kazybek/cosmos3-edge-ur12e-43ep
- Modelo base: https://huggingface.co/lerobot/Cosmos3-Edge
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Dataset de origen: `w3joe/reality-check-dataset` (commit `39a058fa0a71ab0ae60dbdc14a83bab9e4964551`), sin URL directa en la información proporcionada
- LeRobot (librería): no se proporciona URL en la información disponible
