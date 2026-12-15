# mobilint/efficientformerv2_s0_snap_dist_in1k

## Resumen

`efficientformerv2_s0_snap_dist_in1k` es una conversión del checkpoint de clasificación de imágenes EfficientFormerV2 (variante S0, entrenada con destilación y etiquetas de ImageNet-1k) publicada por Mobilint en su formato propietario MXQ y lista para su acelerador Aries-RB. El modelo original procede del repositorio `pytorch-image-models` (timm) de Hugging Face, y esta ficha es un artefacto de despliegue derivado, no un modelo entrenado desde cero por Mobilint.

EfficientFormerV2 S0 es una red de visión de tipo transformer híbrido (atención con token mixing local y reducción progresiva de resolución) diseñada para inferencia de baja latencia en dispositivos de borde. Con unos 6,9 MB de pesos en formato MXQ, está pensada para tareas de clasificación de imágenes en entornos con restricciones severas de memoria y cómputo, como cámaras inteligentes, sistemas embebidos o aceleradores NPU dedicados.

La relevancia de esta publicación es operativa: incluye un *release check* verificable con precisión top-1 de 0,75308 sobre las 50.000 imágenes de validación de ImageNet, hash SHA-256 y modos de ejecución soportados (`single`, `multi`, `global4`, `global8`), lo que permite reproducir la evaluación en hardware Aries-RB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientFormerV2 (vision transformer híbrido con atención local y reducción de tokens), variante S0 |
| Parametros totales | No disponible en la informacion proporcionada (tamano de checkpoint MXQ: 6.955.680 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen, no texto) |
| Tipos de cuantizacion | No disponible (formato MXQv7 propietario; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | No disponible (clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (checkpoint original y codigo timm); la publicacion no concede derechos adicionales |
| Formato de pesos | MXQv7 (formato propietario de Mobilint para Aries-RB); el checkpoint upstream de timm esta en formato PyTorch/safetensors |
| Entrada | Imagen RGB (clasificacion de 1000 clases de ImageNet-1k) |
| Dataset de entrenamiento | ImageNet-1k |
| Modos de ejecucion soportados | single, multi, global4, global8 |
| SHA-256 del artefacto | fe4853c809911613b19a2afc18e7fceb1ef541ff63092dfbfd974e9ba91dc91a |

## Arquitectura y entrenamiento

EfficientFormerV2 es una familia de modelos de vision disenada para equilibrar precision y eficiencia en inferencia. La variante S0 emplea un *stem* convolucional para extraer caracteristicas iniciales seguidas de bloques de transformer con atención local (token mixing restringido a vecindades) y una etapa de reduccion de tokens que disminuye el coste cuadratico de la atencion. El checkpoint upstream fue entrenado con destilacion (`snap_dist`) sobre ImageNet-1k, lo que explica el sufijo `snap_dist_in1k` del identificador.

Mobilint no ha reentrenado el modelo: ha compilado el checkpoint de timm a su formato MXQv7 para el acelerador Aries-RB. El proceso de compilacion usa el esquema de inferencia `all` y genera variantes de ejecucion en modos `single`, `multi`, `global4` y `global8`, que corresponden a distintas estrategias de reparto de trabajo entre los nucleos del acelerador. La evaluacion de release check se ejecuto con la version 1.5.1 de la herramienta (run `20261205T111608Z-fd6a11a9`, toolchain `2ce0bc8a4676`).

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet-1k.
- Extraccion de caracteristicas visuales de bajo nivel y alto nivel (utilizable como backbone congelado para tareas downstream, segun el uso habitual de EfficientFormerV2 en timm).
- Inferencia de baja latencia en hardware Aries-RB mediante los modos single, multi, global4 y global8.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un clasificador de imagenes puro.
- No dispone de modo de vision multimodal ni de entrada de texto.

## Casos de uso

- Clasificacion de imagenes en camaras inteligentes: el modelo puede etiquetar fotogramas en tiempo real en dispositivos con NPU Aries-RB, con un checkpoint de menos de 7 MB que cabe en memoria de sistema embebido.
- Filtrado previo en pipelines de vision: usar la salida top-1 como etapa de cribado rapido antes de invocar modelos mas costosos (deteccion, segmentacion o VLM) solo en imagenes relevantes.
- Control de calidad industrial: clasificar piezas o productos en cinta transportadora en funcion de las clases de ImageNet-1k o de un fine-tuning posterior sobre las caracteristicas extraidas.
- Clasificacion de flora, fauna u objetos en aplicaciones de campo: el bajo consumo del modelo permite ejecucion en dispositivos alimentados por bateria sin conexion a la nube.
- Modulo de vision en robots o drones: como backbone ligero para navegacion basica o reconocimiento de escenas con presupuesto de computo reducido.
- Benchmarking de hardware: el release check con top-1 de 0,75308 sobre 50.000 muestras sirve como referencia reproducible para validar la implementacion de Aries-RB y comparar modos de ejecucion (single frente a multi, global4, global8).
- Prototipado de clasificadores personalizados: partir del checkpoint timm original y hacer fine-tuning con la libreria `timm` antes de recompilar a MXQ.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Top-1 accuracy | 0,75308 (75,308 %) | ImageNet-1k validacion, 50.000 muestras | Release check 1.5.1, run `20261205T111608Z-fd6a11a9`, toolchain `2ce0bc8a4676` |
| Retencion top-1 | 98,951 % | ImageNet-1k | Porcentaje de precision retenida respecto al checkpoint upstream |
| Top-5 accuracy | No disponible | ImageNet-1k | No publicado en la informacion disponible |
| Throughput / latencia | No disponible | - | No se proporcionan medidas de latencia o FPS |

No se han publicado resultados de benchmarks adicionales (top-5, latencia, throughput) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el artefacto MXQ ocupa 6.955.680 bytes (aproximadamente 6,6 MiB); la huella en inferencia es del orden de decenas de MiB incluyendo buffers de activacion, aunque no se publica la cifra exacta.
- GPU recomendadas: el modelo esta compilado para el acelerador Aries-RB de Mobilint; no se indica compatibilidad con GPU NVIDIA o AMD en la informacion disponible.
- GPU de consumo: no disponible; al ser un formato propietario MXQv7, no se garantiza ejecucion en RTX 4090, RTX 3090 u otras GPU de consumo sin reconversion.
- Opciones de despliegue: runtime de Mobilint para Aries-RB con los modos single, multi, global4 y global8. Para ejecucion en GPU convencional habria que usar el checkpoint original de timm (`timm/efficientformerv2_s0.snap_dist_in1k`) con PyTorch, ONNX Runtime o TensorRT, aunque no se documenta esa ruta en esta publicacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efficientformerv2_s0_snap_dist_in1k (esta ficha) | No disponible (checkpoint MXQ de 6,6 MiB) | Imagen RGB, 1000 clases | Top-1 75,308 % en ImageNet-1k (release check) | Apache-2.0 | Hugging Face, formato MXQv7 para Aries-RB |
| timm/efficientformerv2_s0.snap_dist_in1k | No disponible en la informacion disponible | Imagen RGB, 1000 clases | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, checkpoint PyTorch original |
| Otras variantes EfficientFormerV2 (S1, S2, L) | No disponible en la informacion disponible | Imagen RGB, 1000 clases | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face (timm) |
| Otros clasificadores ligeros de timm (p. ej. MobileNet, DeiT-tiny) | No disponible en la informacion disponible | Imagen RGB | No disponible en la informacion proporcionada | Apache-2.0 o similar | Hugging Face (timm) |

No se dispone de datos comparativos detallados de modelos alternativos en la informacion proporcionada; las filas distintas de la primera se incluyen solo como referencia de categoria y sus cifras figuran como no disponibles.

## Limitaciones y advertencias

- Modelo de clasificacion de imagenes: no genera texto ni mantiene conversaciones; no debe usarse para tareas de lenguaje.
- Entrenado exclusivamente con ImageNet-1k: hereda los sesgos de ese dataset (clases sesgadas hacia categorias occidentales, posibles sesgos de genero, raza y contexto) y su vocabulario cerrado de 1000 clases.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de dominio.
- La publicacion es un artefacto derivado de Mobilint; la licencia Apache-2.0 del checkpoint y del codigo timm sigue siendo la aplicable y esta publicacion no concede derechos adicionales.
- El formato MXQv7 es propietario y esta orientado al acelerador Aries-RB; la portabilidad a otros backends requiere reconvertir desde el checkpoint original de timm.
- No se documentan los terminos de uso del dataset ImageNet-1k en el proceso de onboarding; conviene revisarlos para usos comerciales.
- No se publican cifras de latencia, throughput ni precision top-5, lo que limita la evaluacion de rendimiento en produccion.
- El identificador de fecha de creacion (2026-12-15) y el run del release check (20261205) son los unicos datos temporales disponibles; no hay historial de versiones documentado.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/efficientformerv2_s0_snap_dist_in1k
- Checkpoint original en timm: https://huggingface.co/timm/efficientformerv2_s0.snap_dist_in1k/blob/aa226e91a076e760bc7957e5990f19f6ae322c5f/README.md
- Repositorio pytorch-image-models: https://github.com/huggingface/pytorch-image-models
- Licencia timm (Apache-2.0): https://github.com/huggingface/pytorch-image-models/blob/5d535d7a2d4b435b1b5c1177fd8f04a12b942b9a/LICENSE
- Carpeta del artefacto en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/efficientformerv2_s0_snap_dist_in1k
