# constructelligence/data-centre-nameplates

## Resumen

`constructelligence/data-centre-nameplates` es un kit de extracción de información para placas de características (nameplates) de equipos de centros de datos, publicado por Constructelligence bajo licencia Apache-2.0. No es una red neuronal entrenada de extremo a extremo: combina Tesseract.js 5 (modelo LSTM en inglés, sin fine-tuning) con un parser determinista de campos etiquetados, un modelo de errores de OCR y guardas de rango numérico, más una capa de comparación contra el equipment schedule del proyecto. El objetivo es responder a una pregunta concreta de commissioning y QA: si la unidad entregada es la que especificaba el pliego.

El sistema extrae 35 campos agrupados en cinco bloques (identificación, eléctrico, refrigeración, racks de servidor/IT y mecánico) sobre 55 tipos de equipo: UPS, PDU, switchgear, generadores, ATS, transformadores, busway, baterías, CRAH, CRAC, chillers y racks. Todo el pipeline (OCR, extracción y matching) se ejecuta en navegador o Node sin GPU, sin servidor y sin salida de datos, lo que permite fotografiar infraestructura en servicio sin que la imagen abandone el dispositivo. La relevancia actual está en el despliegue edge de verificación documental en obra, donde la privacidad de las fotos y la ausencia de infraestructura de inferencia son requisitos reales.

La versión publicada es un tier "lite" para investigación y evaluación; la compañía mantiene modelos de producción separados y de mayor tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: OCR Tesseract.js 5 (LSTM en inglés, preentrenado) + parser determinista de campos etiquetados + modelo de errores de OCR + guardas de rango numérico + capa de matching con folding de códigos |
| Parámetros totales | No disponible (no es un modelo de parámetros en el sentido habitual; el repo ocupa 0.0 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa una imagen de placa por invocación) |
| Tipos de cuantización | No aplica / no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible; librería `custom`, runtime en navegador o Node |

## Arquitectura y entrenamiento

No hay un transformer entrenado. El componente de reconocimiento es Tesseract.js 5 con el modelo LSTM inglés preentrenado, sin fine-tuning. Sobre esa salida textual actúa un parser determinista que convierte texto de placa en campos estructurados: por ejemplo, "INPUT: 480Y/277 VAC 3 PH 60 HZ" se descompone en `voltage=480Y/277 V`, `phase=3` y `hz=60`, y "RATING: 750 KVA / 675 KW" en `kva=750` y `kw=675`. El parser incorpora un modelo de errores de OCR que repara confusiones típicas de lettering de placa (V→Vv, K→X en "XVA", HZ→Hw, códigos partidos tras puntuación como "NPX- 750- 480") y descarta ruido fuera de rango (0 KVA, amperajes espurios) en lugar de registrarlo.

La capa de verificación compara los campos extraídos contra el equipment schedule con folding de caracteres (O/0, I/L/1, S/5, B/8, Z/2) e ignorando puntuación, de modo que un error de lectura no genere un falso mismatch, mientras que una variante real de tensión (NPX-750-415 frente a NPX-750-480) sí falla. Además, una tensión compartida entre placa y fila del schedule actúa como señal positiva, y el tipo de equipo se prioriza sobre la familia. Antes del OCR se ejecuta un quality gate de foto (desenfoque, brillo, oscuridad, resolución) con carácter advisory. No se dispone de datos sobre volumen o composición del corpus de entrenamiento; el benchmark declara un corpus etiquetado de 1000 placas.

## Capacidades

- OCR de placas de características en inglés sobre imágenes de equipos de centro de datos.
- Extracción estructurada de 35 campos en cinco grupos: identificación, eléctrico, refrigeración, racks de servidor/IT y mecánico.
- Cobertura de 55 tipos de equipo: UPS, PDU, switchgear, generadores, ATS, transformadores, busway, baterías, CRAH, CRAC, chillers y racks de servidor.
- Verificación campo a campo contra el equipment schedule, con marcado explícito de discrepancias en lugar de aprobación silenciosa.
- Reparación de errores de OCR en códigos de modelo y número de serie mediante folding de caracteres y normalización de puntuación.
- Detección de compatibilidad de tensión entre placa y schedule como señal positiva de coincidencia.
- Construcción de registro de activos (asset register) y exportación a CSV.
- Quality gate previo de imagen (desenfoque, glare, oscuridad, resolución).
- Ejecución en navegador, Node y edge sin GPU, sin servidor y sin salida de datos.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso, visión general ni modo de razonamiento explícito.

## Casos de uso

