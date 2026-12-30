# deep1024/DimReader-8B

## Resumen

DimReader-8B es un adaptador LoRA sobre el modelo de vision y lenguaje Qwen3-VL-8B-Instruct, desarrollado por el usuario deep1024, especializado en la lectura automatica de planos de fabricacion mecanica. El modelo extrae como JSON estructurado el cajetin (title block), las llamadas (callouts), las cotas impresas, la tabla de taladros, el tamano de material en bruto, el perfil de ejes y los marcos de tolerancia geometrica (GD&T) a partir de imagenes de planos tecnicos. Resuelve el problema de convertir documentacion CAD industrial no estructurada en datos utilizables por pipelines de fabricacion, presupuestacion y control de calidad.

Es relevante porque combina en un unico modelo la lectura de planos completos y la extraccion de GD&T, una capacidad que el propio autor separo antes en otros adaptadores (DimReader-4B y DimReader-GDT-8B). El modelo base tiene 8.000 millones de parametros y el adaptador ocupa unos 0,2 GB en el repositorio; los pesos combinados en bf16 requieren aproximadamente 17,5 GB. Su licencia es Apache 2.0 y solo cubre el idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model transformer (base Qwen3-VL-8B-Instruct) con adaptador LoRA (r = 48) |
| Parametros totales | 8.000 millones (modelo base) mas adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (los pesos del adaptador se distribuyen en safetensors; no se especifican cuantizaciones probadas) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (r = 48) acoplado al transformer multimodal Qwen3-VL-8B-Instruct, entrenado en dos fases. La primera fase cubre la extraccion de tolerancias geometricas (GD&T) y reutiliza el proceso de DimReader-GDT-8B. La segunda fase entrena sobre 7.987 planos sinteticos, los mismos que se usaron para DimReader-4B v2, que van desde llamadas individuales hasta hojas completas con secciones, vistas de detalle, marcos de tolerancia, tablas de revisiones y listas de piezas. En esa segunda fase se realizaron 998 actualizaciones de 8 hojas en orden mixto, con tasa de aprendizaje 5e-5, LoRA r = 16 y 239 minutos en una A100 compartida, sin aprendizaje por refuerzo.

El adaptador final combina ambas fases con r = 48 y aplica el mismo cambio a los pesos, verificado matriz por matriz. Las puntuaciones se midieron encadenando los dos adaptadores uno tras otro; el archivo combinado no se ha vuelto a evaluar. En el entrenamiento solo aparecen planos reales de cinco hojas NIST de otras piezas (fase 1), y algunos planos sinteticos incorporan piezas de la libreria de FreeCAD (CC BY 3.0). Las hojas NIST provienen del proyecto MBE PMI del NIST, sin que ello implique su respaldo.

## Capacidades

- Extraccion estructurada en JSON de cajetin, llamadas, cotas impresas, tabla de taladros, tamano de material en bruto, perfil de ejes y marcos de tolerancia geometrica (GD&T) a partir de imagenes de planos.
- Procesamiento multimodal de imagen y texto, con entrada de hasta cinco imagenes por consulta: la hoja completa y sus cuatro cuadrantes.
- Comprension de vistas de seccion, vistas de detalle, tablas de revisiones y listas de piezas en planos tecnicos.
- Gestion de tolerancias geometricas en el estilo de los casos de prueba del NIST.
- Salida en ingles; no se documenta soporte multilingue.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explicito.

## Casos de uso

- Presupuestacion automatica de fabricacion (RFQ): el modelo extrae cajetin, material, dimensiones y tolerancias de un plano en PDF renderizado a imagen y devuelve JSON que alimenta el calculo de costes sin revision manual del plano completo.
- Control de calidad en recepcion de piezas: comparar las tolerancias geometricas extraidas contra el plano original para detectar discrepancias en marcos de GD&T antes de aceptar un lote.
- Digitalizacion de archivos historicos de ingenieria: convertir planos escaneados de proyectos antiguos en datos estructurados (tabla de taladros, cotas, perfil de ejes) para migrarlos a sistemas PLM o ERP.
- Generacion de BOM y listas de material: extraer el cajetin y las tablas de piezas de hojas con listas de materiales para construir ordenes de fabricacion automatizadas.
- Validacion de planos en pipelines CAD: integrar el modelo como paso de preprocesado que comprueba la presencia y coherencia de campos del cajetin y llamadas antes de liberar un plano a produccion.
- Busqueda e indexacion de planos: vectorizar las extracciones JSON de miles de hojas para localizar piezas por material, tamano o tolerancias concretas en un catalogo documental.

## Benchmarks y rendimiento

