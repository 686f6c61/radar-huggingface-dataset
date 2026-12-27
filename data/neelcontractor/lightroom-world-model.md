# NeelContractor/lightroom-world-model

## Resumen

Lightroom world model (FireflyRoom) es un modelo del mundo —world model— generativo de tipo Genie, desarrollado por NeelContractor, que predice el siguiente fotograma de una pequeña sala 2D a partir de los fotogramas pasados y de la accion del usuario (teclas de movimiento). El sistema combina un tokenizador VQ-VAE que comprime cada fotograma RGB de 64x64 en una rejilla de 16x16 identificadores de codebook (K = 512) con un transformer espaciotemporal de 6 bloques y 9,7 millones de parametros que modela la dinamica de la sala.

El modelo no esta orientado a tareas de lenguaje, sino a la simulacion interactiva de entornos discretos: permite "jugar dentro del sueno" prediciendo el siguiente fotograma con 5 acciones (quieto, avanzar, retroceder, girar a izquierda y girar a derecha) a 12 fps. Su relevancia es experimental y educativa: demuestra un pipeline completo de world modeling en un presupuesto de 2 GPUs T4 de Kaggle, con exportacion a ONNX para ejecucion en navegador y una evaluacion frente a un baseline de ultimo fotograma congelado.

El repositorio ocupa 0,1 GB, se publica con licencia Apache 2.0 y no registra descargas ni "likes" en el momento de la consulta. No dispone de informacion sobre idiomas ni de pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VQ-VAE (tokenizador) + transformer espaciotemporal de 6 bloques, d = 256, 8 cabezas, con RoPE 3D sobre (fila, columna, tiempo); prediccion MaskGIT en una pasada |
| Parametros totales | 9,7 M (modelo del mundo); VQ-VAE y dinamica entrenados por separado |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8 fotogramas de contexto en offsets 32, 16, 8, 4, 3, 2, 1 y 0, mas un fotograma ancla; rejilla de 256 tokens por fotograma |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch y ONNX sin cuantizar) |
| Idiomas soportados | no disponible (modelo de vision/acciones, sin capacidad de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`vqvae.pt`, `world_model.pt`) y ONNX (`world_model.onnx`, `decoder.onnx`); `rooms.json` con 8 salas iniciales tokenizadas |

## Arquitectura y entrenamiento

El pipeline es: fotograma real de 64x64 RGB -> VQ-VAE -> rejilla de 16x16 identificadores de codebook (K = 512) -> modelo del mundo -> tokens del siguiente fotograma -> decoder VQ-VAE -> pixeles. El VQ-VAE se entreno con perdida L1 mas perdida de bordes, sin GAN, con las luciernagas ponderadas 20x. Los 256 tokens del siguiente fotograma se predicen en una sola pasada de estilo MaskGIT, decodificados de forma voraz (argmax).

La dinamica usa un transformer de 6 bloques que en cada bloque aplica primero atencion espacial dentro del fotograma y despues atencion temporal causal entre fotogramas. Las posiciones se codifican con RoPE 3D sobre (fila, columna, tiempo), con fotogramas de contexto en offsets 32, 16, 8, 4, 3, 2, 1 y 0 mas un fotograma ancla (el primer fotograma real). Las acciones se codifican como enteros: 0 quieto, 1 avanzar, 2 retroceder, 3 girar a izquierda, 4 girar a derecha y 5 "sin accion" entre dos fotogramas de contexto.

Los datos son 4.000 episodios grabados de 256 pasos del entorno `FireflyRoom` a 64x64, aproximadamente 1 millon de fotogramas. El entrenamiento se hizo con 2 GPUs T4 en Kaggle: una etapa 1 (`dyn_k4`) con 12.000 pasos aprendiendo de sus propias predicciones, y una etapa 2 (el modelo RoPE publicado) con 10.000 pasos, inicializada a partir de la etapa 1. No se documenta uso de RLHF, DPO ni datos de lenguaje.

## Capacidades

- Prediccion del siguiente fotograma de una sala 2D a 64x64 a partir de contexto y accion.
- Control interactivo mediante 5 acciones discretas (quieto, avanzar, retroceder, girar a izquierda, girar a derecha) a 12 fps.
- Enrutamiento condicionado a acciones: la prediccion depende de la tecla pulsada en cada paso.
- Rollout autoregresivo de varios pasos sin re-sincronizacion (hasta decenas de pasos antes de degradarse).
- Re-sincronizacion manual con fotogramas reales (tecla espacio o "New room") para corregir la deriva.
- Inferencia en navegador mediante ONNX: `world_model.onnx` recibe `ctx` int64 [1, 7, 256], `fa` int64 [1, 8], `times` float32 [1, 8], `anchor` int64 [1, 256] y `anchor_time` float32 [1], y devuelve `next` int64 [1, 256]; `decoder.onnx` convierte 256 identificadores en RGBA [1, 64, 64, 4].
- No soporta tool calling, agentes, razonamiento simbolico ni capacidades multilingues.

