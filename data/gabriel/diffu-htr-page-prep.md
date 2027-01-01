# Gabriel/diffu-htr-page-prep

## Resumen

`Gabriel/diffu-htr-page-prep` es un paquete de modelos auxiliares de visión por computador para la preparación de páginas en flujos de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*). No realiza HTR en sí: actúa como etapa previa al lector `Gabriel/diffu-nemotron-parse-htr`, convirtiendo un escaneo de archivo en páginas individuales, enderezadas y clasificadas. Lo desarrolla el usuario Gabriel y está entrenado con escaneos del Archivo Nacional de Suecia (Riksarkivet) de los siglos XVII a XX.

El paquete combina cuatro componentes de naturaleza muy distinta: cabezas de regresión logística sobre vectores de DINOv3 y TIPSv2 (0,2 MB), una CNN de 0,90 M de parámetros para detectar el pliegue central o *gutter* de una apertura (3,6 MB, ejecutable en CPU), una CNN de 0,87 M de parámetros para estimar la orientación de la página (3,5 MB, CPU) y un codificador TIPSv2-L/14 afinado sobre 75.528 páginas para clasificar el tipo de página (304 M de parámetros, 608 MB, GPU en la práctica).

Su relevancia es de carácter aplicado: el autor mide con el lector que leer una apertura sin cortar arroja un 7,80 % de tasa de error de carácter frente al 3,45 % al leer sus dos páginas por separado (7 aperturas con verdad humana), y un 14,1 % frente a un 4,4 % cuando el texto de la apertura discurre en un mismo registro a lo largo de ambas páginas (27 aperturas). Es, por tanto, un componente de ingeniería de datos para digitalización masiva de fondos históricos, no un modelo generativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Paquete de cuatro componentes: cabezas de regresión logística sobre DINOv3 y TIPSv2; CNN de 0,90 M de parámetros (gutter); CNN de 0,87 M de parámetros (orientación); codificador TIPSv2-L/14 afinado (clasificación de tipo de página) |
| Parámetros totales | 304 M en `page_kinds.safetensors` (el mayor componente); 0,90 M en `gutter.safetensors`; 0,87 M en `orientation.safetensors`; 0,2 MB en total para las tres cabezas de regresión logística |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de visión; opera sobre miniaturas de 512 x 384 y 512 x 512 píxeles) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Sueco (`sv`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; las cabezas de regresión logística se distribuyen como ficheros `.npz` (`table.npz`, `kind.npz`, `layout.npz`) |

## Arquitectura y entrenamiento

El paquete no es un único transformer, sino una cadena de modelos especializados de imagen. La detección de pliegue (`gutter.safetensors`) y la orientación (`orientation.safetensors`) son CNN pequeñas que trabajan sobre miniaturas en escala de grises: la primera recibe una miniatura de 512 x 384 junto con la forma del escaneo y devuelve la posición del pliegue como fracción del ancho, además de la clase de escaneo (`two`, `account`, `across`, `loose`, `one`, `card`); la segunda recibe una miniatura de 512 x 512 y devuelve la rotación en grados (0, 90, 180, 270) con su probabilidad. La clasificación opcional de tipo de página emplea un codificador TIPSv2-L/14 de 304 M de parámetros afinado sobre 75.528 páginas, y las cabezas de regresión logística sobre vectores de DINOv3 y TIPSv2 clasifican tabla, tipo y diseño del escaneo.

Según la model card, la versión del 22 de diciembre de 2026 reentrena ambas redes (pliegue y orientación) con 20.300 escaneos y 9.400 páginas revisadas manualmente, seleccionadas en su mayoría entre los casos en que las redes anteriores mostraban incertidumbre. La red de pliegue anterior solo conocía aperturas y hojas estrechas, por lo que cortaba cubiertas, cartas y hojas anchas, y a menudo junto al doblez; la nueva elimina las funciones `fold()` y la doble lectura de escaneos anchos. No se especifican en la información disponible los datos de entrenamiento concretos ni si hubo etapas de RLHF o DPO (tratándose de modelos de clasificación, no son de esperar).

## Capacidades

- Detección del pliegue central (*gutter*) en aperturas de escaneos de archivo, con puntuación de confianza y posición como fracción del ancho.
- Clasificación del tipo de escaneo: `two` (dos páginas), `account` (un título común sobre ambas páginas con filas propias en cada una), `across` (tabla cuyas filas empiezan en la página izquierda y acaban en la derecha), `loose` (hoja superpuesta al pliegue), `one` (página o hoja única) y `card` (cubierta, lomo, tarjeta de título o de signatura).
- Corte de la apertura en dos páginas independientes y devolución de una fila JSON por página con `side`, `gutter_score`, `gutter_x`, `scan_kind`, `scan_kind_p`, `turn` y `turn_p`.
- Estimación de orientación de la página (0, 90, 180, 270 grados) y corrección automática a partir de un umbral configurable (`--turn-from`, por defecto 0,9).
- Clasificación opcional de tipo de página entre once clases (`page_kind` con `page_kind_p`), además de una probabilidad específica de tabla o lista (`page_table_p`, con umbral recomendado de 0,3).
- Clasificación opcional de escaneo mediante cabezas de regresión logística sobre vectores DINOv3 y TIPSv2 (`table`, `kind`, `layout`).
- Integración con un pipeline distribuido sobre Ray Data (`ray_pipeline.py`) que encadena clasificación, preparación y lectura con servidores vLLM, escribiendo de tablas Lance de escaneos a tablas Lance de páginas.
- Soporte de dos interfaces de uso: línea de comandos (`page_prep.py --out --classify --page-kinds`) y API de Python (`pp.Gutter()`, `pp.Orientation()`, `pp.PageKinds()`, `pp.Classifier()`, `pp.prepare()`).

## Casos de uso

- Digitalización masiva de fondos históricos: aplicar `gutter.safetensors` y `orientation.safetensors` a lotes de decenas de miles de escaneos del archivo para obtener páginas individuales y enderezadas antes de pasarlas al lector HTR. El paquete está diseñado exactamente para eso, y la mejora medida con el lector (del 7,80 % al 3,45 % de CER) justifica la etapa de preparación.
- Reconocimiento de tablas contables que cruzan el pliegue: detectar la clase `across` y unir las dos mitades tras la lectura, ya que la model card advierte que las mitades de `across` y `account` deben leerse por separado y luego unirse.
- Clasificación previa de páginas para priorizar o excluir contenido: el clasificador TIPSv2-L/14 (304 M) permite etiquetar páginas como texto, lista, tabla, vacía o cubierta; con `page_table_p` por encima de 0,3 se recomienda enrutar la página a un lector de tablas.
- Descarte de material no textual en fondos de archivo: la clase `card` (cubiertas, lomos, tarjetas de título o signatura) permite filtrar estas imágenes para no malgastar inferencia del lector HTR.
- Control de calidad en lotes históricos: `turn_p` y `gutter_score` son probabilidades explícitas, por lo que pueden usarse como criterios de revisión humana o de rechazo automático cuando la confianza por debajo del umbral.
- Integración en pipelines de datos con Ray Data y servidores vLLM: el script `ray_pipeline.py` encadena la preparación (CPU) con la lectura (GPU en servidores vLLM), escribiendo commits periódicos a una tabla Lance; es un patrón reutilizable para procesos ETL de digitalización.
- Investigación sobre HTR: como referencia y como conjunto de pesos públicos con licencia Apache 2.0 para comparar estrategias de segmentación de aperturas con los datos de Riksarkivet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos cuantitativos en la model card son evaluaciones del efecto de la preparación sobre el lector, no benchmarks de código abierto:

| Experimento | CER del lector |
|---|---|
| Apertura leída sin cortar (7 aperturas con verdad humana) | 7,80 % |
| Apertura cortada y leída página a página | 3,45 % |
| Texto en un mismo registro a través de ambas páginas (27 aperturas) | 14,1 % frente a 4,4 % con la página preparada |

## Requisitos de hardware

- Inferencia en CPU para el paso de corte y orientación: las dos CNN (0,90 M y 0,87 M de parámetros; 3,6 MB y 3,5 MB) trabajan sobre miniaturas de 512 x 384 y 512 x 512 en escala de grises. No se publica latencia, pero el tamaño de los pesos y la resolución implican un coste muy bajo.
- Clasificación de tipo de página (`page_kinds.safetensors`, 304 M de parámetros, 608 MB): en práctica requiere GPU, según la model card, aunque el tamaño permite cargarlo en cualquier acelerador con unos pocos GB de VRAM.
- Clasificación con cabezas de regresión logística (`--classify`): requiere GPU en la práctica porque ejecuta DINOv3 y TIPSv2, y además necesita acceso a `facebook/dinov3-vitl16-pretrain-lvd1689m`, que está restringido (gated), y a la ejecución del código de `google/tipsv2-l14`.
- Veredicto sobre GPU de consumo: no hay datos publicados; la parte de preparación (corte y orientación) cabe sin duda en una GPU de consumo incluso de gama baja, y de hecho está pensada para ejecutarse en CPU. El clasificador de tipo de página (608 MB) es igualmente cargable en cualquier GPU de consumo.
- Opciones de despliegue: ejecución directa con Tracha/NumPy/Pillow/safetensors (`page_prep.py` o API de Python); integración con Ray Data (`ray[data]==2.59.0`, `lance-ray==0.5.0`, `pylance==13.0.0`) para un pipeline distribuido que sirve la lectura con vLLM; no se mencionan soporte de llama.cpp, Ollama ni TGI.
- Requisitos de software: `torch`, `numpy`, `pillow`, `safetensors`, `huggingface_hub`; para los clasificadores opcionales, además `transformers` y `sentencepiece`.
- Latencia y throughput: no disponibles.
- Tamaño total del repositorio: 0,6 GB, dominado por `page_kinds.safetensors` (608 MB).

## Comparativa con modelos similares

No se han encontrado en la información disponible modelos comparables de segmentación de aperturas y clasificación de páginas para fondos de archivo con los que comparar de forma rigurosa. La siguiente tabla recoge la comparación con el modelo del propio autor para el que hay datos (el lector) y con los dos modelos base cuyos vectores usa el paquete, a modo de referencia de la cadena de dependencias y no de tarea equivalente:

| Modelo | Parámetros | Longitud de contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Gabriel/diffu-htr-page-prep` | 304 M en total en el mayor componente (CNN de 0,90 M y 0,87 M aparte) | No aplica | No disponible | Apache 2.0 | Dispinible en Hugging Face |
| `Gabriel/diffu-nemotron-parse-htr` (lector al que precede) | No disponible | No disponible | No disponible | No disponible | Disponible en Hugging Face |
| `facebook/dinov3-vitl16-pretrain-lvd1689m` (backbone opcional) | No disponible | No aplica | No disponible | No disponible | Restringido (gated) en Hugging Face |
| `google/tipsv2-l14` (backbone opcional) | No disponible | No aplica | No disponible | No disponible | Disponible en Hugging Face, ejecutado en una revisión fijada |

## Limitaciones y advertencias

- Ámbito de dominio restringido: entrenado con escaneos del Riksarkivet de los siglos XVII a XX y etiquetado en sueco. No hay garantía de transferencia a otras lenguas, escribanías o estilos de encuadernación.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de clasificación errónea: se recomienda revisar `gutter_score`, `turn_p`, `scan_kind_p` y `page_kind_p`, especialmente en imágenes de baja confianza.
- Las mitades de los tipos `across` y `account` deben leerse por separado y luego unirse; leerlas sin unir produce resultados incorrectos. La model card lo advierte explícitamente.
- Umbral de revisión para tablas: con `page_table_p` desde 0,3 hay que pasar también la página por el lector de tablas.
- Corrección de orientación limitada por umbral: solo se endereza automáticamente cuando `turn_p` alcanza `--turn-from` (0,9 por defecto); el resto de páginas se marcan para revisión.
- Dependencias opcionales de acceso restringido: el clasificador `--classify` exige acceso a un modelo DINOv3 bajo *gate* y ejecuta código de `google/tipsv2-l14` fijado a una revisión concreta; sin acceso, el flujo queda limitado a la preparación (corte y orientación).
- La licencia Apache 2.0 es permisiva para uso comercial y no impone restricciones de tipo RAIL, pero las dependencias de terceros que ejecuta (DINOv3, TIPSv2) mantienen sus propios términos y conviene revisarlos.
- No hay resultados de benchmarks ni métricas independientes publicadas; la evidencia de rendimiento es la del autor sobre 7 y 27 aperturas, con la muestra pequeña que eso supone.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, con creación el 16 de diciembre de 2026 y última actualización el 26 de diciembre de 2026: proyecto muy reciente y sin validación externa conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gabriel/diffu-htr-page-prep
- Lector al que precede: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr
- Backbone DINOv3 (restringido): https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Backbone TIPSv2: https://huggingface.co/google/tipsv2-l14
- No se han encontrado papers, blogs ni demos adicionales en la búsqueda web; los resultados obtenidos no guardan relación con el modelo.
