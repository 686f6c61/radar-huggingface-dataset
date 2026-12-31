# anrihaglund/koharu-layout-3-rc

## Resumen

Koharu Layout 3 RC es un modelo de segmentación de instancias orientado a la detección de rotulación en páginas de manga y cómic. Lo publica el usuario anrihaglund en Hugging Face y está diseñado específicamente para encontrar texto de diálogo y onomatopeyas dibujadas a mano, generando máscaras de la tinta para que un traductor pueda borrarla. No detecta bocadillos ni viñetas: su objetivo es exclusivamente la tinta de la rotulación.

El modelo combina dos backbones de DINOv3 (ConvNeXt-Tiny y ViT-L/16) con el codificador híbrido de RT-DETRv4 y el decodificador de D-FINE para localizar cajas, y una etapa de segmentación basada en BiRefNet-V2 con un módulo de detalle de ViTMatte para producir máscaras precisas. Se distribuye en tres variantes (`apexH1`, `apexM7` y `apexD1`) con entre 357 y 595 millones de parámetros en bf16, todas en un único archivo `safetensors`.

Es relevante porque aborda un paso crítico en los pipelines de traducción automática de manga (limpieza de texto antes del redibujado) con una arquitectura moderna y métricas publicadas sobre Manga109, un conjunto de referencia en este dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector híbrido DINOv3 (ConvNeXt-Tiny + ViT-L/16) + RT-DETRv4 encoder + D-FINE decoder + BiRefNet-V2 mask decoder + ViTMatte detail module |
| Parametros totales | 443,8 M (`apexH1`); 357,2 M (`apexM7`); 595,0 M (`apexD1`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); resolución de entrada hasta 1.536 px por lado en el backbone ConvNeXt-Tiny |
| Tipos de cuantizacion | bf16 (pesos nativos); el detector y el módulo de verificación se cargan en fp32; no se documentan cuantizaciones GGUF/INT8/INT4 |
| Idiomas soportados | Japonés (ja) |
| Licencia | Other (combina DINOv3 License, Apache 2.0 y MIT según componente) |
| Formato de pesos | safetensors (un archivo por variante, con configuración JSON en metadatos) |

## Arquitectura y entrenamiento

La página se procesa una sola vez mediante dos backbones de DINOv3: un ConvNeXt-Tiny a hasta 1.536 px por lado y un ViT-L/16 a 0,5625 de esa resolución. El codificador híbrido de RT-DETRv4 y el decodificador de D-FINE generan las cajas a partir de ambos mapas de características. Cada onomatopeya se evalúa dos veces para determinar si realmente es rotulación: una desde los mapas del ViT a su alrededor y, en `apexH1` y `apexD1`, otra desde los píxeles de la propia página ampliados y leídos por el codificador de imagen de Hayai OCR v2.7. Las máscaras se obtienen con el decodificador de BiRefNet-V2 (una query por caja) y el módulo de detalle de ViTMatte.

Los backbones y la etapa de máscara se ejecutan en bf16; el detector y la verificación se promocionan a fp32 al cargar el archivo, al igual que las normas del módulo de inspección cercana. El modelo funciona también en CPU (4-5 segundos por doble página en un Ryzen 9 9950X). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Detección de texto de diálogo en páginas de manga y cómic.
- Detección de onomatopeyas y efectos de sonido dibujados a mano.
- Segmentación de instancias: genera una máscara booleana a resolución de página y cajas delimitadoras por región.
- Clasificación por tipo: devuelve `kinds` con valor 0 para texto y 1 para efecto de sonido.
- Puntuación de confianza por detección (`scores` entre 0 y 1).
- Procesamiento por lotes: acepta una página individual o una carpeta completa.
- Modo overlay para visualizar máscaras y cajas superpuestas sobre la página original.
- No detecta bocadillos ni viñetas de forma explícita.
- Solo japonés como idioma declarado; no se documentan capacidades multilingües.

## Casos de uso

- Limpieza de rotulación para traducción de manga: el modelo genera una máscara de la tinta del texto y de las onomatopeyas que el traductor (humano o automático) puede usar para borrar el contenido original antes de redibujar la traducción, evitando dañar el dibujo subyacente gracias a la segmentación fina de BiRefNet-V2.
- Localización editorial a gran escala: procesar carpetas enteras de páginas con el modo lote para producir máscaras y cajas en JSON que alimenten un pipeline de sustitución de texto en producción, con métricas por página para revisión posterior.
- Detección de onomatopeyas para traducción especializada: la clasificación binaria texto/efecto de sonido permite enrutar las onomatopeyas a un flujo distinto (por ejemplo, redibujado tipográfico o traducción creativa) frente al diálogo estándar.
- Herramientas de asistencia para editores de manga: integrar el modelo en un editor que muestre automáticamente las regiones de texto detectadas con sus cajas y puntuaciones, acelerando el trabajo manual de retoque de las páginas.
- Indexación y búsqueda en archivos de manga: extraer las cajas de texto de una colección digitalizada para inventariar y localizar páginas con diálogo o efectos de sonido, como paso previo a OCR específico de manga.
- Investigación en visión por computador aplicada a cómic: usar el modelo como baseline o componente en estudios sobre segmentación de instancias en dominios artísticos, con métricas publicadas sobre Manga109 (más de 1.800 onomatopeyas y casi 4.000 instancias de texto evaluadas).
- Control de calidad en cadenas de traducción: comparar las máscaras generadas con las etiquetas de revisión manual para detectar páginas donde se han escapado onomatopeyas pequeñas, que según el autor son la principal fuente de error.

