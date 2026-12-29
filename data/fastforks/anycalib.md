# fastforks/anycalib

## Resumen

AnyCalib es un modelo de calibración de cámara a partir de una única imagen RGB, desarrollado por Tirado-Garín y Civera y presentado en ICCV 2025. Resuelve un problema clásico de visión por computador —estimar los parámetros intrínsecos de una cámara sin necesidad de patrones de calibración ni de múltiples vistas— prediciendo un rayo por píxel en coordenadas tangentes sobre la esfera unitaria y ajustando después un modelo de cámara mediante mínimos cuadrados lineales y refinamiento de Gauss-Newton.

La arquitectura parte de un backbone DINOv2 ViT-L/14 con un decodificador DPT ligero y muestreo convexo hacia arriba. El modelo devuelve los intrínsecos de una cámara pinhole (fx, fy, cx, cy) y el campo de visión vertical (vfov); según la model card, la variante publicada no estima gravedad. Es relevante porque permite calibrar imágenes sueltas procedentes de fuentes heterogéneas (vídeo web, datasets, fotografías) a coste de inferencia bajo: 6,79 ms por imagen de 1080x1920 con los kernels optimizados.

Esta ficha corresponde al repositorio `fastforks/anycalib`, que no aloja los pesos: actúa como model card y distribución que descarga los pesos de los autores y los verifica mediante SHA-256. El repositorio tiene 32 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-L/14 como backbone + decodificador DPT ligero con muestreo convexo; ajuste lineal y refinamiento de Gauss-Newton |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen de cualquier H x W >= 32, rellenada a múltiplo de 32) |
| Tipos de cuantizacion | no disponible (se mencionan ejecuciones en fp16 y fp32; no se documentan formatos cuantizados como GGUF o INT8) |
| Idiomas soportados | no disponible (tarea de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (código y pesos de la variante `anycalib-pinhole@1`; uso comercial permitido según la model card) |
| Formato de pesos | PyTorch (`.pt`), descargados desde los releases de GitHub de los autores |

## Arquitectura y entrenamiento

AnyCalib emplea un ViT-L/14 de DINOv2 preentrenado como extractor de características. Sobre él, un decodificador DPT ligero produce una predicción densa: un rayo por píxel expresado en coordenadas tangentes sobre la esfera unitaria, con muestreo convexo hacia arriba para mantener resoluciones altas con poco coste. A partir de esos rayos, un ajuste lineal inicial y un refinamiento posterior con Gauss-Newton estiman los intrínsecos del modelo de cámara seleccionado. El modelo devuelve la matriz de intrínsecos `[3, 3]` y el campo de visión vertical; no estima la gravedad ni el roll/pitch (aunque la model card menciona que, cuando el modelo los estima, se devuelven la dirección "arriba", roll y pitch, la variante `anycalib-pinhole` no los proporciona).

El entrenamiento parte de DINOv2 ViT-L/14, preentrenado sobre LVD-142M (el conjunto curado de imágenes web de DINOv2, no liberado públicamente), y se afina sobre el split de perspectiva de OpenPano (OP_p), formado por recortes en perspectiva de panoramas de 360 grados públicos de PolyHaven, HDRMaps, AmbientCG y BlenderKit. No se documenta en la información disponible el número de tokens ni si hubo etapas de RLHF o DPO; al ser un modelo de visión, no aplican en el sentido habitual de modelos de lenguaje.

## Capacidades

- Calibración de cámara pinhole a partir de una única imagen RGB: devuelve intrínsecos (fx, fy, cx, cy) y campo de visión vertical.
- Predicción densa de rayos por píxel en coordenadas tangentes sobre la esfera unitaria.
- Acepta imágenes de cualquier resolución H x W >= 32, rellenadas a múltiplos de 32.
- Ejecución en dos backends: `portable` (PyTorch portable) y `kernels` (kernels optimizados de `fastforks/kernel-libs`).
- Compatibilidad con `torch.compile` y exportación a TensorRT (fp16).
- Procesamiento por lotes de imágenes de tamaño fijo con latencias estables entre resoluciones.
- No realiza generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es una tarea puramente de visión.

## Casos de uso

- Calibración automática de imágenes en datasets de investigación: al aceptar resoluciones arbitrarias y devolver intrínsecos pinhole, permite normalizar imágenes de fuentes heterogéneas antes de tareas posteriores de reconstrucción o estimación de pose.
- Filtrado y control de calidad de corpus de imágenes web: detectar imágenes con campos de visión atípicos o intrínsecos incoherentes antes de entrenar otros modelos de visión.
- Preprocesado en pipelines de fotogrametría o NeRF: inicializar los intrínsecos de cámara sin disponer de datos EXIF fiables, reduciendo el coste de la calibración tipo bundle adjustment.
- Selección de miniaturas o recortes en aplicaciones de edición: usar el campo de visión vertical estimado para decidir recortes y encuadres coherentes entre imágenes de distinto origen.
- Procesamiento por lotes en servidores de visión: con 6,79 ms por imagen de 1080x1920 en el backend `kernels` (RTX 5060 Ti, fp16), es viable calibrar miles de imágenes en minutos.
- Integración en servicios de captura móvil o web: el modelo se puede embeber en un flujo que reciba una foto del usuario y sugiera ajustes de campo de visión o de cámara virtual.
- Validación de cámaras sintéticas en motores de render: comparar los intrínsecos predichos con los configurados para detectar discrepancias en simulaciones.

## Benchmarks y rendimiento

La model card incluye datos de precisión y de velocidad. La precisión se mide sobre LaMAR2k (2.000 imágenes, 1440x1920) con el protocolo de GeoCalib: AUC del error hasta 5 grados, con errores por debajo de 1 grado contados como 1. El modelo solo evalúa el campo de visión vertical (las columnas de roll y pitch aparecen como "–").

| Variante | Dataset | Original fp32 | Original fp16 | Portable | Portable fp32 | Kernels |
|---|---|---|---|---|---|---|
| `anycalib-pinhole` | LaMAR2k (2.000 imágenes) vFoV AUC@5° (%) | – / – / 51,6 | – / – / 51,6 | – / – / 51,6 | – / – / 51,6 | – / – / 51,5 |
| `anycalib-pinhole` | LaMAR2k cada 10.ª imagen (200) vFoV AUC@5° (%) | – / – / 48,5 | – / – / 48,5 | – / – / 48,4 | – / – / 48,5 | – / – / 48,4 |
| `anycalib-pinhole` | LaMAR2k redimensionado a 480x640 vFoV AUC@5° (%) | – | – | – / – / 13,0 | – | – / – / 13,0 |

Los resultados confirman que las implementaciones `portable` y `kernels` reproducen fielmente la precisión de la implementación original. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K y similares no aplican a esta tarea).

