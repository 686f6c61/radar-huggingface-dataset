# Mengmouxu/JAM-RoboTwin-Base

## Resumen

JAM-RoboTwin-Base es una política robótica (visión-lenguaje-acción) desarrollada por Mengmouxu para manipulación bimanual en el benchmark RoboTwin 2.0. El modelo recibe RGB de tres cámaras (cabeza y ambas muñecas), una instrucción en lenguaje natural y una referencia de comando previa, y produce trozos de 24 acciones bimanuales: deltas de pose de brazo en marco mundial y aperturas absolutas de pinza. Se distribuye como pesos EMA tras 200.000 lotes de entrenamiento con muestreo equilibrado entre escenas Clean y Randomized.

Técnicamente no es un modelo de lenguaje generativo, sino una política de imitación construida sobre un backbone visual DINOv3 (ViT-B/16) y un codificador de texto SigLIP base patch16-224. Su relevancia radica en que aborda el control bimanual de alta frecuencia con instrucciones lingüísticas y robustez a la randomización de dominio, un escenario donde muchas políticas entrenadas solo en simulación fallan al transferir.

El repositorio ocupa 1,9 GB y contiene pesos en formato PyTorch (checkpoint `.ckpt`) junto con las configuraciones de los backbones y el tokenizador en un directorio adyacente `backbones/`. La licencia es la de DINOv3, que restringe el uso comercial, mientras que SigLIP se distribuye bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción con backbone visual DINOv3 ViT-B/16 y codificador de texto SigLIP base patch16-224 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa una instrucción y una referencia de comando por chunk) |
| Tipos de cuantizacion | no disponible (pesos en precisión completa, sin variantes GGUF/cuantizadas publicadas) |
| Idiomas soportados | en, zh |
| Licencia | other (DINOv3 License), con componente SigLIP bajo Apache-2.0 |
| Formato de pesos | PyTorch checkpoint (`.ckpt`) con estadísticas de acción; backbones y tokenizador en directorio `backbones/` |

## Arquitectura y entrenamiento

La política combina un backbone visual derivado de DINOv3 (ViT-B/16, preentrenado en LVD-1689M) que procesa las tres vistas de cámara, y un codificador de texto SigLIP base patch16-224 que codifica la instrucción lingüística. La salida es un chunk de 24 objetivos bimanuales: los deltas de pose de brazo comparten la referencia al inicio del chunk y se decodifican a poses en marco mundial, mientras que las aperturas de pinza son valores absolutos. Esto reduce la carga de predicción y estabiliza el control de alta frecuencia.

El entrenamiento se realizó sobre el dataset TianxingChen/RoboTwin2.0 durante 200.000 lotes con muestreo equilibrado entre escenas Clean y Randomized, y los pesos publicados son la media móvil exponencial (EMA) del entrenamiento. No se documentan en la información disponible detalles sobre el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO; al tratarse de una política de imitación, es razonable que el objetivo sea de regresión supervisada sobre demostraciones, pero esto no se confirma en la model card.

## Capacidades

- Control bimanual de robots manipuladores a partir de tres vistas RGB (cabeza y muñecas).
- Seguimiento de instrucciones en lenguaje natural (inglés y chino) para tareas de manipulación.
- Predicción de chunks de 24 acciones con coherencia temporal dentro del chunk.
- Decodificación de deltas de pose de brazo a poses en marco mundial y aperturas absolutas de pinza.
- Robustez parcial a randomización de dominio gracias al entrenamiento con escenas Clean y Randomized.
- Ejecución en bucle cerrado (closed-loop) con referencia de comando previa.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM; no tiene modo thinking, visión general ni audio.

## Casos de uso

