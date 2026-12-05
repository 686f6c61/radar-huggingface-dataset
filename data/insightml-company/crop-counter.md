# InsightML-Company/crop-counter

## Resumen

Crop Counter es un modelo de visión por computador especializado en la detección y conteo de plantas individuales en imágenes aéreas o cenitales de cultivos. Lo desarrolla InsightML, una empresa centrada en soluciones de aprendizaje automático para agricultura de precisión, y se distribuye como un pipeline de detección de objetos en Hugging Face con licencia AGPL-3.0.

El modelo resuelve un problema concreto del sector agrícola: estimar la emergencia y densidad de cultivos a partir de fotografías de campo, devolviendo un punto `(x, y)` por planta junto con su clase y el recuento agregado. A diferencia de los detectores de cajas delimitadoras convencionales, emplea detección de puntos sobre un mapa de calor, lo que encaja mejor con objetos pequeños, densos y solapados como plántulas en un cuadrante.

Técnicamente se apoya en un backbone DINOv3 ConvNeXt congelado y un decodificador piramidal entrenable de aproximadamente 3,4 millones de parámetros. Esa asimetría —backbone congelado, decodificador ligero— reduce drásticamente el coste de entrenamiento y permite adaptar el modelo a nuevas especies o fenologías con pocos recursos. El repositorio incluye ejemplos funcionales para emergencia de trigo, espigas de trigo y panículas de maíz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone DINOv3 ConvNeXt congelado + decodificador piramidal entrenable |
| Parámetros totales | No disponible (el decodificador suma ~3,4 M; el backbone DINOv3 no se cuantifica en la información) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (no procesa texto) |
| Licencia | AGPL-3.0 (código y decodificadores); backbone DINOv3 bajo licencia propia de Meta con descarga restringida |
| Formato de pesos | Pesos PyTorch (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue un diseño de dos etapas. En la primera, un backbone DINOv3 ConvNeXt congelado extrae cuatro mapas de características multiescala. En la segunda, un decodificador piramidal entrenable de unos 3,4 millones de parámetros fusiona esos mapas en un único mapa de calor con stride 4, donde cada planta visible genera un pico. La conversión de mapa de calor a puntos se realiza mediante un test de máximo local, un umbral de puntuación y supresión de no máximos sobre los puntos resultantes.

El entrenamiento se limita al decodificador; el backbone permanece congelado. La información disponible no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de aumento de datos específicas. El repositorio publica cuadernos de entrenamiento y decodificadores ya entrenados para tres casos: emergencia de trigo, espigas de trigo y panículas de maíz, cada uno acompañado de un informe escrito.

## Capacidades

- Detección de puntos: localiza cada planta individual en imágenes RGB cenitales y devuelve coordenadas `(x, y)`.
- Clasificación por clase: asigna una clase a cada punto detectado, permitiendo distinguir tipos de planta o fenología.
- Conteo agregado: genera el recuento por clase derivado directamente de los puntos localizados, de modo que cada cifra es verificable contra la imagen.
- Adaptabilidad por decodificador: al entrenar solo el decodificador, es posible reentrenar para nuevas especies o estados de crecimiento con un coste computacional bajo.
- Procesamiento de imágenes multiescala: el decodificador piramidal fusiona información de cuatro escalas, útil para plantas de tamaños variables dentro de una misma toma.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de detección.

## Casos de uso

- Estimación de emergencia de cultivos: el modelo cuenta plántulas en fotografías de cuadrante para calcular la tasa de emergencia tras la siembra; la naturaleza verificable del conteo permite auditar cada estimación contra la imagen original.
- Agricultura de precisión y siembra variable: los recuentos por parcela alimentan mapas de densidad que permiten ajustar la dosis de semilla en campañas posteriores.
- Seguimiento fenológico: con decodificadores adaptados (por ejemplo, espigas de trigo o panículas de maíz), el modelo cuantifica la aparición de estructuras reproductivas y apoya la estimación de rendimiento.
- Investigación agronómica: procesamiento por lotes de fotografías de ensayos de campo para obtener conteos objetivos y reproducibles, reduciendo el sesgo del conteo manual.
- Monitorización con drones o robots de campo: integración en pipelines de captura aérea o terrestre para generar recuentos automáticos por vuelo o pasada.
- Control de calidad de inventario vegetal: en viveros o invernaderos con fotografías cenitales, el modelo detecta y cuenta plantas para verificar existencias o detectar marras.
- Validación de modelos de simulación: los conteos reales extraídos de imágenes sirven como datos de calibración y validación de modelos de crecimiento y emergencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un backbone ConvNeXt congelado y un decodificador de ~3,4 M de parámetros, la huella es moderada, pero depende del tamaño de entrada y de la variante concreta de DINOv3.
- GPU recomendadas: no especificadas por el autor. Por el perfil del modelo, una GPU consumer moderna (RTX 3060 o superior) debería bastar para inferencia; para entrenamiento del decodificador, una RTX 4090 o una A100 acelerarían el proceso, aunque al congelar el backbone el coste es bajo.
- Cabe en GPU consumer: previsiblemente sí, al no requerir entrenamiento del backbone; no hay confirmación oficial en la información disponible.
- Opciones de despliegue: PyTorch nativo; el repositorio de GitHub incluye cuadernos de entrenamiento y los decodificadores entrenados. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no aplicables aquí).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de conteo de plantas ni resultados que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Restricción de licencia: el código y los decodificadores están bajo AGPL-3.0, lo que obliga a liberar el código fuente de cualquier servicio construido sobre ellos; para uso comercial sin esas condiciones es necesario contactar con InsightML.
- Backbone con licencia separada: DINOv3 no está cubierto por AGPL-3.0 y se descarga de forma restringida desde Meta bajo su propia licencia, que el usuario acepta al solicitarla.
- Dependencia de imágenes cenitales: el modelo está diseñado para fotos RGB con vista superior y plantas individuales visibles; no se ha documentado su comportamiento en ángulos oblicuos, oclusiones severas o imágenes de muy baja resolución.
- Especificidad de cultivo: los decodificadores publicados cubren trigo y maíz; su rendimiento en otras especies requeriría reentrenamiento del decodificador.
- Riesgo de error en densidades altas: la supresión de no máximos y el umbral de puntuación pueden fusionar u omitir plantas muy próximas; no se han publicado métricas de precisión o recall.
- Ausencia de benchmarks: no hay datos públicos de rendimiento que permitan estimar la fiabilidad en producción.
- Sesgos: no documentados; al depender de datos de entrenamiento no descritos, pueden existir sesgos hacia variedades, suelos o condiciones de iluminación concretas.
- Madurez: el modelo se publicó en diciembre de 2026 con cero descargas y cero likes, por lo que carece de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InsightML-Company/crop-counter
- Página del modelo en InsightML: https://insightml.io/models/crop-counter/
- Repositorio de código, cuadernos y decodificadores: https://github.com/InsightML/crop-counter
- Contacto para licencia comercial: info@insightml.io
