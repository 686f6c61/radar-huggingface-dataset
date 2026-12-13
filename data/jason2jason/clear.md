# Jason2Jason/CLEAR

## Resumen

CLEAR (Combining Scene Changes and Action Trajectories for Robot Control) es un modelo de visión-lenguaje-acción (VLA) orientado al control de robots manipuladores, desarrollado por el autor independiente Jason2Jason. El modelo combina dos representaciones complementarias: una representación de cambios de escena regularizada geométricamente y una representación de trayectorias de acción condicionada por el efecto, sobre las que se aplica una política de robot basada en flow matching. La implementación se apoya en LaWAM, Qwen3-VL-2B-Instruct y DINOv3 ViT-B/16 como componentes base.

El modelo se publica con checkpoints completos para dos benchmarks de manipulación robótica: LIBERO y RoboTwin. Según la model card, los resultados reportados en el artículo asociado son del 99,1 % de éxito medio en LIBERO, 93,86 % en RoboTwin clean y 90,92 % en RoboTwin randomized. Estos son resultados de la tabla principal del artículo, no una reevaluación realizada durante la publicación del bundle.

La relevancia de CLEAR reside en su enfoque híbrido: separa la percepción del cambio de escena (qué cambia en el entorno tras una acción) de la generación de la trayectoria motora, y utiliza un experto de flujo para producir acciones densas. El bundle publicado incluye políticas completas, profesores de efecto y ActionVAE, con hashes SHA-256 verificables en un manifiesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: VLM (Qwen3-VL-2B-Instruct) + encoder visual DINOv3 ViT-B/16 + política de flow matching sobre ActionVAE condicionada por efecto |
| Parametros totales | no disponible (repo de 30,5 GB con múltiples checkpoints) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | other (dinov3-and-upstream-model-terms; componentes DINOv3 bajo LICENSE-DINOv3.md, Qwen3-VL y LaWAM bajo términos upstream, texto Apache-2.0 incluido) |
| Formato de pesos | PyTorch (state dictionaries `.pt`; profesores en serialización Lightning original) |

## Arquitectura y entrenamiento

CLEAR articula tres piezas. Primero, un profesor de efecto regularizado geométricamente que aprende representaciones de cambios de escena a partir de DINOv3 ViT-B/16 y del VLM Qwen3-VL-2B-Instruct. Segundo, un ActionVAE condicionado por efecto que codifica trayectorias de acción densas. Tercero, una política de robot basada en flow matching que genera las acciones desplegadas. La decodificación final de acciones la realiza el experto de flujo, aunque los parámetros del decodificador del ActionVAE permanecen en el grafo completo por compatibilidad estricta de checkpoint.

El entrenamiento se organiza en fases (la model card menciona fase E y pasos locales concretos por benchmark). Para LIBERO se publica la política en el paso 13.500, el profesor de efecto en la época 39 y el ActionVAE en el paso 9.889. Para RoboTwin, la política está en el paso 28.500, el profesor en la época 9 y el ActionVAE en el paso 10.000. La model card advierte de una discrepancia de procedencia en el calendario de entrenamiento de RoboTwin: el registro de artefactos indica 4k/16k/30k y selección del ActionVAE en el paso 10.000, mientras que el suplemento del artículo indica 8k/12k/30k y paso 5.000; los artefactos originales no se han alterado. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de los benchmarks LIBERO y RoboTwin.

## Capacidades

- Control robótico de manipulación: genera trayectorias de acción densas para tareas de manipulación en los entornos LIBERO y RoboTwin.
- Percepción de cambios de escena: representa explícitamente las diferencias visuales entre estados antes y después de una acción, regularizadas geométricamente.
- Modelado de efectos de acción: condiciona la generación de trayectorias al efecto esperado sobre la escena.
- Generación de acciones por flow matching: produce acciones continuas mediante un experto de flujo.
- Integración visión-lenguaje: hereda del VLM base Qwen3-VL-2B-Instruct la capacidad de procesar instrucciones en lenguaje natural junto con observaciones visuales.
- Despliegue como servidor de política: incluye un servidor de inferencia (`deployment.model_server.server_policy`) que expone la política por puerto.
- Soporte de dos benchmarks con bundles separados: LIBERO y RoboTwin, seleccionables por argumento.
- Idioma: únicamente inglés según la model card.

## Casos de uso

- Manipulación robótica en laboratorio con LIBERO: el bundle `libero/policy/` permite evaluar y desplegar la política entrenada en tareas de manipulación del benchmark LIBERO, con un servidor de política listo para recibir observaciones y devolver acciones.
- Manipulación bimanual y de precisión con RoboTwin: el bundle `robotwin/policy/` está pensado para tareas del benchmark RoboTwin, incluyendo la variante randomized, útil para estudiar robustez ante cambios de apariencia y disposición de objetos.
- Investigación en representaciones de cambio de escena: los profesores de efecto publicados (`libero/effect/`, `robotwin/effect/`) permiten analizar cómo se codifican las diferencias visuales y reutilizarlas en nuevos experimentos de percepción para control.
- Estudio de políticas generativas con flow matching: el ActionVAE condicionado por efecto y el experto de flujo sirven como base para comparar métodos de generación de trayectorias frente a políticas deterministas o de difusión.
- Reproducción de resultados de artículo: los checkpoints con hashes SHA-256 verificables en `manifest.json` permiten reproducir las cifras reportadas (99,1 % LIBERO, 93,86 % RoboTwin clean, 90,92 % RoboTwin randomized) bajo las condiciones del artículo.
- Desarrollo de pipelines de evaluación de VLA: el servidor de política y la estructura de bundle con estadísticas de dataset, normalización de estado de entrada y configuración de arquitectura facilitan integrar CLEAR en arneses de evaluación automatizados.
- Base para fine-tuning en tareas reales: aunque los checkpoints de tareas del mundo real no se incluyen en este bundle inicial, la política y el ActionVAE publicados pueden servir de inicialización para adaptaciones posteriores.

