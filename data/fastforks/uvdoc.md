# fastforks/uvdoc

## Resumen

UVDoc es un modelo de corrección de deformaciones geométricas en documentos (document unwarping) implementado en el paquete `fastforks`. Dado un torcedor o foto de una página curvada, doblada o arrugada, produce una imagen de la página aplanada a la misma resolución de entrada. Está basado en el método publicado por Verhoeven et al. en SIGGRAPH Asia 2023 y reproduce los pesos originales de los autores, verificándolos mediante SHA-256.

El repositorio `fastforks/uvdoc` es únicamente una *model card*: no aloja los pesos. Incluye la especificación de la variante `uvdoc@1`, que referencia los pesos originales (`best_model.pkl`) del repositorio de Tanguy Magne, e implementa dos backends de ejecución: `portable` (PyTorch) y `kernels` (kernels CUDA propios para mayor rendimiento). Su relevancia actual radica en que permite ejecutar un modelo de restauración documental con licencia MIT, con aceleración CUDA y verificación de paridad numérica frente al código original.

Aunque la tarea declarada es *restoration*, la arquitectura está especializada en el desalabeo geométrico de documentos, no en super-resolución general; el campo `scale` del modelo refleja la ampliación de la rejilla de predicción (31 x 45) a la resolución de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet dilatada con seis ramas (bridges) dilatadas paralelas; predice una rejilla de 31 x 45 posiciones de origen sobre una entrada llevada a 488 x 712 |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | No disponible; ejecución en fp16 (por defecto) y fp32 |
| Idiomas soportados | No disponibles |
| Licencia | MIT (código y pesos); el paquete original es de carácter research-use |
| Formato de pesos | `.pkl` (checkpoint original `best_model.pkl`); el repo no aloja pesos |

## Arquitectura y entrenamiento

UVDoc es una red tipo *resnet dilatado* con seis ramas dilatadas paralelas que observan la fotografía redimensionada a 488 x 712 píxeles y predicen una rejilla gruesa de 31 x 45 posiciones fuente. Esa rejilla se reescalada al tamaño de la imagen de entrada y se usa para remuestrear la fotografía a resolución completa, obteniendo la página aplanada.

El entrenamiento se realizó sobre una combinación del dataset Doc3D (documentos sintéticos renderizados con forma 3D, de Stony Brook) y el dataset UVDoc (documentos deformados pseudo-fotorrealistas, de ETH Zurich IGL), según la model card del paquete. No se menciona uso de RLHF, DPO ni datos adicionales.

No hay innovaciones técnicas declaradas más allá del propio método de desalabeo y de la optimización de inferencia mediante kernels CUDA propios (`igev`, `cudnn_hacc`, `fvm_conv`, `torch_resize`) y compilación con `torch.compile` y TensorRT.

## Capacidades

- Desalabeo (unwarping) de fotografías de páginas: corrige curvaturas, dobleces y torsiones de papel.
- Restauración de documentos aplanados manteniendo la resolución de entrada.
- Procesamiento de imágenes RGB de cualquier tamaño H x W >= 8 (redimensionadas o con padding dentro del modelo).
- Segmentación por *tiles* (`tile=`) para imágenes grandes (aunque no recomendado para el desalabeo global).
- Backends `portable` (PyTorch) y `kernels` (CUDA), con selección automática mediante `mode="auto"`.
- Inferencia en fp16 por defecto y fp32 disponible.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni visión semántica: es un modelo puramente de restauración de imagen.

## Casos de uso

