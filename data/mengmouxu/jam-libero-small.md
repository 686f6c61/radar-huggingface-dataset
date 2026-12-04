# Mengmouxu/JAM-LIBERO-Small

## Resumen

JAM-LIBERO-Small es una política robótica (vision-language-action, VLA) publicada por Mengmouxu que convierte dos vistas RGB (una externa y otra de muñeca) junto con una instrucción en lenguaje natural en secuencias de acciones de control. El modelo se ha entrenado sobre los cuatro suites del benchmark LIBERO y se distribuye como checkpoint de pesos EMA tras 16.000 lotes de entrenamiento. No es un modelo de lenguaje generalista: es un componente de control para manipulación robótica que combina un backbone visual DINOv3 ViT-S/16 con un codificador de texto SigLIP base.

El modelo resuelve el problema de mapear percepción visual y lenguaje a acciones motoras de 7 dimensiones, emitiendo chunks de 8 acciones por paso de inferencia. Su relevancia radica en que emplea backbones abiertos y bien documentados (DINOv3 y SigLIP) sobre un benchmark estandarizado de manipulación (LIBERO), lo que facilita la reproducibilidad y la comparación con otras políticas VLA.

El repositorio ocupa 0,8 GB e incluye pesos, estadísticas de acciones y configuraciones de los backbones. La licencia es la de DINOv3 (no comercial en sus términos habituales), lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política vision-language-action (VLA) con backbone visual DINOv3 ViT-S/16 y codificador de texto SigLIP base-patch16-224 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (instrucción de lenguaje + 2 vistas RGB; sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural; idioma no declarado) |
| Licencia | dinov3 (other), con componentes SigLIP bajo Apache-2.0 |
| Formato de pesos | checkpoint PyTorch (`model.ckpt`) con estadísticas de acciones y directorio `backbones/` |
| Dimension de acciones | 7 dimensiones por acción, chunks de 8 acciones |
| Entradas | Vista RGB externa, vista RGB de muñeca, instrucción de lenguaje |
| Dataset de entrenamiento | yuanty/LIBERO-fastwam (suites LIBERO) |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

JAM-LIBERO-Small es una política de imitación que fusiona percepción visual y lenguaje para producir acciones. El backbone visual deriva de DINOv3 ViT-S/16 (preentrenado en LVD-1689M), y el codificador de texto es SigLIP base-patch16-224, ambos congelados o adaptados según la receta de entrenamiento recogida en `configs/libero.yaml`. La política emite un chunk de 8 acciones de 7 dimensiones por inferencia, lo que reduce la frecuencia de decisión y suaviza el control.

El entrenamiento se realizó durante 16.000 lotes sobre los cuatro suites de LIBERO (Spatial, Object, Goal y Long), usando el dataset `yuanty/LIBERO-fastwam`. Los pesos publicados son la media móvil exponencial (EMA) del entrenamiento, práctica habitual para estabilizar políticas de imitación. No se documenta en la información disponible el uso de RLHF, DPO ni un número explícito de tokens o episodios de entrenamiento.

## Capacidades

