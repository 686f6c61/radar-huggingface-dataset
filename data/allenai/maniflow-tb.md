# allenai/maniflow-tb

## Resumen

ManiFlow-tb es el modelo de accion de bajo nivel del proyecto ToyBlocks de Allen Institute for AI (AI2), un sistema de manipulacion robotica para apilar bloques sobre una mesa. Se trata de un modelo de difusion basado en flow matching con consistencia (consistency training) que genera trayectorias de accion continuas para un brazo Franka en simulacion, cubriendo habilidades de pick-and-place, volteo y rotacion de bloques. No es un modelo de lenguaje: es una politica visuomotora que consume imagenes RGB (o RGB-D), el estado del robot y el nombre de la tarea, y produce chunks de acciones de 9 dimensiones.

El repositorio publica dos checkpoints: una variante RGB de 322,5 M de parametros y una variante RGBD de 324,0 M que anade mapas de puntos de profundidad. Ambos se entrenaron con 200.000 pasos sobre datos simulados de Franka generados por ToyBlocks, en tres niveles de dificultad (Easy, Medium, Hard). La relevancia actual reside en que demuestra un pipeline completo y reproducible de robot learning open source (datos, entrenamiento, servidor de politicas y evaluacion) con licencia Apache 2.0, y reporta transferencia zero-shot a un brazo FR3 fisico con pinza Robotiq.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ManiFlowMultiModal con cabeza de accion DiTX (12 capas, 8 cabezas, ancho 768); flow matching con consistency training |
| Parametros totales | 322,5 M (RGB) / 324,0 M (RGBD) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; horizonte de prediccion de 50 pasos, chunk de 25 acciones ejecutadas |
| Tipos de cuantizacion | no disponible; pesos almacenados en bf16 |
| Idiomas soportados | no disponible (entrada de tarea via T5-small en modo `action_only`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo combina un encoder visual CLIP ViT-B/16 (imagenes frontales y de pinza a 224 x 224), un encoder de texto T5-small para el nombre de la tarea y un estado del robot de 9 dimensiones. La cabeza de accion DiTX (12 capas, 8 cabezas, ancho 768) genera un chunk de 25 acciones absolutas de 9 dimensiones mediante flow matching con consistency training, usando 12 pasos de integracion en inferencia. La ultima dimension codifica el modo de reproduccion (1 play, 0 pausa, -1 habilidad terminada), entrenado con `pause_on_attempt: true`, y debe realimentarse al modelo cuando vale 1 o 0. La variante RGBD anade mapas de puntos de 224 x 224 construidos con las intrinsecas de camara, normalizados a cotas fijas y codificados por el encoder RGB compartido como tokens adicionales.

El entrenamiento usa tres datasets LeRobot de ToyBlocks (`Easy/Train`, `Medium/Train`, `Hard/Train`) con 200.000 pasos en 8 GPU, batch por dispositivo de 128, AdamW (lr 1e-4, betas 0.9/0.95, weight decay 1e-3), schedule coseno con 500 pasos de warmup y precision mixta bf16. Los pesos publicados son los online (no EMA) del paso final. La variante RGBD anade aumento por camara con intrinsecas corregidas por recorte, 1 % de ruido en intrinsecas, 10 % de dropout de profundidad por camara y elimina la rotacion aleatoria. Los pesos RGB se actualizaron en diciembre de 2026 respecto a la primera release de noviembre de 2026 (revision `1e8385f`), eliminando dos filtros de muestras (saltos de articulaciones, rotaciones pequenas).

## Capacidades

- Generacion de trayectorias de accion continuas para manipulacion de bloques en mesa (pick-and-place, flip, rotate).
- Apilado de tres bloques con 9 habilidades distintas evaluadas.
- Condicionamiento multimodal: imagenes RGB frontales y de pinza, estado del robot de 9 dimensiones, nombre de tarea y token de mapa de calor objetivo inyectado por la politica de alto nivel.
- Variante RGBD con mapas de puntos derivados de profundidad y intrinsecas de camara.
- Control de modo de reproduccion (play/pausa/fin de habilidad) integrado en la accion.
- Inferencia con 12 pasos de integracion gracias al consistency training del flow matching.
- No dispone de generacion de texto, razonamiento simbolico, tool calling ni capacidades multilingues: es exclusivamente una politica robotica.

## Casos de uso

- Apilado de bloques en simulacion: el modelo ejecuta las 9 habilidades de ToyBlocks sobre un brazo Franka simulado, con 82,9 % de exito (RGB) y 87,7 % (RGBD) cuando las colisiones con otros bloques cuentan como fallo.
- Transferencia zero-shot a hardware real: la politica RGB se evaluo sin ajuste sobre un FR3 fisico con pinza Robotiq, lo que permite prototipar tareas de manipulacion antes de invertir en datos reales.
- Generacion de datos sinteticos para entrenamiento: al integrarse en el servidor de politicas de ToyBlocks, puede usarse para rodar episodios y ampliar datasets LeRobot con trayectorias etiquetadas.
- Investigacion en flow matching para robotica: el codigo de entrenamiento (`scripts/train_maniflow.py`) y las configuraciones permiten reproducir el entrenamiento y comparar variantes RGB frente a RGBD.
- Benchmark de politicas de manipulacion: el layout del repositorio (`config.yaml`, `stats.json`, `checkpoints/`) esta pensado para que ToyBlocks lo cargue directamente y sirva como linea base frente a otros metodos.
- Control jerarquico con politica de alto nivel: el modelo acepta un token de mapa de calor objetivo, lo que permite conectarlo a un planificador que decida que bloque mover y delegue la ejecucion de bajo nivel en ManiFlow-tb.
- Estudio de ablacion de profundidad: comparar RGB (322,5 M) y RGBD (324,0 M) bajo el mismo optimizador y numero de pasos aisla el efecto de la informacion de profundidad en el exito de la tarea.

## Benchmarks y rendimiento

| Metrica | RGB | RGBD |
|---|---|---|
| Exito en simulacion (9 habilidades, colisiones = fallo) | 82,9 % | 87,7 % |
| Evaluacion real zero-shot (FR3 + Robotiq) | reportada en la model card, cifra no disponible en el extracto | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a un modelo de accion robotica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 322,5 M de parametros en bf16 los pesos ocupan aproximadamente 0,65 GB, mas el encoder CLIP ViT-B/16, T5-small y las activaciones de la cabeza DiTX.
- GPU recomendadas: no disponible; el entrenamiento se realizo en 8 GPU con batch por dispositivo de 128, lo que sugiere aceleradores de datacenter (A100/H100) para entrenar, aunque la inferencia es mucho mas ligera.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de pesos, aunque la model card no lo confirma.
- Opciones de despliegue: el servidor de politicas de ToyBlocks (`scripts/launch_eval.py --policy maniflow`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la inferencia usa 12 pasos de integracion por chunk de 25 acciones.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| ManiFlow-tb (RGB) | 322,5 M | RGB + estado + tarea + heatmap | Apache 2.0 | Hugging Face |
| ManiFlow-tb (RGBD) | 324,0 M | RGB-D + intrinsecas + estado + tarea + heatmap | Apache 2.0 | Hugging Face |
| Otros modelos de manipulacion (p. ej. HVLA referenciado en el codigo de ToyBlocks) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado solo con bloques sobre mesa en simulacion; no se garantiza generalizacion a otros objetos, escenas o brazos sin ajuste.
- La evaluacion real zero-shot sobre FR3 se describe en la model card, pero la cifra concreta no esta disponible en el extracto proporcionado.
- La dimension de modo de reproduccion debe realimentarse correctamente al modelo cuando vale 1 o 0; un manejo incorrecto degrada la ejecucion.
- Los pesos RGB se actualizaron en diciembre de 2026 y sustituyen a la release de noviembre (`1e8385f`); resultados reproducidos con la version antigua pueden no coincidir.
- La variante RGBD requiere intrinsecas de camara correctas y mapas de puntos normalizados a cotas fijas; errores de calibracion afectan a la entrada.
- No hay informacion sobre sesgos, alucinacion o soporte multilingue porque el modelo no genera lenguaje.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; revisar los terminos de los componentes de terceros (CLIP, T5) si se redistribuye.

## Enlaces

- Hugging Face: https://huggingface.co/allenai/maniflow-tb
- Blog de ToyBlocks: https://allenai.org/blog/toyblocks
- Codigo de ToyBlocks: https://github.com/allenai/toyblocks
- Codigo de entrenamiento de ManiFlow: https://github.com/allenai/maniflow-tb
- Dataset ToyBlocks: https://huggingface.co/datasets/allenai/toyblocks-data
