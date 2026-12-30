# eng7mi/road-damage-model

## Resumen

`eng7mi/road-damage-model` es una red U-Net-lite para segmentación semántica de daños en el firme de carreteras, publicada por el usuario eng7mi (Abdulaziz Mohammed Alqudimi) dentro de su AI Vision Suite. El modelo segmenta imágenes de 256×256 en cuatro clases contractuales: fondo, bache (pothole), grieta (crack) y parche (patch), y se distribuye con pesos en PyTorch y ONNX, además de un pipeline de postprocesado que extrae instancias y estima severidad y prioridad de reparación según reglas geométricas documentadas en `config.json`.

Su relevancia práctica reside en que ocupa menos de 0,5 millones de parámetros (482.500), pesa alrededor de 1,9 MB y se ejecuta en CPU (28,7 ms de latencia media en ONNX sobre 2 vCPU para una imagen de 256×256), lo que lo hace adecuado para inspección preliminar en entornos sin GPU. La model card es explícita sobre el dominio: el entrenamiento se realizó sobre 2.600 pares imagen-máscara generados de forma procedural, no sobre fotografía real de carreteras.

El autor declara un mIoU de 0,8797 y una precisión de píxel de 0,9937 sobre el split de test de 390 imágenes del dataset `eng7mi/road-damage-dataset`, resultados no verificados de forma externa y restringidos al dominio sintético de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net-lite (encoder 16→32→64, cuello de botella 128, decoder simétrico con skip connections y convoluciones transpuestas) |
| Parametros totales | 482.500 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen de 256×256 píxeles, 1 canal en escala de grises, float32 normalizado (uint8/255) |
| Tipos de cuantizacion | No se documentan cuantizaciones específicas; exportación ONNX opset 17 (~1,9 MB) y state dict de PyTorch (~1,9 MB) |
| Idiomas soportados | Etiquetas y documentación en árabe (ar) e inglés (en); la salida es un mapa de segmentación, no texto |
| Licencia | MIT según la etiqueta de Hugging Face y la sección final de la model card; el cuerpo árabe de la model card indica CC BY 4.0 (discrepancia a revisar) |
| Formato de pesos | `model.onnx` (opset 17, eje de batch dinámico), `model.pt` (state dict), `labels.json`, `config.json` |

## Arquitectura y entrenamiento

U-Net-lite con encoder de tres etapas (16→32→64 canales), cuello de botella de 128 y decoder espejo con conexiones de salto. La entrada es un tensor `(batch, 1, 256, 256)` en float32 y la salida, logits `(batch, 4, 256, 256)` que se convierten en probabilidades mediante softmax y en mapa de clases mediante argmax. Las clases tienen índices contractuales: 0 fondo, 1 bache, 2 grieta, 3 parche.

El entrenamiento se realizó durante 27 épocas (aproximadamente 20 minutos en 2 vCPU, semilla 42) sobre 2.600 pares de 256×256 generados de forma procedural con asfalto sintético y ruido filtrado (split 1820/390/390 de entrenamiento/validación/test). No se documenta el uso de RLHF/DPO ni de datos reales anotados. La paridad entre PyTorch y ONNX se verificó con una diferencia máxima de 7,15e-06 (umbral declarado de 1e-3), y la latencia media de ONNX en 256×256 sobre 2 vCPU es de 28,69 ms frente a unos 50,2 ms en PyTorch.

## Capacidades

- Segmentación semántica densa de 4 clases en imágenes de firme (fondo, bache, grieta, parche) a 256×256.
- Extracción de instancias tras el postprocesado: cajas envolventes y áreas por defecto detectado, con tasa de detección declarada de 0,98515 para baches (IoU > 0,3), 0,80723 para grietas y 1,0 para parches.
- Estimación de severidad y prioridad de reparación mediante reglas geométricas documentadas en `config.json`.
- Inferencia sobre CPU en formato ONNX con eje de batch dinámico, lo que permite procesar lotes de imágenes o fotogramas.
- Soporte para imágenes en escala de grises; las imágenes no cuadradas se recortan de forma central antes del reescalado.
- Interfaz de usuario en árabe (Streamlit) descrita por el autor para analizar una imagen o un vídeo y descargar un informe JSON.
- No soporta tool calling, ni razonamiento multi-paso, ni salida de texto generativo, ni audio o vídeo nativo más allá del procesamiento fotograma a fotograma.

## Casos de uso

- Inspección preliminar de firmes en municipios: procesar lotes de fotografías de asfalto en CPU para obtener mapas de baches, grietas y parches y priorizar visitas de las brigadas de mantenimiento con el índice de severidad del postprocesado.
- Despliegue en dispositivos de borde sin GPU: el modelo ONNX de 1,9 MB se ejecuta en 28,69 ms por imagen de 256×256 sobre 2 vCPU, por lo que cabe en ordenadores de campo, mini-PC o placas embebidas para triaje rápido en ruta.
- Integración en un pipeline de vídeo: recorrer un vídeo de inspección fotograma a fotograma con inferencia ONNX y exportar los informes JSON por fotograma para construir un inventario georreferenciable de defectos.
- Prototipado de aplicaciones smart city: usar la salida de 4 clases y las cajas de instancias como entrada de cuadros de mando de mantenimiento urbano en fase de prueba de concepto, siempre con revisión humana.
- Investigación y docencia en segmentación con recursos limitados: su tamaño (482.500 parámetros) y su entrenamiento en 27 épocas y 20 minutos en 2 vCPU lo hacen útil como referencia reproducible para comparar arquitecturas U-Net y técnicas de exportación ONNX.
- Validación de pipelines de cuantización y aceleración: la paridad documentada entre PyTorch y ONNX (7,15e-06) sirve como caso de prueba para verificar exportaciones propias en proyectos de visión por computador.
- Interfaz en árabe para operadores locales: la aplicación Streamlit con interfaz árabe y descarga de informe JSON está pensada para equipos de mantenimiento que no manejan inglés.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados externamente) sobre el split de test de 390 imágenes de `eng7mi/road-damage-dataset`:

