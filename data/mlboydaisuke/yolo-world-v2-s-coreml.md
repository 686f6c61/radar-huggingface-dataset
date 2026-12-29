# mlboydaisuke/YOLO-World-V2-S-CoreML

## Resumen
YOLO-World-V2-S-CoreML es una conversion a Core ML del detector de objetos de vocabulario abierto YOLO-World (variante V2-S) acompanado del codificador de texto CLIP ViT-B/32, orientada a inferencia en dispositivo en iPhone, iPad y Mac. Lo publica mlboydaisuke (Daisuke Majima, john-rocky) a partir del trabajo upstream de AILab-CVC. Resuelve la deteccion zero-shot mediante consultas en lenguaje natural: el usuario describe con texto las clases que quiere localizar y el modelo devuelve las cajas delimitadoras sin entrenamiento especifico para esas categorias.

Es relevante porque traslada un detector abierto a un pipeline 100 % local en hardware Apple (ANE, GPU y CPU), sin servidor ni conectividad, con dos paquetes Core ML de 23 MB y 111 MB (134 MB comprimidos) y un pico de memoria de aproximadamente 600 MB. El autor indica que la conversion se verifico con configuraciones concretas de `compute_units` por paquete y que cambiarlas puede alterar la numerica o provocar fallos, algo critico para quien integre el modelo en produccion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | YOLO-World V2-S (detector abierto) + CLIP ViT-B/32 (codificador de texto), convertidos a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos convertidos a Core ML; el autor menciona numerica FP16 en las notas de conversion) |
| Idiomas soportados | no disponible (consultas de texto procesadas por CLIP ViT-B/32; idiomas cubiertos no especificados) |
| Licencia | GPL-3.0 |
| Formato de pesos | Core ML `.mlpackage` comprimido en `.zip` (dos paquetes) |

## Arquitectura y entrenamiento
El modelo combina, por un lado, el detector YOLO-World V2-S de AILab-CVC, que extiende la familia YOLO con deteccion de vocabulario abierto y capacidad zero-shot, y por otro un codificador de texto CLIP ViT-B/32 (`clip_text_encoder.mlpackage.zip`, 111 MB, `computeUnits: cpuOnly`) que transforma las consultas textuales en embeddings. El paquete detector (`yoloworld_detector.mlpackage.zip`, 23 MB, `computeUnits: all`) consume esas representaciones para localizar objetos. Los paquetes son apatridas: no gestionan secuencias ni estado interno, de modo que toda la logica de ejecucion y el buffer de resultados residen en Swift.

La conversion se realizo con `coremltools` sobre el repositorio oficial de AILab-CVC. El autor documenta en sus notas los problemas encontrados durante la conversion (desbordamiento FP16 en la atencion, limites de buffer del ANE y tratamiento de strides). Los detalles completos de entrenamiento del modelo original (numero de tokens de imagen-texto, composicion del dataset, uso de RLHF/DPO, tecnicas de data augmentation o reparameterization) no se especifican en la informacion disponible.

## Capacidades
- Deteccion de objetos de vocabulario abierto mediante consultas de texto libres (zero-shot object detection).
- Localizacion de clases no vistas durante el entrenamiento supervisado cerrado.
- Inferencia completamente local en iPhone, iPad y Mac mediante Core ML (ANE, GPU y CPU).
- Ejecucion en dos fases secuenciales: codificacion de texto con CLIP y deteccion con YOLO-World.
- Integracion en aplicaciones Swift/SwiftUI mediante `MLModel` y `MLModel.compileModel(at:)`.
- Soporte de despliegue en runtime: compilacion de `.mlpackage` descargado o inclusion en la app para compilacion en tiempo de build.
- No dispone de tool calling, razonamiento multi-paso, generacion de texto, vision generativa ni modo de reflexion.

## Casos de uso
- Aplicaciones iOS de inventario visual: el usuario escribe "tornillos, llaves inglesas" y la app detecta y cuenta las piezas en fotos de taller, con inferencia 100 % local y sin subir imagenes a un servidor.
- Asistencia de accesibilidad: sobre el flujo de camara del iPhone, etiquetar en tiempo real objetos relevantes (puertas, escaleras, semaforos) consultados mediante voz convertida en texto por el sistema operativo, sin red.
- Control de calidad industrial en Mac: detectar componentes o defectos descritos con texto sobre imagenes capturadas por camara USB, sin entrenar un detector nuevo para cada referencia.
- Organizacion de fotos en app de escritorio: filtrar imagenes locales por categorias descritas textualmente ("barcos, perros pequeños") para clasificar encuadres o etiquetar carpetas.
- Busqueda visual en bibliotecas de imagenes medicas o cientificas de bajo riesgo: localizar regiones mediante prompts, aunque no se recomienda para decisiones clinicas.
- Prototipos de investigacion en deteccion abierta: evaluar YOLO-World en dispositivo sin infraestructura de servidor, valida para pruebas de concepto y comparaciones frente a variantes en servidor.
- Automatizacion en robótica o drones de hobby basados en Apple silicon: revision de imagenes con consultas cambiantes sin reentrenamiento.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor si aporta metricas operativas de los paquetes:

