# AndersMAT/sentinel2-container-unet

## Resumen

sentinel2-container-unet es un modelo de segmentación semántica binaria desarrollado por Anders Baunelin-Eriksen (usuario AndersMAT) que detecta pilas de contenedores en parches de imagen Sentinel-2 de 10 m de resolución en grandes puertos de contenedores. Se trata de una U-Net clásica de cuatro niveles con 31 millones de parámetros, entrenada específicamente para producir una señal cuantitativa (superficie ocupada por contenedores) que alimenta una estrategia de inversión basada en datos alternativos, según el paper asociado "From Orbit to Allocation: A Reproducible Pipeline from Sentinel-2 Port Imagery to Country Equity Portfolios" (2026, enviado a arXiv en q-fin.PM).

El modelo resuelve un problema concreto de teledetección aplicada a finanzas: convertir imágenes satelitales gratuitas y de cobertura global en una métrica reproducible de actividad portuaria. No es un modelo de propósito general ni un foundation model: es un componente de un pipeline de investigación, con un checkpoint único, una arquitectura fija y un umbral de decisión calibrado (τ = 0,4) sobre un conjunto de validación.

Su relevancia actual es doble. Por un lado, demuestra que una U-Net pequeña y bien regularizada (GroupNorm, aumento de datos geométrico) puede extraer señal útil de Sentinel-2 a 10 m, donde los contenedores individuales no son resolubles. Por otro, ejemplifica una tendencia creciente: modelos de visión pequeños y auditables integrados en flujos de datos alternativos para inversión cuantitativa, con código y pesos publicados para permitir la replicación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net de 4 niveles (64, 128, 256, 512 canales), GroupNorm con 8 grupos |
| Parámetros totales | 31.037.633 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 512×512 píxeles RGB) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (model.safetensors); checkpoint completo best.pt en el repositorio de código vía Git LFS |

## Arquitectura y entrenamiento

La arquitectura es una U-Net encoder-decoder de cuatro niveles con 64, 128, 256 y 512 canales por nivel, normalización GroupNorm de 8 grupos en lugar de BatchNorm. La entrada es un parche de 512×512 píxeles con las bandas B4, B3 y B2 de Sentinel-2 L1C (color verdadero), escaladas por imagen con los percentiles 2 y 98. La salida es un logit por píxel que, tras sigmoid y umbral τ = 0,4, produce la máscara binaria de pilas de contenedores. La función de pérdida combina entropía cruzada binaria y Dice suave con pesos 1:1.

El entrenamiento usó Adam con tasa de aprendizaje 1e-4, tamaño de lote 1, 100 épocas y semilla 42, con aumento de datos consistente en volteos y rotaciones de ±10°. Se seleccionó el checkpoint de la época 96 por mejor Dice de validación. El conjunto de datos comprende 1.143 pares imagen-máscara anotados manualmente entre 2017 y 2023, procedentes de 49 grupos portuarios entre los 50 mayores puertos de contenedores del mundo, divididos cronológicamente 80/10/10 (914 entrenamiento, 114 validación, 115 test). El test es una retención temporal de observaciones posteriores, no una retención de puertos no vistos. El ablation del paper concluye que la normalización independiente del lote (GroupNorm o InstanceNorm), y no el término Dice, es el factor determinante con tamaño de lote 1.

## Capacidades

- Segmentación semántica binaria de pilas de contenedores en imágenes Sentinel-2 de color verdadero a 10 m de resolución.
- Producción de una máscara por píxel con probabilidad calibrada mediante sigmoid y umbral ajustable.
- Generalización entre puertos dentro del período 2017-2023, con variabilidad conocida entre terminales.
- Entrada estrictamente RGB de 512×512 píxeles; no acepta otras bandas espectrales ni resoluciones arbitrarias sin reescalado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni modo de razonamiento (thinking mode); no procesa lenguaje natural.
- No incorpora visión general: está especializado en una única clase semántica (contenedores) sobre un único tipo de sensor.

## Casos de uso