## Benchmarks y rendimiento

Evaluación sobre 400 dobles páginas de Manga109 no vistas durante entrenamiento ni ajuste:

| Metrica | apexH1 | apexM7 | apexD1 |
|---|---:|---:|---:|
| Onomatopeyas omitidas (de 1.805) | 64 | 95 | 64 |
| Onomatopeyas no pintadas en absoluto (de 1.360) | 29 | 49 | 29 |
| Onomatopeyas pintadas por completo (de 1.360) | 1.035 | 1.025 | 955 |
| Texto omitido (de 3.981) | 4 | 4 | 4 |
| Cajas fuera de toda etiqueta | 70 | 79 | 70 |
| Píxeles pintados fuera de las etiquetas | 322.440 | 324.793 | 285.023 |
| Milisegundos por doble página, RTX 5090 | 80 | 76 | 86 |

El autor advierte que las etiquetas de Manga109 no están auditadas y que parte de lo contabilizado como error fuera de etiqueta podría ser rotulación real no anotada. No se han publicado resultados adicionales (MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no publicada de forma explícita; con pesos bf16 de 357-595 M de parámetros, el modelo ronda el rango de 1-2 GB en GPU para los pesos, más activaciones a resoluciones de hasta 1.536 px por lado.
- GPU recomendadas: el autor reporta 76-86 ms por doble página en una RTX 5090; no se especifican A100, H100 ni otras GPU concretas.
- Cabe en GPU de consumo: sí, según el dato de RTX 5090; no se confirma compatibilidad con tarjetas de gama inferior.
- Opciones de despliegue: script `inference.py` con Python (`pip install -r requirements.txt`) y librería Python `koharu_layout.py` (clase `KoharuLayout.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 80/76/86 ms por doble página en RTX 5090 para `apexH1`/`apexM7`/`apexD1`; 4-5 segundos por doble página en CPU (Ryzen 9 9950X).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de detección/segmentación de texto en manga en la información proporcionada.

| Modelo | Parametros | Contexto/resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Koharu Layout 3 RC (apexH1/M7/D1) | 357-595 M | Hasta 1.536 px lado | Métricas Manga109 arriba | Other (DINOv3 + Apache 2.0 + MIT) | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor indica que los fallos principales son onomatopeyas pequeñas que el modelo omite y franjas finas de dibujo junto a la rotulación que se pintan por error.
- Las etiquetas de evaluación de Manga109 no están auditadas, por lo que las métricas pueden infravalorar la calidad real en páginas con rotulación no anotada.
- Solo se declara japonés como idioma soportado; no hay evidencia de generalización a otros alfabetos ni a cómics occidentales.
- La licencia es "other" y depende de componentes: DINOv3 License para los backbones, Apache 2.0 para el detector y el codificador de OCR, y MIT para el decodificador de máscaras. Es necesario revisar las restricciones de la DINOv3 License antes de uso comercial.
- El modelo no detecta bocadillos ni viñetas, solo la tinta de rotulación; los pipelines que necesiten estructura de página deben complementarlo con otro componente.
- La diferencia entre variantes implica compromisos: `apexM7` omite más onomatopeyas (95 frente a 64) sin la verificación cercana; `apexD1` pinta menos por completo (955 frente a 1.035) pero con más píxeles fuera de etiqueta corregidos (285.023 frente a 322.440).
- Riesgo de alucinación de detecciones en zonas de dibujo complejas no cuantificado en la información disponible.
- La inferencia promociona parte del modelo a fp32, lo que puede afectar al uso de memoria y a la latencia en GPUs modestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anrihaglund/koharu-layout-3-rc
- Referencia citada en la model card: https://huggingface.co/mayocream/koharu-layout-3-rc
- DINOv3: https://github.com/facebookresearch/dinov3
- D-FINE-seg: https://github.com/ArgoHA/D-FINE-seg
- BiRefNet-V2: https://github.com/ZhengPeng7/BiRefNet-V2
- Transformers: https://github.com/huggingface/transformers
- Hayai OCR v2.7: https://huggingface.co/JustANormalTinkerer/hayai-ocr-v2.7-supernova
- Licencias incluidas en el repo: licenses/DINOv3.md, licenses/D-FINE-seg.txt, licenses/BiRefNet-V2.txt
