# Mengmouxu/JAM-LIBERO-Small

## Resumen

JAM-LIBERO-Small es una política robótica (visión-lenguaje-acción, VLA) publicada por el desarrollador Mengmouxu bajo el paraguas del proyecto JAM. Convierte una vista RGB externa, una vista RGB de muñeca y una instrucción en lenguaje natural en un bloque de ocho controles de 7 dimensiones, es decir, una secuencia de acciones motrices para un brazo robótico. No es un modelo de lenguaje generativo, sino un modelo de control entrenado específicamente para las cuatro suites del benchmark LIBERO de manipulación.

El modelo parte de un backbone visual DINOv3 (facebook/dinov3-vits16-pretrain-lvd1689m) y de un codificador de texto SigLIP (google/siglip-base-patch16-224), ambos preentrenados. Sobre esa base, el autor ha ajustado una cabeza de política que emite acciones en formato de chunk de ocho pasos. Los pesos publicados corresponden a la media móvil exponencial (EMA) de 16.000 lotes de entrenamiento sobre LIBERO.

Es relevante ahora porque LIBERO se ha consolidado como referencia para evaluar políticas de manipulación con instrucciones lingüísticas, y este checkpoint ofrece un punto de partida reproducible (con script de rollout y configuración de entrenamiento publicados) para investigadores que quieran evaluar o reajustar políticas VLA ligeras sin partir de cero.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción sobre backbone visual DINOv3 ViT-S/16 y codificador de texto SigLIP base patch16-224 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: dos imágenes RGB más una instrucción de lenguaje; salida: chunk de 8 acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de LIBERO están en inglés) |
| Licencia | other (DINOv3 license); el codificador SigLIP se distribuye bajo Apache-2.0 |
| Formato de pesos | checkpoint PyTorch (.ckpt) con estadísticas de acción; directorio `backbones/` adyacente con configuraciones y tokenizador |

## Arquitectura y entrenamiento

La política combina un backbone visual DINOv3 ViT-S/16, que procesa la vista RGB externa y la vista de muñeca, con un codificador de texto SigLIP base patch16-224 que procesa la instrucción en lenguaje natural. La salida es un chunk de ocho acciones de 7 dimensiones, una formulación típica de políticas de imitación tipo action chunking que reduce la acumulación de error en horizontes largos.

El entrenamiento se realizó sobre el dataset yuanty/LIBERO-fastwam, que cubre las cuatro suites de LIBERO (Spatial, Object, Goal y Long). Los pesos publicados son los EMA tras 16.000 lotes. No se detalla en la información disponible el número de tokens vistos, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; en robótica de manipulación lo habitual es entrenamiento por imitación supervisada, pero el autor no lo confirma explícitamente en la model card.

## Capacidades