| Metrica | Valor |
|---|---|
| mIoU (test, 390 imagenes) | 0,87967 |
| Precision de pixel | 0,99368 |
| IoU fondo | 0,99327 |
| IoU bache | 0,89973 |
| IoU grieta | 0,65564 |
| IoU parche | 0,97003 |
| Deteccion de instancias de bache (IoU > 0,3) | 0,98515 (199/202) |
| Deteccion de instancias de grieta | 0,80723 (201/249) |
| Deteccion de instancias de parche | 1,0 (153/153) |
| Paridad ONNX (max abs torch - onnx) | 7,15e-06 |
| Latencia ONNX media (256×256, 2 vCPU) | 28,69 ms |

No se han publicado resultados de benchmarks en la informacion disponible frente a otros modelos de segmentación de daños en carretera (por ejemplo, variantes de U-Net o SegFormer entrenadas con datos reales), y los valores anteriores corresponden exclusivamente al dominio sintético del dataset del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 50 MB en cualquiera de los formatos; el modelo (482.500 parámetros, ~1,9 MB de pesos) cabe holgadamente en memoria de CPU.
- GPU recomendadas: ninguna específica; el autor documenta ejecución en CPU (2 vCPU). Cualquier GPU consumer (GTX serie 10xx en adelante, RTX 20xx/30xx/40xx) puede acelerar la inferencia en PyTorch u ONNX Runtime.
- Cabe en GPU consumer: sí, en cualquier GPU consumer y también en CPU sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider` documentado), PyTorch; el formato es compatible con despliegues embebidos mediante ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación de imágenes.
- Latencia y throughput estimados: 28,69 ms de latencia media por imagen de 256×256 en ONNX sobre 2 vCPU y ~50,2 ms en PyTorch, según el autor. No se publica throughput agregado ni percentiles P50/P95 en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eng7mi/road-damage-model | 482.500 | Imagen 256×256 monocanal, 4 clases | mIoU 0,8797; precision de pixel 0,9937 (dominio sintetico) | MIT (etiqueta) / CC BY 4.0 (texto de la model card) | Hugging Face, ONNX y PyTorch |
| Otras U-Net para daños en carretera | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |
| SegFormer / modelos de segmentacion general | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos de modelos comparables en la información proporcionada; la comparativa directa tendría que apoyarse en el propio dataset y en la advertencia del autor de que las métricas solo son válidas sobre su dominio sintético.

## Limitaciones y advertencias

- Dominio sintético: entrenado con 2.600 imágenes de asfalto generadas de forma procedural con ruido filtrado; el autor advierte que sobre fotografías reales no etiquetadas las evaluaciones cualitativas han sido dispares y muestran tendencia a la sobresegmentación.
- Clase más débil: la grieta alcanza solo IoU 0,656 y recuerdo 0,741; los trazos finos tienen bordes a nivel de píxel.
- Sensibilidad a perturbaciones: el mIoU se degrada de forma acusada con niebla (σ=2) o ruido (σ=16).
- Campo de visión: las imágenes no cuadradas se recortan de forma central antes del reescalado, por lo que se pierde información fuera del cuadrado central.
- Reglas de severidad heurísticas, no basadas en normativa municipal; no debe usarse como sistema certificado de evaluación de seguridad de puentes o infraestructuras.
- No apto para decisiones contractuales o legales (sanciones, reclamaciones) sin auditoría humana previa.
- No diseñado para conducción nocturna, imágenes térmicas ni radar.
- Discrepancia de licencia: la etiqueta de Hugging Face y el pie de la model card indican MIT, mientras que el cuerpo árabe indica CC BY 4.0 y remite a `LICENSES.md`. Ambas licencias permiten uso comercial con atribución; conviene resolver la discrepancia antes de integrarlo en productos.
- Resultados no verificados: los valores de benchmarks están marcados como `verified: false` en el model-index y provienen del autor.
- Etiquetado y documentación mayoritariamente en árabe; la interfaz Streamlit también, lo que limita su uso por equipos que solo manejen castellano o inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eng7mi/road-damage-model
- Dataset asociado: https://huggingface.co/eng7mi/road-damage-dataset
- Código fuente (AI Vision Suite): https://github.com/Alqudimi/ai-vision-suite
- Métricas completas: carpeta `metrics/` dentro del repositorio en Hugging Face
- Documentación de evaluación (citada en la model card): `docs/EVALUATION.md` (solo referenciada; no se ha localizado URL directa en la búsqueda web)
- Dataset card relacionada: `DATASET_CARD.md` en `Alqudimi/road-damage-dataset` (solo referenciado; no se ha localizado URL directa en la búsqueda web)
- Cita BibTeX del autor:
  ```
  @software{alqudimi2026roaddamage,
    author = {Abdulaziz Mohammed Alqudimi},
    title  = {Road Damage Detector (model) — Alqudimi AI Vision Suite},
    year   = {2026},
    url    = {https://huggingface.co/eng7mi/road-damage-model}
  }
  ```
