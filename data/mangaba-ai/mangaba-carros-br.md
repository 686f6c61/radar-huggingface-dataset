# mangaba-ai/Mangaba-Carros-BR

## Resumen

Mangaba-Carros-BR es una cabeza de clasificación de imagen desarrollada por Mangaba AI que identifica 106 modelos de coches del mercado brasileño (Onix, HB20, Strada, Kwid, Gol, Mobi, T-Cross, Hilux, BYD Dolphin, entre otros). No es un modelo completo: se compone únicamente de los pesos de la capa final (`head.safetensors`, 106 × 768 más sesgo, 324 KB) que se monta sobre el backbone congelado `openai/clip-vit-large-patch14-336`. El repo apenas ocupa espacio porque el backbone se descarga por separado desde el repositorio original de OpenAI.

El modelo resuelve un problema muy concreto: la clasificación fine-grained de modelos de vehículos en el contexto del mercado brasileño, donde los CLIP genéricos confunden versiones y modelos populares. La innovación principal es el método de entrenamiento: la cabeza parte de los embeddings de texto del propio CLIP y se entrena con entropía cruzada más una penalización L2 hacia los pesos iniciales, de modo que las clases con pocas fotos conservan parte del comportamiento zero-shot.

Es relevante por su eficiencia extrema (entrenamiento de 300 pasos en embeddings precalculados, ejecutable en segundos en un Mac) y por el salto de rendimiento frente al zero-shot: 87,6% top-1 frente a 52,2% del CLIP sin ajustar sobre la misma lista de clases. Está pensado para integrarse en pipelines de visión por computador con detección previa de vehículos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza lineal de clasificación sobre backbone CLIP ViT-L/14-336 congelado |
| Parametros totales | 106 × 768 + 106 de sesgo en la cabeza (324 KB); el backbone CLIP ViT-L/14-336 se descarga aparte |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de imagen 336 × 336 píxeles) |
| Tipos de cuantizacion | No disponible (los pesos de la cabeza se distribuyen en safetensors; el backbone admite las cuantizaciones habituales de CLIP) |
| Idiomas soportados | Portugués (pt) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`head.safetensors`) más `config.json` con etiquetas y `logit_scale` |

## Arquitectura y entrenamiento

La arquitectura es un clasificador lineal de 106 clases sobre el espacio de embeddings de imagen de CLIP ViT-L/14-336 (768 dimensiones), con backbone completamente congelado. La cabeza se inicializa a partir de los embeddings de texto del CLIP generados con la plantilla `"a photo of a {modelo}, a type of car."`, lo que proporciona un punto de partida semánticamente informado en lugar de una inicialización aleatoria. El entrenamiento usa entropía cruzada con una penalización L2 hacia los pesos iniciales (λ = 0,01, seleccionado por validación), de forma que las clases con pocas imágenes mantienen parte del comportamiento zero-shot del modelo base.

Los datos de entrenamiento son 5.382 fotos de exterior de coches con licencia libre procedentes de Wikimedia Commons. Se descartaron mediante un filtro zero-shot las imágenes de interior, motor, emblema y miniatura. El entrenamiento consiste en 300 pasos de AdamW sobre embeddings precalculados, lo que reduce el coste a unos pocos segundos en un Mac. La validación se hizo con 1.038 fotos (20% de cada clase, fuera del entrenamiento).

## Capacidades