- Medición de actividad portuaria para estrategias de inversión: el modelo genera series temporales de superficie ocupada por contenedores por puerto, que el pipeline del paper agrega a nivel de país para construir carteras de renta variable. Es adecuado porque ofrece una señal objetiva, reproducible y de cobertura global a partir de datos Copernicus gratuitos.
- Monitorización de congestión logística: comparando la máscara predicha entre fechas sucesivas se puede estimar la evolución de la ocupación de patios de contenedores y detectar episodios de saturación en cadenas de suministro.
- Investigación académica en teledetección aplicada a economía: el checkpoint y el código publicados permiten replicar el experimento, sustituir la arquitectura o reentrenar con nuevos puertos y períodos.
- Auditoría de datos alternativos: como modelo pequeño y determinista (semilla fija, pesos publicados), sirve para verificar la calidad de proveedores comerciales de datos satelitales comparando sus métricas con esta línea base abierta.
- Seguimiento de expansión de infraestructura portuaria: la evolución de la máscara a lo largo de varios años permite detectar ampliaciones de terminales o nuevos patios de contenedores en puertos monitorizados.
- Docencia y prototipado en segmentación semántica: con 31 millones de parámetros y un repositorio de 0,1 GB, es un ejemplo manejable para ilustrar U-Net, GroupNorm, pérdida Dice y validación temporal en cursos de visión por computador.
- Integración en pipelines de análisis geoespacial: el script de uso con safetensors y PyTorch permite incorporar el modelo como etapa de inferencia por lotes sobre mosaicos Sentinel-2 descargados de Copernicus.

## Benchmarks y rendimiento

| Split | Dice | Condiciones |
|---|---|---|
| Test (retención cronológica) | 0,632 | τ = 0,4 |
| Test con filtro de ROI por terminal | 0,635 | τ = 0,4 |

No se han publicado resultados de benchmarks adicionales (mIoU, precisión, recall, F1 por puerto) en la información disponible. El paper asociado está enviado a arXiv y su enlace aún no está disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un parche de 512×512; el modelo tiene 31 millones de parámetros (unos 124 MB en FP32 y unos 62 MB en FP16).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una NVIDIA RTX 4090, A100 o H100 es sobredimensionada para este modelo, que se ejecuta sin problemas en GPUs de gama baja.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 o superiores; también puede ejecutarse en CPU para inferencia por lotes, aunque con mayor latencia.
- Opciones de despliegue: PyTorch nativo con safetensors (el método documentado en la model card); no se han publicado conversiones a ONNX, TorchScript ni TensorRT. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo de este tamaño en GPU moderna se espera del orden de milisegundos por parche, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sentinel2-container-unet | U-Net específica para contenedores en Sentinel-2 | 31,0 M | 512×512 RGB | Dice 0,632 en test | CC-BY-4.0 | Hugging Face, 0 descargas |
| Segmentación genérica tipo SAM | Foundation model de segmentación | no disponible en la información | resolución variable | no comparable directamente (requiere prompts) | no disponible en la información | no disponible en la información |
| U-Net estándar de teledetección (p. ej. arquitecturas tipo ResNet-UNet) | Segmentación semántica genérica | variable | variable | no disponible | variable | múltiples repositorios |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible. La comparativa se limita a categoría, tamaño y licencia.

## Limitaciones y advertencias

- A 10 m de resolución el modelo detecta textura similar a contenedores, no contenedores individuales, altura de apilamiento ni throughput portuario; la señal es una proxy de ocupación superficial.
- Las máscaras de referencia son una verdad terreno práctica con límites ambiguos y sin estudio de acuerdo entre anotadores, lo que introduce incertidumbre en las métricas.
- El rendimiento varía entre puertos; las terminales de bajo contraste (por ejemplo, Tanjung Perak) son un caso de fallo conocido.
- Entrenado con imágenes de 2017-2023: aplicarlo al mismo período solapa con los datos de entrenamiento y sobreestima el rendimiento; la retención del test es temporal, no por puerto no visto.
- El umbral τ = 0,4 está calibrado sobre validación y puede no ser óptimo para puertos o años fuera de la distribución de entrenamiento.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero exige citar la fuente y conservar el aviso de datos Copernicus modificados; conviene revisar los términos de Copernicus para el uso de las imágenes de entrada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.
- El dataset anotado se publicará por separado y aún no está disponible, lo que limita la reproducibilidad completa del entrenamiento.
- Riesgo de alucinación en sentido figurado: el modelo puede producir máscaras plausibles en zonas sin contenedores si la textura del puerto se parece a la de un patio de contenedores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AndersMAT/sentinel2-container-unet
- Código del pipeline: https://gitlab.com/AndersNBE/Alternative-data-portfolio-optimization-bachelor
- Paper (enviado a arXiv, enlace pendiente): "From Orbit to Allocation: A Reproducible Pipeline from Sentinel-2 Port Imagery to Country Equity Portfolios", Baunelin-Eriksen, Kristensen y Lindhardtsen (2026), q-fin.PM
- Datos Sentinel-2 (Copernicus): no se proporciona enlace directo en la información disponible