| Test | Preguntas | Qwen3-VL-8B | DimReader-4B v2 | DimReader-8B |
|---|---|---|---|---|
| 58 planos reales con cuadrantes (test principal) | 150 | 59,6% | 85,5% | 86,1% |
| DimBench-RFQ test (sintetico) | 500 | 81,9% | 94,8% | 94,6% |
| DimBench-RFQ hard (sintetico) | 500 | 70,6% | 82,5% | 89,3% |

Marcos de tolerancia en 25 hojas reales del NIST (credito parcial):

| Entrada mostrada al modelo | Qwen3-VL-8B | DimReader-GDT-8B | DimReader-8B |
|---|---|---|---|
| Texto OCR y cuadrantes ampliados | 55,3% | 79,1% | 83,2% |
| Una sola imagen | 27,4% | 73,6% | 76,1% |

No se han publicado resultados de MMLU, HumanEval u otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17,5 GB para los pesos combinados en bf16, mas memoria para activaciones y vision; el adaptador LoRA por si solo ocupa unos 0,2 GB adicionales.
- GPU recomendadas: A100 (el entrenamiento se realizo en una A100 compartida durante 239 minutos); tambien GPU con 24 GB o mas de VRAM para inferencia en bf16.
- En GPU de consumo: cabe en RTX 3090/4090 (24 GB) en bf16 con margen limitado; en tarjetas de 16 GB seria necesario cuantizar, aunque el autor no documenta cuantizaciones probadas.
- Opciones de despliegue: el uso documentado es mediante el script `read_drawing.py` con PyTorch, torchvision, transformers, accelerate, peft y pillow, descargando el adaptador y el modelo base por separado. No se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El script envia cinco imagenes por consulta (hoja completa mas cuatro cuadrantes), lo que incrementa el coste de inferencia frente a una sola imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (58 planos reales) | Caso hard (sintetico) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DimReader-8B | 8.000 millones + LoRA | no disponible | 86,1% | 89,3% | Apache 2.0 | Hugging Face |
| DimReader-4B v2 | 4.000 millones (aprox.) | no disponible | 85,5% | 82,5% | no disponible | Hugging Face |
| DimReader-GDT-8B | 8.000 millones + LoRA | no disponible | no evaluado en este test | no evaluado | no disponible | Hugging Face |
| Qwen3-VL-8B-Instruct | 8.000 millones | no disponible | 59,6% | 70,6% | no disponible | Hugging Face |

El propio autor indica que en planos reales DimReader-8B no supera significativamente a DimReader-4B v2 (+0,6 puntos, p = 0,73); la ventaja de 8B esta en el test hard sintetico (+6,8 puntos) y en unificar planos y GD&T en un solo modelo. Si no se necesitan marcos de tolerancia, el 4B ofrece rendimiento equivalente con la mitad de tamano.

## Limitaciones y advertencias

- 37 de los 58 planos reales del test principal tienen al menos una respuesta incorrecta; hay que revisar todo antes de cotizar o fabricar una pieza.
- La mayoria de los errores se concentran en el cajetin y en llamadas ausentes o listadas de mas.
- El conteo de taladros en varias vistas es debil: 53% en 5 preguntas.
- Identificar la vista a la que pertenece una llamada obtiene 69% en 7 preguntas, frente al 83% de DimReader-4B v2.
- Las tolerancias GD&T solo se probaron en un estilo: los casos de prueba del NIST. Los planos de taller habituales con GD&T solo aparecieron en 4 preguntas.
- Un solo entrenamiento y una sola semilla; las claves de respuesta las escribio una persona que no es mecanico.
- Los planos del test principal (58 hojas de 25 proyectos) no son publicos, pero las respuestas de DimReader-4B v2 sobre ellos se conocian antes de entrenar este modelo.
- Solo soporta ingles y no se documenta comportamiento multilingue.
- El adaptador final combinado (r = 48) no se ha vuelto a evaluar; las metricas corresponden a los pasos encadenados.
- Licencia Apache 2.0: permite uso comercial, pero los planos sinteticos de entrenamiento usan piezas de FreeCAD bajo CC BY 3.0 y hojas del NIST, lo que puede exigir atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/deep1024/DimReader-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- DimReader-4B v2: https://huggingface.co/deep1024/DimReader-4B
- DimReader-GDT-8B: https://huggingface.co/deep1024/DimReader-GDT-8B
- Script de lectura de GD&T: https://huggingface.co/deep1024/DimReader-GDT-8B/blob/main/read_gdt.py
- Dataset DimBench-RFQ: https://huggingface.co/datasets/deep1024/dimbench-rfq
- Libreria de FreeCAD: https://github.com/FreeCAD/FreeCAD-library
- Proyecto MBE PMI del NIST: https://www.nist.gov/el/systems-integration-division-73400/mbe-pmi-validation-and-conformance-testing/download-free-cad
