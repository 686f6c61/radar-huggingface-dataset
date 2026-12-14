# glowskeleton/goblin-models

## Resumen

Goblin models no es un modelo de lenguaje, sino un repositorio de artefactos ONNX que el compositor nodal acelerado por GPU [Goblin](https://github.com/rotoshake/Goblin) descarga durante su instalación. El autor, glowskeleton, publica aquí los ficheros exactos contra los que se ha probado cada versión del compositor, de modo que una versión concreta de Goblin fija sus dependencias en lugar de seguir la rama `main` de los proyectos upstream. El repositorio agrupa cuatro familias de modelos de visión por computador: propagación de vídeo con SAM2, matting con ViTMatte, interpolación de fotogramas con RIFE 4.25 y un espejo de los ficheros de imagen de SAM2.

La relevancia técnica del repositorio está en los re-exports y reescrituras de grafos que contiene, no en los pesos originales. SAM2 no dispone de exportación ONNX pública de su ruta de vídeo, por lo que el autor ha reescrito el RoPE de valores complejos a valores reales y ha añadido la salida `obj_ptr` que la propagación necesita. ViTMatte se ha reescrito sustituyendo 24 nodos `Einsum` por `MatMul` con broadcasting para poder ejecutarse en CoreML y DirectML sin corromper el resultado. RIFE 4.25 se exporta devolviendo los campos `flow` y `mask` en lugar del fotograma final, lo que permite aplicar el warp sobre los fotogramas lineales en coma flotante originales.

El repositorio ocupa 0,8 GB, no declara pipeline ni idiomas y se distribuye bajo licencia Apache 2.0, con artefactos derivados que conservan sus licencias upstream (Apache 2.0 para SAM2 de Meta, MIT para RIFE de hzwer). No contiene parámetros de lenguaje, contexto ni capacidades de generación de texto: es infraestructura de inferencia visual para postproducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo único: SAM2 (Hiera), ViTMatte (ViT + decoder), RIFE 4.25 (IFNet), exportados a ONNX |
| Parametros totales | no disponible (repositorio de artefactos, 0,8 GB en total) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión; RIFE admite H y W dinámicos múltiplos de 64) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en ONNX (se citan tensores constantes en `*.f32`) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 (repositorio); SAM2 Apache 2.0, RIFE MIT, ViTMatte según `hustvl/vitmatte-small-composition-1k` |
| Formato de pesos | ONNX; tensores constantes en ficheros `.f32` |
| Libreria declarada | sam2 |
| Tamano del repositorio | 0,8 GB |
| Fecha de creacion / actualizacion | 2026-08-21 / 2026-11-30 |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: redistribuye y transforma artefactos existentes. La carpeta `sam2-video/` contiene re-exports del checkpoint `facebook/sam2.1-hiera-tiny` para la ruta de vídeo: `memory_attention.onnx` requiere una reescritura del RoPE a valores reales porque los tensores complejos de SAM2 no tienen representación en ONNX; `memory_encoder.onnx` es el export del codificador de memoria; y `prompt_encoder_mask_decoder.onnx` es un re-export que incorpora la salida `obj_ptr`, los cuatro tokens de máscara y el prompt denso `input_masks`. Este decoder sustituye al upstream, que carece de `obj_ptr` y por tanto no permite la propagación en vídeo.