| Metrica | Valor |
|---|---:|
| Tamano comprimido del paquete detector | 23 MB |
| Tamano comprimido del codificador CLIP | 111 MB |
| Tamano total de descarga | 134 MB |
| Pico de RAM estimado | ~600 MB |
| Version minima de iOS | 17.0 |

## Requisitos de hardware
- VRAM/RAM: pico de memoria aproximado de 600 MB segun el autor.
- Plataformas: iPhone, iPad y Mac con iOS/iPadOS 17.0 o superior.
- GPU/ANE: paquete detector configurado para `computeUnits: .all`; el codificador CLIP para `cpuOnly`. Cambiar estas configuraciones puede alterar la numerica (desbordamiento FP16 en la atencion) o fallar en la GPU.
- Cabe en iPhone y iPad modernos; se recomienda liberar un paquete antes de cargar el siguiente, ya que dos modelos Core ML grandes simultaneos pueden provocar OOM en iPhone.
- Opciones de despliegue: Core ML integrado en Xcode, carga en runtime con `MLModel.compileModel(at:)`, o la app Models Zoo en el App Store.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Formato | Deteccion abierta | Contexto/tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO-World-V2-S-CoreML (este) | Core ML | Si, mediante CLIP ViT-B/32 | 134 MB comprimido, ~600 MB RAM | GPL-3.0 | Hugging Face |
| YOLO-World V2-S original (AILab-CVC) | PyTorch/ONNX (upstream) | Si | Pesos completos del detector | GPL-3.0 (hereda el original) | GitHub AILab-CVC |
| Grounding DINO | PyTorch | Si, open-vocabulary | Modelo de mayor tamano; requiere GPU | no disponible en esta ficha | Repositorio publico |
| OWL-ViT | PyTorch | Si, zero-shot | Basado en transformer vision-language | no disponible en esta ficha | Hugging Face |

Nota: los datos de Grounding DINO y OWL-ViT no provienen de las fuentes consultadas en esta busqueda; considerense como referencia general y verifiquense antes de un uso comparativo serio.

## Limitaciones y advertencias
- Licencia GPL-3.0: impone obligaciones copyleft; cualquier distribucion derivada que incluya el modelo debe respetar esas condiciones, lo cual puede ser incompatible con apps propietarias o cerradas en la App Store segun el criterio legal aplicable.
- Riesgo de alucinacion en deteccion: al aceptar consultas abiertas, el modelo puede devolver cajas para clases que no existen en la imagen o con puntuaciones infladas; requiere umbralizacion y validacion.
- Latencia y precision dependen de la consulta textual y de la resolucion de entrada; no hay metricas publicadas de mAP en este repositorio.
- Las notas de conversion advierten de que modificar `computeUnits` respecto a la configuracion verificada puede cambiar la numerica o provocar fallos; no es una eleccion libre.
- Dos paquetes Core ML deben cargarse de forma secuencial y liberando memoria; hacerlo en paralelo puede causar OOM en iPhone.
- Los pesos son especificos para Apple silicon y Core ML; su uso en Linux o Windows requiere alternativas (por ejemplo, el modelo original de AILab-CVC).
- No se ha publicado informacion sobre sesgos en las categorias o en el CLIP ViT-B/32 subyacente, ni sobre comportamiento en dominios distintos de los contemplados en el entrenamiento original.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/YOLO-World-V2-S-CoreML
- Repositorio upstream YOLO-World: https://github.com/AILab-CVC/YOLO-World
- Repositorio CoreML-Models: https://github.com/john-rocky/CoreML-Models
- App de ejemplo SwiftUI: https://github.com/john-rocky/CoreML-Models/tree/master/sample_apps/YOLOWorldDemo
- Notas de conversion: https://github.com/john-rocky/CoreML-Models/blob/master/docs/coreml_conversion_notes.md
- App Models Zoo: https://apps.apple.com/app/id6762083207
- Solicitudes de modelos on-device: https://github.com/john-rocky/on-device-requests
- Coleccion Core ML Model Zoo: https://huggingface.co/collections/mlboydaisuke/core-ml-model-zoo-6a7078dc888e7b13efd35631
- Paper YOLO-World (arXiv 2401.17270): https://arxiv.org/abs/2401.17270