## Requisitos de hardware

- Inferencia en fp16 con backend `portable` a 1080x1920: 41,1 ms por imagen, 705 MiB asignados / 742 MiB reservados en una RTX 5060 Ti 16 GB (sm_120).
- Con backend `kernels`: 6,79 ms por imagen (5,7x frente al original, 6,1x frente a portable), 674 MiB asignados / 730 MiB reservados.
- Con `torch.compile`: 25,5 ms por imagen, 719 MiB asignados / 756 MiB reservados, 16,5 s de preparación en frío.
- Con TensorRT (fp16): 12,0 ms por imagen, 778 MiB asignados / 780 MiB reservados, 116 s de construcción del engine.
- Imágenes de 480x640: 28,9 ms (portable) / 27,6 ms (kernels), con 692–693 MiB asignados; comportamiento de tamaño fijo análogo en 1080x1920 (28,8 / 27,7 ms).
- Imagen probada hasta 3000x4000 (12 MP): pico de 1,0 GiB asignados / 1,1 GiB reservados en fp16 con portable.
- Cabe holgadamente en GPU de consumo: los picos rondan 0,7–1,1 GiB, por lo que cualquier GPU con 4 GB o más (RTX 3050, RTX 4060, RTX 5060 Ti, etc.) puede ejecutarlo.
- Tiempo de carga: 4,09 s el original, 0,62–0,73 s portable/kernels; primera llamada 0,58 s original, 0,51 s portable, 0,08 s kernels.
- Opciones de despliegue: PyTorch (portable), kernels optimizados, `torch.compile` y TensorRT. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencias y throughput medidos en RTX 5060 Ti 16 GB; los datos de rendimiento dependen de la GPU no documentada del original.

