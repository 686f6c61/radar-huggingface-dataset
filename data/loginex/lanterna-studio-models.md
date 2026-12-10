# loginex/lanterna-studio-models

## Resumen

Lanterna Studio — AI models es un repositorio de modelos ONNX publicado por el usuario loginex, pensado para ser consumido por la aplicacion Lanterna Studio. No se trata de un modelo de lenguaje ni de un modelo generativo entrenado por el autor: es una coleccion de cuatro artefactos ONNX de vision por computador y procesamiento de video, exportados desde proyectos de terceros y distribuidos para que la aplicacion los descargue bajo demanda. El autor declara explicitamente que "nothing here is retrained", es decir, no hay reentrenamiento ni ajuste fino propio.

El repositorio agrupa tres funcionalidades: interpolacion de fotogramas (RIFE 4.26, exportado sin el paso de ensemble), superresolucion (SPAN con preentrenamiento oficial 2x) y segmentacion de video (SAM 2.1 en variante Hiera Tiny, dividido en encoder y decoder). Cada archivo conserva la licencia de su autor original (MIT para RIFE, Apache-2.0 para SPAN y SAM 2.1) y se verifica mediante hash SHA-256 en el momento de la descarga.

Su relevancia es practica mas que investigadora: sirve como ejemplo de empaquetado reproducible de modelos ONNX para una aplicacion de escritorio o movil, con verificacion de integridad criptografica y separacion clara de licencias. El tamano total del repositorio es de aproximadamente 0,2 GB y no se publican datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (cuatro artefactos ONNX independientes: RIFE para interpolacion, SPAN para superresolucion, SAM 2.1 Hiera Tiny para segmentacion) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible (los artefactos se distribuyen en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelos sin entrada de texto) |
| Licencia | Mixta: MIT (RIFE 4.26), Apache-2.0 (SPAN, SAM 2.1 encoder y decoder); licencia agregada del repo "mixed-permissive" |
| Formato de pesos | ONNX (cuatro archivos: `rife-4.26.onnx`, `span-x2.onnx`, `sam2.1-tiny-encoder.onnx`, `sam2.1-tiny-decoder.onnx`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo unico sino cuatro artefactos ONNX derivados de proyectos de terceros. RIFE 4.26 es una red de interpolacion de fotogramas basada en flujo optico y warping, exportada sin el paso de ensemble que suele usar la implementacion de referencia. SPAN es una red de superresolucion de imagenes (preentrenamiento oficial 2x) orientada a eficiencia computacional. SAM 2.1 Hiera Tiny es el segmentador de video de Meta, dividido en un encoder (Hiera Tiny) y un decoder separado, lo que permite reutilizar el encoder entre fotogramas y abaratar la inferencia en video.

No se publican datos sobre el numero de tokens, composicion del dataset, ni procesos de RLHF o DPO, porque ninguno de estos modelos es un modelo de lenguaje. Tampoco se documenta si los ONNX se exportaron con opset concreto, si se aplicaron optimizaciones como fusion de operadores o si se cuantizaron los pesos. La innovacion tecnica del repositorio es de empaquetado: verificacion SHA-256 por archivo, licencias individuales preservadas en archivos `LICENSE-*.txt` y descarga bajo demanda desde la aplicacion.

## Capacidades

- Interpolacion de fotogramas de video (RIFE 4.26): genera fotogramas intermedios entre dos fotogramas consecutivos para aumentar la tasa de refresco o crear camara lenta.
- Superresolucion de imagen 2x (SPAN): aumenta la resolucion espacial de una imagen por un factor de 2.
- Segmentacion de video (SAM 2.1 Hiera Tiny): segmentacion guiada por prompts (puntos, cajas o mascaras) sobre secuencias de video, con encoder y decoder separados.
- Ejecucion en ONNX Runtime: los cuatro artefactos estan en formato ONNX, lo que permite desplegarlos en CPU, GPU o aceleradores compatibles.
- Verificacion de integridad: cada archivo incluye hash SHA-256 para comprobar que la descarga no se ha corrompido o manipulado.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues, porque no es un modelo de lenguaje.

## Casos de uso

- Postproduccion de video: RIFE 4.26 permite duplicar la tasa de fotogramas de un clip (por ejemplo, de 30 a 60 fps) para mejorar la fluidez o generar camara lenta, integrado en la aplicacion Lanterna Studio.
- Restauracion de material de archivo: SPAN 2x puede aumentar la resolucion de imagenes o fotogramas antiguos antes de su reedicion, con un coste computacional bajo por su tamano reducido (1,7 MB).
- Rotoscopia y seguimiento de objetos: SAM 2.1 Hiera Tiny permite segmentar un objeto a lo largo de un video usando prompts, util para composicion, eliminacion de fondo o efectos.
- Edicion asistida en aplicaciones de escritorio: el empaquetado ONNX con verificacion SHA-256 facilita la descarga bajo demanda en una app de escritorio sin embeber los modelos en el instalador.
- Prototipado de pipelines de vision: los cuatro modelos sirven como bloques de referencia para construir demos de interpolacion, superresolucion y segmentacion sobre ONNX Runtime.
- Educacion y experimentacion: el repositorio documenta tamanos, licencias y hashes, lo que lo hace util como ejemplo de buena practica de distribucion de modelos de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Por tamano de artefacto, RIFE 4.26 (22,8 MB) y SPAN 2x (1,7 MB) son ligeros y caben en cualquier GPU consumer; SAM 2.1 Hiera Tiny encoder (109,5 MB) y decoder (16,4 MB) requieren mas memoria por las activaciones de video, pero siguen siendo manejables en GPU de gama media.
- GPU recomendadas: no disponibles en la documentacion. Por tamano, cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) deberia poder ejecutar los cuatro modelos; para SAM 2.1 en video se recomienda una GPU dedicada.
- Cabe en GPU consumer: si, por el tamano de los artefactos; no se documentan requisitos minimos.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, CoreML, TensorRT); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a modelos de vision.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lanterna Studio — AI models (este repo) | Coleccion ONNX (RIFE + SPAN + SAM 2.1) | No disponible | No aplica | Mixta (MIT + Apache-2.0) | Hugging Face, 0 descargas |
| Practical-RIFE (original) | Interpolacion de fotogramas | No disponible | No aplica | MIT | GitHub |
| SPAN (original) | Superresolucion | No disponible | No aplica | Apache-2.0 | GitHub |
| SAM 2.1 (original de Meta) | Segmentacion de video | Variantes Tiny a Large | No aplica | Apache-2.0 | GitHub, Hugging Face |

