# BelieverLin22/EndoWAM

## Resumen
EndoWAM es un modelo de mundo y accion (world-action model) orientado a la navegacion endoscopica generalizable, presentado por su autor BelieverLin22 (con codigo y pagina de proyecto asociados al laboratorio REN de la CUHK) y vinculado al articulo arXiv 2608.01221, con la nota de aceptacion en ICLR 2027. El modelo combina un backbone de video, un codificador de texto, un VAE de video, un modelo de accion causal y una cabeza de grounding basada en DiT.

Su relevancia radica en que aborda un problema especifico de la robotica medica: predecir acciones de navegacion (flexion horizontal, flexion vertical e insercion o retraccion) a partir de observaciones endoscopicas, con el objetivo de generalizar a escenarios anatomicos no vistos. El checkpoint publicado es el estado final de la ejecucion `endowam_causal_cls_all_0702_z60_rot45_LoraFfn_gaze_dit`, con el registro de entrenamiento finalizando en el paso 100.000.

El repositorio ocupa 21,3 GB y el fichero principal de pesos pesa 21.268.689.753 bytes, lo que indica un modelo de gran tamano con pesos en PyTorch. La informacion disponible es limitada en cuanto a hiperparametros, datasets y resultados cuantitativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model con backbone de video, codificador de texto, VAE de video, modelo de accion causal y cabeza de grounding DiT (referencia a Cosmos-Predict2.5-2B) |
| Parametros totales | No disponible (el fichero de pesos ocupa 21.268.689.753 bytes) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | PyTorch state dict (`final_model/pytorch_model.pt`) |

## Arquitectura y entrenamiento
El modelo se instancia mediante la clase `EndoWAM_Causal` de la implementacion correspondiente. Segun la model card, el checkpoint contiene el backbone, el codificador de texto, el VAE de video, el modelo de accion causal y la cabeza de grounding DiT. La configuracion de entrenamiento hace referencia a Cosmos-Predict2.5-2B, lo que sugiere que el backbone de video se basa en ese modelo de difusion para prediccion de video.

El entrenamiento registrado corresponde a la ejecucion `endowam_causal_cls_all_0702_z60_rot45_LoraFfn_gaze_dit`, con un log que termina en el paso 100.000. El nombre de la ejecucion sugiere el uso de LoRA en las capas feed-forward y una senal de tipo gaze, aunque no se detalla en la informacion disponible. Las etiquetas de accion representan flexion horizontal, flexion vertical e insercion o retraccion, cada eje con valores sin unidades -1, 0 y +1; la model card advierte explicitamente de que no deben interpretarse como RPM de motor. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades
- Prediccion de acciones de navegacion endoscopica en tres ejes (flexion horizontal, flexion vertical, insercion o retraccion) con valores discretos -1, 0 y +1.
- Modelado de mundo: generacion o prediccion de video endoscopico mediante el VAE de video y el backbone asociado a Cosmos-Predict2.5-2B.
- Grounding visual mediante la cabeza DiT, orientada a alinear las acciones con la observacion.
- Modelo de accion causal, que sugiere dependencia del historial de observaciones y acciones.
- Procesamiento de instrucciones o contexto textual en ingles mediante el codificador de texto.
- No se documentan capacidades de tool calling, function calling, agentes genericos, vision general fuera del dominio endoscopico, audio ni modo de razonamiento explicito.

## Casos de uso
- Navegacion asistida en fantomas anatomicos: el modelo predice acciones de flexion e insercion a partir de fotogramas endoscopicos, adecuado para experimentos de control en laboratorio con fantomas fisicos, que es el escenario reportado por los autores.
- Investigacion en modelos de mundo para robotica medica: sirve como base para estudiar la generalizacion de politicas de navegacion a anatomias no vistas, dado su diseno de world-action model.
- Generacion de datos sinteticos de video endoscopico: el VAE de video y el backbone permiten explorar la sintesis de trayectorias para aumento de datos en entrenamiento de politicas.
- Evaluacion de grounding viso-accion: la cabeza DiT permite analizar como se alinean las acciones predichas con regiones de la imagen, util en estudios de interpretabilidad.
- Reproduccion de experimentos academicos: el repositorio incluye configuracion, estadisticas de acciones y estados, log de entrenamiento y script de lanzamiento, lo que facilita replicar la ejecucion `endowam_causal_cls_all_0702_z60_rot45_LoraFfn_gaze_dit`.
- Base para fine-tuning en tareas endoscopicas especificas: al estar los pesos en PyTorch y con una implementacion de referencia, puede adaptarse a otros conjuntos de datos endoscopicos de investigacion.
- Estudio de politicas de accion discreta: las etiquetas en {-1, 0, +1} por eje permiten integrar el modelo en simuladores o bancos de pruebas con espacios de accion discretos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. El fichero de pesos ocupa 21,27 GB, por lo que en precision de 32 bits se requeriria del orden de 21 GB solo para pesos, mas memoria para activaciones y el VAE de video; en precision de 16 bits, aproximadamente 11 GB para pesos, sin contar activaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del checkpoint, son razonables GPU de centro de datos con 40-80 GB (A100, H100) o GPUs de consumo de gama alta con 24 GB en configuraciones reducidas, aunque esto no esta confirmado por el autor.
- Cabe en consumer GPU: no disponible; depende de la cuantizacion y de si se puede cargar el modelo en precision reducida, aspecto no documentado.
- Opciones de despliegue: la model card solo indica el uso de la implementacion EndoWAM con la clase `EndoWAM_Causal` y la carga del state dict de PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas. Como referencias conceptuales de la misma categoria (world models para robotica y modelos de video), podrian considerarse Cosmos-Predict2.5-2B, del que el propio modelo declara dependencia en su configuracion, y modelos de politica viso-motora para navegacion, pero no hay datos de parametros, contexto, rendimiento ni licencia de esas alternativas en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EndoWAM | No disponible | No disponible | No disponible | No disponible | Hugging Face (BelieverLin22/EndoWAM) |
| Cosmos-Predict2.5-2B | No disponible en esta ficha | No disponible | No disponible | No disponible | Referenciado en la configuracion |
| Alternativas de navegacion endoscopica | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El checkpoint esta destinado a investigacion y no ha sido validado para uso clinico, segun advierte la propia model card.
- Los experimentos reportados se realizaron con fantomas anatomicos fisicos, no con pacientes reales; la generalizacion a tejido humano no esta demostrada.
- Las etiquetas de accion son valores sin unidades (-1, 0, +1) por eje y no deben interpretarse como RPM de motor ni como comandos directos de actuadores reales.
- El checkpoint no incluye los videos de entrenamiento, lo que limita la reproduccion completa del pipeline de datos.
- La configuracion y el script de lanzamiento contienen rutas locales que deben actualizarse para cada entorno.
- La licencia no esta disponible, por lo que no se puede confirmar si se permite uso comercial.
- El modelo solo declara soporte de ingles.
- No hay informacion sobre sesgos, tasas de alucinacion, robustez ante dominios fuera de la endoscopia ni sobre el comportamiento en escenarios no presentes en el entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia publica de validacion independiente.
- No se documentan requisitos de hardware ni estrategias de cuantizacion, lo que dificulta planificar el despliegue.

## Enlaces
- Hugging Face: https://huggingface.co/BelieverLin22/EndoWAM
- Paper: https://arxiv.org/abs/2608.01221
- Pagina de proyecto y demostraciones: https://jinsonglin-cuhk.github.io/renlab-project-homepages/EndoWAM/