- Control robótico de manipulación: genera secuencias de acciones de 7 dimensiones a partir de observaciones visuales y una instrucción.
- Fusión multimodal de dos vistas RGB (externa y de muñeca) con texto.
- Seguimiento de instrucciones en lenguaje natural para tareas de manipulación (por ejemplo, colocar un cuenco en un plato).
- Ejecución en bucle cerrado mediante el script de rollout incluido.
- Carga programática en Python con soporte de pesos EMA.
- Evaluación reproducible en las cuatro suites de LIBERO.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de referencia en LIBERO: usar el checkpoint como línea base para comparar nuevas políticas VLA en las suites Spatial, Object, Goal y Long, aprovechando la configuración de entrenamiento publicada.
- Reajuste fino para tareas propias: partir de los pesos EMA y adaptarlos a un conjunto reducido de demostraciones de un brazo robótico con cámaras externa y de muñeca.
- Prototipado de pipelines de imitación: integrar el modelo en un bucle de simulación MuJoCo 3.3.2 para validar arquitecturas de action chunking antes de pasar a hardware.
- Investigación en fusión viso-lenguaje: estudiar cómo DINOv3 y SigLIP se combinan para condicionar acciones, sustituyendo uno de los backbones por alternativas.
- Docencia y reproducción: el script `examples/rollout.sh libero` permite reproducir un episodio cerrado desde el primer estado inicial oficial de la tarea bowl-and-plate, útil para demostraciones.
- Benchmarking de hardware: medir latencia y throughput de una política VLA ligera en GPUs de consumo antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a la página de evaluación de LIBERO del repositorio, pero no incluye cifras de éxito por suite ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,8 GB, lo que sugiere que el checkpoint cabe holgadamente en GPUs de consumo, pero no se confirma el pico de memoria en ejecución.
- GPU recomendadas: no disponible; por el tamaño del backbone (ViT-S/16 más SigLIP base) es plausible que funcione en RTX 3060/4060 o superiores, aunque el autor no lo especifica.
- Cabe en GPU de consumo: probablemente sí, sin datos oficiales.
- Opciones de despliegue: carga nativa en PyTorch (`jam.checkpoint.load_model`), simulación con MuJoCo 3.3.2 y el script de rollout del repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JAM-LIBERO-Small | Política VLA para LIBERO | DINOv3 ViT-S/16 + SigLIP | 2 vistas RGB + texto | other (DINOv3) | Hugging Face |
| JAM-RoboTwin-Base | Política VLA para RoboTwin | no disponible | no disponible | no disponible | Hugging Face (Mengmouxu) |
| Políticas VLA de referencia (p. ej. OpenVLA, π0) | Políticas VLA generales | variables | variables | variables | no verificadas en esta búsqueda |

No se dispone de datos numéricos comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: entrenado para las cuatro suites de LIBERO; el rendimiento fuera de ese dominio no está caracterizado.
- Sin métricas publicadas: no hay tasas de éxito ni comparaciones que permitan juzgar su calidad frente a alternativas.
- Dependencia de simulación: el flujo documentado usa MuJoCo 3.3.2; el traslado a hardware real no está validado.
- Idiomas: las instrucciones de LIBERO están en inglés; no se documenta soporte multilingüe.
- Licencia: hereda la licencia DINOv3 (marcada como "other"), lo que puede imponer restricciones al uso comercial; conviene revisar LICENSE-DINOv3.md antes de desplegar.
- Riesgo de alucinación: en políticas de imitación se traduce en acciones fuera de distribución ante escenas no vistas; no hay evaluación de robustez publicada.
- Sesgos: no documentados; el dataset LIBERO tiene una distribución acotada de objetos y tareas.
- Reproducibilidad: requiere descargar el checkpoint y los backbones adyacentes; la versión de MuJoCo y las dependencias deben coincidir con la guía de instalación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mengmouxu/JAM-LIBERO-Small
- Página del proyecto: https://mengmouxu.github.io/Jam/
- Código: https://github.com/Mengmouxu/JAM
- Pesos base RoboTwin: https://huggingface.co/Mengmouxu/JAM-RoboTwin-Base
- Paper (arXiv): https://arxiv.org/abs/2612.10944
- Guía de instalación: https://github.com/Mengmouxu/JAM#1-installation
- Evaluación en LIBERO: https://github.com/Mengmouxu/JAM/blob/main/docs/evaluation.md#libero
- Configuración de entrenamiento: https://github.com/Mengmouxu/JAM/blob/main/configs/libero.yaml
- Licencia DINOv3: https://huggingface.co/Mengmouxu/JAM-LIBERO-Small/blob/main/LICENSE-DINOv3.md
- Licencia SigLIP: https://huggingface.co/Mengmouxu/JAM-LIBERO-Small/blob/main/LICENSE-SigLIP.txt
- Dataset: https://huggingface.co/datasets/yuanty/LIBERO-fastwam
- Backbone visual: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Codificador de texto: https://huggingface.co/google/siglip-base-patch16-224