## Casos de uso

- Prototipado de world models en investigacion: sirve como banco de pruebas de bajo coste para estudiar tokenizacion VQ-VAE, transformers espaciotemporales con RoPE 3D y decodificacion MaskGIT antes de escalar a entornos mayores.
- Simulacion interactiva de entornos discretos: permite controlar una sala 2D en tiempo real y comparar lado a lado la sala real y la "sonada" (`play_dream.py`) para medir la fidelidad de la dinamica aprendida.
- Demos web en navegador: los modelos ONNX (`world_model.onnx` de 39 MB y `decoder.onnx` de 6 MB) permiten ejecutar un paso de inferencia en cliente sin servidor GPU, util para articulos tecnicos y demostraciones de evaluacion.
- Investigacion en planificacion implícita: al disponer de un modelo que predice el siguiente estado dada una accion, puede usarse como nucleo de simulador para probar politicas sencillas sobre un entorno de baja dimension.
- Estudio de deriva en rollouts largos: la evaluacion documento error absoluto medio frente al fotograma congelado en horizontes de 1-10, 11-30 y 31+ pasos, por lo que es un caso de uso metodologico para medir acumulacion de error en modelos generativos de estado.
- Docencia y formacion en visión por computador y modelos generativos: el repositorio incluye scripts de juego, evaluacion y exportacion ONNX, con un pipeline reproducible en Kaggle con 2 T4.

## Benchmarks y rendimiento

El autor publica una evaluacion de error absoluto medio de pixel (escala 0-255, menor es mejor; decodificacion argmax en una pasada, sin re-sincronizacion tras el inicio) frente a un baseline de ultimo fotograma congelado, sobre 12 escenas retenidas de 60 pasos cada una:

| Pasos de sueno | Ultimo fotograma congelado | Modelo del mundo |
|---|---|---|
| 1-10 | 15,9 | 6,5 |
| 11-30 | 44,2 | 20,7 |
| 31+ | 54,4 | 33,2 |

No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar (MMLU, HumanEval, GSM8K u otras), al no ser un modelo de lenguaje.

## Requisitos de hardware

- Inferencia en GPU: el checkpoint `world_model.pt` ocupa 39 MB y el VQ-VAE 11 MB en PyTorch (float32); un modelo de 9,7 M de parametros cabe holgadamente en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) y tambien en CPU.
- Entrenamiento: documentado con 2 GPUs T4 en Kaggle (12.000 + 10.000 pasos), sin requerimientos especiales de memoria.
- Despliegue: PyTorch (`play_live.py`, `play_dream.py`, `eval_decoding.py`) y ONNX Runtime en navegador (`world_model.onnx` de 39 MB y `decoder.onnx` de 6 MB).
- Velocidad: 12 fps en el entorno de demo sobre CPU o GPU consumer; no se publican cifras de throughput ni latencia por paso.
- No requiere vLLM, TGI, llama.cpp ni Ollama, al no ser un modelo de lenguaje.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables con arquitectura y escala equivalentes (world models Genie-style de 9,7 M a 64x64). La informacion disponible solo incluye la comparacion interna frente al baseline de ultimo fotograma congelado de la tabla de benchmarks.

## Limitaciones y advertencias

- Alcance muy restringido: solo simula el entorno de juguete `FireflyRoom`, sala 2D de 64x64, con 5 acciones y 12 fps.
- Los rollouts acumulan error: la deriva y el "deshielo" de la imagen son evidentes tras unos segundos, por lo que se recomienda re-sincronizar (tecla espacio o "New room").
- El VQ-VAE y la dinamica se entrenaron por separado, por lo que el techo de reconstruccion del tokenizador limita todo lo que el modelo puede sonar.
- No soporta lenguaje natural, tool calling ni agentes; no es apto para aplicaciones de texto, vision general ni produccion fuera del entorno simulado.
- El repositorio registra 0 descargas y 0 "likes" en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de cambios, pero el modelo no incluye garantias ni datos de sesgo sistematico (no documentados).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeelContractor/lightroom-world-model
- Repositorio de codigo: https://github.com/theneelbuilds/computer_vision_recipes (directorio `world_model/lightroom`)
- Archivos clave del repo: `vqvae.pt`, `world_model.pt`, `world_model.onnx`, `decoder.onnx`, `rooms.json`, `dream_step_10000.mp4`