## Benchmarks y rendimiento

Resultados reportados en el artículo asociado, según la model card (no reevaluados en esta publicación):

| Benchmark | Metrica | Resultado |
|---|---|---|
| LIBERO | Éxito medio | 99,1 % (99,05 % sin redondear) |
| RoboTwin | Éxito clean | 93,86 % |
| RoboTwin | Éxito randomized | 90,92 % |

No se han publicado en la información disponible resultados desglosados por tarea ni comparaciones numéricas con modelos alternativos dentro de la propia model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo ocupa 30,5 GB e incluye múltiples checkpoints (políticas, profesores y ActionVAE); para inferencia solo se necesita el bundle de política seleccionado, pero no se detalla su tamaño individual.
- GPU recomendadas: no disponibles en la información proporcionada. El modelo base Qwen3-VL-2B-Instruct es de 2B parámetros, lo que sugiere que la política puede ejecutarse en GPUs de gama alta de consumo, pero no hay confirmación del autor.
- ¿Cabe en GPU de consumo? No confirmado; dependerá del bundle de política y del VLM base. El VLM de 2B es manejable en GPUs consumer, pero el grafo completo con ActionVAE y componentes adicionales puede requerir más memoria.
- Opciones de despliegue: servidor propio incluido en el repositorio de código (`deployment.model_server.server_policy`), con `--ckpt_path` y `--port`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisitos adicionales: es necesario descargar Qwen3-VL-2B-Instruct y DINOv3 ViT-B/16 desde sus publicadores y configurar `CLEAR_QWEN_PATH` y `CLEAR_DINO_PATH`. Los profesores son opcionales para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CLEAR | no disponible (base VLM 2B + DINOv3 ViT-B/16) | no disponible | LIBERO 99,1 %; RoboTwin clean 93,86 %; randomized 90,92 % | other (DINOv3 + upstream) | Hugging Face + GitHub |
| Qwen3-VL-2B-Instruct | 2B | no disponible en esta ficha | no aplica (VLM general, no política robótica) | términos upstream Qwen | Hugging Face |
| LaWAM | no disponible | no disponible | no disponible | términos upstream | no disponible en esta ficha |

No se dispone en la información proporcionada de comparaciones directas con otras políticas VLA (por ejemplo, OpenVLA, π0 o RT-2) ni de sus cifras en LIBERO o RoboTwin, por lo que la comparativa numérica queda limitada a los datos del propio CLEAR.

## Limitaciones y advertencias

- Los resultados reportados (99,1 % LIBERO, 93,86 % RoboTwin clean, 90,92 % randomized) provienen de la tabla principal del artículo y no han sido reevaluados durante esta publicación.
- Existe una discrepancia documentada entre el calendario de entrenamiento de RoboTwin registrado en los artefactos (4k/16k/30k, ActionVAE en paso 10.000) y el suplemento del artículo (8k/12k/30k, paso 5.000); los artefactos no se han modificado para ocultarla.
- Los checkpoints de tareas del mundo real no están incluidos en este bundle inicial; el alcance se limita a LIBERO y RoboTwin.
- Idioma soportado: únicamente inglés según la model card.
- Licencia restrictiva: los componentes derivados de DINOv3 se rigen por `LICENSE-DINOv3.md`; Qwen3-VL y LaWAM conservan sus términos upstream. La licencia MIT del código no relicencia los pesos del modelo, por lo que el uso comercial requiere revisar los términos de cada componente.
- La inferencia requiere descargar y aceptar los términos de Qwen3-VL y DINOv3 por separado.
- Algunos archivos de procedencia y configuración archivados conservan rutas históricas como parte de su identidad de hash; las configuraciones públicas de política usan rutas relocalizables `repo://` y `bundle://`, lo que puede complicar la portabilidad si no se mantiene la estructura del bundle.
- El decodificador del ActionVAE permanece en el grafo por compatibilidad estricta, aunque las acciones desplegadas las genera el experto de flujo; esto puede inducir a error al inspeccionar el checkpoint.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo de control robótico, el riesgo principal es la ejecución de acciones incorrectas en entornos no vistos, no la generación de texto.
- No se proporcionan datos sobre latencia, throughput ni requisitos mínimos de VRAM, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jason2Jason/CLEAR
- Código, instalación y evaluación: https://github.com/Jason2Wang07/CLEAR
- Licencia DINOv3: https://huggingface.co/Jason2Jason/CLEAR/blob/main/LICENSE-DINOv3.md
- Modelo base Qwen3-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Modelo base DINOv3 ViT-B/16: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
