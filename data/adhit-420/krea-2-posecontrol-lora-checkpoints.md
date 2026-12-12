# adhit-420/Krea-2-PoseControl-LoRA-checkpoints

## Resumen

Krea-2 Pose Control-LoRA es un adaptador de control de pose para el modelo de generación de imágenes Krea-2 Turbo, desarrollado por el usuario adhit-420. Su función es condicionar la generación de imágenes a un esqueleto corporal de 17 keypoints en formato COCO, de modo que el usuario puede especificar la geometría y colocación del cuerpo mientras el prompt de texto controla la apariencia del sujeto, la ropa, el entorno, la iluminación y el estilo. No se trata de un modelo generativo autónomo, sino de un artefacto de adaptación que se aplica sobre los pesos congelados de Krea-2 Turbo.

El mecanismo de control no emplea una rama ControlNet paralela, sino una capa `ControlInputLayer` expandida combinada con un LoRA de rango 64. El checkpoint recomendado para uso público es `mix-025`, con 215.488.512 parámetros guardados, y el repositorio incluye además carpetas con ejecuciones de entrenamiento históricas de carácter archivístico. El tamaño total del repositorio es de 298,3 GB, lo que refleja la acumulación de esos checkpoints intermedios.

Su relevancia actual radica en que aporta control estructural explícito a un modelo turbo de pocos pasos (8 pasos de inferencia, CFG 0), un caso de uso muy demandado en flujos de trabajo de ilustración, cómic y previsualización de composiciones. Se distribuye con licencia MIT y cuenta con integración mediante nodos personalizados para ComfyUI, además de un script de inferencia en Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 64 sobre Krea-2 Turbo, con capa `ControlInputLayer` expandida para el condicionamiento de pose (no es una rama ControlNet paralela) |
| Parametros totales | 215.488.512 parámetros guardados en el artefacto de release `mix-025` |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de generación de imágenes, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt de texto depende de las capacidades del modelo base Krea-2 Turbo) |
| Licencia | MIT |
| Formato de pesos | safetensors (`release/krea2-pose-control-mix025.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Krea-2 Turbo, cuyos pesos permanecen congelados durante la inferencia. La señal de control se inyecta mediante una `ControlInputLayer` expandida junto con un LoRA de rango 64, una elección de diseño que evita duplicar el coste computacional y de memoria de una rama ControlNet independiente. La condición de pose se representa con 17 keypoints de estilo COCO: nariz, ojos, orejas, hombros, codos, muñecas, caderas, rodillas y tobillos. Manos, dedos y puntos faciales quedan fuera de la señal de control.

El conjunto de datos empleado se denomina PoseBridge y está publicado en Hugging Face como `adhit-420/PoseBridge`. El autor advierte explícitamente que deben usarse rasters de pose generados en el formato entrenado por el proyecto, y no asumir que renders arbitrarios de OpenPose sean compatibles. El repositorio conserva varias carpetas con ejecuciones de entrenamiento históricas además del artefacto de release recomendado; el checkpoint `mix-025` tiene el hash SHA-256 `6d97e9c2e102e07928fc8864346401a0d2e6082d610ca6b037c4704102e3f8d1`. No se detallan en la información disponible el número de tokens, el volumen de pares imagen-pose ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de imágenes condicionada por pose: controla la geometría corporal amplia y la colocación del sujeto en el encuadre.
- Control complementario por prompt de texto: apariencia del sujeto, vestimenta, entorno, iluminación y estilo.
- Extracción de pose desde imagen de referencia mediante el nodo `Krea2PoseExtractor`, que convierte una imagen en una condición de pose COCO-17.
- Validación de condiciones de pose existentes mediante el nodo `Krea2PoseCondition`.
- Generación en 8 pasos con CFG 0 y `mu` 1.15, propia del esquema turbo del modelo base.
- Ajuste de la adherencia a la pose mediante la escala de control, con valores de 1,25 a 1,50 recomendados para mayor fidelidad.
- Inferencia con preservación de la relación de aspecto nativa, que según la evaluación del autor ofrece mejor adherencia a la pose que el modo dinámico de 768.
- Soporte de múltiples sujetos, con limitaciones en el caso de poses solapadas.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente; es un adaptador de generación de imágenes.

## Casos de uso

- Previsualización de composiciones en ilustración: el artista define el esqueleto de la figura con 17 keypoints y deja que el prompt fije el vestuario y la iluminación, lo que permite iterar sobre la pose sin volver a redactar la descripción del personaje.
- Storyboard y cómic: se encadenan varias poses compatibles con una misma descripción de personaje para mantener la continuidad visual entre viñetas, ajustando la escala de control a 1,25–1,50 cuando se requiere máxima fidelidad postural.
- Transferencia de pose desde fotografía de referencia: el nodo `Krea2PoseExtractor` convierte una foto en condición COCO-17 y el adaptador reproduce esa geometría corporal con un sujeto y estilo distintos dictados por el prompt.
- Generación de material para animación y referencia de movimiento: se producen fotogramas clave con poses concretas que sirven como referencia para animadores o para posteriores pipelines de interpolación.
- Diseño de personajes en poses específicas: útil para fichas de personaje donde se necesita una postura determinada (acción, reposo, combate) manteniendo coherencia de vestuario y entorno.
- Prototipado rápido en ComfyUI: la integración mediante el paquete `ComfyUI-Krea2-Pose` y el nodo `Krea2PoseGenerate` permite incorporar el control de pose a grafos existentes de Krea-2 Turbo con los valores por defecto ya calibrados (8 pasos, CFG 0, escala de control 1,0).
- Evaluación comparativa de adherencia postural: los valores PCK publicados permiten usar el adaptador como referencia en experimentos internos sobre control estructural en modelos de difusión turbo.

## Benchmarks y rendimiento

| Modelo | PCK@0.05 | PCK@0.10 | PCK@0.20 | CLIP |
|---|---:|---:|---:|---:|
| Turbo base | 0,0356 | 0,1101 | 0,3387 | 0,34402 |
| mix-025 | 0,4521 | 0,6043 | 0,7241 | 0,33694 |

La mejora en adherencia a la pose es sustancial en las tres métricas PCK, mientras que la puntuación CLIP desciende ligeramente (de 0,34402 a 0,33694), lo que sugiere un compromiso leve entre fidelidad al prompt textual y adherencia postural. La evaluación congelada indica además que la inferencia con preservación de la relación de aspecto nativa supera al modo dinámico de 768 en adherencia a la pose. No se han publicado en la información disponible resultados de otros benchmarks (FID, SSIM, LPIPS) ni comparaciones con adaptadores de pose de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador añade 215.488.512 parámetros guardados sobre el modelo base, por lo que el requisito dominante es el de Krea-2 Turbo, cuyas especificaciones no se detallan en la información proporcionada.
- GPU recomendadas: no disponible. Al ejecutarse en 8 pasos con CFG 0, la carga computacional por imagen es reducida en comparación con esquemas de 20–50 pasos, pero no se especifican modelos de GPU concretos.
- Cabe en GPU de consumo: no disponible; depende enteramente del tamaño y la cuantización del modelo base Krea-2 Turbo.
- Opciones de despliegue: script `inference.py` del repositorio (invocado con `PYTHONPATH=.` y los argumentos `--turbo-ckpt`, `--release-artifact`, `--prompt`, `--pose-image`, `--output`, `--seed`) y nodos personalizados para ComfyUI (`Krea2PoseExtractor`, `Krea2PoseCondition`, `Krea2PoseGenerate`), distribuidos a través de Comfy Registry.
- Latencia y throughput: no disponibles. Los valores de referencia de inferencia son 8 pasos, CFG 0, `mu` 1.15 y escala de control 1,0.

## Comparativa con modelos similares

| Modelo | Tipo de control | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2 Pose Control-LoRA (mix-025) | Pose COCO-17 mediante `ControlInputLayer` + LoRA rango 64 | 215.488.512 guardados | no aplica | MIT | Hugging Face y Comfy Registry |
| Krea-2 Turbo (base) | Sin control estructural; solo prompt | no disponible | no aplica | no disponible | Referenciado como `krea/Krea-2-Turbo` |
| ControlNet para modelos de difusión convencionales | Rama paralela dedicada | no disponible | no aplica | varía según autor | Amplia, múltiples autores |

La comparación directa con adaptadores de pose de otros ecosistemas no está disponible en la información proporcionada. La diferencia arquitectónica principal frente a un ControlNet convencional es que este adaptador evita una rama paralela completa, lo que reduce el coste adicional de memoria e inferencia, a cambio de una señal de control limitada a 17 keypoints sin manos ni rostro.

## Limitaciones y advertencias

- Las poses de varias personas con solapamiento son más difíciles de resolver correctamente.
- Los dedos y la pose facial no están directamente controlados, ya que la señal se limita a 17 keypoints COCO.
- Los prompts que contradicen la pose suministrada, el encuadre o el número de sujetos reducen la adherencia a la pose.
- No debe asumirse compatibilidad con renders arbitrarios de OpenPose: es necesario usar rasters de pose generados en el formato entrenado por el proyecto.
- El repositorio contiene carpetas con ejecuciones de entrenamiento históricas de carácter archivístico; solo `release/krea2-pose-control-mix025.safetensors` es el artefacto público recomendado.
- El tamaño del repositorio (298,3 GB) puede dificultar la descarga completa; conviene obtener únicamente el archivo de release.
- El descenso de la puntuación CLIP respecto al base (0,33694 frente a 0,34402) indica una posible pérdida leve de fidelidad al prompt textual al priorizar la pose.
- No se han publicado en la información disponible datos sobre sesgos demográficos, tasas de alucinación visual ni comportamiento del adaptador con prompts en distintos idiomas.
- La licencia MIT del adaptador no exime de verificar las condiciones de uso del modelo base Krea-2 Turbo, cuyos términos no se detallan en la información proporcionada.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/adhit-420/Krea-2-PoseControl-LoRA-checkpoints)
- [Repositorio GitHub del proyecto](https://github.com/s-adhit/krea2-pose-control-LoRA)
- [Paquete ComfyUI-Krea2-Pose](https://github.com/s-adhit/ComfyUI-Krea2-Pose)
- [Comfy Registry](https://registry.comfy.org/nodes/comfyui-krea2-pose-control)
- [Blog del proyecto: entrenamiento del LoRA de control de pose para Krea-2](https://s-adhit.github.io/blog/training-a-pose-control-lora-for-krea-2/)
- [Guía de prompting](https://github.com/s-adhit/krea2-pose-control-LoRA/blob/main/prompting.md)
- [Dataset PoseBridge](https://huggingface.co/datasets/adhit-420/PoseBridge)
- [Krea-2 (repositorio del modelo base)](https://github.com/krea-ai/krea-2)
