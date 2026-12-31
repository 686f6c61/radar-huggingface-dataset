# jeonghooooooon/roomulate-ai

## Resumen

Roomulate-ai es un conjunto de pesos ONNX derivados de modelos abiertos que el autor, jeonghooooooon, publica para ejecutar en el navegador con `onnxruntime-web`, de modo que las fotos procesadas nunca salen del dispositivo del usuario. El repositorio incluye tres componentes: una copia de TripoSR (image-to-3D) exportada a ONNX, cuantizada a 4 bits y dividida en partes; Detic R50 LVIS como archivo ONNX dividido en dos mitades, cuantizado a 8 bits, orientado a detección de objetos con vocabulario abierto; y MobileSAM (`see.onnx`, `cut.onnx`), cuantizado a 4 bits, para segmentación. La etiqueta de pipeline de Hugging Face es `object-detection`, aunque el conjunto cubre también `image-to-3d` e `image-segmentation`.

El interés práctico del repositorio no está en un rendimiento estado del arte, sino en la combinación de licencias permisivas (MIT y Apache-2.0 según los originales) con un empaquetado de bajo peso y ejecutable en cliente. El repo ocupa 0,4 GB y no declara idiomas soportados, ya que las entradas son imágenes. El autor advierte explícitamente de que los archivos están modificados, que la reducción de precisión degrada los resultados respecto a los originales y que no existe aval de los autores de TripoSR, Detic ni MobileSAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo único: TripoSR (image-to-3D, encoder visual tipo DINO), Detic R50 LVIS (detector de objetos con ResNet-50), MobileSAM (segmentación sobre Segment Anything y TinyViT) |
| Parametros totales | No disponible (el repo pesa 0,4 GB en total) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica: entradas de imagen |
| Tipos de cuantizacion | ONNX de 4 bits (TripoSR y MobileSAM) y de 8 bits (Detic) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT y Apache-2.0 (campo `license: other`, `license_name: mit-and-apache-2.0`) |
| Formato de pesos | ONNX, con pesos binarios externos (`shape-1.bin` a `shape-7.bin`, `find-1.bin`, `find-2.bin`) y metadatos `shape.json` |

## Arquitectura y entrenamiento

No hay entrenamiento propio: el repositorio contiene exportaciones y cuantizaciones de modelos preexistentes. `shape-1/` deriva de TripoSR (Copyright 2024 Tripo AI & Stability AI), cuyo encoder de imagen sigue DINO (Apache-2.0); se exportó a ONNX, se redujo a 4 bits y se troceó en siete ficheros `.bin` más un `shape.json`. `find-1/` contiene Detic R50 LVIS de Meta, cuantizado a 8 bits y dividido en dos mitades que forman un único ONNX, y `see.onnx` y `cut.onnx` de MobileSAM (Segment Anything, Apache-2.0, y TinyViT, MIT), cuantizado a 4 bits.

Los ONNX de Detic y MobileSAM parten de las exportaciones publicadas por ailia-models. El autor indica que los resultados son "más toscos" que los de los originales. No se documentan tokens de entrenamiento, composición de dataset, ni fases de RLHF o DPO, por no tratarse de modelos generativos de texto.

## Capacidades

- Reconstrucción 3D aproximada a partir de una sola foto (`shape.onnx` y pesos asociados, derivados de TripoSR).
- Detección de objetos con vocabulario abierto sobre conceptos de LVIS (`find-1.bin` y `find-2.bin`, derivados de Detic R50).
- Segmentación de instancias y generación de máscaras (`see.onnx`, `cut.onnx`, derivados de MobileSAM).
- Ejecución íntegra en el cliente con `onnxruntime-web` (WASM o WebGPU según el runtime), sin envío de imágenes al servidor.
- Empaquetado por partes para carga progresiva o diferida en navegador.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, ni capacidades de texto, audio o vídeo.

## Casos de uso

