# mobilint/regnetx_006_pycls_in1k

## Resumen

`mobilint/regnetx_006_pycls_in1k` es un modelo de clasificación de imágenes basado en la arquitectura RegNetX-006, originalmente entrenado por el equipo de `timm` (PyTorch Image Models) sobre ImageNet-1k y redistribuido por Mobilint en formato propietario MXQv7 para su toolchain de compilación e inferencia (Aries-RB). No es un modelo de lenguaje: es un clasificador convolucional de propósito general para imágenes de 224x224 con 1.000 clases de ImageNet.

El modelo es relevante para desarrolladores que despliegan clasificación de imágenes en hardware edge o aceleradores compatibles con el runtime de Mobilint, ya que la publicación incluye artefactos compilados y métricas de verificación de release (top-1 accuracy de 0,7386 sobre las 50.000 muestras de validación de ImageNet). Su tamaño reducido (31,1 MB en MXQv7) y su licencia MIT lo hacen atractivo para prototipado rápido y despliegue en dispositivos con recursos limitados.

La ficha se centra en la versión redistribuida por Mobilint; el checkpoint original de `timm` (`timm/regnetx_006.pycls_in1k`) es la referencia upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetX (red convolucional, familia RegNet de Facebook AI Research) |
| Parametros totales | No disponible en la informacion proporcionada (RegNetX-006 tiene ~2,7 M de parametros segun la literatura original, dato no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | No disponible; el artefacto publicado es MXQv7 con modos `single`, `multi`, `global4` y `global8` |
| Idiomas soportados | No aplica (clasificacion de imagenes) |
| Licencia | MIT (checkpoint); codigo timm bajo Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el upstream de timm usa safetensors/PyTorch |
| Tamano del artefacto | 31.139.835 bytes (~31,1 MB) |
| SHA-256 | `a06fe896fbdd77153176a8834630476794847fabe9fb9b9065ebad5b8784e858` |
| Entrada | Imagen (clasificacion ImageNet-1k, 1.000 clases) |
| Dataset de entrenamiento | ImageNet-1k |

## Arquitectura y entrenamiento

RegNetX es una familia de redes neuronales convolucionales disenada por Facebook AI Research mediante busqueda de arquitectura (design space exploration) sobre parametros estructurales como anchura, profundidad y grupos. RegNetX-006 es la variante mas pequena de la familia X, con bloques residuales y convoluciones agrupadas. La model card no detalla hiperparametros de entrenamiento (epocas, aumentos de datos, optimizador) ni si hubo tecnicas adicionales como destilacion o label smoothing.

El checkpoint fue entrenado por el equipo de `timm` sobre ImageNet-1k y posteriormente compilado por Mobilint con su toolchain (hash `2ce0bc8a4676`, release 1.5.1) en formato MXQv7. La verificacion de release se ejecuto el 5 de diciembre de 2026 (run `20261205T111608Z-8d54d396`) sobre las 50.000 muestras de validacion de ImageNet, obteniendo una top-1 accuracy de 0,7386. El campo `retention_percent` indica 100,016 %, lo que sugiere que la version compilada iguala o supera ligeramente la precision del checkpoint de referencia.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1k.
- Inferencia en modos `single`, `multi`, `global4` y `global8` segun el esquema de compilacion de Mobilint.
- Ejecucion mediante el runtime `mobilint` / Aries-RB.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision-lenguaje, audio ni otras modalidades.

## Casos de uso

- Clasificacion de imagenes en dispositivos edge: el modelo ocupa ~31 MB en MXQv7 y puede desplegarse en aceleradores Aries-RB de Mobilint para etiquetar fotos en tiempo real sin depender de la nube.
- Filtrado y moderacion de contenido visual: usar la salida de 1.000 clases como senal previa para descartar o marcar imagenes antes de un analisis mas costoso.
- Organizacion automatica de bibliotecas fotograficas: clasificar lotes de imagenes por categoria ImageNet para indexacion y busqueda.
- Prototipado de pipelines de vision: servir como baseline rapido en experimentos de clasificacion antes de entrenar modelos especificos.
- Verificacion de calidad en linea de produccion: detectar categorias de producto o defectos visuales en cintas transportadoras cuando la tarea se alinea con clases de ImageNet.
- Benchmarking de hardware: medir throughput y latencia del runtime de Mobilint con un modelo pequeno y bien conocido.
- Educacion e investigacion: ejemplo ligero para ensenar compilacion de modelos y despliegue en aceleradores.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Notas |
|---|---|---|---|---|
| ImageNet-1k | Top-1 accuracy | 0,7386 | 50.000 muestras de validacion | Release check 1.5.1, run `20261205T111608Z-8d54d396` |
| ImageNet-1k | Retention percent | 100,016 % | 50.000 muestras | Respecto al checkpoint de referencia |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (top-5, throughput, latencia) ni comparativas directas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el artefacto pesa ~31 MB en MXQv7, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no disponibles; el modelo esta compilado para el runtime de Mobilint (Aries-RB). No se especifican GPUs NVIDIA/AMD compatibles.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del artefacto, pero no hay confirmacion en la model card.
- Opciones de despliegue: runtime `mobilint` (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagenes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/regnetx_006_pycls_in1k | No disponible (~2,7 M segun literatura) | Imagen 224x224 | 0,7386 | MIT | Hugging Face (repo mobilint) |
| timm/regnetx_006.pycls_in1k | ~2,7 M (segun literatura) | Imagen 224x224 | No disponible en la informacion | MIT (checkpoint) | Hugging Face (repo timm) |
| Otras variantes RegNetX (p. ej. regnetx_016, regnetx_032) | Mayores | Imagen 224x224 | No disponible en la informacion | MIT | Hugging Face (repo timm) |

La comparativa se limita a la familia RegNetX porque la informacion proporcionada no incluye datos de otros clasificadores (ResNet, EfficientNet, MobileNet) ni sus metricas.

## Limitaciones y advertencias

- Es un clasificador de imagenes: no genera texto ni mantiene conversaciones; cualquier uso fuera de clasificacion visual es inadecuado.
- Las clases se limitan a las 1.000 categorias de ImageNet-1k; no reconoce categorias fuera de ese vocabulario.
- Riesgo de sesgo heredado de ImageNet-1k (desequilibrios de clase, sesgos geograficos y culturales en el dataset original).
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza; se recomienda calibrar umbrales en produccion.
- La licencia MIT del checkpoint convive con la licencia Apache-2.0 del codigo de timm; el uso comercial esta permitido, pero conviene revisar ambas.
- El formato MXQv7 es propietario de Mobilint y requiere su toolchain/runtime; no es portable a otros frameworks sin conversion.
- No se registraron terminos de uso del dataset de entrenamiento (ImageNet-1k) durante el onboarding, lo que puede afectar a usos comerciales estrictos.
- El modelo se publico en diciembre de 2026 con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni soporte de la comunidad.
- No hay informacion sobre latencia, throughput ni requisitos de hardware especificos del runtime Aries-RB.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/regnetx_006_pycls_in1k
- Checkpoint upstream (timm): https://huggingface.co/timm/regnetx_006.pycls_in1k
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta de artefactos en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/regnetx_006_pycls_in1k
- README upstream: https://huggingface.co/timm/regnetx_006.pycls_in1k/blob/dd492dec3433aab0642bfb52a8ea1a2a3010d75b/README.md
