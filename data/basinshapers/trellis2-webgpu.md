# BasinShapers/trellis2-webgpu

## Resumen
TRELLIS.2 for WebGPU es un empaquetado de los pesos de TRELLIS.2 (modelo de Microsoft de generacion de 3D a partir de imagen, 4B parametros) y del codificador de imagen DINOv3 ViT-L/16 de Meta, preparado para ejecutarse integramente en el navegador mediante WebGPU con la libreria Kaminos. El autor del empaquetado es BasinShapers (repositorio de origen: lyonsno/kaminos) y el objetivo es convertir una imagen en un GLB texturizado usando unicamente la GPU del visitante, sin Python, sin CUDA y sin servidor de inferencia.

El pipeline incluye codificador DINOv3, flujo de estructura dispersa, decodificador de ocupacion (procedente de TRELLIS original), modelo de flujo y decodificador de forma a 512, y modelo de flujo y decodificador de textura a 512. Los pesos se conservan en su precision original (BF16, F16 o F32), sin cuantizacion, poda ni reentrenamiento; solo se reorganizan tensores (por ejemplo, la proyeccion de patches de DINOv3 pasa a channels-last) y se eliminan tres tensores de DINOv3 no usados por TRELLIS.2. El repo pesa 11.0 GB distribuidos en ficheros `.bin` de unos 64 MB cada uno mas un indice `trellis2-512.json` con configuracion, ubicacion, forma y SHA-256 de cada tensor.

Su relevancia actual reside en habilitar inferencia de generacion 3D en el cliente: despliegue sin backend, privacidad de la imagen de entrada, coste nulo de servidor GPU y una distribucion verificable tensor a tensor antes de subir cargas a la GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline generativo 3D: codificador de imagen DINOv3 ViT-L/16, flujos de estructura dispersa, forma y textura, y decodificadores de ocupacion, forma y textura (empaquetado Kaminos/WebGPU) |
| Parametros totales | 4B (modelo base microsoft/TRELLIS.2-4B) mas codificador DINOv3 ViT-L/16 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen a 3D, no de lenguaje) |
| Tipos de cuantizacion | Sin cuantizacion. Pesos en precision original BF16, F16 y F32 |
| Idiomas soportados | no disponible |
| Licencia | other (`mit-and-dinov3`): componentes TRELLIS/TRELLIS.2 bajo MIT y ficheros DINOv3 bajo DINOv3 License |
| Formato de pesos | `.bin` por bloques de ~64 MB mas indice `trellis2-512.json` (mapa de tensores y SHA-256); los originales son safetensors |

## Arquitectura y entrenamiento
El modelo es un pipeline multi-etapa de generacion 3D condicionada por imagen. En primer lugar, DINOv3 ViT-L/16 extrae caracteristicas de la imagen de entrada. A continuacion, un modelo de flujo de estructura dispersa predice una estructura 3D discreta, seguido de un decodificador de ocupacion (reutilizado de TRELLIS). Sobre esa estructura se aplica un modelo de flujo de forma a resolucion 512 y su decodificador, obteniendo la geometria. Finalmente, un modelo de flujo de textura a 512 y su decodificador generan el mapa de color, produciendo un GLB texturizado. Los ficheros adicionales `shared-00.bin` contienen tablas de activacion y posiciones calculadas para el navegador, sin pesos aprendidos.

Detalles de entrenamiento del modelo base TRELLIS.2-4B (numero de tokens, dataset, RLHF/DPO, etc.): no disponibles en la informacion proporcionada. Lo que si se documenta es que este empaquetado no introduce cambios en los pesos: no hay cuantizacion, poda ni ajuste fino, y las unicas transformaciones son copia a `.bin` en la precision almacenada, reordenado a channels-last de la proyeccion de patches de DINOv3 y eliminacion de tres tensores de DINOv3 no utilizados. Las fuentes citadas y sus commits son `microsoft/TRELLIS.2-4B` en `af44b45f`, `microsoft/TRELLIS-image-large` en `25e0d31f` y `facebook/dinov3-vitl16-pretrain-lvd1689m` en `ea8dc286`.

## Capacidades
- Generacion de malla 3D texturizada a partir de una imagen (pipeline `image-to-3d`).
- Generacion de 3D a partir de texto segun las etiquetas del repo (`text-to-3d`), aunque la model card describe principalmente el flujo imagen a 3D.
- Inferencia integra en navegador mediante WebGPU, sin backend ni CUDA.
- Verificacion de integridad de cada tensor en el cliente con SHA-256 antes de enviarlo a la GPU.
- Cache local persistente de los ficheros descargados una vez.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el modelo no es de lenguaje).
- Capacidades especiales: empaquetado orientado a despliegue estatico y a privacidad de la imagen enviada por el usuario.