La carpeta `vitmatte/` contiene `model.onnx`, derivado de `Xenova/vitmatte-small-composition-1k`, con sus 24 nodos `Einsum` (12 de tipo `bhwc,hkc->bhwk` y 12 de tipo `bhwc,wkc->bhwk`, correspondientes al sesgo de posición relativa descompuesto del ViT) reescritos como `MatMul` con broadcasting. La reescritura es bit-idéntica en el execution provider de CPU (diferencia absoluta máxima de 0,000e+00 sobre entradas aleatorias), no introduce operadores nuevos ni cambia el opset, y la herramienta que la genera rechaza emitir un modelo cuya salida derive más de 1e-4. La carpeta `rife/` contiene `interp_model.onnx`, exportación de Practical-RIFE 4.25 desde los pesos oficiales `flownet_v4.25.pkl`, que devuelve `flow` con forma `[1,4,H,W]` (desplazamientos de fotograma 0 a t en `xy` y de fotograma 1 a t en `zw`) y `mask` con forma `[1,1,H,W]` (peso del lado del fotograma 0, con sigilo aplicado). Las entradas son `img0` e `img1` en `[1,3,H,W]`, sRGB en rango 0..1 con H y W múltiplos de 64, y `timestep` en `[1,1,1,1]`. Como RIFE 4.x no tiene red de refinamiento, la salida del modelo es exactamente `warp(img0, flow.xy) * mask + warp(img1, flow.zw) * (1 - mask)`, y el export verifica que los campos reconstruyen el fotograma de IFNet de forma bit-idéntica. La carpeta `sam2-upstream/` es un espejo byte a byte de `onnx-community/sam2.1-hiera-tiny-ONNX` para que la instalación sea autocontenida.

## Capacidades