- Configurador de muebles en e-commerce: el usuario sube una foto de su sofá y el modelo genera una malla aproximada en 3D para probarla en una escena virtual, con privacidad total al ejecutarse en el navegador.
- Catalogación automática de inventario en fotos de habitaciones: Detic con vocabulario LVIS detecta categorías de mobiliario y MobileSAM produce máscaras por instancia para recorte y etiquetado.
- Limpieza o sustitución de objetos en editores de imagen web: `see.onnx` y `cut.onnx` segmentan el objeto seleccionado y generan la máscara que se pasa a un modelo de inpainting local o del lado servidor.
- Herramientas de realidad aumentada en cliente: la malla 3D derivada de TripoSR puede mostrarse en un `canvas` WebGL o Three.js dentro de la propia página, sin infraestructura de servidor.
- Aplicaciones de accesibilidad o asistencia visual en el navegador: detección de objetos sobre fotos subidas por el usuario para describir su contenido, aprovechando la cuantización a 8 bits para no cargar un detector de gran tamaño.
- Prototipado rápido y demos sin backend: el paquete completo de 0,4 GB puede servirse desde un CDN estático, útil para pruebas de concepto de visión por computador sin GPU ni contenedores.
- Análisis de planos o fotos de interiores en herramientas de decoración: combinar detección y segmentación para aislar piezas y estimar su silueta antes de aplicar transformaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente señala, de forma cualitativa, que la cuantización a 4 y 8 bits produce resultados "más toscos" que los modelos originales.

## Requisitos de hardware

- VRAM estimada: no disponible con cifras; el repo completo pesa 0,4 GB, por lo que la memoria necesaria en inferencia es del orden de ese peso más las activaciones de cada submodelo.
- GPU recomendadas: no se especifican; al ejecutarse con `onnxruntime-web`, funciona sobre CPU (WASM) y puede acelerarse con WebGPU en GPU de navegador.
- Cabe en GPU de consumo: sí, todo el paquete es inferior a 0,5 GB y está cuantizado a 4-8 bits; también cabe en memoria de portátil y en móviles modernos con WebGPU, aunque sin cifras de latencia publicadas.
- Opciones de despliegue: `onnxruntime-web` sobre servidor estático o CDN; los ficheros ONNX pueden usarse también con `onnxruntime` en Python o C++ si se reproducen los preprocesados originales de cada modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roomulate-ai (`shape-1`, `find-1`, `see/cut`) | Paquete ONNX cuantizado (TripoSR + Detic R50 + MobileSAM) | No disponible (repo de 0,4 GB) | No aplica | MIT y Apache-2.0 | Hugging Face, con pesos ONNX troceados |
| TripoSR original | Image-to-3D | No disponible | No aplica | MIT | GitHub de VAST-AI-Research y Stability AI |
| Detic R50 LVIS original | Detección de objetos | Backbone ResNet-50, cifra total no disponible | No aplica | Apache-2.0 | Repo de Facebook Research |
| MobileSAM original | Segmentación de instancias | Arquitectura TinyViT, cifra total no disponible | No aplica | Apache-2.0 | Repo de ChaoningZhang |

La ventaja diferencial del paquete es su formato (ONNX cuantizado y partido) y su orientación a navegador; en precisión queda por debajo de los originales, según el propio autor.

## Limitaciones y advertencias

- Los archivos están modificados respecto a los originales: exportados a ONNX, cuantizados y troceados; los resultados son peor calidad que los modelos base.
- No es una publicación oficial de Tripo AI, Stability AI, Meta, ChaoningZhang ni Microsoft, y esos autores no lo respaldan.
- Licencia declarada como `other` con `mit-and-apache-2.0`: conviene revisar `LICENSE.md` y la carpeta `licenses/` antes de uso comercial, porque las obligaciones varían por subcarpeta (MIT para TripoSR, Apache-2.0 para Detic y MobileSAM).
- Sin datos de evaluación ni benchmarks: el comportamiento en producción y el error de cuantización no están cuantificados.
- Riesgo de alucinación en detección de vocabulario abierto: Detic con LVIS puede etiquetar categorías plausibles pero incorrectas en escenas ambiguas.
- La malla 3D de TripoSR es una reconstrucción aproximada de una sola vista, con geometría trasera no observada e inventada.
- No hay soporte declarado de idiomas ni de texto: cualquier capa de descripción o diálogo debe añadirse aparte.
- Repositorio con 0 descargas y 1 "like" en el momento de la consulta: madurez y mantenimiento no verificados.
- El tamaño de 0,4 GB sigue siendo elevado para carga inicial en navegador; la división en partes sugiere carga diferida, pero no se documentan tiempos de descarga ni estrategias de caché.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jeonghooooooon/roomulate-ai
- TripoSR: https://github.com/VAST-AI-Research/TripoSR
- DINO: https://github.com/facebookresearch/dino
- Detic: https://github.com/facebookresearch/Detic
- MobileSAM: https://github.com/ChaoningZhang/MobileSAM
- Segment Anything: https://github.com/facebookresearch/segment-anything
- TinyViT (Cream): https://github.com/microsoft/Cream/tree/main/TinyViT
- Exportaciones ONNX de ailia-models: https://github.com/axinc-ai/ailia-models
