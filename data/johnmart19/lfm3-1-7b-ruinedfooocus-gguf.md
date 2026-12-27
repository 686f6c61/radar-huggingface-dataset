# johnmart19/LFM3-1.7B-RuinedFooocus-GGUF

## Resumen

LFM3-1.7B-RuinedFooocus es un ajuste fino (finetune) mediante LoRA del modelo LiquidAI/LFM3-1.7B, publicado por el usuario johnmart19 en Hugging Face. Su proposito es especializar un modelo de 1,7 mil millones de parametros en la seleccion y ejecucion de llamadas a herramientas (tool calling) dentro de RuinedFooocus-Next, una aplicacion de escritorio que genera imagenes, video, modelos 3D y audio localmente. El modelo base pertenece a la familia LFM3 de Liquid AI, de arquitectura Liquid, y este ajuste anade la capacidad de decidir entre invocar una herramienta con argumentos validos o responder directamente con texto.

El modelo esta distribuido en formato GGUF para su uso con llama.cpp y pesa aproximadamente 1,1 GB en cuantizacion Q4_K_M, lo que permite ejecutarlo en una GPU de consumo sin comprometer la memoria necesaria para los modelos generativos paralelos de la aplicacion. La relevancia inmediata radica en el salto de precision en la tarea de seleccion de herramientas: del 62,9 % al 86,7 % en una bateria de 115 solicitudes evaluadas tres veces cada una, sin necesidad de un modelo de mayor tamano.

