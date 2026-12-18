# 1c99/totalsegmentator-p150

## Resumen

`1c99/totalsegmentator-p150` es un paquete de despliegue que permite ejecutar TotalSegmentator, el modelo de segmentación anatómica en volúmenes 3D de TC y RM desarrollado por Jakob Wasserthal y colaboradores del Hospital Universitario de Basilea, sobre hardware Tenstorrent p150. No se trata de un modelo nuevo: los pesos son los originales de TotalSegmentator, descargados en tiempo de ejecución desde las releases de GitHub del proyecto upstream, y el paquete aporta la infraestructura de servicio (contenedor Docker, servidor HTTP propio y registro de variantes con comprobación sha256).

El modelo subyacente es una nnU-Net (PlainConvUNet de 5 etapas) que segmenta hasta 104 estructuras anatómicas en volúmenes de TC de cuerpo completo. La variante por defecto, `total --fast` (task 297), tiene 16,6 millones de parámetros, opera sobre TC de 3 mm isotrópicos con teselas de 112 x 112 x 128 vóxeles y produce 117 clases más fondo. El paquete expone 20 variantes de TotalSegmentator (v1, v2, v3 `total`, variantes de RM, vértebras, cavidades del tronco, aneurisma cerebral, etc.) seleccionables por petición.

Es relevante porque demuestra la portabilidad de un pipeline clínico de segmentación 3D completo (preprocesado, inferencia por ventana deslizante con mezcla gaussiana, promediado de folds y postprocesado) a aceleradores Tenstorrent, con perfiles de precisión configurables (`fast` y `accurate`). Su uso previsto es exclusivamente de investigación: no está destinado a uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net, PlainConvUNet de 5 etapas (InstanceNorm, LeakyReLU), 32 a 320 canales |
| Parametros totales | 16,6 M (variante por defecto `total --fast`, task 297) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de segmentación de imagen 3D; entrada máxima 512 x 512 x 900 vóxeles tras remuestreo y 512 x 512 x 2048 tal cual se envía) |
| Tipos de cuantizacion | no disponible; el paquete sirve en bf16 con acumulación fp32 (perfiles `fast` y `accurate`) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | `totalsegmentator-weights-per-variant` (licencia por variante; algunas variantes como `brain_aneurysm` son no comerciales y requieren opt-in del operador) |
| Formato de pesos | pesos originales de TotalSegmentator descargados de GitHub Releases (no incluidos en la imagen ni en el repo de HF); el repo de HF ocupa 1,3 GB e incluye código, registro de variantes y una muestra de TC |

## Arquitectura y entrenamiento

La red es una U-Net convolucional 3D de 5 etapas (PlainConvUNet) con normalización de instancia y activación LeakyReLU, entrenada dentro del framework nnU-Net v2 sobre TC de 3 mm isotrópicos. La inferencia se realiza con ventana deslizante y mezcla gaussiana, promediado de folds y combinación de partes múltiples; el preprocesado y postprocesado son las funciones de TotalSegmentator 2.18.0 y nnU-Net v2 (reorientación canónica, remuestreo, normalización de TC en unidades Hounsfield, remuestreo de vuelta a la geometría original). Cada tesela de la red se ejecuta en el dispositivo Tenstorrent.

Los detalles de entrenamiento (número de tokens o volúmenes, composición del dataset, aumentos de datos) no se incluyen en la información disponible y se remiten al README upstream y al artículo de Wasserthal et al. (Radiology: Artificial Intelligence, 2023). La innovación técnica del paquete no está en el modelo sino en el despliegue: dos perfiles de servicio en p150 (`fast`: matmuls HiFi2, estadísticas de InstanceNorm en bf16; `accurate`, por defecto: matmuls HiFi4 y estadísticas de InstanceNorm en fp32), con acumulación fp32 en ambos casos.

## Capacidades

- Segmentación anatómica 3D en volúmenes de TC y RM de cuerpo completo, con hasta 104 estructuras y 117 clases más fondo en la variante por defecto.
- 20 variantes seleccionables por petición: v1, v2 y v3 `total` (default, fast, fastest y los modelos `small` de v3), `total_mr`, `body_mr`, `vertebrae_mr`, `vertebrae_body`, `breasts`, `trunk_cavities` y `brain_aneurysm`.
- Entrada en formato NIfTI (`.nii` o `.nii.gz`) en cualquier orientación, con espaciado de vóxel en cabecera entre 0,05 y 50 mm; TC en unidades Hounsfield o RM para las variantes de RM.
- Salida como mapa de etiquetas uint8 en la geometría de entrada, en archivo NIfTI, acompañado de recuento de vóxeles por clase y el sha256 de cada checkpoint utilizado.
- Servidor HTTP propio en el puerto 20000 con `POST /predict`, `GET /health`, `GET /info` (estado, perfil de precisión y variantes disponibles) y `GET /v1/models` como stub. No es una API compatible con OpenAI.
- No soporta tool calling, agentes, razonamiento multi-turno ni capacidades de lenguaje: no es un modelo generativo de texto.

## Casos de uso

