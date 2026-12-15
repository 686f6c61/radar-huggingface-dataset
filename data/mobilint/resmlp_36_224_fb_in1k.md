# mobilint/resmlp_36_224_fb_in1k

## Resumen

`mobilint/resmlp_36_224_fb_in1k` es una conversión y empaquetado del modelo de clasificación de imágenes ResMLP-36 entrenado sobre ImageNet-1k, originalmente publicado por el equipo de `timm` (Hugging Face). El modelo emplea una arquitectura puramente basada en perceptrones multicapa (MLP-Mixer con conexiones residuales), sin mecanismos de atención ni convoluciones, lo que lo hace especialmente adecuado para despliegue en aceleradores de bajo consumo.

El repositorio de Mobilint no contiene los pesos originales en PyTorch, sino una versión compilada en formato propietario MXQv7 destinada a su runtime NPU (línea Aries-RB). El paquete incluye una evaluación reproducible sobre las 50.000 imágenes de validación de ImageNet con una precisión top-1 de 0,79192 y una retención del 99,27 % respecto al modelo de referencia.

Es relevante para desarrolladores que necesiten clasificación de imágenes en dispositivos de borde con una arquitectura ligera (55,2 MB de pesos) y licencia Apache-2.0, aunque el formato de despliegue está atado al ecosistema de Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResMLP (MLP-Mixer con conexiones residuales, sin atención ni convoluciones) |
| Parametros totales | no disponible (tamano del artefacto MXQv7: 55.183.962 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes; entrada 224x224) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; modos `single`, `multi`, `global4`, `global8`) |
| Idiomas soportados | no disponible (modelo de visión sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (ONNX/MXQ empaquetado para runtime Mobilint); pesos originales en timm no incluidos en este repo |

## Arquitectura y entrenamiento

ResMLP-36 es una red de tipo MLP-Mixer: divide la imagen en parches, aplica capas de mezcla entre parches y entre canales mediante perceptrones multicapa con normalización y conexiones residuales, y prescinde por completo de operaciones de auto-atención. La variante `_36` corresponde a 36 bloques, con entrada de 224x224 píxeles.

El entrenamiento se realizó sobre ImageNet-1k (1.000 clases) siguiendo el pipeline estándar de `timm` (`fb_in1k`, pesos publicados por el equipo de Facebook/timm). La model card indica que no se registraron términos específicos del dataset durante el onboarding. El repositorio de Mobilint añade una fase de compilación y verificación de release (release check 1.5.1, run `20261205T111608Z-164bafb0`, hash de toolchain `2ce0bc8a4676`) que produce el artefacto MXQv7 con SHA-256 `0c158479620fae905a64968331cf8ff1434b88408946ef522dc8fd446eb67e13`.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Inferencia sobre entradas de 224x224 píxeles.
- Ejecución en runtime NPU de Mobilint (Aries-RB) en cuatro modos de compilación: `single`, `multi`, `global4` y `global8`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión generativa, audio ni otras modalidades.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo (55 MB en MXQv7) puede ejecutarse en NPUs Aries-RB para etiquetar imágenes en cámaras o sensores industriales sin depender de la nube.
- Filtrado y moderación de contenido visual: clasificación automática de imágenes subidas por usuarios en 1.000 categorías para detectar clases no permitidas antes de su publicación.
- Organización de bibliotecas de imágenes: etiquetado masivo de fotografías o capturas en un pipeline de gestión documental o de activos digitales.
- Control de calidad en líneas de producción: identificación de piezas o defectos visuales en entornos industriales donde la latencia y el consumo energético son críticos.
- Clasificación previa en pipelines de visión más complejos: uso como extractor o etiquetador rápido que filtra imágenes antes de pasarlas a modelos más pesados.
- Investigación en arquitecturas sin atención: referencia reproducible (accuracy top-1 0,79192 sobre ImageNet val) para comparar MLP-Mixer frente a ViT o CNN en el mismo hardware.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| ImageNet-1k (val, 50.000 muestras) | Top-1 accuracy | 0,79192 | Release check 1.5.1, run `20261205T111608Z-164bafb0` |
| Retención frente al modelo de referencia | Top-1 retention | 99,27 % | Calculado sobre el mismo conjunto |

No se han publicado resultados adicionales de benchmarks (top-5, throughput, latencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto ocupa 55,2 MB en disco, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible; el modelo está compilado para NPUs Mobilint Aries-RB, no para GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible en el formato MXQv7; sería necesario recuperar los pesos originales de `timm/resmlp_36_224.fb_in1k` para ejecutarlo en PyTorch/ONNX sobre GPU.
- Opciones de despliegue: runtime de Mobilint (modos `single`, `multi`, `global4`, `global8`); vLLM, llama.cpp, Ollama y TGI no aplican a un modelo de clasificación de imágenes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/resmlp_36_224_fb_in1k | ResMLP (MLP-Mixer) | no disponible | 224x224 | 0,79192 | Apache-2.0 | MXQv7 para NPU Mobilint |
| timm/resmlp_36_224.fb_in1k | ResMLP (MLP-Mixer) | no disponible | 224x224 | no disponible en la informacion | Apache-2.0 | Pesos PyTorch en HF |
| ViT-B/16 (referencia de la misma epoca) | Transformer | ~86 M | 224x224 | no disponible en la informacion | Apache-2.0 (segun variante) | Pesos PyTorch en HF |
| ResNet-50 | CNN | ~25 M | 224x224 | no disponible en la informacion | Apache-2.0 (segun variante) | Amplia disponibilidad |

Los datos de los modelos comparables no se han extraído de la información proporcionada; se incluyen como referencia de categoría y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- El artefacto publicado está en formato MXQv7 propietario y solo es ejecutable con el runtime de Mobilint; no es directamente utilizable en PyTorch, ONNX Runtime, TensorFlow ni en GPUs convencionales.
- La licencia Apache-2.0 cubre el código de `timm` y la model card del checkpoint original; no se registraron términos específicos del dataset ImageNet-1k durante el onboarding, por lo que conviene revisar las condiciones de uso de ImageNet para aplicaciones comerciales.
- Al ser un modelo de clasificación cerrado a 1.000 clases de ImageNet, no generaliza a categorías fuera de ese conjunto ni admite prompts en lenguaje natural.
- Riesgo de sesgo heredado del dataset ImageNet-1k (desequilibrios de clase y sesgos de representación).
- No hay información sobre calibración, robustez frente a perturbaciones ni comportamiento en dominios fuera de ImageNet.
- El modelo no genera texto, por lo que no hay riesgo de alucinación en el sentido habitual, pero sí de clasificaciones erróneas con alta confianza.
- No se han publicado métricas de latencia ni throughput, lo que dificulta estimar su rendimiento en producción sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/resmlp_36_224_fb_in1k
- Modelo original en timm: https://huggingface.co/timm/resmlp_36_224.fb_in1k
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0 de timm: https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/resmlp_36_224_fb_in1k
