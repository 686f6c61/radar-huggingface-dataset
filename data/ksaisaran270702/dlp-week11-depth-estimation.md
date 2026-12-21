# KSAISARAN270702/dlp-week11-depth-estimation

## Resumen

`KSAISARAN270702/dlp-week11-depth-estimation` es un modelo de estimacion de profundidad relativa publicado por el usuario KSAISARAN270702, desarrollado como solucion para la asignatura DLP 26T3 (semana 11). No se trata de un modelo de lenguaje, sino de un pipeline de vision por computador que predice mapas de profundidad a partir de imagenes RGB degradadas en condiciones de baja iluminacion.

El sistema combina dos componentes: una copia ajustada (fine-tuned) de Depth Anything V2 Small, que aporta el 75% de la prediccion final, y una U-Net residual (ResUNet) entrenada con la imagen RGB original, una version con mejora de exposicion y dos priors de profundidad preentrenados, que aporta el 25% restante. Ambos modelos aplican aumento por volteo horizontal durante la inferencia. El resultado se normaliza por imagen al rango 0-255 y se exporta como PNG monocanal de 16 bits de 128x128 pixeles.

Su relevancia es acotada: es un artefacto de competicion academica con cero descargas y cero likes en el momento de la consulta, pero resulta interesante como ejemplo de estrategia de ensamblado sobre un modelo base pequeno (Depth Anything V2 Small, Apache 2.0) para tareas de profundidad en baja luz. El repositorio ocupa 0,1 GB y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de dos redes: Depth Anything V2 Small (transformer de vision con cabecera DPT, fine-tuned) al 75% + ResUNet (U-Net residual) al 25% |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen, salida 128x128) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`: `depth_anything_finetuned.pt`, `resunet_depth_prior.pt`) |

## Arquitectura y entrenamiento

El modelo base es Depth Anything V2 Small, un estimador de profundidad relativa monoculo de la familia Depth Anything V2, distribuido en formato Transformers por `depth-anything`. Sobre el se ha realizado un ajuste fino con el split de entrenamiento proporcionado en la asignatura. El segundo componente es una ResUNet que recibe como entrada la imagen RGB, una version con mejora de exposicion y dos priors de profundidad preentrenados, y produce una prediccion residual de profundidad. La combinacion final es una mezcla ponderada: 75% Depth Anything ajustado y 25% ResUNet residual.

Durante la inferencia ambos modelos aplican aumento por volteo horizontal, lo que sugiere una estrategia de test-time augmentation para reducir varianza en la prediccion. No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni sobre el uso de tecnicas como RLHF o DPO (no aplicables en un modelo de vision). Tampoco se detalla si el ajuste fino congelo el backbone o actualizo todos los pesos.

## Capacidades

- Estimacion de profundidad relativa monoculo a partir de una unica imagen RGB.
- Prediccion de mapas de profundidad normalizados por imagen al rango 0-255.
- Robustez declarada frente a imagenes degradadas o en condiciones de baja iluminacion (tag `low-light`).
- Salida en PNG monocanal de 16 bits con resolucion de 128x128 pixeles.
- Inferencia mediante script de linea de comandos (`python inference.py input.png depth.png`).
- Descarga automatica de checkpoints y del modelo base al ejecutar el script.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No se declaran capacidades de vision adicionales (deteccion, segmentacion, VQA).

## Casos de uso

- **Percepcion en robotica de bajo coste**: el modelo puede estimar profundidad relativa en escenarios con poca luz donde camaras RGB convencionales pierden detalle, gracias a la rama de mejora de exposicion de la ResUNet.
- **Asistencia a la conduccion nocturna**: como modulo auxiliar para estimar distancias relativas a obstaculos en imagenes nocturnas o con ruido, usando el ensamblado como estimador rapido y ligero.
- **Realidad aumentada en interiores**: insercion de objetos virtuales con oclusion aproximada a partir de mapas de profundidad de 128x128, suficiente para escenas de baja resolucion.
- **Prototipado academico y docencia**: el repositorio sirve como referencia reproducible de una estrategia de ensamblado (fine-tuning + red residual con priors) para asignaturas de deep learning.
- **Preprocesado para reconstruccion 3D**: generacion de mapas de profundidad iniciales que alimenten pipelines de nubes de puntos en condiciones de iluminacion adversa.
- **Evaluacion comparativa de tecnicas de ensamblado**: permite reproducir la mezcla 75/25 y el test-time augmentation por volteo horizontal para estudiar su impacto en RMSE.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| RMSE en validacion (ensemble seleccionado) | 13.9347 |
| RMSE en leaderboard publico de Kaggle | 14.49979 |
| RMSE en leaderboard privado de Kaggle | 15.31947 |

Los mapas de profundidad se normalizan por imagen al rango 0-255 antes de calcular la metrica. Los pesos liberados corresponden al ensemble guardado que obtuvo 14.49979 en el leaderboard publico. No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y el uso de Depth Anything V2 Small mas una ResUNet, es esperable que quepa en GPUs consumer de gama media, aunque no se confirma en la model card.
- GPU recomendadas: no disponible. El modelo base Depth Anything V2 Small esta disenado para inferencia en GPUs modestas; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU consumer: probable por el tamano del modelo base, pero no confirmada en la documentacion.
- Opciones de despliegue: script propio de PyTorch (`inference.py`) con `requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.
- Salida: PNG monocanal de 16 bits de 128x128, con conversion posterior mediante `imgs2csv.py` de la competicion para enviar a Kaggle.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KSAISARAN270702/dlp-week11-depth-estimation | no disponible | Imagen RGB, salida 128x128 | RMSE 13.9347 (val), 14.49979 (publico) | Apache 2.0 | Hugging Face (0 descargas) |
| depth-anything/Depth-Anything-V2-Small-hf | no disponible | Imagen RGB, profundidad relativa | no disponible en esta ficha | Apache 2.0 | Hugging Face (modelo base) |
| Depth Anything V2 (variantes mayores) | no disponible | Imagen RGB, profundidad relativa | no disponible en esta ficha | Apache 2.0 (segun modelo base) | Hugging Face |