- Digitalización de libros y archivos: aplanar fotografías de páginas curvadas tomadas con móvil para alimentar posteriormente un OCR.
- Escaneado con cámara de documentos doblados: corregir la geometría antes de aplicar OCR en pipelines de gestión documental.
- Procesamiento de documentos históricos: recuperar legibilidad de páginas con dobleces en fondos de archivo.
- Preprocesado en pipelines de OCR: usar `ocr.scan` para recortar la página y luego UVDoc para aplanarla, manteniendo el tamaño de la foto.
- Aplicaciones en ComfyUI y flujos de imagen: el paquete incluye soporte de procesamiento por tiles compatible con el flujo de ComfyUI.
- Servicios de escaneado móvil: integrar el modelo en una app de captura documental para ofrecer vista previa aplanada en tiempo real (latencia de unos pocos milisegundos en 512x512 con backend `kernels`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión reconocidos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El paquete sí documenta medidas de velocidad y memoria en una RTX 5060 Ti 16 GB (sm_120):

| Medida | Original fp32 | Original | Portable | Kernels |
|---|---|---|---|---|
| Tiempo 512x512 (ms) | 9,48 | 10,7 | 4,96 | 1,26 |
| Pico memoria (MiB, alloc/reserv) | 62 / 94 | — | 35 / 60 | 37 / 66 |
| Carga (s) | 0,28 | — | 0,16 | 0,26 |
| Primera llamada (s) | 0,38 | — | 0,23 | 0,09 |

| Entrada | Portable | Kernels |
|---|---|---|
| 480x640 | 5,0 ms / 35 / 62 MiB | 2,8 ms / 37 / 62 MiB |
| 1080x1920 | 5,3 ms / 99 / 118 MiB | 3,1 ms / 87 / 94 MiB |
| 12 MP 3000x4000 | — | 0,5 GiB pico |

Con `torch.compile` (512x512): 1,98 ms; con TensorRT fp16: 0,846 ms. El backend `kernels` ofrece aproximadamente 7,6x de aceleración frente al código original y 4,0x frente a `portable` en 512x512.

Paridad numérica frente al código original: en CPU fp32, |diff| máximo <= 0,002; en GPU fp16 (portable y kernels), |diff| medio <= 0,009 y p99 <= 0,06.

## Requisitos de hardware

- VRAM estimada: ~35-37 MiB de pico asignado para la entrada 512x512 (60-66 MiB reservados); ~0,5 GiB de pico para 12 MP.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA reciente; el benchmark se ejecutó en RTX 5060 Ti 16 GB (sm_120).
- Compatibilidad con GPU de consumidor: sí, cabe en cualquier GPU consumer NVIDIA moderna thanks to su bajo consumo de memoria.
- Opciones de despliegue: paquete `fastforks` (PyTorch portable), kernels CUDA propios, `torch.compile`, TensorRT, ONNX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~5 ms en 480x640 con portable y ~2,8 ms con kernels; ~1,26 ms en 512x512 con kernels.
- Backend `kernels`: requiere driver NVIDIA reciente y kernels precompilados descargados de `fastforks/kernel-libs`; si no están disponibles, lanza `BackendUnavailableError` sin fallback silencioso.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información disponible. `uvdoc` combina desalabeo documental con un empaquetado de inferencia optimizado, lo que dificulta la comparación directa con otros modelos de restauración genérica.

| Modelo | Tarea | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/uvdoc | desalabeo de documentos | no disponible | no aplica | MIT | pesos originales vía enlace externo |
| UVDoc original (tanguymagne) | desalabeo de documentos | no disponible | no aplica | MIT (código) | Github |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Espera una foto recortada a una sola página; `ocr.scan` se encarga del recorte previo.
- El output conserva el tamaño de la entrada, no el *aspect ratio* de la página original.
- La red ve la foto completa redimensionada a 488 x 712; no se recomienda usar `tile=` para el desalabeo global, ya que cada tile se desalabea por separado.
- El paquete original tiene marca "research-use": revisar las condiciones antes de un uso distinto al de investigación.
- Riesgo de alucinación geométrica en documentos extremadamente doblados o con contenido que la rejilla de 31 x 45 no pueda capturar.
- Solo aplica a fotos de páginas; no es un modelo de super-resolución general ni de restauración de contenido.
- El backend `kernels` depende de kernels precompilados para la arquitectura de la GPU y de un driver NVIDIA reciente.
- No hay datos de sesgos ni de evaluación multilingüe (no aplica, es modelo de imagen).

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/uvdoc
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Kernels: https://huggingface.co/fastforks/kernel-libs
- Código original UVDoc: https://github.com/tanguymagne/UVDoc (commit `4c9b82b53705`)
- Pesos originales: https://raw.githubusercontent.com/tanguymagne/UVDoc/4c9b82b537057aff2526e6dd118a847cdd072e82/model/best_model.pkl
- Licencia original: https://github.com/tanguymagne/UVDoc/blob/4c9b82b537057aff2526e6dd118a847cdd072e82/LICENSE
- Documentación de benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Card TOML: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/restoration/models/uvdoc/card.toml
