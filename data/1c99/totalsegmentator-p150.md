# 1c99/totalsegmentator-p150

## Resumen

TotalSegmentator-p150 es un paquete de despliegue del modelo TotalSegmentator, desarrollado originalmente por Jakob Wasserthal y colaboradores del University Hospital Basel, empaquetado por el usuario 1c99 para ejecutarse sobre hardware Tenstorrent p150. El modelo realiza segmentación automática de estructuras anatómicas en volúmenes 3D de tomografía computarizada (CT) y resonancia magnética (MR), cubriendo hasta 117 clases más fondo en la variante por defecto.

La arquitectura subyacente es nnU-Net, concretamente una PlainConvUNet de 5 etapas con 16,6 millones de parámetros en la variante `total --fast` (tarea 297), con canales de 32 a 320, InstanceNorm y LeakyReLU, operando sobre CT isotrópico de 3 mm con teselas de 112 x 112 x 128. El paquete expone un servidor HTTP propio en el puerto 20000 que acepta imágenes NIfTI 3D y devuelve mapas de etiquetas uint8 en la geometría de entrada.

Su relevancia radica en que permite ejecutar inferencia de segmentación médica 3D sobre aceleradores Tenstorrent p150, ofreciendo una alternativa a la implementación CPU/GPU de referencia para investigación, comparación de métodos y prototipado. No está destinado a uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net, PlainConvUNet de 5 etapas (16,6 M parametros en variante `total --fast`, 32 a 320 canales, InstanceNorm, LeakyReLU) |
| Parametros totales | 16,6 millones (variante por defecto `total --fast`, tarea 297) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen 3D de hasta 512 x 512 x 900 voxeles tras remuestreo y 512 x 512 x 2048 tal cual se envian) |
| Tipos de cuantizacion | bf16 para activaciones y pesos conv3d; acumulacion fp32; matmuls HiFi2 (perfil `fast`) o HiFi4 (perfil `accurate`); estadisticas InstanceNorm en bf16 (perfil `fast`) o fp32 (perfil `accurate`) |
| Idiomas soportados | no disponible (no aplica; modelo de segmentacion de imagen) |
| Licencia | TotalSegmentator weights (por variante); licencia `other` con nombre `totalsegmentator-weights-per-variant` |
| Formato de pesos | no disponible en el repositorio de Hugging Face; los pesos se descargan en tiempo de ejecucion desde las releases de GitHub de TotalSegmentator, verificados por sha256 |

## Arquitectura y entrenamiento

El modelo emplea nnU-Net con una PlainConvUNet de 5 etapas. La variante por defecto (`total --fast`, tarea 297) tiene 16,6 millones de parámetros, canales de 32 a 320, normalización InstanceNorm y activación LeakyReLU, y procesa CT isotrópico de 3 mm con teselas de 112 x 112 x 128. El paquete sirve 20 variantes de TotalSegmentator seleccionables por petición: v1, v2 y v3 `total` (default, fast, fastest y los modelos `small` de v3), `total_mr`, `body_mr`, `vertebrae_mr`, `vertebrae_body`, `breasts`, `trunk_cavities` y `brain_aneurysm` (esta última con pesos no comerciales y servida solo tras opt-in del operador).

El preprocesamiento y postprocesamiento son las funciones de TotalSegmentator 2.18.0 y nnU-Net v2: reorientación canónica, remuestreo, normalización de CT, ventana deslizante con mezcla gaussiana, promediado de folds, combinación multiparte y remuestreo de vuelta. Cada tesela de red se ejecuta en el dispositivo Tenstorrent p150. Los detalles de entrenamiento y evaluación se remiten al README original de TotalSegmentator; en la información proporcionada no se especifican el número de tokens ni la composición del dataset de entrenamiento.

## Capacidades

- Segmentación automática de estructuras anatómicas en volúmenes 3D de CT y MR.
- Cobertura de 117 clases más fondo en la variante por defecto `total --fast`.
- Selección de variante por petición entre 20 variantes de TotalSegmentator (v1, v2, v3 `total`, `total_mr`, `body_mr`, `vertebrae_mr`, `vertebrae_body`, `breasts`, `trunk_cavities`, `brain_aneurysm`).
- Entrada en formato NIfTI (`.nii` o `.nii.gz`) en cualquier orientación, con espaciado de vóxel en cabecera de 0,05 a 50 mm.
- Salida de mapa de etiquetas uint8 en la geometría de entrada, como archivo NIfTI, con recuento de vóxeles por clase y sha256 de cada checkpoint utilizado.
- Endpoint HTTP `POST /predict` con JSON y base64; `GET /health` y `GET /info` para estado, perfil de precisión y variantes disponibles.
- Perfiles de servicio `fast` y `accurate` (por defecto `accurate`) que ajustan la precisión de matmuls y estadísticas InstanceNorm.
- No dispone de API compatible con chat de OpenAI; la interfaz es la propia del modelo.

## Casos de uso