La comparativa relevante es con los proyectos originales, ya que este repositorio solo reempaqueta sus pesos en ONNX. La ventaja del repositorio es la verificacion SHA-256 y la separacion encoder/decoder de SAM 2.1; la desventaja es la ausencia de documentacion sobre opset, optimizaciones y rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso en esos ambitos es inadecuado.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de contexto o idioma porque no aplican a estos modelos de vision.
- La licencia agregada es "mixed-permissive" pero cada archivo tiene su propia licencia; es imprescindible revisar los `LICENSE-*.txt` antes de uso comercial, especialmente si se redistribuyen los pesos.
- El autor declara que no hay reentrenamiento; cualquier mejora o ajuste corre por cuenta del usuario.
- No se documenta el opset ONNX ni la compatibilidad con versiones concretas de ONNX Runtime, lo que puede provocar fallos de carga en entornos no probados.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-10), por lo que no hay evidencia de uso en produccion ni de mantenimiento continuo.
- La fecha de creacion (2026) es posterior a la fecha actual en muchos entornos; conviene verificar la integridad y procedencia antes de confiar en los hashes publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loginex/lanterna-studio-models
- Practical-RIFE (RIFE 4.26): https://github.com/hzwer/Practical-RIFE
- SPAN: https://github.com/hongyuanyu/SPAN
- SAM 2.1: https://github.com/facebookresearch/sam2
