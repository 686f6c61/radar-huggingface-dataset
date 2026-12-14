# KCS97/PCM-world

## Resumen

PCM-World es un conjunto de pesos LoRA que implementa un modelo de mundo (world model) orientado a la generacion de video de largo horizonte con consistencia espacial. Lo desarrolla el laboratorio BAIKLAB de la Universidad de Hanyang y se publica bajo el identificador KCS97/PCM-world en Hugging Face. El modelo resuelve un problema concreto de los generadores de video interactivos: cuando la camara vuelve a un lugar ya visitado, los modelos convencionales tienden a "olvidar" como era esa zona y generan geometria inconsistente. PCM-World mantiene una nube de puntos 3D en linea de todo lo generado hasta el momento y condiciona cada nuevo clip a renderizaciones de esa memoria, de modo que un lugar se ve igual al revisitarlo.

Tecnicamente no es un modelo autonomo, sino un adaptador LoRA sobre el backbone Wan2.2-TI2V-5B (un DiT de 5.000 millones de parametros para text/image-to-video) combinado con la rama de control del modelo Spatia (arXiv:2512.15716). El repositorio redistribuye unicamente los pesos LoRA y una distribucion de acciones aprendida; el modelo base y la rama de control deben descargarse de sus fuentes originales. El paquete incluye dos variantes: una LoRA de 40 pasos (rank 32) y una LoRA estudiante de 4 pasos (rank 128) destilada con DMD que acelera la generacion.

La relevancia actual radica en su enfoque de "memoria geometrica explicita" para world models interactivos: control por teclado (WASD/JL), consistencia en revisitas y una velocidad de 1,05 FPS a 153 frames en una H200 con la variante de 4 pasos, lo que lo situa en el terreno practico para prototipos de entornos navegables generados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) Wan2.2-TI2V-5B + rama de control Spatia + LoRA; memoria de nube de puntos 3D en linea |
| Parametros totales | 5.000 millones en el backbone (no se redistribuye); LoRA T1 de ~322,5 MB y LoRA estudiante de ~1,29 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; genera clips de 153 frames por defecto (secuencia `A*76,D*76`) |
| Tipos de cuantizacion | no disponible (pesos LoRA en float32) |
| Idiomas soportados | no disponible |
| Licencia | por anunciar ("to be announced"); el modelo base y Spatia tienen sus propias licencias |
| Formato de pesos | safetensors (LoRA en formato DiffSynth, claves `pipe.dit.blocks.N...lora_A/B.default.weight`) y `.pt` para `motion_prior.pt` |

## Arquitectura y entrenamiento

PCM-World se construye sobre Wan2.2-TI2V-5B, un transformer de difusion (DiT) para generacion de video a partir de imagen y texto, al que se anade la rama de control de Spatia. La innovacion central es un bucle de memoria: durante la generacion se mantiene una nube de puntos 3D en linea construida con reconstruccion MapAnything a partir de los frames ya generados; cada nuevo clip se condiciona a renderizaciones de esa nube, lo que impone consistencia geometrica entre segmentos y permite que la camara regrese a lugares previos sin deriva visual.

El entrenamiento se articula en dos etapas. La LoRA T1 (rank 32) se aplica en cada clip y corresponde al modelo de 40 pasos. Sobre ella se entrena una LoRA estudiante de 4 pasos (rank 128) mediante destilacion DMD (Distribution Matching Distillation) por rondas, inicializada desde el propio profesor, lo que reduce el coste de inferencia aproximadamente a la cuarta parte en pasos. Ademas se aprende `motion_prior.pt`, una distribucion de acciones que mapea pulsaciones de teclado a trayectorias de camara, utilizable con `--action prior` para muestrear movimientos plausibles. No se detallan en la informacion disponible el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de video condicionada por imagen y texto (image-to-video) con control explicito de camara.
- Control interactivo por teclado: W/S avance/retroceso, A/D izquierda/derecha, J/L giro izquierda/derecha, `-` inactivo, y sintaxis `K*n` para mantener una tecla n frames.
- Consistencia de largo horizonte y en revisitas gracias a la memoria de nube de puntos 3D.
- Generacion rapida en 4 pasos (variante estudiante) frente a 40 pasos de la variante T1.
- Muestreo de trayectorias de camara a partir de una distribucion de acciones aprendida (`--action prior`).
- Produccion de clips de 153 frames por invocacion (segun el ejemplo de la model card).
- No se documentan capacidades de tool calling, agentes, vision general, audio ni razonamiento multi-paso fuera del bucle de generacion de video.

## Casos de uso

- Prototipado de entornos navegables: un desarrollador introduce una imagen de escena y genera un recorrido controlado por teclado, usando la memoria de nube de puntos para que el entorno mantenga coherencia al girar y volver sobre los pasos.
- Previsualizacion arquitectonica o de interiores: a partir de un render o foto, generar un paseo virtual con camara controlada y consistencia geometrica en revisitas, util para presentar espacios antes de construirlos.
- Generacion de datos sinteticos para percepcion: producir secuencias de video con trayectorias de camara conocidas y geometria consistente para entrenar o evaluar modelos de odometria visual y SLAM.
- Investigacion en world models: servir como baseline reproducible (pesos LoRA publicos) para experimentar con memoria geometrica, destilacion DMD y control interactivo sobre Wan2.2.
- Creacion de contenido para videojuegos o cinematica: generar clips de 153 frames con movimientos de camara dictados por teclas, integrables en pipelines de previsualizacion.
- Demos interactivas de generacion de video: con la variante de 4 pasos (1,05 FPS en H200) es viable construir prototipos de exploracion en tiempo casi real sobre una GPU de datacenter.
- Evaluacion comparativa de metodos de consistencia: los protocolos de revisita (Revisit Match Accuracy, PSNR_C, LPIPS_C) permiten medir mejoras frente a Spatia u otros modelos de mundo.