- Control robótico de manipulación a partir de dos vistas RGB y una instrucción de lenguaje.
- Generación de chunks de 8 acciones de 7 dimensiones (típicamente posición y orientación del efector más pinza).
- Ejecución en bucle cerrado (closed-loop) sobre entornos LIBERO con MuJoCo 3.3.2.
- Condicionamiento por instrucciones en lenguaje natural mediante el codificador SigLIP.
- Evaluación reproducible en las cuatro suites de LIBERO (Spatial, Object, Goal, Long).
- Carga programática mediante `jam.checkpoint.load_model` con soporte de pesos EMA.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de referencia en LIBERO: ejecutar el rollout de ejemplo (`bash examples/rollout.sh libero`) para reproducir la tarea bowl-and-plate del suite Spatial y comparar políticas sobre un estado inicial oficial.
- Investigación en políticas VLA: usar el checkpoint como línea base para estudiar el efecto de cambiar el backbone visual (DINOv3) o el codificador de texto (SigLIP) en tareas de manipulación.
- Aprendizaje por imitación en laboratorio: reentrenar o afinar la política sobre demostraciones propias con la receta de `configs/libero.yaml`, aprovechando que los backbones están documentados y son abiertos.
- Prototipado de manipulación con dos cámaras: integrar el modelo en un entorno simulado con vista externa y de muñeca para validar pipelines de percepción-acción antes de transferir a hardware.
- Benchmarking interno de infraestructura: medir latencia y throughput de una política que emite chunks de 8 acciones, útil para dimensionar GPUs en despliegues de robótica.
- Docencia y divulgación: demostrar de forma reproducible cómo se compone una política VLA moderna (visión + lenguaje + acciones) sobre un benchmark estándar.
- Comparación de estrategias de control: contrastar el uso de chunks de acciones frente a control paso a paso en las mismas tareas de LIBERO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a la documentación de evaluación (`docs/evaluation.md#libero`), pero no incluye cifras de éxito por suite en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,8 GB e incluye backbones ViT-S/16 y SigLIP base, por lo que la inferencia en FP32 probablemente requiere varios GB, pero no se confirma.
- GPU recomendadas: no disponible. El ejemplo de carga usa `device="cuda:0"`.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño de los backbones (ViT-S y SigLIP base) es plausible que quepa en GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: carga nativa con el paquete `jam` (`load_model`), simulación con MuJoCo 3.3.2 y LIBERO. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone visual | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JAM-LIBERO-Small | Política VLA para LIBERO | DINOv3 ViT-S/16 + SigLIP | 2 vistas RGB + instrucción | dinov3 (other) | Hugging Face (20 descargas) |
| JAM-RoboTwin-Base | Política VLA para RoboTwin | no disponible | no disponible | no disponible | Hugging Face (enlazado por el autor) |
| Otras políticas VLA de LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar parámetros, rendimiento o contexto con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ámbito restringido: es una política entrenada específicamente para los suites de LIBERO; no es un modelo de propósito general y su transferencia a otros entornos no está validada.
- Licencia DINOv3: los términos de la licencia pueden restringir el uso comercial; es necesario revisar `LICENSE-DINOv3.md` antes de desplegar en producción. El componente SigLIP es Apache-2.0.
- Idiomas: no se declara qué idiomas admiten las instrucciones de lenguaje; el comportamiento multilingüe es desconocido.
- Sin datos de benchmarks publicados en la información disponible: no es posible afirmar tasas de éxito ni comparar rendimiento de forma cuantitativa.
- Riesgo de sobreajuste al benchmark: al entrenarse solo en LIBERO, el modelo puede fallar ante variaciones de iluminación, cámaras o tareas fuera de distribución.
- Dependencia de la simulación: el flujo de ejecución documentado requiere MuJoCo 3.3.2 y el entorno LIBERO; el uso en robot real no está documentado.
- Repositorio con pocas descargas (20) y sin likes: ecosistema de validación limitado, lo que reduce la evidencia externa sobre su robustez.
- No se documentan sesgos sociales ni de alucinación en el sentido de modelos de lenguaje; el riesgo principal es el fallo de control y la acumulación de error en bucle cerrado.

## Enlaces

- Hugging Face: https://huggingface.co/Mengmouxu/JAM-LIBERO-Small
- Página del proyecto: https://mengmouxu.github.io/Jam/
- Código: https://github.com/Mengmouxu/JAM
- Pesos base RoboTwin: https://huggingface.co/Mengmouxu/JAM-RoboTwin-Base
- Guía de instalación: https://github.com/Mengmouxu/JAM#1-installation
- Evaluación en LIBERO: https://github.com/Mengmouxu/JAM/blob/main/docs/evaluation.md#libero
- Configuración de entrenamiento: https://github.com/Mengmouxu/JAM/blob/main/configs/libero.yaml
- Licencia DINOv3: https://huggingface.co/Mengmouxu/JAM-LIBERO-Small/blob/main/LICENSE-DINOv3.md
- Licencia SigLIP: https://huggingface.co/Mengmouxu/JAM-LIBERO-Small/blob/main/LICENSE-SigLIP.txt
- Backbone visual: https://huggingface.co/facebook/dinov3-vits16-pretrain-lvd1689m
- Codificador de texto: https://huggingface.co/google/siglip-base-patch16-224
- Dataset: https://huggingface.co/datasets/yuanty/LIBERO-fastwam