- Segmentación y propagación de máscaras en vídeo mediante SAM2, con prompt de máscara densa (`input_masks`) y salida `obj_ptr` para propagación entre fotogramas.
- Segmentación de imagen en modo prompt con el decoder original de la comunidad (`sam2-upstream/`).
- Matting de composición (extracción de alfa con detalle fino de pelo y bordes) con ViTMatte small.
- Interpolación de fotogramas con RIFE 4.25 devolviendo campos de flujo y máscara en lugar de fotograma final.
- Ejecución en CoreML y DirectML gracias a la eliminación de `Einsum` en ViTMatte.
- Warp a resolución completa sobre fotogramas lineales en coma flotante, lo que preserva altas luces HDR y canal alfa.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Rotoscopia automática en postproducción: SAM2 en modo vídeo propaga una máscara inicial a lo largo de un plano, usando `obj_ptr` y los cuatro tokens de máscara para mantener la coherencia temporal entre fotogramas.
- Extracción de alfa para composición: ViTMatte small genera mattes de alta calidad sobre recortes de pelo, cristal o humo, y la reescritura de `Einsum` permite ejecutarlo en GPU mediante CoreML o DirectML en lugar de quedarse en CPU.
- Retimado de planos (speed ramps): RIFE 4.25 interpolando fotogramas intermedios con `timestep` continuo, aplicando el warp sobre los fotogramas lineales originales para conservar el rango dinámico HDR.
- Aumento de cadencia de material rodado a 24 fps hacia 60 fps para entregas deportivas o de movimiento rápido, con control del peso de mezcla mediante la máscara sigmoide del modelo.
- Limpieza de máscaras en flujos de VFX: el prompt denso `input_masks` permite corregir una máscara manual fotograma a fotograma y dejar que SAM2 la propague, reduciendo el trabajo de roto manual.
- Integración en pipelines de compositor nodal: al estar todo en ONNX y fijado por versión de Goblin, un estudio puede empaquetar una instalación reproducible sin depender de cambios en los repositorios upstream.
- Prototipado de herramientas de segmentación en aplicaciones de escritorio: el espejo `sam2-upstream/` permite una instalación autocontenida que no se rompe si el repositorio de la comunidad recibe un force-push.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta verificaciones de equivalencia numérica de los exports: ViTMatte con diferencia máxima de 0,000e+00 en CPU y tolerancia de 1e-4 en la herramienta de reescritura; RIFE con reconstrucción bit-idéntica del fotograma de IFNet (0,000e+00) y comprobación frente a PyTorch a tamaños distintos del trazado. Se menciona además que CoreML fragmentaba ViTMatte en unas 51 particiones sin ganancia sobre CPU, y que DirectML tiene un bug documentado de resultados incorrectos con `Einsum` (onnxruntime#19837).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,8 GB y los modelos son ligeros (SAM2.1 Hiera tiny, ViTMatte small, RIFE 4.25), por lo que se espera que quepan en GPUs de consumo, aunque no se publican cifras.
- GPU recomendadas: no disponibles; el diseño apunta a aceleración por GPU mediante CoreML (Apple) y DirectML (Windows), además del execution provider de CPU de ONNX Runtime.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de los modelos y del repositorio, sin cifras publicadas.
- Opciones de despliegue: ONNX Runtime con execution providers CPU, CoreML y DirectML; integración nativa en el compositor Goblin. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos modelos.
- Latencia y throughput: no disponibles. La model card solo indica que la reescritura de ViTMatte evita el particionado de CoreML y el fallo de DirectML, sin métricas de velocidad.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Goblin models (este repo) | Artefactos ONNX de SAM2, ViTMatte y RIFE | no disponible | no aplica | Apache 2.0 (MIT para RIFE) | Hugging Face, 0 descargas, 1 like |
| `facebook/sam2.1-hiera-tiny` | Segmentación de imagen y vídeo (PyTorch) | variante tiny de SAM2.1 | no aplica | Apache 2.0 | Hugging Face, upstream oficial |
| `onnx-community/sam2.1-hiera-tiny-ONNX` | Export ONNX de SAM2 en modo imagen | variante tiny de SAM2.1 | no aplica | Apache 2.0 | Hugging Face, espejo incluido en este repo |
| `Xenova/vitmatte-small-composition-1k` | Matting de composición | variante small | no aplica | según repositorio upstream | Hugging Face, base de `vitmatte/model.onnx` |
| Practical-RIFE 4.25 | Interpolación de fotogramas | no disponible | no aplica | MIT | GitHub (hzwer), base de `rife/interp_model.onnx` |

La diferencia frente a los upstream no está en los pesos sino en las modificaciones de grafo: SAM2 con salida `obj_ptr` y RoPE real, ViTMatte sin `Einsum` y RIFE devolviendo campos en lugar de fotograma.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier evaluación como LLM carece de sentido.
- El repositorio tiene 0 descargas y 1 like, y no declara pipeline ni idiomas; la validación externa es prácticamente nula.
- Los artefactos están pensados para una versión concreta de Goblin; usarlos fuera del compositor requiere conocer las firmas de entrada y salida documentadas en la model card.
- SAM2 en modo vídeo depende del decoder re-exportado; el decoder upstream no sirve porque carece de `obj_ptr`.
- ViTMatte sobre DirectML con el grafo original produce resultados incorrectos de forma silenciosa (bug de `Einsum`), por lo que la reescritura es obligatoria, no opcional.
- RIFE 4.25 está entrenado sobre sRGB de 8 bits; el warp debe aplicarse sobre los fotogramas lineales originales para no perder altas luces HDR ni alfa.
- RIFE exige H y W múltiplos de 64 en la entrada.
- Licencias: el repositorio es Apache 2.0, pero los artefactos derivados conservan la licencia upstream (SAM2 Apache 2.0 de Meta, RIFE MIT de hzwer, ViTMatte según `hustvl/vitmatte-small-composition-1k`); conviene revisar cada una antes de uso comercial.
- No se publican sesgos, tasas de alucinación ni métricas de calidad subjetiva; la única garantía es la equivalencia numérica de los exports.
- Al ser un espejo y un re-export, la trazabilidad depende de que el autor mantenga la correspondencia con los checkpoints upstream citados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/glowskeleton/goblin-models
- Proyecto Goblin: https://github.com/rotoshake/Goblin
- Herramienta de reescritura de ViTMatte: https://github.com/rotoshake/Goblin/blob/main/tools/ml/rewrite_vitmatte_einsum.py
- Herramienta de exportación de RIFE: https://github.com/rotoshake/Goblin/blob/main/tools/ml/export_rife_fields.py
- SAM2.1 Hiera tiny (upstream): https://huggingface.co/facebook/sam2.1-hiera-tiny
- SAM2.1 Hiera tiny ONNX (comunidad): https://huggingface.co/onnx-community/sam2.1-hiera-tiny-ONNX
- ViTMatte small composition 1k: https://huggingface.co/Xenova/vitmatte-small-composition-1k
- Pesos ViTMatte originales: https://huggingface.co/hustvl/vitmatte-small-composition-1k
- Practical-RIFE: https://github.com/hzwer/Practical-RIFE
- Bug de `Einsum` en DirectML: https://github.com/microsoft/onnxruntime/issues/19837