- Procesamiento por lotes de datasets de investigación en TC de cuerpo completo: el servidor acepta volúmenes NIfTI individuales vía `POST /predict` y devuelve mapas de etiquetas con recuentos por clase, lo que permite automatizar la segmentación de cohortes completas sobre hardware p150.
- Comparación de métodos frente a la implementación upstream en CPU o GPU: al usar exactamente los mismos pesos y las mismas funciones de preprocesado y postprocesado de TotalSegmentator 2.18.0, los resultados son directamente comparables con la referencia.
- Prototipado de pipelines de análisis radiológico: la salida con recuento de vóxeles por clase y sha256 de checkpoints facilita la trazabilidad y la reproducibilidad en estudios metodológicos.
- Segmentación de vértebras y cuerpo vertebral: las variantes `vertebrae_mr` y `vertebrae_body` cubren casos de columna en RM y TC, útiles en estudios de imagen vertebral.
- Segmentación de cavidades del tronco y tejido mamario: las variantes `trunk_cavities` y `breasts` permiten análisis regionales específicos sobre volúmenes ya adquiridos.
- Evaluación de precisión numérica en aceleradores: los perfiles `fast` (HiFi2) y `accurate` (HiFi4, por defecto) permiten medir el impacto de la precisión de matmuls y de las estadísticas de InstanceNorm en la calidad de la segmentación.
- Investigación en aneurismas cerebrales: la variante `brain_aneurysm` está disponible solo tras opt-in del operador por sus pesos no comerciales, adecuada para proyectos de investigación con esa restricción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al README upstream y al artículo de Wasserthal et al. (Radiology: Artificial Intelligence, 2023) para los detalles de entrenamiento y evaluación.

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent p150 (mesh P150). No se documenta soporte para GPU NVIDIA, AMD ni CPU en este paquete.
- VRAM: no aplica; el paquete está diseñado para el acelerador p150 y no se proporcionan cifras de memoria del dispositivo.
- El repositorio de Hugging Face ocupa 1,3 GB, pero los pesos de cada variante se descargan de GitHub Releases en la primera petición y no están incluidos en la imagen.
- Despliegue: `tt serve 1c99/totalsegmentator-p150` (requiere Tenstorrent CLI, `uv tool install tenstorrent`, y Docker) o `tt-model serve 1c99/totalsegmentator-p150`. El servidor HTTP escucha en el puerto 20000 o el siguiente libre.
- La primera puesta en marcha compila kernels para el dispositivo y tarda varios minutos; el servidor está listo cuando registra `Application startup complete`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requiere acceso de red a github.com en la primera petición de cada variante para descargar los pesos con comprobación sha256.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Variantes | Licencia | Hardware |
|---|---|---|---|---|---|
| `1c99/totalsegmentator-p150` | 16,6 M (variante por defecto) | NIfTI 3D, TC/RM | 20 variantes de TotalSegmentator | `totalsegmentator-weights-per-variant` (por variante) | Tenstorrent p150 |
| TotalSegmentator upstream | 16,6 M (misma red) | NIfTI 3D, TC/RM | Las mismas 20 variantes | Licencia por variante (GitHub) | CPU y GPU (PyTorch) |
| nnU-Net v2 genérico | Depende de la tarea | NIfTI 3D | Configurable por dataset | Apache 2.0 (framework) | CPU y GPU |

La diferencia principal frente al upstream es el backend de ejecución: el paquete de `1c99` ejecuta las teselas de la red en p150 con perfiles de precisión configurables, mientras que el upstream usa PyTorch sobre CPU o GPU. Los pesos y el pipeline de preprocesado y postprocesado son idénticos, por lo que la comparación de calidad es directa. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigación: la model card indica explícitamente que no es para uso clínico.
- Licencia por variante: algunas variantes, como `brain_aneurysm`, tienen pesos no comerciales y solo se sirven tras opt-in del operador (`TOTALSEG_ALLOW_NONCOMMERC...` en la configuración del servidor). Es necesario revisar la licencia de cada variante antes de usarla.
- Dependencia de red: los pesos no se distribuyen en el repositorio de Hugging Face; se descargan de GitHub Releases en la primera petición de cada variante, lo que exige acceso a github.com y complica entornos aislados.
- Dependencia de hardware: solo funciona en Tenstorrent p150; no hay soporte documentado para otras plataformas en este paquete.
- Límites de entrada: espaciado de vóxel en cabecera entre 0,05 y 50 mm, máximo 512 x 512 x 900 vóxeles tras remuestreo al espaciado de la red y 512 x 512 x 2048 tal cual se envía; los volúmenes mayores deben recortarse o remuestrearse antes.
- API no estándar: el servidor expone formas de petición y respuesta propias del modelo, no una API compatible con OpenAI; `GET /v1/models` es solo un stub.
- Primera ejecución lenta: la compilación de kernels para el dispositivo tarda varios minutos.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe porque no aplican a un modelo de segmentación de imagen.
- Los detalles de entrenamiento y evaluación no están en la información disponible y deben consultarse en el artículo y el README upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1c99/totalsegmentator-p150
- Repositorio upstream TotalSegmentator: https://github.com/wasserth/TotalSegmentator
- Releases de pesos de TotalSegmentator: https://github.com/wasserth/TotalSegmentator/releases
- Artículo (Radiology: Artificial Intelligence, 2023): https://doi.org/10.1148/ryai.230024
- Preprint arXiv: https://arxiv.org/abs/2208.05868
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