- Procesamiento por lotes de datasets de investigación en CT y MR de cuerpo completo: el modelo segmenta volúmenes 3D completos con ventana deslizante y mezcla gaussiana, adecuado para pipelines de análisis anatómico a gran escala sobre hardware Tenstorrent p150.
- Comparación de métodos frente a la implementación de referencia en CPU o GPU: al exponer un servidor HTTP con salida NIfTI y sha256 de checkpoints, permite validar reproducibilidad y medir diferencias de precisión entre el perfil `fast` y `accurate`.
- Prototipado de flujos de segmentación multiorgánica: la selección de variante por petición (`total/fast`, `total/default`, `total_v3/fast:small`, `total_mr/default`, etc.) permite adaptar el modelo a distintos dominios anatómicos sin cambiar el despliegue.
- Segmentación de vértebras y cuerpo vertebral: las variantes `vertebrae_mr` y `vertebrae_body` cubren casos específicos de columna vertebral en MR y CT.
- Segmentación de cavidades torácicas y mama: las variantes `trunk_cavities` y `breasts` permiten análisis regionales concretos dentro de un mismo servidor.
- Integración en herramientas de investigación clínica no diagnóstica: el cliente `code/tt_totalseg/server/client.py` (solo biblioteca estándar) construye peticiones desde cualquier archivo `.nii` o `.nii.gz`, selecciona variante y guarda el mapa de etiquetas devuelto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent p150 (malla P150). El modelo no está pensado para ejecutarse en GPU convencional en este paquete.
- VRAM estimada para inferencia: no disponible; el despliegue se realiza sobre p150, no sobre GPU.
- GPU recomendadas: no aplica para este paquete; la implementación upstream de TotalSegmentator puede ejecutarse en CPU o GPU, pero este paquete está empaquetado para p150.
- Cabe en consumer GPU: no disponible para este paquete; requiere hardware Tenstorrent p150.
- Opciones de despliegue: `tt serve 1c99/totalsegmentator-p150` (Tenstorrent CLI) o `tt-model serve 1c99/totalsegmentator-p150`; requiere Docker y acceso de red a github.com en la primera petición de cada variante para descargar los pesos.
- Tamaño del repositorio: 4,9 GB.
- Latencia y throughput estimados: no disponible. La primera puesta en marcha compila kernels para el dispositivo y tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- El servidor escucha en el puerto 20000 (o el siguiente libre).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TotalSegmentator-p150 (este paquete) | 16,6 M (variante `total --fast`) | Volumen 3D de hasta 512 x 512 x 900 voxeles tras remuestreo | No disponible | TotalSegmentator weights por variante | Hugging Face (paquete de despliegue para p150) |
| TotalSegmentator upstream (Wasserthal et al.) | No disponible en la informacion | Segmentacion 3D de CT y MR | Resultados publicados en el paper original (Radiology: Artificial Intelligence 2023) | TotalSegmentator weights por variante | GitHub y Zenodo |
| nnU-Net v2 | No disponible en la informacion | Framework generico de segmentacion 3D | No disponible | No disponible | GitHub |

No se dispone de datos de benchmarks comparativos en la información proporcionada para cuantificar diferencias de rendimiento entre este paquete y las alternativas.

## Limitaciones y advertencias

- No apto para uso clínico: el propio autor indica que está destinado a investigación, comparación de métodos y prototipado.
- La variante `brain_aneurysm` utiliza pesos no comerciales y solo se sirve tras opt-in explícito del operador.
- La licencia es `other` con nombre `totalsegmentator-weights-per-variant`; las condiciones varían por variante y deben revisarse en el repositorio de TotalSegmentator antes de cualquier uso comercial.
- Los pesos no están incluidos en el repositorio de Hugging Face: se descargan en tiempo de ejecución desde las releases de GitHub de TotalSegmentator, por lo que se requiere acceso de red a github.com en la primera petición de cada variante.
- Límites de entrada: espaciado de vóxel en cabecera de 0,05 a 50 mm; máximo 512 x 512 x 900 vóxeles tras remuestreo (`TOTALSEG_MAX_VOXELS`) y 512 x 512 x 2048 tal cual se envían (`TOTALSEG_MAX_INPUT_VOXELS`).
- La interfaz no es compatible con la API de chat de OpenAI; los clientes deben adaptarse al esquema propio de petición y respuesta.
- La primera puesta en marcha requiere compilación de kernels durante varios minutos.
- No se dispone de información sobre sesgos, tasas de alucinación o comportamiento fuera de los dominios anatómicos cubiertos por las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/1c99/totalsegmentator-p150
- Repositorio upstream TotalSegmentator: https://github.com/wasserth/TotalSegmentator
- Releases de pesos de TotalSegmentator: https://github.com/wasserth/TotalSegmentator/releases
- Paper (Radiology: Artificial Intelligence 2023): https://doi.org/10.1148/ryai.230024
- arXiv: https://arxiv.org/abs/2208.05868
- Tenstorrent tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
