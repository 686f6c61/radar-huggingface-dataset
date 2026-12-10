# dlwj/sketchtune-v1

## Resumen

SketchTune v1 (identificador interno EXP-063) es un modelo de elevación 2D→3D de figuras de palo (stick figures) desarrollado por el usuario dlwj. Convierte un dibujo esquemático de una figura humana en una representación 3D de su esqueleto, resolviendo el problema de reconstruir la pose tridimensional a partir de trazos bidimensionales informales, como los que producen niños o personas sin formación artística. Es relevante como referencia histórica dentro de la familia SketchTune: el autor lo ha archivado explícitamente y recomienda migrar a sketchtune-v2 para producción.

El modelo se distribuye en formato ONNX (FP32 y FP16) con un checkpoint PyTorch adicional, y está pensado para ejecutarse en el navegador mediante WebGPU, con una latencia declarada de 3,4 ms. Su tamaño es muy reducido (8,96 MiB en FP32, 4,49 MiB en FP16), lo que lo hace apto para despliegues en cliente sin infraestructura de servidor.

La arquitectura se basa en un regresor CoordConv acoplado que mapea directamente de la imagen 2D al esqueleto 3D. El autor señala que esta aproximación fue sustituida en v2 por un diseño desacoplado (DSNT anclado en 2D más un lifter invariante a escala con K=3), lo que indica limitaciones conocidas del enfoque de v1 en cuanto a robustez y recall de extremidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor CoordConv 2D→3D (elevación de figuras de palo a esqueleto 3D) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | FP32 y FP16 (ONNX); checkpoint PyTorch en precisión original |
| Idiomas soportados | no disponible (no aplica, modelo de imagen a 3D) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32 y FP16) y checkpoint PyTorch (.pt) |

## Arquitectura y entrenamiento

SketchTune v1 emplea un regresor basado en CoordConv que toma como entrada una imagen de una figura de palo y predice directamente las coordenadas 3D del esqueleto correspondiente. CoordConv añade canales de coordenadas explícitas a la convolución, lo que en teoría ayuda al modelo a razonar sobre posiciones absolutas en la imagen, algo crítico cuando la entrada son trazos escasos y sin textura. El diseño es un pipeline acoplado: la localización 2D de las articulaciones y su elevación a 3D se resuelven en un único paso, lo que el autor identifica como la causa principal de las limitaciones que motivaron el rediseño de v2.

El entrenamiento utiliza el dataset dlwj/sketchtune-dataset, según declara la model card. No se especifican en la información disponible el número de tokens, el volumen de muestras, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o ajuste por preferencias, algo por otra parte poco habitual en un modelo de regresión geométrica de este tamaño. La innovación técnica destacable no está en el entrenamiento sino en el despliegue: exportación a ONNX en FP16 para inferencia en WebGPU con latencia de milisegundos.

## Capacidades

- Elevación de figuras de palo 2D a esqueletos 3D: entrada imagen, salida coordenadas 3D de articulaciones.
- Inferencia en navegador mediante WebGPU, con latencia declarada de 3,4 ms.
- Ejecución en FP32 y FP16, con versiones ONNX de 8,96 MiB y 4,49 MiB respectivamente.
- Disponibilidad de checkpoint PyTorch para reentrenamiento o integración en pipelines de Python.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente perceptivo y de regresión geométrica.
- No dispone de capacidades multilingües ni de generación de texto.
- No tiene modo de razonamiento (thinking), visión general ni audio: su dominio es exclusivamente el dibujo esquemático de figuras humanas.

## Casos de uso

