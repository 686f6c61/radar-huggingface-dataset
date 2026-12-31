# fengraoyaoshi/HMH-Vision

## Resumen
HMH Vision 0.1.1 es un runtime de entrenamiento e inferencia para visión por computador escrito de forma nativa en C++17 y CUDA, desarrollado por el usuario fengraoyaoshi. El proyecto no depende de PyTorch ni de un entorno Python en tiempo de inferencia y permite recorrer todo el camino desde los píxeles RGB hasta una predicción de clase, inspeccionando cada vector de patch y propagando gradientes a través de seis llamadas a bloques que comparten tres conjuntos de pesos.

El componente central es un codificador de imágenes recurrente de tipo vision transformer en el que un mismo bloque de pesos se aplica varias veces al mismo estado. En la versión Base se ejecutan ocho llamadas (4 bloques × 2 pasadas) y en Large seis (3 × 2). El repositorio principal contiene el codificador, retropropagación nativa, un optimizador AdamW para host, entrada/salida de checkpoints, tests y ejemplos; los pesos entrenados se distribuyen en cinco repositorios independientes (Tiny, Nano, Small, Base y Large), desde 56.704 parámetros hasta 86.129.664, exportados en formato propietario `HMHVIS01` en FP32.

Su relevancia es fundamentalmente educativa: los pesos incluidos resuelven una tarea trivial y reproducible (distinguir rayas horizontales de verticales), lo que permite auditar paso a paso el grafo de cómputo y el entrenamiento. No es un modelo listo para producción, sino una base sobre la que entrenar cabezales y codificadores para nuevas tareas de clasificación de imágenes con datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer recurrente (bloques compartidos con múltiples pasadas), encoder de parches |
| Parametros totales | 56.704 (Tiny) / 10.621.952 (Nano) / 23.600.640 (Small) / 55.324.672 (Base) / 86.129.664 (Large), con 2 clases de salida |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | Limitada por la resolución de entrada: 32 × 32 (Tiny, 196 tokens aproximadamente) y 224 × 224 (resto) |
| Tipos de cuantizacion | No disponible; únicamente exportación FP32 nativa en formato `HMHVIS01` |
| Idiomas soportados | en, zh (según etiquetas del repositorio, aplica a documentación y ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | `HMHVIS01` (formato binario propietario del runtime nativo) |
| Entrada | 224 × 224 en la mayoría de variantes; Tiny a 32 × 32 |
| Bloques × pasadas | Tiny 1×2, Nano 3×2, Small 3×2, Base 4×2, Large 3×2 |
| Tarea | Clasificación de imágenes (pipeline `image-classification`) |

## Arquitectura y entrenamiento
El codificador convierte una imagen RGB en 196 vectores de parches y un token global. El estado resultante atraviesa los bloques A, B y C dos veces cada uno, de modo que los pesos permanecen en la misma dirección de memoria mientras la representación de entrada cambia entre la primera y la segunda pasada. La segunda pasada puede, por tanto, utilizar información agregada por la primera sobre otras regiones de la imagen. Tras las múltiples llamadas, la salida alimenta un clasificador, una cabeza densa o la interfaz de características completa.

El entrenamiento se implementa a través de retropropagación nativa en C++/CUDA: las dos llamadas a cada bloque contribuyen conjuntamente a la actualización de los mismos pesos. El optimizador AdamW corre en el host. No hay detalles publicados en la información disponible sobre volumen de datos, composición del corpus ni uso de RLHF o DPO. La tarea de los modelos EDU consiste en discriminar rayas horizontales de verticales y los resultados de validación reportados son 127/128 (Tiny) y 128/128 (Nano, Small, Base y Large). Los modelos EDU incluyen configuración con orden de etiquetas, ajustes de preprocesamiento y receta de entrenamiento.

## Capacidades
- Clasificación de imágenes (dos clases en los pesos EDU) mediante vision transformer recurrente.
- Extracción de características: cada parche y el token global son accesibles para inspección.
- Inferencia offline sin dependencia de PyTorch ni de Python.
- Retropropagación nativa y entrenamiento de nuevos cabezales mediante AdamW en host.
- Test automatizado del runtime (ctest) y comparación frente a referencias independientes.
- Ejecución en CPU y en CUDA, con CLI incluida (`hmh-vision probe`).
- Soporte multilingüe en documentación (en, zh).
- No dispone de tool calling, agentes, modo thinking, visión generativa ni generación de texto.

## Casos de uso
- Entrenamiento reproducible de clasificadores simples: partir de los pesos EDU y sustituir el cabezal final para tareas binarias con pocas clases.
- Laboratorio docente de visión por computador: seguir la imagen desde los píxeles hasta la clase, inspeccionar los vectores de parche y trazar la contribución de cada pasada del bloque compartido a la actualización de pesos.
- Prototipado offline en entornos sin Python: compilar el runtime en C++17 y ejecutar clasificación en sistemas embebidos o HPC con solo la CLI nativa.
- Aprendizaje sobre atención y peso compartido: analizar cómo un mismo bloque extrae información complementaria en la primera y la segunda pasada.
- Investigación en eficiencia arquitectónica: comparar variantes Tiny/Nano/Small/Base/Large en la relación parámetros-profundo-ancho (Base es más profundo; Large es más ancho).
- Integración en pipelines CUDA existentes como biblioteca nativa (`hmh-vision`) sin arrastrar dependencias de marcos de deep learning.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandarizados (ImageNet, MMLU, HumanEval, GSM8K) en la información disponible. Los únicos resultados reportados corresponden a la tarea sintética de rayas horizontales/verticales:

| Modelo | Parámetros | Bloques × pasadas | Resultado test |
|---|---|---|---|
| Tiny EDU | 56.704 | 1 × 2 | 127/128 |
| Nano EDU | 10.621.952 | 3 × 2 | 128/128 |
| Small EDU | 23.600.640 | 3 × 2 | 128/128 |
| Base EDU | 55.324.672 | 4 × 2 | 128/128 |
| Large EDU | 86.129.664 | 3 × 2 | 128/128 |

## Requisitos de hardware
- VRAM: no disponible de forma explícita; en FP32, Large (328,56 MiB en disco) y Base (211,05 MiB) ocupan un orden de cientos de MB de memoria del modelo, más activaciones durante inferencia y entrenamiento.
- Recomendación de GPU: no se especifica. El runtime es CUDA-compatible y permite CPU; la inferencia de Tiny (0,22 MiB) cabe en cualquier CPU.
- GPU consumer: plausiblemente cualquier GPU con CUDA o incluso CPU; no hay datos oficiales publicados.
- Opciones de despliegue: runtime nativo C++17/CUDA con CMake 3.22 o superior y Ninja, generador de configuración única. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se ha publicado en la información disponible una comparación oficial con otros modelos. Como referencia general de la categoría (vision transformer de unos 55-86 M de parámetros) caben DeiT-Small/Base o ViT-Base, pero HMH Vision difiere en pesos compartidos y runtime nativo. Se indica comparativa: no disponible.

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| HMH Vision Base EDU | 55,32 M | 224 × 224 | Apache 2.0 | Hugging Face, formato propietario |
| HMH Vision Large EDU | 86,13 M | 224 × 224 | Apache 2.0 | Hugging Face, formato propietario |
| Alternativas (ViT/DeiT equivalentes) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Los pesos publicados son experimentales y educativos: distinguen rayas horizontales de verticales; no son aptos para reconocimiento real sin entrenamiento adicional.
- Formato de pesos `HMHVIS01` propietario: no hay confirmación de interoperabilidad con herramientas estándar (PyTorch, ONNX, etc.).
- Sin datos públicos sobre sesgos, robustez ante distribución o alucinaciones (al ser clasificación, se traduce en falsos positivos).
- Resolución de entrada inferior a la de transformers convencionales: Tiny operando a 32 × 32; el resto a 224 × 224.
- Idiomas de la documentación limitados a inglés y chino.
- Licencia Apache 2.0 permite uso comercial, pero no existiría garantía de calidad en producción dado el alcance educativo.
- Requiere checkpoints, catálogo y utilidades de descarga adicionales (Python opcional) para obtener pesos que no vienen incluidos en el clonado del código.

## Enlaces
- Hugging Face del proyecto: https://huggingface.co/fengraoyaoshi/HMH-Vision
- Catálogo y configuración: https://huggingface.co/fengraoyaoshi/HMH-Vision/blob/main/config.json
- Diagrama de arquitectura: https://huggingface.co/fengraoyaoshi/HMH-Vision/resolve/main/docs/architecture-en.png
- Tiny EDU: https://huggingface.co/fengraoyaoshi/HMH-Vision-Tiny-EDU
- Nano EDU: https://huggingface.co/fengraoyaoshi/HMH-Vision-Nano-EDU
- Small EDU: https://huggingface.co/fengraoyaoshi/HMH-Vision-Small-EDU
- Base EDU: https://huggingface.co/fengraoyaoshi/HMH-Vision-Base-EDU
- Large EDU: https://huggingface.co/fengraoyaoshi/HMH-Vision-Large-EDU
- Repositorio Git (clonado): https://huggingface.co/fengraoyaoshi/HMH-Vision