## Comparativa con modelos similares

No se proporcionan en la información disponible datos de modelos comparables de calibración de imagen única como GeoCalib u otros, más allá de mencionar que se usa el protocolo de evaluación de GeoCalib. No es posible construir una comparativa cuantitativa fiable con los datos aportados.

| Modelo | Enfoque | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnyCalib (`anycalib-pinhole`) | DINOv2 ViT-L/14 + DPT, calibración de imagen única | no disponible | no aplica | Apache-2.0 | Pesos en releases de GitHub; card en HF |
| GeoCalib | Método de referencia citado en la evaluación | no disponible | no aplica | no disponible | no disponible en esta ficha |
| Otros calibradores de imagen única | no disponible | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- La variante `anycalib-pinhole` no estima gravedad, roll ni pitch; solo devuelve intrínsecos pinhole y campo de visión vertical. Cualquier uso que requiera orientación requerirá otro modelo.
- Calidad limitada en imágenes pequeñas: al redimensionar LaMAR2k a 480x640, la AUC@5° del vFoV cae a 13,0 %, frente a 51,6 % en resolución nativa (1440x1920).
- El repositorio `fastforks/anycalib` no contiene pesos: depende de descargas externas de los releases de GitHub de los autores y de la verificación SHA-256. Si esos enlaces cambian o desaparecen, el paquete no podrá operar.
- Los datos de entrenamiento incluyen LVD-142M (no liberado) y OpenPano (panoramas públicos); los sesgos de composición y dominio de esas fuentes pueden afectar la calibración en tipos de escena poco representados.
- Riesgo de error en imágenes con distorsiones no pinhole, ojo de pez o campos de visión extremos, que no se contemplan en la tarea documentada.
- La model card marca el modelo como de nivel experimental dentro del ecosistema `fastforks`; no hay un historial de producción.
- Aunque la licencia Apache-2.0 permite uso comercial, la model card original aparece descrita como paquete de uso en investigación, por lo que conviene revisar las condiciones del repositorio original antes de un despliegue comercial.
- No hay datos publicados sobre cuantizaciones de bajo bit ni sobre ejecución en CPU.
- Los benchmarks de velocidad se han medido en una RTX 5060 Ti 16 GB; los tiempos en otras GPUs pueden diferir sustancialmente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fastforks/anycalib
- Código de `fastforks`: https://github.com/kleinicke/fastforks
- Kernels para el backend `kernels`: https://huggingface.co/fastforks/kernel-libs
- Código original de AnyCalib (commit `027a8497d893`): https://github.com/javrtg/AnyCalib
- Pesos de `anycalib-pinhole@1`: https://github.com/javrtg/AnyCalib/releases/download/v1.0.0/anycalib_pinhole.pt
- `card.toml` con hashes SHA-256 completos: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/calibration/models/anycalib/card.toml
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Licencia del proyecto original: https://github.com/javrtg/AnyCalib/blob/027a8497d893f4b2596f23d6324c05e4b81064ed/LICENSE
- README del proyecto original: https://github.com/javrtg/AnyCalib/blob/027a8497d893f4b2596f23d6324c05e4b81064ed/README.md
- Paper (Tirado-Garín y Civera, ICCV 2025): no disponible enlace directo en la información proporcionada