## Benchmarks y rendimiento

Medias sobre 100 casos por protocolo, mismos casos y semillas. Baseline: checkpoint publico de Spatia con el codigo oficial.

| Metrica | Spatia (ckpt publico) | 40 pasos (T1) | 4 pasos (T1 + T) |
|---|---:|---:|---:|
| Long-horizon PSNR_C, 6 clips (dB) ↑ | 15,40 | **19,47** | 18,79 |
| Revisit Match Accuracy ↑ | 0,311 | 0,538 | **0,745** |
| Revisit PSNR_C (dB) ↑ | 16,31 | **19,62** | 19,22 |
| Revisit LPIPS_C ↓ | 0,424 | 0,238 | **0,222** |
| RealEstate10K PSNR (dB) ↑ | 16,99 | 17,56 | **18,50** |
| RealEstate10K SSIM ↑ | 0,576 | 0,600 | **0,631** |
| RealEstate10K LPIPS ↓ | 0,299 | 0,280 | **0,258** |
| Velocidad de generacion, 153 frames en una H200 (FPS) ↑ | – | 0,35 | **1,05** |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la model card indica que se requiere una GPU con memoria suficiente para mantener residente el DiT de 5.000 millones de parametros. Como referencia orientativa, el backbone en precision reducida ronda los 10-12 GB solo en pesos, a lo que se suman activaciones, la rama de control Spatia y el renderizado de nube de puntos.
- GPU recomendadas: H200 (medicion oficial). Por capacidad, cabria esperar viabilidad en A100/H100 de 80 GB y probablemente en GPUs de 24 GB con cuantizacion o descarga parcial de modulos, aunque esto no esta verificado en la informacion disponible.
- Cabe en GPU consumer: no confirmado; el requisito de mantener el DiT residente y el coste del renderizado de nube de puntos hacen dudoso su uso en GPUs de 8-16 GB.
- Opciones de despliegue: repositorio oficial de codigo (github.com/BAIKLAB/PCM-world) con `scripts/infer.py`; pesos en formato DiffSynth. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLM, no aplicables directamente a este modelo de difusion).
- Latencia y throughput: 0,35 FPS (40 pasos) y 1,05 FPS (4 pasos) para 153 frames en una H200. La mayor parte del tiempo de la variante de 4 pasos se atribuye al renderizado de nube de puntos y a la reconstruccion MapAnything.

## Comparativa con modelos similares

| Modelo | Parametros backbone | Enfoque | Consistencia en revisita | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PCM-World (T1 + T, 4 pasos) | 5.000 M (Wan2.2) | LoRA + memoria de nube de puntos + control teclado | Revisit Match Acc. 0,745 | Por anunciar | Pesos LoRA publicos; base y Spatia aparte |
| Spatia (checkpoint publico) | 5.000 M (Wan2.2) | Rama de control sobre Wan2.2 | Revisit Match Acc. 0,311 | Segun su repositorio | Publico |
| Wan2.2-TI2V-5B | 5.000 M | DiT image/text-to-video sin memoria geometrica | No aplica (sin control de revisita) | Segun su repositorio | Publico |

No se dispone de datos de otros world models comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere una GPU con memoria suficiente para mantener residente el DiT de 5.000 millones de parametros; no se documenta su funcionamiento en hardware de consumo.
- El renderizado de nube de puntos y la reconstruccion MapAnything dominan el tiempo de generacion de la variante de 4 pasos, limitando el throughput real.
- La licencia esta "por anunciar", lo que impide confirmar condiciones de uso comercial; ademas, el modelo base Wan2.2-TI2V-5B y los pesos de Spatia se rigen por sus propias licencias y deben descargarse por separado.
- El repositorio no redistribuye el backbone ni la rama de control, por lo que la reproducibilidad depende de la disponibilidad de esos artefactos externos.
- No se documentan sesgos, idiomas soportados ni tasas de alucinacion; al ser un modelo de generacion visual, existe riesgo de artefactos geometricos y de incoherencias en zonas no revisadas o con poca cobertura de la nube de puntos.
- La longitud de contexto y el numero de frames estan acotados al ejemplo de 153 frames; no se especifica comportamiento mas alla de ese horizonte.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: ecosistema practicamente inexistente, sin validacion independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/KCS97/PCM-world
- Codigo y resultados: https://github.com/BAIKLAB/PCM-world
- Paper Spatia: https://arxiv.org/abs/2512.15716
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Rama de control Spatia: https://huggingface.co/Jinjing713/Spatia
- Repositorio Wan2.2: https://github.com/Wan-Video/Wan2.2