- Clasificación de imagen en 106 clases de modelos de coches del mercado brasileño.
- Salida de probabilidades por clase (softmax sobre `logit_scale` · similitud), con top-k configurable.
- Funciona bien sobre recortes de coche con poco fondo; integrable tras un detector de vehículos (el autor lo probó con Faster R-CNN COCO).
- Capacidad zero-shot parcial heredada del CLIP base para clases con pocas imágenes de entrenamiento.
- Soporte de tool calling / function calling: no disponible (es un clasificador de imagen, no un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: etiquetas en portugués e inglés; el modelo no genera texto.
- Capacidades especiales: no disponible (sin thinking mode, visión generativa ni audio).

## Casos de uso

- Catalogación automática de inventario en concesionarios y portales de venta de coches usados: dado un recorte del vehículo, el modelo devuelve el modelo con probabilidad, lo que permite etiquetar automáticamente miles de anuncios y reducir la intervención manual.
- Moderación y verificación de anuncios clasificados: comprobar que la foto publicada corresponde al modelo declarado en el título del anuncio, usando el top-1 y el margen frente al top-2 como señal de discrepancia.
- Análisis de tráfico urbano en vídeo: combinado con un detector de vehículos (Faster R-CNN COCO) y un recorte por coche, etiqueta los vehículos próximos con confianza superior al 85%, útil para estudios de composición del parque automovilístico.
- Aforo y estadísticas de flota para aseguradoras y gestores de flotas: clasificación de vehículos en imágenes de siniestros o inspecciones para enrutar el caso al perito o tarifa correctos.
- Investigación de mercado automovilístico en Brasil: agregación de imágenes de redes sociales o prensa para medir presencia de modelos concretos (por ejemplo, cuota de BYD Dolphin frente a HB20 en imágenes publicadas).
- Etiquetado asistido para construir datasets propios: usar el modelo como preetiquetador sobre imágenes nuevas y revisar solo los casos de baja confianza, acelerando la anotación de un corpus de vehículos.
- Aplicaciones móviles o de borde de identificación de coches: al ser una cabeza de 324 KB sobre un CLIP que puede cuantizarse, el coste de despliegue es bajo y permite ejecución en dispositivos con recursos limitados.

## Benchmarks y rendimiento

Validación con 1.038 fotos (20% de cada clase, fuera del entrenamiento):

| Modelo | top-1 | top-5 |
|---|---|---|
| CLIP zero-shot con la misma lista de clases | 52,2% | 76,5% |
| Mangaba-Carros-BR | 87,6% | 98,6% |

Prueba adicional con 10 fotos de otros autores, sin ninguna de ellas en el entrenamiento: acertó 9 de 10 modelos. El fallo fue un HB20 clasificado como HB20S (versión sedán), con el HB20 en segunda posición. En un vídeo de calle con detector de vehículos y un recorte por coche, etiqueta los coches próximos con confianza superior al 85%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un clasificador de imagen.

## Requisitos de hardware

- VRAM estimada: el backbone CLIP ViT-L/14-336 ocupa aproximadamente 1,7 GB en fp32 y unos 0,9 GB en fp16; la cabeza añade 324 KB. En la práctica, menos de 2 GB de VRAM para inferencia.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM. Funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100; también en CPU para volúmenes moderados.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU.
- Opciones de despliegue: PyTorch con `transformers` (CLIPModel + CLIPProcessor) y `safetensors`, tal como muestra el código de la model card; el backbone puede servirse con ONNX Runtime o TensorRT para reducir latencia.
- Latencia y throughput estimados: no disponibles de forma oficial. El entrenamiento de la cabeza tarda segundos en un Mac; la inferencia depende del backbone CLIP y del hardware, pero al ser una pasada de encoder de imagen más un producto matricial 768 × 106 es muy ligera.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Contexto / entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Mangaba-Carros-BR | Cabeza lineal sobre CLIP ViT-L/14-336 | 106 modelos de coches BR | Imagen 336 × 336 | 87,6% top-1 en validación propia | MIT |
| CLIP ViT-L/14-336 (zero-shot) | Modelo base multimodal | Abierto (prompts libres) | Imagen 336 × 336 + texto | 52,2% top-1 con la misma lista | MIT |
| CLIP ViT-B/32 (zero-shot) | Modelo base multimodal | Abierto (prompts libres) | Imagen 224 × 224 + texto | No disponible en esta información | MIT |

No se dispone de datos de otros clasificadores específicos de modelos de coches brasileños en la información proporcionada para establecer una comparación directa.

## Limitaciones y advertencias

- Solo reconoce el modelo del coche, no el año ni la versión concreta (salvo que la versión sea una clase distinta, como HB20 frente a HB20S).
- Algunas clases tienen menos de 5 fotos de entrenamiento: HB20S, Citroën Basalt, Mitsubishi L200 Triton, BYD Dolphin Mini y BYD King; su precisión será menor.
- Wikimedia Commons suele contener varias fotos del mismo coche que pueden caer tanto en entrenamiento como en validación, por lo que la validación tiende a ser algo optimista.
- Coches vistos de lejos (menos de ~110 px de ancho) o muy ocluidos tienen baja precisión.
- Funciona mejor con un recorte del coche y poco fondo; imágenes con mucho contexto o interiores/emblemas no están soportadas.
- Riesgo de confusión entre versiones del mismo modelo (el caso documentado es HB20 / HB20S), relevante en producción si la versión importa.
- Sesgos conocidos: la distribución de fotos de Commons no representa necesariamente el parque real brasileño ni la distribución de colores, ángulos o condiciones de iluminación de un despliegue concreto.
- Licencia MIT en la cabeza; el backbone CLIP de OpenAI mantiene su propia licencia MIT. La propiedad intelectual del ajuste corresponde a Mangaba AI (en constitución; titularidad registrada a nombre del fundador, Dheiver Santos, hasta la apertura del CNPJ).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Carros-BR
- Modelo base: https://huggingface.co/openai/clip-vit-large-patch14-336
- Sitio de Mangaba AI: https://www.mangaba.ia.br
- Repositorio de Mangaba AI: https://mangaba.ia.br
