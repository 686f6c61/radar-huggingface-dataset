# KineforgeLab/KineForge-2.1-Scout

## Resumen

KineForge-2.1-Scout es un modelo vision-language-action (VLA) desarrollado por KineforgeLab, orientado a robotica, humanoides y navegacion. Se presenta como un adaptador sobre Qwen/Qwen3-VL-2B-Instruct, de modo que hereda la base multimodal de vision-lenguaje de 2.000 millones de parametros y anade una cabeza de accion para convertir observaciones visuales y ordenes en castellano o ingles en comandos motores. La libreria declarada es PyTorch y el pipeline asociado es robotics.

El modelo aparece publicado en Hugging Face con acceso restringido (gated), lo que exige aceptar las condiciones de uso antes de descargar los pesos. La ficha tecnica disponible es muy escasa: no se detallan el numero exacto de parametros del adaptador, la longitud de contexto, los formatos de pesos ni resultados de benchmarks, y el tamano del repositorio figura como 0.0 GB. La licencia es kineforge-open-weights-1.0, una licencia propia de pesos abiertos con condiciones adicionales.

Su relevancia actual reside en que los modelos VLA son la pieza que conecta la percepcion multimodal con el control de robots, y KineForge-2.1-Scout propone hacerlo partiendo de un backbone compacto de 2B, lo que facilita el despliegue en hardware cercano al robot. El entrenamiento se apoya, segun las etiquetas del repositorio, en datos sinteticos y simulacion en MuJoCo, un enfoque habitual para reducir el coste de recogida de datos reales en tareas de manipulacion y navegacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) multimodal; adaptador sobre Qwen/Qwen3-VL-2B-Instruct (transformer multimodal) |
| Parametros totales | No disponible (modelo base: 2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles |
| Licencia | kineforge-open-weights-1.0 |
| Formato de pesos | No disponible (libreria pytorch; tamano del repo 0.0 GB) |

## Arquitectura y entrenamiento

El modelo se construye como un adaptador (adapter) sobre el backbone Qwen/Qwen3-VL-2B-Instruct, un transformer multimodal vision-lenguaje de 2.000 millones de parametros. Sobre esa base, KineForge anade la capa de accion propia de los modelos VLA: a partir de la imagen de camara y la instruccion en lenguaje natural, el modelo produce una representacion de accion que se traduce en comandos para el robot. Las etiquetas del repositorio indican soporte para humanoides y navegacion, lo que sugiere cabezas o cabeceras de accion especificas para manipulacion y desplazamiento.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Las etiquetas mencionan simulacion en MuJoCo y datos sinteticos (synthetic-data), lo que apunta a un pipeline de generacion de trayectorias y observaciones en simulador antes de, o en lugar de, un ajuste con datos reales. Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Percepcion visual multimodal: procesa imagenes de camara junto con instrucciones textuales para interpretar la escena.
- Generacion de acciones roboticas: traduce la intencion en comandos motores para manipulacion, humanoides y navegacion.
- Comprension de instrucciones en lenguaje natural en ingles.
- Soporte de tareas de navegacion, segun las etiquetas del repositorio.
- Entrenamiento con datos sinteticos y simulacion en MuJoCo, orientado a transferencia sim-a-real.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma documentada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, audio, vision adicional): no disponible.

## Casos de uso

- Manipulacion de objetos en brazo robotico: el modelo recibe la imagen de la camara y la orden en ingles (por ejemplo, "coloca la taza en la bandeja") y emite la secuencia de acciones; su backbone VLA de 2B permite ejecutarlo en un ordenador cercano al robot.
- Navegacion de interiores: las etiquetas de navegacion indican que puede usarse para desplazamiento guiado por instrucciones en pasillos o habitaciones, combinando la imagen frontal con el objetivo textual.
- Humanoides en tareas de pick-and-place: al estar etiquetado como humanoid, encaja en pipelines de agarre y traslado con un humanoide de laboratorio, usando datos sinteticos para cubrir configuraciones dificiles de recoger en real.
- Prototipado rapido en simulacion: gracias al entrenamiento con MuJoCo y datos sinteticos, sirve para validar politicas en simulador antes de invertir en despliegue fisico.
- Generacion de datos de entrenamiento: el modelo puede actuar como politica base para rodar episodios en simulador y generar trayectorias etiquetadas que alimenten modelos mayores.
- Investigacion en adaptadores VLA: al ser un adaptador sobre Qwen3-VL-2B, es una referencia practica para estudiar como adaptar un VLM de 2B a control motor sin reentrenar el backbone.
- Demostraciones en robotica educativa: su tamano reducido (base 2B) permite ejecutarlo en estaciones de laboratorio con GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; como referencia, un backbone VLM de 2.000 millones de parametros en precision fp16 ocupa aproximadamente 4 GB de pesos, por lo que se espera un consumo de VRAM en el rango de 5 a 8 GB en fp16, y de 2 a 4 GB con cuantizacion de 4 bits (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la documentacion; por tamano del backbone, encajan GPU consumer como RTX 3060 12 GB, RTX 4070, RTX 4090 y GPUs de datacenter como A10, L4 o A100 para lotes mayores.
- Cabe en GPU consumer: previsiblemente si, en tarjetas con 6-8 GB o mas, segun la cuantizacion (no confirmado).
- Opciones de despliegue: no documentadas; dado que la libreria es pytorch y el backbone es Qwen3-VL, son candidatos vLLM, llama.cpp (si existe conversion GGUF) y Ollama (si hay publicacion de GGUF); no se confirma ninguno en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KineForge-2.1-Scout | No disponible (base 2B) | No disponible | VLA multimodal | kineforge-open-weights-1.0 | Hugging Face, acceso restringido (gated) |
| Modelos VLA comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos sobre modelos VLA alternativos (por ejemplo, de la familia OpenVLA, Octo o GR00T) que permitan una comparacion cuantitativa fiable; por tanto, la comparativa queda como no disponible.

## Limitaciones y advertencias

- La ficha de Hugging Face apenas aporta datos tecnicos: no hay benchmarks, ni contexto, ni composicion de entrenamiento, lo que impide evaluar su calidad antes de aceptar las condiciones de uso.
- El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar los pesos.
- La licencia es propia (kineforge-open-weights-1.0) y figura como licencia "other" en las etiquetas; no se detallan en la informacion disponible las restricciones para uso comercial, lo que obliga a revisar el texto de la licencia antes de usarlo en produccion.
- Solo se declara soporte de ingles; las instrucciones en castellano no estan garantizadas.
- El entrenamiento se basa en simulacion (MuJoCo) y datos sinteticos; es previsible una brecha sim-a-real no cuantificada.
- Riesgo de alucinacion y sesgos: no disponible en la documentacion del autor.
- Tamano del repositorio indicado como 0.0 GB, lo que puede reflejar una ficha incompleta o pesos no publicados en el momento de la consulta; conviene verificarlo antes de integrarlo.
- No se documentan opciones de cuantizacion ni formatos de pesos, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KineforgeLab/KineForge-2.1-Scout
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Repositorios, papers o demos adicionales: no disponible en la informacion proporcionada.