- Previsualización 3D en el navegador para aplicaciones de dibujo: al integrar el ONNX FP16 con WebGPU, la aplicación puede mostrar en tiempo real una figura 3D a partir del trazo del usuario con 3,4 ms de latencia, sin enviar datos a un servidor.
- Herramientas educativas de dibujo anatómico: el modelo permite convertir bocetos de alumnos en esqueletos 3D para ilustrar proporciones y posturas, aprovechando su tolerancia a trazos informales de figuras de palo.
- Prototipado rápido de animación esquemática: un animador puede dibujar poses clave en 2D y obtener un esqueleto 3D base para blockouts, aunque para producción conviene migrar a v2 por su mejor recall de piernas y uprightness.
- Aplicaciones offline o de bajo consumo: con 4,49 MiB en FP16, el modelo puede empaquetarse en una PWA o aplicación de escritorio y ejecutarse sin GPU dedicada de servidor.
- Investigación en elevación 2D→3D: sirve como línea base reproducible (checkpoint PyTorch incluido) para comparar contra arquitecturas desacopladas como la de v2.
- Filtrado y análisis de corpus de dibujos infantiles: permite extraer poses 3D de colecciones de figuras de palo para estudios de desarrollo motor o de percepción visual, siempre que se acepte su precisión limitada (70,69 mm WTA-MPJPE).
- Integración en pipelines de captura de movimiento de bajo coste: como primer paso para inicializar un solver de pose a partir de bocetos, aunque la métrica de error aconseja usarlo solo como aproximación.

## Benchmarks y rendimiento

| Metrica | SketchTune v1 |
|---|---|
| WTA-MPJPE | 70,69 mm |
| Latencia WebGPU | 3,4 ms |
| Uprightness | no disponible para v1 |
| Recall de piernas | no disponible para v1 |

No se han publicado resultados de benchmarks adicionales (MPJPE medio, PCK, etc.) en la información disponible. La model card solo reporta WTA-MPJPE y latencia para v1, y menciona que v2 alcanza 100 % de uprightness y recall de piernas en dibujos informales e infantiles, sin cifras equivalentes para v1.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier cuantización; el modelo FP32 ocupa 8,96 MiB y el FP16 4,49 MiB.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la versión ONNX (integradas incluidas); para el checkpoint PyTorch, cualquier GPU consumer con al menos 1 GB de memoria libre.
- Cabe en cualquier GPU consumer, e incluso en CPU para inferencia por lotes pequeños; la latencia de 3,4 ms está medida en WebGPU.
- Opciones de despliegue: ONNX Runtime Web con WebGPU, ONNX Runtime nativo, PyTorch para el checkpoint .pt.
- Latencia y throughput: 3,4 ms por inferencia en WebGPU según el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada/salida | Precision (WTA-MPJPE) | Licencia | Estado |
|---|---|---|---|---|---|
| SketchTune v1 | no disponible | Figura de palo 2D → esqueleto 3D | 70,69 mm | Apache 2.0 | Archivado |
| SketchTune v2 | no disponible (6,61 MB) | Figura de palo 2D → esqueleto 3D | no disponible | no disponible | Activo, recomendado por el autor |
| Otros elevadores 2D→3D genéricos | no disponible | Pose 2D → pose 3D | no disponible | varía | no disponible |

La única comparación directa documentada es con sketchtune-v2, su sucesor dentro de la misma familia. No se dispone de datos de benchmarks de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo archivado: el autor recomienda explícitamente no usarlo en producción y migrar a sketchtune-v2.
- Precisión limitada: 70,69 mm de WTA-MPJPE, sin cifras publicadas de uprightness ni de recall de piernas para v1; v2 se presenta como superior en ambos aspectos.
- Arquitectura acoplada: el regresor CoordConv único dificulta corregir errores de localización 2D y de elevación 3D de forma independiente.
- Dominio restringido a figuras de palo; no se ha validado para dibujos detallados, fotografías ni poses complejas.
- Riesgo de fallo en dibujos con oclusiones, extremidades cruzadas o proporciones atípicas; no hay documentación sobre sesgos demográficos ni de estilo.
- Licencia Apache 2.0: permite uso comercial y modificación, pero al tratarse de un modelo archivado no habrá mantenimiento ni correcciones de seguridad.
- No se especifican limitaciones de idioma porque el modelo no procesa texto; cualquier uso que dependa de metadatos textuales queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dlwj/sketchtune-v1
- Sucesor recomendado: https://huggingface.co/dlwj/sketchtune-v2
- Dataset: https://huggingface.co/datasets/dlwj/sketchtune-dataset