- Recepción de equipos en obra: el operario fotografía la placa de un UPS o un transformador desde el móvil y el sistema devuelve los campos extraídos y su conformidad con el schedule, sin subir la imagen a ningún servidor.
- Commissioning eléctrico: verificación de tensión, fases, frecuencia y potencia (kVA/kW) de switchgear, PDU y generadores frente a las especificaciones del pliego, con marcado de variantes de tensión no conformes.
- Control de calidad de refrigeración: lectura de placas de CRAH, CRAC y chillers para comprobar caudal, refrigerante y capacidades nominales contra el equipment schedule antes de la puesta en marcha.
- Construcción de asset register: generación incremental del registro de activos a partir de fotos de placa y exportación a CSV para integrarlo en el sistema de gestión de activos del proyecto.
- Auditoría de racks de servidor: identificación de racks y equipos IT mediante sus placas, con folding de códigos para tolerar lecturas imperfectas en etiquetas desgastadas.
- Verificación en campo con conectividad limitada: al ejecutarse en navegador o Node sin GPU ni servidor, funciona en tablets y portátiles de obra sin infraestructura de inferencia.
- Evaluación de proveedores y recepción de material: detección sistemática de unidades entregadas con rating incorrecto (por ejemplo, variante de tensión equivocada) antes de su instalación.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Extracción de campos de placa y verificación de schedule | Data Centre Construction labelled plate corpus (n = 1000), split clean | Exact-plate accuracy (clean) | 0,941 |
| Extracción de campos de placa y verificación de schedule | Data Centre Construction labelled plate corpus (n = 1000), split clean | Micro-F1 (clean) | 0,997 |
| Extracción de campos de placa y verificación de schedule | Data Centre Construction labelled plate corpus (n = 1000), split clean | Micro-F1 (character-error stress) | 0,897 |

La model card indica además que el Micro-F1 bajo estrés de errores de carácter era del 79,9 % en una versión anterior. No se han publicado resultados comparativos con otros sistemas en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el pipeline corre en CPU mediante Tesseract.js 5 en navegador o Node.
- GPU recomendadas: no aplica; no se necesita A100, H100 ni RTX 4090.
- Consumer GPU: no aplica; funciona en cualquier dispositivo con navegador moderno o Node, incluidos móviles y tablets.
- Despliegue: ejecución directa en navegador (demo en Hugging Face Spaces), en Node o en edge; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de pesos en esos formatos.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del tiempo de OCR de Tesseract.js sobre la imagen y del hardware del dispositivo.

## Comparativa con modelos similares

| Modelo / enfoque | Tipo | Campos / salida | Verificación contra schedule | Ejecución | Licencia |
|---|---|---|---|---|---|
| constructelligence/data-centre-nameplates | OCR + parser determinista | 35 campos estructurados en 5 grupos | Sí, con folding de códigos y señal de tensión | Navegador, Node, edge; sin GPU | Apache-2.0 |
| Tesseract.js 5 (OCR genérico) | OCR | Texto plano | No | Navegador, Node | Apache-2.0 |
| OCR en la nube (APIs comerciales) | OCR gestionado | Texto y, según proveedor, campos | No de forma nativa para schedules de obra | Servidor remoto; requiere subida de imagen | Comercial |

La diferencia principal frente a un OCR genérico no es la lectura de texto, sino la conversión a campos, la reparación de errores típicos de lettering de placa y la comparación contra el equipment schedule. No se dispone de datos de benchmarks de los sistemas alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el OCR y el parser están diseñados para placas en inglés; placas en otros idiomas no están soportadas.
- Es un tier "lite" para investigación y evaluación; los modelos de producción de Constructelligence son una tier separada y de mayor tamaño.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados; el corpus de evaluación (n = 1000) es propio.
- El Micro-F1 cae del 99,7 % al 89,7 % bajo estrés de errores de carácter, lo que indica degradación apreciable con imágenes de baja calidad o lettering ambiguo.
- El quality gate de foto es advisory: no bloquea el procesamiento, por lo que imágenes deficientes pueden producir extracciones erróneas.
- La extracción es determinista y basada en reglas: placas con formatos no contemplados o campos fuera de los 35 definidos no se capturan.
- El rango de equipos cubiertos son 55 tipos; equipos fuera de esa taxonomía quedan fuera del alcance.
- Aunque la licencia Apache-2.0 permite uso comercial, la model card advierte que se trata de un kit de evaluación, por lo que conviene validar su comportamiento en el dominio concreto antes de usarlo en producción.
- No hay información sobre sesgos; al ser un pipeline determinista sobre OCR, el riesgo principal es de error de lectura y de falsos positivos o negativos en la verificación, no de alucinación generativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/constructelligence/data-centre-nameplates
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/constructelligence/data-centre-nameplates
- Constructelligence: https://constructelligence.co/?utm_source=huggingface&utm_medium=model_card&utm_campaign=data-centre-nameplates
- Herramientas y modelos open source: https://constructelligence.co/open-source/?utm_source=huggingface&utm_medium=model_card&utm_campaign=data-centre-nameplates
- ConstructBench AI benchmark: https://constructelligence.co/constructbench/?utm_source=huggingface&utm_medium=model_card&utm_campaign=data-centre-nameplates
- Otros modelos en Hugging Face: https://huggingface.co/constructelligence
- Imagen de resultados: https://huggingface.co/constructelligence/data-centre-nameplates/resolve/main/figures/nameplates-results.png
