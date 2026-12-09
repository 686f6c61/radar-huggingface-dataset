# grsm-lab/poem-optical2sar-nir-lite

## Resumen

POEM Optical-to-SAR/NIR Lite es un paquete de inferencia de traducción de imágenes entre dominios para teledetección, desarrollado por grsm-lab. Resuelve un problema concreto: generar imágenes sintéticas de radar de apertura sintética (SAR) y de infrarrojo cercano (NIR) a partir de imágenes ópticas RGB, lo que permite aumentar conjuntos de datos, simular condiciones de sensor o entrenar modelos con pares multimodales donde faltan modalidades.

El paquete agrupa dos ramas independientes: una conversión óptico a SAR basada en un generador BicycleGAN (variante QXS) que trabaja a 256×256 píxeles, y una conversión óptico a NIR basada en una UNet con pérdida L1 que opera a 512×512 píxeles. Las ramas se cargan de forma perezosa según el argumento `--task`, de modo que un servicio que solo necesite una dirección minimiza el consumo de VRAM.

La relevancia de esta versión "lite" es que elimina la dependencia de FLUX.1-dev que sí tiene la versión de alta capacidad del mismo autor, reduciendo drásticamente los requisitos de memoria y disco (el repositorio ocupa 0,3 GB). Está pensada para despliegue en sistemas con GPU de gama baja o recursos limitados. No se trata de un modelo de lenguaje: no genera texto ni tiene ventana de contexto en tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Dos ramas independientes: BicycleGAN (QXS) para óptico→SAR y UNet-L1 para óptico→NIR |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a imagen) |
| Tipos de cuantización | no disponible (pesos en FP32/PTH y PT, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | research-use (uso exclusivo de investigación y evaluación; sujeta además a licencias de proyectos, datasets y fuentes de entrenamiento upstream) |
| Formato de pesos | `.pth` (BicycleGAN QXS, `weights/sar/final_generator.pth`) y `.pt` (UNet-L1, `weights/nir/best.pt`) |
| Resolución de entrada/salida | SAR: 256×256 RGB → 256×256 monocanal; NIR: 512×512 RGB → 512×512 monocanal |
| Tamaño del repositorio | 0,3 GB |
| Pipeline | image-to-image |

## Arquitectura y entrenamiento

La rama SAR emplea un generador BicycleGAN en su variante QXS, una arquitectura de traducción imagen a imagen que combina un autoencoder condicional con un codificador latente para producir salidas multimodales y controlables mediante semilla (`--seed`). La rama NIR usa una UNet entrenada con pérdida L1, una elección más simple y determinista, adecuada para una transformación espectral relativamente directa. Ambas ramas son independientes y se cargan bajo demanda.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición de los datasets, el uso de RLHF/DPO (no aplicable en este dominio) ni innovaciones técnicas adicionales más allá del empaquetado ligero. Los pesos NIR proceden de la migración desde el repositorio original POEM, y los SAR corresponden al generador BicycleGAN QXS. El repositorio no incluye código de entrenamiento, evaluación ni ablación, solo inferencia. Las verificaciones de integridad y el origen de los pesos se documentan en `WEIGHTS.md`.

## Capacidades

- Traducción óptico→SAR: genera una imagen SAR monocanal de 256×256 a partir de una entrada RGB, con control de aleatoriedad mediante semilla.
- Traducción óptico→NIR: genera una imagen NIR monocanal de 512×512 a partir de una entrada RGB.
- Procesamiento por lotes: el modo `--task both` recorre un directorio de entrada y produce ambas salidas.
- Redimensionado automático: escalado bilineal a 256×256 en la rama SAR y Lanczos a 512×512 en la rama NIR cuando la entrada no coincide; se puede desactivar con `--strict-size`.
- Interfaz Python: clase `OpticalTranslationLiteModel` con carga selectiva de tareas (`load_tasks`) para minimizar VRAM.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, visión general ni audio; su alcance es exclusivamente la traducción entre modalidades de imagen satelital.

## Casos de uso

- Aumento de datos para entrenamiento SAR: generar pares óptico-SAR sintéticos donde solo existen imágenes ópticas, útil para preentrenar detectores de barcos o segmentadores de cultivos que luego se ajustan con SAR real.
- Simulación de condiciones de sensor: producir vistas NIR de 512×512 a partir de ortofotos RGB para probar índices de vegetación o algoritmos de estrés hídrico antes de disponer de datos NIR reales.
- Relleno de huecos en archivos multimodales: completar series temporales donde falta la modalidad SAR o NIR en determinadas fechas, manteniendo coherencia espacial con la escena óptica.
- Prototipado en estaciones de trabajo con poca GPU: al eliminar FLUX.1-dev, el paquete puede ejecutarse en equipos con VRAM limitada, lo que facilita pruebas rápidas de pipelines de teledetección.
- Evaluación de robustez de modelos downstream: alimentar clasificadores con SAR o NIR sintéticos para medir su degradación frente a datos reales y decidir si merece la pena invertir en sensores adicionales.
- Docencia y experimentación en traducción de dominio: servir como banco de pruebas reproducible (semilla fija, resoluciones definidas) para comparar BicycleGAN frente a UNet-L1 en tareas de image-to-image.
- Servicio de inferencia de una sola dirección: usando `load_tasks=("sar",)` o `("nir",)` se despliega únicamente la rama necesaria, reduciendo el coste de memoria en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numérica; el autor indica que el objetivo del paquete es el despliegue en sistemas de baja VRAM, y que cargar una sola rama reduce el consumo al mínimo.
- GPU recomendadas: no disponible; el ejemplo de la model card usa `--device cuda:0` sin especificar modelo de GPU.
- ¿Cabe en GPU de consumo? Previsiblemente sí, dado el tamaño del repositorio (0,3 GB) y la ausencia de FLUX.1-dev, pero no se confirma un modelo concreto.
- Opciones de despliegue: inferencia por línea de comandos (`infer.py`) e interfaz Python (`OpticalTranslationLiteModel`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Resolución | Dependencia pesada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| POEM Optical-to-SAR/NIR Lite (este) | BicycleGAN QXS + UNet-L1 | 256×256 (SAR), 512×512 (NIR) | Ninguna (sin FLUX) | research-use | Hugging Face, 0,3 GB |
| grsm-lab/poem-optical2sar-nir | BicycleGAN + FLUX.1-dev (rama SAR) | no disponible | FLUX.1-dev | no disponible | Hugging Face |
| Otros modelos de traducción óptico-SAR | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con la versión de alta capacidad del mismo autor, que conserva FLUX.1-dev en la rama SAR y por tanto exige muchos más recursos de memoria y disco. No se dispone de información sobre alternativas de terceros para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia research-use: no permite uso comercial sin autorización; además, los pesos y el código derivado quedan sujetos a las licencias de BicycleGAN, UNet y de los datasets y fuentes de entrenamiento originales.
- Sesgos y fidelidad: al ser modelos generativos entrenados con datos de teledetección, las salidas SAR y NIR pueden no corresponder físicamente con la retrodispersión o reflectancia reales de la escena; no deben usarse como sustituto de mediciones de sensor en aplicaciones críticas.
- Riesgo de alucinación visual: la rama BicycleGAN puede introducir estructuras o texturas inexistentes en la imagen de entrada, especialmente con entradas fuera de la distribución de entrenamiento.
- Sin información sobre datos de entrenamiento: no se puede evaluar la cobertura geográfica, estacional o de tipos de superficie, lo que limita la confianza en dominios no representados.
- Resoluciones fijas y bajas (256×256 y 512×512): inadecuadas para análisis de detalle fino; el redimensionado automático puede degradar escenas de alta resolución.
- Repositorio mínimo: no incluye código de entrenamiento, evaluación ni ablación, lo que dificulta la reproducibilidad y la auditoría del rendimiento.
- Sin métricas publicadas: no hay FID, SSIM ni comparaciones cuantitativas que permitan juzgar la calidad de las traducciones antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/grsm-lab/poem-optical2sar-nir-lite
- Versión de alta capacidad: https://huggingface.co/grsm-lab/poem-optical2sar-nir
- Verificación y origen de pesos: WEIGHTS.md (dentro del repositorio)
- Licencia: LICENSE (dentro del repositorio)
