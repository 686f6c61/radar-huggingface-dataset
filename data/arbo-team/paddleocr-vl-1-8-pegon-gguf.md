# arbo-team/paddleocr-vl-1.8-pegon-gguf

## Resumen

PaddleOCR-VL-1.8 Pegon GGUF es una adaptacion especializada del modelo vision-lenguaje PaddleOCR-VL-1.8 de PaddlePaddle, afinada por arbo-team para el reconocimiento optico de caracteres (OCR) de texto en escritura pegon, la variante del alfabeto arabe utilizada para escribir javanes e indonesio. El modelo parte de una base de aproximadamente 0,9B parametros (ERNIE 4.5) y se ha ajustado mediante LoRA en BF16 sobre un conjunto derivado de Wikipedia, segun declara el autor, para manejar lineas de kitab makna gandul inclinadas entre -40 grados y +40 grados, texto horizontal y escaneos ruidosos de telefono.

La relevancia de este modelo es su caracter de nicho: cubre un hueco practico en digitalizacion de manuscritos y textos religiosos javaneses que los OCR genericos no resuelven bien, y lo hace con un peso muy reducido. El repositorio distribuye el modelo cuantizado en formato GGUF Q4_K_M (287 MB) junto con el codificador visual y el proyector multimodal en F16 (840 MB), lo que permite ejecutarlo en CPU o GPUs de consumo mediante llama.cpp sin infraestructura dedicada.