- Manipulación bimanual en simulación: el modelo ejecuta tareas como levantar botellas en RoboTwin 2.0, sirviendo como línea base para comparar políticas en el benchmark.
- Investigación en imitación visuomotora: permite reproducir experimentos con pesos EMA y receta de entrenamiento documentada en `config.json`.
- Evaluación de robustez a randomización: al haberse entrenado con escenas Clean y Randomized, es útil para estudiar la brecha sim-a-real en condiciones controladas.
- Desarrollo de pipelines de evaluación cerrada: el script `examples/rollout.sh` permite lanzar un episodio completo y generar vídeo de tres vistas para inspección cualitativa.
- Base para fine-tuning en nuevas tareas: el checkpoint incluye estadísticas de acción y backbones separados, lo que facilita adaptar la cabeza de acción a otros entornos.
- Prototipado de instrucciones en inglés y chino: útil para estudiar el efecto del idioma en el seguimiento de comandos dentro de RoboTwin.
- Comparación con políticas de referencia: sirve como baseline para medir mejoras en éxito de tarea y suavidad de trayectoria en manipulación bimanual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a la página de evaluación del repositorio, pero no incluye cifras de éxito, MMLU, HumanEval ni métricas comparables en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 1,9 GB, por lo que la inferencia en precisión completa requiere al menos unos pocos GB de VRAM, aunque la cifra exacta no se documenta.
- GPU recomendadas: no disponible; el ejemplo de carga usa `device="cuda:0"` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: probable en tarjetas con suficiente VRAM para un ViT-B/16 más la cabeza de acción, pero no confirmado en la información disponible.
- Opciones de despliegue: carga mediante `jam.checkpoint.load_model` en PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JAM-RoboTwin-Base | Política VLA bimanual (DINOv3 + SigLIP) | no disponible | no disponible | DINOv3 (other) | Hugging Face, 29 descargas |
| JAM-LIBERO-Small | Política VLA (variante Small) | no disponible | no disponible | no disponible | Hugging Face (enlace en model card) |
| Políticas de RoboTwin 2.0 de referencia | Políticas de imitación del benchmark | no disponible | no disponible | no disponible | Repositorio del benchmark |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia DINOv3: restringe el uso comercial; es necesario revisar `LICENSE-DINOv3.md` antes de cualquier despliegue productivo. El componente SigLIP es Apache-2.0.
- Ámbito limitado: es una política específica para RoboTwin 2.0 y manipulación bimanual; no es un modelo de propósito general ni un LLM.
- Idiomas: solo inglés y chino; no hay soporte documentado para castellano.
- Riesgo de fallo fuera de distribución: aunque se entrenó con randomización, no hay datos publicados sobre transferencia a robots reales.
- Sin cifras de benchmark publicadas en la información disponible, lo que impide validar su rendimiento frente a alternativas.
- Dependencia de calibración de cámaras y de la referencia de comando previa; errores en estas entradas pueden degradar la predicción de chunks.
- No se documentan sesgos específicos, pero al ser un modelo entrenado en simulación puede heredar sesgos de las demostraciones del dataset.
- Riesgo de alucinación en el sentido de acciones no válidas o inseguras: al ser una política de control, requiere límites de seguridad externos en cualquier despliegue físico.

## Enlaces

- Hugging Face: https://huggingface.co/Mengmouxu/JAM-RoboTwin-Base
- Página del proyecto: https://mengmouxu.github.io/Jam/
- Código: https://github.com/Mengmouxu/JAM
- Pesos JAM-LIBERO-Small: https://huggingface.co/Mengmouxu/JAM-LIBERO-Small
- Paper (arXiv): https://arxiv.org/abs/2612.10944
- Guía de instalación: https://github.com/Mengmouxu/JAM#1-installation
- Ejemplo de inferencia RoboTwin: https://github.com/Mengmouxu/JAM/blob/main/docs/model/README.md#predict-a-robotwin-chunk
- Evaluación en RoboTwin: https://github.com/Mengmouxu/JAM/blob/main/docs/evaluation.md#robotwin
- Configuración de entrenamiento: https://github.com/Mengmouxu/JAM/blob/main/configs/robotwin.yaml
- Licencia DINOv3: https://huggingface.co/Mengmouxu/JAM-RoboTwin-Base/blob/main/LICENSE-DINOv3.md
- Licencia SigLIP: https://huggingface.co/Mengmouxu/JAM-RoboTwin-Base/blob/main/LICENSE-SigLIP.txt
- Dataset RoboTwin 2.0: https://huggingface.co/datasets/TianxingChen/RoboTwin2.0
- Modelo base visual: https://huggingface.co/facebook/dinov3-vitb16-pretrain-lvd1689m
- Modelo base de texto: https://huggingface.co/google/siglip-base-patch16-224