La comparativa se limita al modelo base declarado y a la familia Depth Anything V2, ya que no se han proporcionado datos de otros estimadores de profundidad (MiDaS, ZoeDepth, etc.) en la informacion disponible.

## Limitaciones y advertencias

- Modelo academico de competicion: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en produccion ni mantenimiento.
- Salida de baja resolucion (128x128) y normalizada por imagen, lo que impide obtener profundidad metrica absoluta.
- Entrenado para un split concreto de una asignatura; el rendimiento fuera de esa distribucion (dominio, condiciones de luz, sensores) no esta validado.
- No se documentan sesgos, pero al derivar de Depth Anything V2 hereda los sesgos del dataset de entrenamiento del modelo base, no detallados aqui.
- Riesgo de alucinacion en profundidad: en regiones sin textura, con reflejos o con oclusiones severas, la profundidad relativa puede ser incorrecta; el ensemble no elimina este riesgo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los priors preentrenados usados por la ResUNet deben verificarse individualmente (no se detalla su procedencia ni licencia en la model card).
- Dependencia de `requirements.txt` y de descarga automatica de checkpoints; no se especifican versiones fijadas ni reproducibilidad exacta del entorno.
- No apto para tareas de lenguaje, agentes o tool calling: es exclusivamente un estimador de profundidad.
- La evaluacion se realiza con RMSE sobre mapas normalizados 0-255, metrica sensible a la escala y no directamente comparable con metricas absolutas (AbsRel, delta1) de otros trabajos.

## Enlaces

- Hugging Face: https://huggingface.co/KSAISARAN270702/dlp-week11-depth-estimation
- Modelo base: https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf
- Repositorio de Depth Anything V2 (referencia del modelo base): no disponible en la informacion proporcionada
- Paper de Depth Anything V2: no disponible en la informacion proporcionada
- Demo o Space: no disponible en la informacion proporcionada
