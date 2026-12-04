# AlanDemetrio/epi-detection-yolo26n

## Resumen

epi-detection-yolo26n es un modelo de deteccion de objetos basado en YOLO26n (Ultralytics) afinado para identificar equipos de proteccion individual (EPI) en imagenes de obras de construccion. Lo desarrolla AlanDemetrio como prueba de concepto de su trabajo de fin de curso en Ciencia de Datos e IA (UNISO). Resuelve una tarea acotada de vision por computador: localizar cascos, chalecos y botas en imagenes de obra, con tres clases de salida y un pipeline estandar de deteccion.

Se trata de un modelo pequeno de la familia YOLO26n, entrenado sobre 4491 imagenes y evaluado sobre 213, con un mAP50 de 0,879 y un mAP50-95 de 0,709. Su relevancia es practica y limitada: sirve como referencia para prototipos de seguridad laboral y como ejemplo de fine-tuning de YOLO26n, pero no es un modelo de produccion ni un modelo de lenguaje. La licencia AGPL-3.0 condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (Ultralytics), red neuronal convolucional de deteccion de objetos en una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos entregados en .pt, sin variantes documentadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt), archivo best_final.pt |

## Arquitectura y entrenamiento

El modelo parte de los pesos preentrenados de YOLO26n de Ultralytics y se afina mediante fine-tuning supervisado para tres clases: helmet (casco), Vest (chaleco) y shoes (botas). El entrenamiento se realizo durante 50 epocas con imagenes de 640 px, batch de 64, optimizador AdamW y tasa de aprendizaje inicial de 0,001, sobre un conjunto de 4491 imagenes de entrenamiento y 213 de evaluacion. No se documenta el numero de tokens ni composicion de dataset en el sentido de modelos de lenguaje, al tratarse de un modelo de vision.

La innovacion tecnica es limitada: se trata de un ajuste fino estandar sobre la arquitectura YOLO26n, sin decodificacion especulativa, atencion lineal ni tecnicas de RLHF/DPO. El autor advierte que el dataset no contenia carpeta de validacion, por lo que las mismas 213 imagenes se usaron para seleccionar el mejor checkpoint y para evaluar, lo que puede inflar ligeramente las metricas reportadas.

## Capacidades

- Deteccion de objetos en imagenes: localiza cascos, chalecos y botas en escenas de obra.
- Salida de cajas delimitadoras y etiquetas de clase con puntuaciones de confianza.
- Integracion con la libreria ultralytics para inferencia en Python.
- Ajuste de umbral de confianza en tiempo de inferencia (por ejemplo, conf=0.5).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No incorpora modo thinking, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Monitorizacion de seguridad en obra: procesar imagenes o fotogramas de camaras para verificar la presencia de casco, chaleco y botas en los trabajadores detectados, usando el umbral de confianza para filtrar falsos positivos.
- Auditoria de imagenes historicas: analizar lotes de fotografias de obra para generar informes de cumplimiento de EPI, aprovechando el mAP50 de 0,957 en cascos.
- Prototipo de alertas en tiempo real: integrar el modelo en un pipeline de videovigilancia con ultralytics para emitir avisos cuando falte un EPI en la escena.
- Investigacion academica: servir como base reproducible para comparar fine-tuning de YOLO26n en tareas de seguridad laboral, dado que el autor documenta hiperparametros y metricas.
- Etiquetado asistido: usar las detecciones para preanotar nuevas imagenes de obra y acelerar la creacion de datasets de EPI.
- Control de calidad en formacion: analizar imagenes de simulacros o practicas para verificar que los participantes llevan el equipo completo.
- Demo educativa: mostrar en clase o taller como un modelo de deteccion pequeno resuelve una tarea de vision aplicada con recursos modestos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 213 imagenes de evaluacion (con la salvedad de que esas mismas imagenes se usaron para seleccionar el checkpoint):

| Metrica | Valor |
|---|---|
| Precision | 0,887 |
| Recall | 0,800 |
| mAP50 | 0,879 |
| mAP50-95 | 0,709 |

| Clase | mAP50 |
|---|---|
| helmet | 0,957 |
| Vest | 0,894 |
| shoes | 0,784 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un modelo YOLO26n de talla nano, se espera un consumo bajo, pero no se aporta cifra concreta.
- GPU recomendadas: no disponible; por el tamano del modelo, una GPU consumer moderna seria suficiente, pero no se documenta.
- Cabe en GPU consumer: probablemente si, dado el tamano nano de la arquitectura, aunque no se confirma en la informacion.
- Opciones de despliegue: libreria ultralytics en Python; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| epi-detection-yolo26n | no disponible | no aplica | mAP50 0,879; mAP50-95 0,709 | AGPL-3.0 | Hugging Face |
| YOLO26n preentrenado (Ultralytics) | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 | Ultralytics |
| Otros detectores de EPI | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El dataset no incluye la clase persona, por lo que el modelo no identifica a una persona sin EPI; solo detecta los EPI presentes en la imagen.
- Peor desempeno en botas (recall 0,68), lo que puede generar falsos negativos en esa clase.
- Las metricas pueden estar optimistas porque las mismas 213 imagenes se usaron para seleccionar el mejor entrenamiento y para evaluar.
- Riesgo de alucinacion en el sentido de detecciones falsas positivas, especialmente con objetos similares a EPI o condiciones de iluminacion adversas.
- Sin informacion sobre sesgos de genero, etnia o condiciones de captura.
- Licencia AGPL-3.0: impone obligaciones de compartir el codigo fuente en determinados usos comerciales o de red; revisar antes de integrar en productos propietarios.
- Modelo de prueba de concepto academica, sin validacion externa ni despliegue en produccion documentado.
- No apto para tareas de texto, razonamiento, codigo ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/AlanDemetrio/epi-detection-yolo26n
- Repositorio de Ultralytics (libreria y arquitectura YOLO26): https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com
- No se han encontrado en la busqueda web papers, blogs, repos adicionales ni demos especificos de este modelo.