El autor declara una perdida de precision del 0,00 por ciento frente a BF16 en su conjunto de validacion interno, si bien se trata de una evaluacion sobre solo 12 imagenes, por lo que la cifra debe interpretarse con cautela. La licencia es Apache 2.0 y los idiomas declarados son javanes (jv), indonesio (id) y arabe (ar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (base PaddleOCR-VL-1.8, ERNIE 4.5, ~0,9B); ajuste LoRA r=16, alpha=32 |
| Parametros totales | 466.654.208 (safetensors del repo); el autor cita ~0,9B para el modelo base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | javanes (jv), indonesio (id), arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (LLM Q4_K_M y mmproj F16) |

## Arquitectura y entrenamiento

El modelo es un vision-lenguaje de tipo image-to-text construido sobre PaddleOCR-VL-1.8, cuya base es ERNIE 4.5 con aproximadamente 0,9B parametros. La adaptacion se realizo mediante un adaptador LoRA en BF16 con rango 16 y alpha 32, entrenado sobre un dataset derivado de wikimedia/wikipedia segun los metadatos del repositorio. El objetivo del ajuste es el reconocimiento de escritura pegon en condiciones tipograficas dificiles: lineas inclinadas propias de las anotaciones interlineales de los kitab makna gandul, texto horizontal convencional y escaneos de baja calidad tomados con movil.

El repositorio separa el modelo en dos componentes GGUF: el modelo de lenguaje cuantizado a Q4_K_M (287 MB) y el codificador visual mas el proyector multimodal en F16 (840 MB), un desglose habitual en el ecosistema llama.cpp (llama-mtmd-cli) para modelos multimodales. El autor publica tambien el adaptador LoRA original en BF16 dentro de la carpeta `best_lora/`, lo que permite continuar el afinado o reexportar a otras cuantizaciones. La salida se define como texto pegon canonico en Unicode, no transliteracion latina, con caracteres especificos como چ (U+0686), ڠ (U+06A0), ڤ (U+06A4), ڬ (U+06AC), ڽ (U+06BD) y el signo pepet/madda ٓ (U+0653). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Reconocimiento optico de caracteres (OCR) de texto en escritura pegon, con salida en Unicode pegon canonico.
- Manejo de lineas inclinadas en un rango declarado de -40 a +40 grados, orientado a anotaciones interlineales de kitab makna gandul.
- Reconocimiento de texto horizontal convencional.
- Tolerancia a escaneos ruidosos y fotografias de baja calidad tomadas con telefono.
- Conversion de imagen a texto (pipeline image-to-text) en una sola pasada.
- Soporte multilingue limitado a los idiomas declarados: javanes, indonesio y arabe.
- Ejecucion local mediante llama.cpp con la interfaz `llama-mtmd-cli` y plantilla jinja.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso ni modo thinking en la informacion disponible.

## Casos de uso

- Digitalizacion de manuscritos y kitab javaneses: el modelo reconoce las lineas interlineales inclinadas de las anotaciones makna gandul, un caso que los OCR genericos suelen fallar por la rotacion y la mezcla de escrituras.
- Archivado y catalogacion de bibliotecas islamicas javanesas: permite extraer texto pegon de escaneos historicos para indexarlo y hacerlo buscable, manteniendo la grafia original en Unicode.
- Procesamiento por lotes en servidores sin GPU: con 287 MB de modelo de lenguaje y 840 MB de proyector, el conjunto cabe en memoria modesta y puede ejecutarse en CPU mediante llama.cpp para grandes volumenes de imagenes.
- Aplicaciones moviles o de campo: el tamano reducido del GGUF Q4_K_M facilita el despliegue en dispositivos con recursos limitados para digitalizar textos sobre el terreno.
- Preservacion linguistica y corpus de investigacion: la salida en Unicode pegon canonico facilita la construccion de corpus alineados imagen-texto para estudios de filologia javanesa.
- Preprocesado para pipelines de traduccion o busqueda: el texto pegon extraido puede alimentar etapas posteriores de transliteracion, traduccion o recuperacion de informacion.
- Base para afinado adicional: la publicacion del adaptador LoRA en BF16 permite a otros equipos continuar el entrenamiento con sus propios datos de escritura pegon.

## Benchmarks y rendimiento

El autor publica una comparativa de cuantizacion sobre 12 imagenes de validacion reservadas (4 horizontales, 4 inclinadas entre -40 y +40 grados, 4 escaneos ruidosos pequenos), evaluadas con `llama-mtmd-cli --jinja --temp 0`:

| Formato | Tamano LLM | Precision de caracter global | Horizontal | Inclinado (-40 a +40) | Escaneo ruidoso | Delta vs BF16 |
|---|---|---|---|---|---|---|
| BF16 | 893 MB | 97,87% | 100,00% | 98,91% | 94,70% | 0,00% |
| Q8_0 | 476 MB | 97,87% | 100,00% | 98,91% | 94,70% | +0,00% |
| Q4_K_M | 287 MB | 97,87% | 100,00% | 98,91% | 94,70% | +0,00% |

No se han publicado resultados en la informacion disponible para benchmarks estandar como MMLU, HumanEval o GSM8K, que por otra parte no son representativos para un modelo de OCR. La muestra de validacion es muy reducida (12 imagenes), por lo que las cifras deben tomarse como indicativas y no como una garantia de rendimiento en produccion.

## Requisitos de hardware

- VRAM estimada: el conjunto Q4_K_M (LLM) mas el proyector F16 suma aproximadamente 1,1 GB en disco; en inferencia, la huella es del orden de 1,5 a 2,5 GB segun el backend y el tamano de imagen de entrada (estimacion, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060 o superiores funcionan sin problema. Para lotes grandes, A100 o H100 aportan mayor throughput pero no son necesarias.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de consumo, e incluso en CPU.
- Opciones de despliegue: llama.cpp mediante `llama-mtmd-cli` (documentado por el autor); otros backends compatibles con GGUF multimodal pueden funcionar pero no se documentan.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8 Pegon GGUF (este) | ~0,9B (466M en safetensors) | no disponible | OCR pegon especializado | Apache 2.0 | GGUF + LoRA en HF |
| PaddlePaddle/PaddleOCR-VL-1.8 | ~0,9B | no disponible | OCR vision-lenguaje generico | no disponible en la informacion | HF |
| arbo-team/pegon-ppocrv6-small | no disponible | no disponible | OCR pegon de linea unica en ONNX (12 MB) | no disponible en la informacion | HF |
| OCR clasicos (Tesseract, etc.) | no aplica | no aplica | OCR basado en reglas/modelos ligeros | variable | amplia |

La comparativa con OCR genericos es cualitativa: los motores clasicos no estan entrenados para pegon ni para lineas inclinadas, por lo que la ventaja de este modelo es de cobertura de dominio mas que de precision bruta. No se dispone de datos de benchmarks cruzados entre estas alternativas.

## Limitaciones y advertencias

- La evaluacion de cuantizacion se basa en solo 12 imagenes; la afirmacion de 0,00 por ciento de perdida no es estadisticamente robusta.
- El ambito es estrecho: javanes, indonesio y arabe en escritura pegon; no se garantiza buen rendimiento en otros idiomas o escrituras.
- Riesgo de alucinacion inherente a los modelos vision-lenguaje: puede generar texto plausible que no corresponde a la imagen, especialmente en escaneos muy degradados.
- No se documentan sesgos especificos, pero el dataset de entrenamiento derivado de Wikipedia puede introducir sesgos de dominio y de estilo.
- El modelo esta pensado para OCR de lineas o fragmentos; el comportamiento con documentos de pagina completa o maquetacion compleja no esta documentado.
- No se especifican la longitud de contexto ni el tamano maximo de imagen soportado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base PaddleOCR-VL-1.8 debe verificarse por separado para confirmar compatibilidad.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- Para produccion, conviene validar con un conjunto propio representativo antes de confiar en las cifras declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arbo-team/paddleocr-vl-1.8-pegon-gguf
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Repositorio de scripts de entrenamiento y dataset: https://github.com/ARBO-TEAM/pegon-ppocrv6-small
- Hermano ONNX ligero (12 MB): https://huggingface.co/arbo-team/pegon-ppocrv6-small