El ajuste se realizo con 2.394 conversaciones sinteticas en 11 idiomas generadas por Gemma 4 26B y verificadas mediante scripts, y se publica tanto en GGUF (Q4_K_M y Q8_0) como en un LoRA de 99 MB compatible con PEFT. La licencia es LFM Open License v1.0, que restringe el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid (familia LFM3 de Liquid AI), Transformer con mecanismos Liquid; modelo base LiquidAI/LFM3-1.7B |
| Parametros totales | 1,7 mil millones (segun nombre del modelo y model card; recuento del Hub sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (1,1 GB), Q8_0 (1,8 GB); LoRA en PEFT (99 MB) |
| Idiomas soportados | Ingles, ruso, aleman, ucraniano, frances, portugues, espanol, polaco, japones, italiano y chino (11 idiomas) |
| Licencia | LFM Open License v1.0 (etiqueta `other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (llama.cpp) y safetensors (LoRA PEFT) |
| Tamano del repositorio | 3,1 GB |
| Libreria | gguf, llama.cpp (b13712) |
| Modelo base | LiquidAI/LFM3-1.7B (revision `f72dfe95`) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un modelo de 1,7 mil millones de parametros de la familia LFM3 de Liquid AI, que implementa la arquitectura Liquid (transformer con mecanismos Liquid especificos de la familia). Sobre ese modelo base se aplico un ajuste fino con LoRA de rango 16 sobre las ultimas 18 capas, con el aprendizaje concentrado en la eleccion de la herramienta y en el contenido de la ultima respuesta. Se combinaron dos ejecuciones de entrenamiento y se fusionaron en los pesos BF16 antes de la conversion a GGUF. Todo el entrenamiento se llevo a cabo en una unica Radeon RX 7900 XTX con 24 GB de VRAM.

Los datos de entrenamiento consisten en 2.394 conversaciones sinteticas en 11 idiomas, la mayoria generadas por Gemma 4 26B y verificadas mediante scripts; no se utilizaron conversaciones reales de usuarios. El tokenizador y la plantilla de chat son los de LiquidAI, sin cambios. La conversion a GGUF se realizo con llama.cpp b13712. No se indica el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en 11 idiomas, con respuestas directas cuando ninguna herramienta es necesaria.
- Tool calling y function calling: selecciona la herramienta adecuada y genera argumentos completos y validos en JSON, orientada a las herramientas de RuinedFooocus (generacion de imagen, video, modelo 3D, voz, musica y efectos de sonido, edicion, upscaling, restauracion, eliminacion de fondo y gestion de notas).
- Multiples llamadas en una misma solicitud: genera dos imagenes simultaneas cuando se pide, por ejemplo "Zeichne zwei Bilder de un faro en la tormenta".
- Razonamiento de varios pasos para tareas conversacionales encadenadas, como indicaciones de seguimiento del tipo "la misma pero de noche".
- Manejo de estado conversacional para notas: recordar, modificar u olvidar elementos mencionados.
- Capacidad de reconocer cuando se solicita mirar una imagen y responder que no puede hacerlo, en lugar de alucinar una descripcion.
- Traduccion de instrucciones al ingles para los prompts de las herramientas, con fallos ocasionales.
- Modo thinking opcional (etiquetas think): la model card indica que con thinking desactivado se obtiene 86,7 % y con thinking activado 87,0 %, pero casi el doble de tiempo, por lo que se recomienda desactivarlo.
- No dispone de capacidad de vision ni de audio como entrada; las tareas de imagen se resuelven delegando en herramientas externas.

## Casos de uso

- Automatizacion de generacion de imagenes en aplicaciones de escritorio: el modelo interpreta la peticion del usuario en su idioma y emite una llamada `generate_image` con un prompt en ingles y el numero de imagenes solicitado; el 88 % de acierto en tareas de imagen y el 83 % en multiples imagenes lo hacen fiable como enrutador de peticiones.
- Control conversacional de generacion de video: el modelo transforma peticiones como "haz un video de 5 segundos de olas al atardecer" en una llamada `generate_video` con prompt en ingles y duracion en segundos, logrando un 71 % de acierto frente al 10 % del 1.7B anterior.
- Asistente de gestion de notas: las tareas de recordar, cambiar y olvidar notas alcanzan un 95 % de acierto, lo que permite usarlo como capa de interpretacion de comandos sobre un cuaderno de notas persistente.
- Edicion de imagen por lenguaje natural: interpreta instrucciones de edicion (67 %), upscaling, restauracion y eliminacion de fondo (73 %) y llamadas de seguimiento del tipo "la misma pero de noche" (100 %), integrable en un pipeline de postprocesado en aplicaciones graficas.
- Generacion de modelos 3D y audio: obtiene un 100 % en las peticiones de modelo 3D y un 80 % en voz, musica o efectos de sonido, validando su uso como selector de herramientas para herramientas multimedia heterogeneas.
- Atencion al cliente multimodal interna en un producto creativo: con una ventana de contexto no publicada, el modelo puede sostener conversaciones de varios turnos en las que mezcla respuestas directas (89 % de acierto sin herramienta) con llamadas a herramientas, manteniendo el idioma del usuario.
- Base para sistema multiagente en local: al ser un 1.7B en Q4_K_M de 1,1 GB, puede convivir con modelos de imagen en la misma GPU y actuar como capa de enrutamiento de herramientas en un usuario de consumo, liberando VRAM para el modelo generativo.
- Adaptacion adicional con LoRA: el LoRA de 99 MB permite reentrenar la capacidad de seleccion de herramientas en otros conjuntos de herramientas con PEFT, sin partir de cero, ya que la model card confirma que tambien mejora en la variante AtomicChat/LFM3-1.7B-Uncensored-GGUF (del 62,9 % al 81,4 %).

## Benchmarks y rendimiento

Evaluacion propia del autor sobre 115 solicitudes escritas a mano y excluidas del entrenamiento, cada una ejecutada tres veces (345 intentos), con llama.cpp b13712. Se considera acierto solo cuando se invoca la herramienta correcta con argumentos completos y validos que conservan lo pedido, o cuando se responde texto plano en los casos sin herramienta. La columna "Antes" corresponde a AtomicChat/LFM3-1.7B-Uncensored-GGUF (Q4_K_M), no al modelo original de LiquidAI.

| Tarea | Antes | Este modelo (Q4_K_M) |
|---|---:|---:|
| Hacer una imagen | 65 % | 88 % |
| Hacer varias imagenes | 25 % | 83 % |
| Prompt de imagen con etiquetas | 33 % | 56 % |
| Seguimientos tipo "la misma pero de noche" | 100 % | 100 % |
| Editar una imagen | 40 % | 67 % |
| Upscale, restaurar, quitar fondo | 40 % | 73 % |
| Mirar una imagen o decir que no puede | 67 % | 100 % |
| Hacer un video | 10 % | 71 % |
| Hacer un modelo 3D | 92 % | 100 % |
| Hacer voz, musica o sonidos | 70 % | 80 % |
| Recordar, cambiar y olvidar notas | 68 % | 95 % |
| Responder sin herramienta | 74 % | 89 % |
| Total (345 intentos) | 62,9 % | 86,7 % |

Otras observaciones de rendimiento publicadas por el autor: con la cuantizacion Q8_0 la puntuacion mejora solo 0,3 puntos; con thinking activado se obtiene 87,0 % y casi se duplica el tiempo de respuesta; en una Radeon RX 7900 XTX con Vulkan y un unico chat se generan cerca de 300 tokens por segundo. No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 1,1 GB y el Q8_0 1,8 GB; sumando el contexto activo (no publicado) la inferencia completa cabe holgadamente en 4-6 GB de VRAM.
- GPU recomendadas: Radeon RX 7900 XTX (24 GB) es la GPU usada por el autor, con unos 300 tokens/s en Vulkan; cualquier GPU con 4 GB o mas es suficiente para el modelo, y la eleccion de gama alta se justifica por la carga concurrente del modelo de imagen.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RX 6600, entre otras); no hay pruebas publicadas para modelos concretos.
- Opciones de despliegue: llama.cpp (recomendado, con `llama-server -m LFM3-1.7B-RuinedFooocus-Q4_K_M.gguf --jinja`), y RuinedFooocus-Next, que lo carga como modelo de chat por defecto desde el boton "Download & Load" o desde `models/chat/llm/llm`. El LoRA puede convertirse a GGUF con `convert_lora_to_gguf.py` y cargarse con `--lora`. No se menciona soporte en vLLM, TGI, Ollama ni LM Studio.
- Latencia y throughput: aproximadamente 300 tokens/s en RX 7900 XTX con Vulkan y un chat; no hay datos de latencia en otras GPU ni con mas de una conversacion concurrente.
- Ajustes de inferencia probados por el autor: temperatura 0,1, top-k 50, penalizacion de repeticion 1,1 y thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion en el test de herramientas | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-1.7B-RuinedFooocus | 1,7 B | No disponible | 86,7 % | LFM Open License v1.0 | GGUF, LoRA PEFT |
| AtomicChat/LFM3-1.7B-Uncensored-GGUF | 1,7 B | No disponible | 62,9 % (81,4 % con el LoRA aplicado) | No disponible | GGUF |
| LiquidAI/LFM3-1.7B | 1,7 B | No disponible | No medido por el autor | LFM Open License v1.0 | safetensors (GGUF via conversion) |

La comparacion directa solo esta disponible dentro del ecosistema LFM3 1.7B, porque el conjunto de prueba mide herramientas especificas de RuinedFooocus y no resultados generales. No hay datos publicados frente a otros modelos de ~1.7B (por ejemplo de otras familias) en la misma bateria; no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado explicitamente; el modelo es un ajuste de un base LFM3 y hereda los sesgos del modelo original, no evaluados en la informacion disponible.
- Riesgo de alucinacion: el autor advierte de que es un modelo pequeno y no debe usarse como fuente de conocimiento; ademas, en mensajes con dos hechos suele recordar solo el primero y puede alterar detalles ("un perezoso en una hamaca" pasa a "un perezoso en un arbol").
- Traducciones: ocasionalmente sintetiza voz para un texto que solo debia traducirse.
- Robustez en herramientas: el 56 % en prompts con etiquetas y el 67 % en edicion de imagen indican margen de mejora; la model card recomienda que la aplicacion valide los argumentos y pida confirmacion antes de llamadas destructivas o de larga duracion.
- El test fue disenado para las herramientas de RuinedFooocus; el rendimiento con otras herramientas y el conocimiento general no se han medido.
- Restricciones de licencia: LFM Open License v1.0 no cubre el uso comercial por parte de empresas con ingresos anuales de 10 millones de dolares o mas.
- No esta indicada la longitud de contexto del modelo; no es un proyecto oficial de Liquid AI, sino una iniciativa comunitaria independiente.
- La cuantizacion Q8_0 apenas aporta (0,3 puntos) y duplica el tamano; el modo thinking no aporta mejora significativa (87,0 % frente a 86,7 %) y casi duplica la latencia.

## Enlaces

- Hugging Face (modelo GGUF): https://huggingface.co/johnmart19/LFM3-1.7B-RuinedFooocus-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio de la aplicacion: https://github.com/johnmart19/RuinedFooocus-Next
- Variante comunitaria del base: https://huggingface.co/AtomicChat/LFM3-1.7B-Uncensored-GGUF
- Licencia LFM Open License v1.0: archivo `LICENSE` del repositorio de Hugging Face
