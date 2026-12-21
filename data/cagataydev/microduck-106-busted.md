# cagataydev/microduck-106-busted

## Resumen

Microduck-106-busted es una política de control entrenada mediante aprendizaje por refuerzo (PPO) para un robot simulado tipo pato, denominado Duck the Mini. El modelo ha sido publicado por el usuario cagataydev dentro de un proyecto experimental de robótica y simulación (etiquetas `microduck`, `mjlab`, `onnx`, `simulation`, `reinforcement-learning`). Su tarea concreta es ejecutar una coreografía: caminar con un ritmo fijo hasta recibir una señal (cue), detenerse de forma abrupta y mirar hacia otro lado como si nada hubiera ocurrido.

El modelo se distribuye como un grafo ONNX (`policy.onnx`) pensado para ejecutarse en el simulador MuJoCo, no en hardware físico. La model card reporta 200 de 200 aprobados primarios y 200 de 200 incluyendo la puntuación de estilo en el conjunto de test retenido, tanto para la política PPO como para una política de control sin la corrección aprendida. El autor advierte explícitamente de que se trata de un entorno de simulación muy acotado y de que estos resultados no permiten establecer ninguna ventaja en hardware real.

Aunque la ficha se publica en la categoría de modelos de IA, conviene subrayar que no es un modelo de lenguaje: es una política de control robótico con 65 observaciones de entrada a 50 Hz y 15 salidas de acción. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política neuronal de control entrenada con PPO (red con estado recurrente: entradas `h_in` y `c_in` de 1×1×1 float32); arquitectura interna detallada no disponible |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observación de 65 valores a 50 Hz con realimentación de estado en cada paso |
| Tipos de cuantización | No disponible (se distribuye un grafo ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (documentación); el modelo no procesa lenguaje |
| Licencia | Apache 2.0 para código y política; medios renderizados bajo CC BY-NC-SA 4.0; componentes upstream con sus propios términos |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política es una red neuronal con estado recurrente que recibe 65 observaciones a 50 Hz y emite 15 salidas de acción con escala 1.0. El estado interno se inicializa con `h_in` y `c_in` a ceros (1×1×1 float32) y se realimenta en cada paso de control. El entrenamiento se realizó con PPO en el entorno mjlab: un smoke test de 64 mundos seguido de 128 actualizaciones PPO sobre 1.024 mundos, con 32 decisiones por rollout. El checkpoint desplegado (`p127`) se seleccionó sobre 16 semillas de desarrollo y un ensayo en el dashboard antes de abrir el conjunto de test fresco.

El entrenamiento mezcla tiempos de señal aleatorios con pulsos distractores; un umbral determinista y un latch seleccionan la pose final. La política ajusta la marcha, el direccionamiento y la mirada sobre un ritmo de caminata fijo. La evaluación se hizo sobre el modelo CAD completo en MuJoCo, con retardos de motor simulados, alimentación de 6,8–8,1 V y fricción del suelo variada hasta un 12 %. La política de control utiliza las mismas señales, tiempos y pesos congelados, pero con la nueva corrección desactivada.

## Capacidades

- Control locomotor simulado: marcha con ritmo fijo y direccionamiento lateral mediante comandos de velocidad.
- Detección de señal (cue) sintética y parada abrupta dentro de 500 ms con inclinación inferior a 5°, mantenida 250 ms.
- Rechazo de distractores: mantiene la marcha sin paradas incidentales de 250 ms ni falsos disparos.
- Expresión de estilo: giro de mirada de 35° en pruebas positivas o al menos 28 cm de desplazamiento entre distractores.
- Control de la boca por parte del runtime (no forma parte de la política aprendida).
- No procesa lenguaje, imágenes ni audio; las señales son sintéticas y el grafo no ve personas ni detecta caras.
- No soporta tool calling, agentes ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- Recreación de coreografías en simulación: ejecutar la rutina de caminar, detenerse y mirar hacia otro lado dentro de MuJoCo para validar el comportamiento antes de plantear un despliegue físico.
- Investigación en aprendizaje por refuerzo: usar la política y el código fuente como referencia reproducible de un pipeline PPO en mjlab con selección de checkpoint y conjunto de test retenido.
- Evaluación de robustez ante distractores: emplear los 100 ensayos con pulsos distractores para medir falsos disparos y estabilidad de la marcha bajo perturbaciones.
- Control de un robot bípedo simulado en el dashboard de Duck the Mini: enviar el comando `[0.10, 0, 0]` durante cuatro segundos y soltar a `[0, 0, 0]` para reiniciar, reproduciendo la rutina documentada.
- Integración en pipelines de simulación a gran escala: el grafo ONNX permite ejecutar la política en bucle a 50 Hz con estado recurrente realimentado, útil para barridos de parámetros de fricción, voltaje y retardo de motor.
- Docencia y divulgación de robótica: el vídeo de vista previa, el manifiesto del dashboard y los datos de ensayos permiten ilustrar cómo se valida una política de control con métricas de inclinación, margen articular y velocidad de asentamiento.

## Benchmarks y rendimiento

| Test retenido | Aprobados primarios | Incluyendo estilo | Inclinación máxima | Margen articular mínimo |
|---|---:|---:|---:|---:|
| PPO | 200/200 | 200/200 | 9,0° | 10,98° |
| Misma rutina sin corrección aprendida | 200/200 | 200/200 | 8,9° | 10,98° |

Desglose por tipo de ensayo: atención 100/100 PPO y 100/100 control; distractores 100/100 PPO y 100/100 control. El ensayo de física del dashboard midió una inclinación máxima de 6,9° con el comando por defecto y un desplazamiento inferior a 1,3 mm en la prueba con comando cero. Los totales de aprobados empatan entre PPO y control; solo la versión PPO superó 0 ensayos emparejados y solo el control superó 0. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0.0 GB y no se documenta el número de parámetros de la política.
- GPU recomendadas: no disponible; el entrenamiento se ejecutó en un job de Hugging Face con dispositivo CUDA y 1.024 mundos simulados en paralelo.
- GPU de consumo: no disponible; al ser un grafo ONNX de política de control, es previsible que quepa en GPU de gama media, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: runtime ONNX con realimentación de estado a 50 Hz; el entrenamiento y la reproducción usan MuJoCo y mjlab. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la frecuencia de control es de 50 Hz (paso de 20 ms) y cada rollout de entrenamiento usó 32 decisiones.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-106-busted | Política PPO para robot simulado | No disponible | No aplica (65 observaciones a 50 Hz) | 200/200 en test retenido (simulación) | Apache 2.0 (medios CC BY-NC-SA 4.0) | Hugging Face |
| Política de control de la misma rutina sin corrección aprendida | Política base congelada | No disponible | No aplica | 200/200 en test retenido (simulación) | Apache 2.0 | Incluida en el mismo repositorio |
| Modelo Pollen Robotics (geometría 3D) | Activo CAD, no política | No aplica | No aplica | No aplica | Términos propios del upstream | Referenciado en NOTICE.md |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no se usó hardware ni entrada Bluetooth y que los resultados no establecen ninguna ventaja en hardware real.
- Entorno muy acotado: los ensayos caracterizan un montaje de simulación estrecho (retardos de motor simulados, 6,8–8,1 V, fricción variada hasta 12 %).
- Señales sintéticas: el grafo no ve personas, no procesa imágenes ni detecta caras; todas las señales son sintéticas.
- Empate con el control: PPO y la política sin corrección obtienen los mismos totales de aprobados, por lo que la corrección aprendida no demuestra una mejora medible en este test.
- Reproducibilidad limitada: el autor advierte de que los resultados pueden variar entre ejecuciones de entrenamiento.
- Licencia: código y política bajo Apache 2.0, pero los medios renderizados están bajo CC BY-NC-SA 4.0, lo que restringe su uso comercial; los componentes upstream mantienen sus propios términos.
- Sin datos de sesgo, alucinación o multilingüismo aplicables, al no ser un modelo de lenguaje; no se documentan parámetros totales ni requisitos de VRAM.
- Estado experimental: el propio modelo se etiqueta como `experimental` y no registra descargas ni likes.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-106-busted
- Vídeo de vista previa: https://huggingface.co/cagataydev/microduck-106-busted/resolve/main/media/preview.mp4
- Grafo ONNX: https://huggingface.co/cagataydev/microduck-106-busted/blob/main/policy.onnx
- Ensayo de ejemplo: https://huggingface.co/cagataydev/microduck-106-busted/blob/main/clip.json
- Manifiesto del dashboard: https://huggingface.co/cagataydev/microduck-106-busted/blob/main/manifest.json
- Datos de ensayo (PPO): https://huggingface.co/cagataydev/microduck-106-busted/blob/main/evidence/fresh-p127.json
- Datos de control: https://huggingface.co/cagataydev/microduck-106-busted/blob/main/evidence/fresh-base.json
- Registro de selección de checkpoint: https://huggingface.co/cagataydev/microduck-106-busted/blob/main/evidence/selection.json
- Física del dashboard: https://huggingface.co/cagataydev/microduck-106-busted/blob/main/evidence/dashboard.json
- Código fuente de entrenamiento: https://huggingface.co/cagataydev/microduck-106-busted/tree/main/evidence/source
- Créditos: https://huggingface.co/cagataydev/microduck-106-busted/blob/main/NOTICE.md
- Checksums: https://huggingface.co/cagataydev/microduck-106-busted/blob/main/SHA256SUMS
- Licencia Apache 2.0: https://huggingface.co/cagataydev/microduck-106-busted/blob/main/LICENSE-APACHE-2.0.txt
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