## Casos de uso
- Visualizacion de productos en comercio electronico: el visitante sube una fotografia del articulo y obtiene un GLB texturizado ejecutado sobre su propia GPU, sin coste de servidor ni subida de la imagen a terceros.
- Procesado por lotes en cliente: aplicaciones de catalogacion pueden paralelizar la generacion 3D en el navegador mientras el usuario trabaja con la interfaz.
- Privacidad de datos sensibles: muestra de productos, piezas medicas o prototipos industriales que no deben salir de la red del cliente, gracias a que el pipeline se ejecuta en local.
- Demostraciones y portafolios web: integracion en una web estatica hospedada en cualquier CDN (la model card indica que cualquier host estatico sirve estos ficheros).
- Generacion rapida de prototipos 3D para designers y desarrolladores: imagen de referencia a malla con textura para previsualizacion o importacion posterior en un editor 3D.
- Flujos de realidad aumentada o configuradores web: obtener un GLB ligero a partir de una foto para mostrarlo en WebGL/WebXR del navegador.
- Plataformas con restricciones de cumplimiento: al no requerir backend, se elimina la superficie de datos personales en servidor.
- Educacion: cultivar la comprension de pipelines generativos 3D observando directamente la configuracion y los bloques del modelo, dado que el indice JSON expone cada tensor con su forma y su SHA-256.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el repo pesa 11.0 GB, aunque los pesos se descargan por bloques y se ejecutan en WebGPU, por lo que la VRAM requerida depende del backend y del pipeline, no midiendose en la informacion facilitada.
- GPU recomendadas: no disponibles por modelo concreto; el requisito es soportar WebGPU en el navegador.
- Compatibilidad con GPU de consumo: no disponible; en principio cualquier GPU con soporte WebGPU del navegador, aunque la memoria disponible condicionara la ejecucion. No se especifican modelos como RTX 4090, A100 o H100.
- Opciones de despliegue: Kaminos (libreria `kaminos`) en navegador con WebGPU; cualquier servidor estatico puede alojar la carpeta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TRELLIS.2 for WebGPU (este repo) | 4B + DINOv3 ViT-L/16 | Imagen a 3D, resolucion 512 en forma y textura | `mit-and-dinov3` | Hugging Face + GitHub de Kaminos | Empaquetado para inferencia en navegador |
| microsoft/TRELLIS.2-4B | 4B | Imagen a 3D | MIT | Hugging Face | Modelo original, uso con Python/CUDA |
| microsoft/TRELLIS-image-large | no disponible | Imagen a 3D | MIT | Hugging Face | De aqui procede el decodificador de ocupacion replicado |
| facebook/dinov3-vitl16-pretrain-lvd1689m | no disponible | Codificador de imagen | DINOv3 License | Hugging Face | Componente de caracteristicas de entrada |

## Limitaciones y advertencias
- Licencia mixta: los componentes TRELLIS/TRELLIS.2 son MIT, pero los ficheros `dino-*` se distribuyen bajo la DINOv3 License de Meta; usar o distribuir este repo implica aceptar esa licencia (`LICENSE-DINOv3.md`).
- El repo no ha sido cuantizado ni podado: la precision original (BF16/F16/F32) implica 11.0 GB de descarga para el usuario final y una huella en GPU mayor que una version cuantizada.
- No se documentan sesgos, calidad de malla, errores de textura ni tasas de alucinacion geometrica; ademas del hecho de que el modelo no es de lenguaje y no aplican riesgos de alucinacion textual.
- La compatibilidad depende de WebGPU del navegador, que aun no esta disponible en todos los entornos y puede variar por version de navegador, sistema operativo y driver.
- El autor asume un servidor estatico; la disponibilidad depende de que el host sirva ficheros `.bin` y el indice `trellis2-512.json` con los headers correctos.
- No se especifican idiomas soportados; el pipeline no contiene un modelo de lenguaje.
- La informacion disponible no incluye tiempos de generacion ni consumo de memoria; en produccion conviene medir estas cifras en el parque real de dispositivos antes de fijar expectativas de UX.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/BasinShapers/trellis2-webgpu
- Modelo base original: https://huggingface.co/microsoft/TRELLIS.2-4B
- Codificador de imagen (DINOv3 ViT-L/16): https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Codigo y guia de Kaminos: https://github.com/lyonsno/kaminos y https://github.com/lyonsno/kaminos/tree/main/models/trellis2
- Licencia DINOv3 incluida en el repo: https://huggingface.co/BasinShapers/trellis2-webgpu/blob/main/LICENSE-DINOv3.md
