# KnightParzivalll/SGEM-MSN-Legacy

## Resumen

SGEM-MSN-Legacy es un paquete de tres checkpoints (v2, v3 y v4) de una red siamesa desarrollada por el usuario KnightParzivalll para puntuar la similitud visual entre dos componentes raster extraidos de expresiones matematicas. Un componente puede ser un simbolo completo, un fragmento de simbolo o varios trazos unidos. Cada modelo devuelve una puntuacion de similitud en el rango 0-1, que segun el autor no debe interpretarse como probabilidad calibrada.

El modelo no es un modelo de lenguaje ni un transformer generativo: es un encoder visual siames con un clasificador de pares, empaquetado con un script autocontenido (`msn.py`) que realiza el preprocesamiento y la inferencia en PyTorch, NumPy y OpenCV. Su relevancia radica en el caso de uso concreto: el reconocimiento y la normalizacion de notacion matematica manuscrita o impresa, donde comparar glifos visualmente permite detectar componentes equivalentes o duplicados independientemente de su posicion o escala.

La release se publica bajo licencia Apache 2.0, ocupa 0.0 GB en el repositorio y no declara idiomas ni pipeline de Hugging Face. El checkpoint por defecto es v4, inicializado a partir de v3 y con caracteristicas multi-escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red siamesa (encoder compartido + clasificador de pares), implementada en PyTorch |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagenes de 24x24) |
| Tipos de cuantizacion | no disponible (solo checkpoints `.pt` en precision de PyTorch) |
| Idiomas soportados | no disponible (entrada visual, no textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (`SGEM-MSN-Legacy-v2.pt`, `SGEM-MSN-Legacy-v3.pt`, `SGEM-MSN-Legacy-v4.pt`) |

## Arquitectura y entrenamiento

Los tres checkpoints comparten un esquema siames: dos imagenes de componente pasan por un encoder con pesos compartidos y sus representaciones se combinan en un clasificador de pares que produce un score de similitud. v4 anade caracteristicas multi-escala sobre las capas inicializadas a partir de v3. El script `msn.py` incluye la funcion `norm` (normalizacion de imagenes a 24x24, esperando marcas oscuras sobre fondo claro) y `predict`, que acepta lotes con forma `(N, 2, 24, 24)` en `uint8`; el cargador verifica el SHA-256 del checkpoint y lo carga con `weights_only=True`.

El entrenamiento se realizo sobre partes del dataset `SGEM-Components` mientras este se estaba construyendo. v2 se entreno desde inicializacion aleatoria con 77.008 imagenes de simbolos y 730 pares anotados manualmente. v3 reutilizo el encoder y el clasificador de pares de v2 y amplio el banco de simbolos a 113.097 imagenes, manteniendo los mismos 730 pares. v4 partio de las capas compartidas de v3, anadio multi-escala y uso 112.977 imagenes de simbolos y 659 pares, los finalmente publicados en los splits de entrenamiento de `SGEM-Components` tras un filtrado que elimino algunas imagenes y pares anotados. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion, ni el numero de tokens (no aplica).

## Capacidades

- Puntuacion de similitud visual entre dos componentes raster de expresiones matematicas, con salida en el rango 0-1.
- Comparacion de simbolos completos, fragmentos de simbolos y grupos de trazos unidos.
- Preprocesamiento incluido (`norm`) para imagenes con marcas oscuras sobre fondo claro; las imagenes del dataset `SGEM-Components` ya estan normalizadas con marcas claras sobre fondo oscuro y se pasan directamente como arrays `uint8` de forma `(N, 2, 24, 24)`.
- Inferencia por lotes de pares (`predict` acepta la dimension N).
- Carga segura de checkpoints con verificacion SHA-256 y `weights_only=True`.
- No dispone de generacion de texto, razonamiento simbolico, codigo, tool calling, capacidades de agente ni multilingues: es exclusivamente un modelo de comparacion visual.

## Casos de uso

- Normalizacion de notacion matematica: agrupar glifos de un documento escaneado o de una pizarra digital comparando cada componente candidato con un banco de simbolos conocidos mediante el score de similitud.
- Deduplicacion de componentes en pipelines de OCR matematico: detectar simbolos repetidos o equivalentes entre segmentos extraidos antes de asignarles etiquetas LaTeX.
- Deteccion de errores de segmentacion: si dos fragmentos que deberian ser el mismo simbolo obtienen un score bajo, el pipeline puede marcar la segmentacion como sospechosa para revision.
- Construccion de bancos de simbolos: al incorporar nuevos componentes a un dataset, comparar contra los existentes para evitar duplicados antes de la anotacion manual.
- Revision asistida de anotaciones: priorizar pares con score dudoso (ni muy alto ni muy bajo) para que un humano los verifique, reduciendo el coste de revision.
- Limpieza de datasets de expresiones matematicas: el flujo de filtrado descrito para v4 (eliminacion de imagenes y pares inconsistentes) es reproducible con los checkpoints heredados para auditar versiones anteriores.
- Integracion en herramientas de correccion de ejercicios: comparar el simbolo escrito por el alumno con el simbolo esperado y usar el score como senal auxiliar de correccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall, AUC ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratar imagenes de 24x24 y ser una red siames compacta, la huella esperada es pequena y cabe con holgura en GPU consumer, aunque el autor no publica el numero de parametros.
- GPU recomendadas: no especificadas; cualquier GPU con soporte PyTorch es suficiente, y tambien es viable en CPU.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU consumer moderna; el dato no esta confirmado en la documentacion.
- Opciones de despliegue: inferencia directa con PyTorch, NumPy y OpenCV usando `msn.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni resultados que permitan una comparacion cuantitativa. Como referencia interna, los tres checkpoints del propio paquete difieren en datos de entrenamiento (v2: 77.008 imagenes y 730 pares; v3: 113.097 imagenes y 730 pares; v4: 112.977 imagenes y 659 pares con multi-escala), pero no se publican metricas comparativas entre ellos.

## Limitaciones y advertencias

- Las puntuaciones de similitud no son probabilidades calibradas; no deben usarse con umbrales interpretados como confianza estadistica.
- Los modelos se entrenaron sobre partes de `SGEM-Components` mientras el dataset estaba en construccion, con bancos de simbolos y pares distintos entre versiones; el rendimiento puede variar segun la version elegida y no se documenta cual es mejor en cada escenario.
- La entrada esta restringida a imagenes de 24x24 con preprocesamiento especifico: marcas oscuras sobre fondo claro para `norm`, o marcas claras sobre fondo oscuro si se pasan arrays ya normalizados. Un formato incorrecto produce resultados invalidos.
- No hay informacion sobre sesgos, dominios de simbolos cubiertos, alfabetos o estilos de escritura soportados.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la similitud visual, sin tasas de error publicadas.
- Licencia Apache 2.0: se debe consultar `LICENSE`, `NOTICE` y `THIRD_PARTY_NOTICES.md` para el alcance exacto, las fuentes de entrenamiento y la atribucion de datasets upstream; se requiere citar SGEM y los datasets upstream correspondientes.
- El repositorio no declara pipeline ni idiomas, y no hay demos ni Spaces asociados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KnightParzivalll/SGEM-MSN-Legacy
- Dataset de entrenamiento: https://huggingface.co/datasets/KnightParzivalll/SGEM-Components
- Archivos de licencia y atribucion en el repositorio: `LICENSE`, `NOTICE`, `THIRD_PARTY_NOTICES.md`, `SHA256SUMS`
- Script de inferencia incluido en el repositorio: `msn.py`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
