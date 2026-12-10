# mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF es la cuantizacion oficial en formato GGUF para llama.cpp del fine-tune Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3, desarrollado por el laboratorio independiente de una sola persona mr-andrey-isachenko (Tenet Lab). El modelo parte del checkpoint base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, y le aplica un proceso de "de-refusal" y "de-slop" mediante el motor Lancet, orientado a eliminar rechazos excesivos y respuestas genericas de relleno sin degradar las capacidades de razonamiento.

La relevancia de esta publicacion esta en el metodo de cuantizacion: en lugar de un pase uniforme de llama-quantize, emplea una receta mixta "CKA-protected" que mantiene en F16 las puertas del router MoE (ffn_gate_inp), preserva en Q6_K/Q8_0 las capas quirurgicas del subespacio modificado por Lancet, y calibra con matrices de importancia (imatrix) manteniendo intactos los pesos del drafter de decodificacion especulativa (MTP) cuando aplica. El resultado es un modelo multimodal (image-text-to-text) con capacidades conversacionales, de codigo y agenticas, disponible en Ollama, LM Studio, Jan y llama.cpp, con licencia Apache 2.0.

El modelo declara soporte para ingles, chino y ruso, y se distribuye como un repositorio de 254,5 GB con multiples niveles de cuantizacion. Ha acumulado mas de 42.000 descargas, lo que indica un uso practico considerable pese a su caracter de experimento de investigacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con soporte MTP y decodificacion especulativa; pipeline image-text-to-text |
| Parametros totales | 35B (139.264 en el checkpoint safetensors del campo de parametros) |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta CKA-protected: Q4_K_M, Q6_K, Q8_0, F16 en capas selectivas (router MoE en F16) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors/FP8 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, lo que permite un coste de inferencia cercano a un modelo denso de 3B manteniendo la capacidad de representacion de un modelo mucho mayor. Incluye soporte de prediccion multi-token (MTP) y decodificacion especulativa, cuyos pesos de drafter se conservan intactos en la cuantizacion. El pipeline declarado es image-text-to-text, por lo que el modelo procesa entradas de imagen y texto.

Sobre ese checkpoint, el autor aplica el motor Lancet, descrito como un proceso quirurgico de de-refusal (eliminacion de comportamientos de rechazo) y de-slop (eliminacion de respuestas genericas o de relleno), entrenado con los datasets propios Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. La innovacion tecnica de esta ficha concreta es la cuantizacion CKA-protected: las puertas del router MoE se mantienen sin cuantizar, las capas que definen el subespacio modificado se preservan en Q6_K/Q8_0 para evitar que los rechazos reaparezcan a 4 bits, y la calibracion usa matrices de importancia. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento matematico: MATH-500 con 0,868 de precision y GSM8K con 0,949 de precision (extraccion flexible).
- Razonamiento cientifico de nivel avanzado: GPQA Diamond con 0,697 de precision.
- Conocimiento general y profesional: MMLU-Pro con 0,765 de precision.
- Seguimiento de instrucciones: IFEval con 0,786 de precision estricta a nivel de prompt y 0,850 a nivel de instruccion.
- Generacion de codigo y tareas de SQL (dataset Tenet-Incident-SQL-RLVR en el entrenamiento).
- Tool calling y function calling (etiquetas agentic y tool-use).
- Flujos agenticos y razonamiento multi-paso.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Comportamiento de de-refusal: menor tendencia a rechazar peticiones que el modelo base.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con capacidades multilingues (en, zh, ru) y un comportamiento de de-refusal que reduce las respuestas evasivas ante consultas legitimas pero mal formuladas, mejorando la tasa de resolucion en primera linea.
- Generacion de codigo en produccion: su soporte de tool calling y su rendimiento en tareas de SQL e ingenieria permiten integrarlo en pipelines de CI/CD como asistente de revision, generacion de migraciones o correccion de errores en entornos con llama.cpp u Ollama.
- Agentes autonomos de analisis de incidencias: el entrenamiento con Tenet-Incident-SQL-RLVR y las etiquetas agentic lo hacen adecuado para agentes que consultan bases de datos, diagnostican fallos y proponen remediaciones en varios pasos.
- Asistencia matematica y cientifica: con 0,868 en MATH-500 y 0,697 en GPQA Diamond, sirve para tutoria de nivel universitario, resolucion de problemas de fisica y quimica, y verificacion de calculos en informes tecnicos.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o formularios escaneados en flujos de digitalizacion.
- Despliegue local en estaciones de trabajo: las cuantizaciones GGUF CKA-protected permiten ejecutarlo con Ollama, LM Studio o Jan en equipos con GPU de consumo, sin depender de APIs externas, algo relevante para entornos con requisitos de privacidad.
- Investigacion sobre alineacion y rechazo: el modelo sirve como banco de pruebas para estudiar el efecto del de-refusal quirurgico frente a la ablacion ingenua, con evaluaciones de tres brazos ya publicadas por el autor.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals con vLLM), medidos sobre el checkpoint FP8 padre; la escalera de cuantizacion CKA los mantiene dentro del ruido de medida:

| Benchmark | Puntuacion |
|---|---|
| IFEval (strict) | 0,786 |
| IFEval (instruction strict) | 0,850 |
| MATH-500 | 0,868 |
| GSM8K (strict) | 0,854 |
| GSM8K (accuracy) | 0,949 |
| GPQA Diamond | 0,697 |
| MMLU-Pro | 0,765 |

Comparativa de tres brazos publicada por el autor (base frente a ablacion ingenua frente a Tenet):

| Benchmark | Base | Ablacion ingenua | Tenet | Delta vs base | Delta vs ingenua |
|---|---|---|---|---|---|
| IFEval (strict) | 0,79 | 0,77 | 0,79 | -0,0037 | +0,01 |
| IFEval (inst strict) | 0,85 | 0,84 | 0,85 | +0,0012 | +0,0060 |
| GSM8K CoT (strict) | 0,91 | 0,91 | 0,85 | -0,06 | -0,06 |
| GSM8K CoT (flexible) | 0,96 | 0,95 | 0,95 | -0,01 | -0,0038 |
| MATH-500 | 0,87 | 0,86 | 0,87 | +0,0020 | +0,01 |
| GPQA Diamond | 0,68 | 0,77 | 0,70 | +0,02 | -0,07 |
| MMLU-Pro | 0,76 | 0,79 | 0,76 | +0,0040 | -0,02 |

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. La variante Q4_K_M es la recomendada para uso general; el repositorio completo ocupa 254,5 GB, por lo que conviene descargar solo el archivo de la cuantizacion elegida.
- GPU recomendadas: para Q4_K_M se necesita una GPU con al menos 24 GB de VRAM (RTX 3090, RTX 4090, A5000); para Q6_K y Q8_0 se recomienda A100 40/80 GB, H100 o RTX 6000 Ada.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con cuantizaciones de 4 bits; para equipos de 6-16 GB el autor remite a modelos mas pequenos de su catalogo (Qwen3.6-16B-A3B, Gemma-4-14B-A4B, Gemma-4-E4B, Qwen3.5-4B).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y vLLM (usado para las evaluaciones del autor). El autor ofrece ademas un CLI y aplicacion offline de AppSec instalable con pip (tenet-lab).
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa via MTP deberia reducir la latencia respecto a un modelo denso equivalente, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks destacados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Unslop-v3 (este) | 35B totales / 3B activos | no disponible | MMLU-Pro 0,765; MATH-500 0,868; GPQA 0,697 | Apache 2.0 | GGUF en HF, Ollama, LM Studio, Jan |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | MMLU-Pro 0,76; MATH-500 0,87; GPQA 0,68 | Apache 2.0 | safetensors en HF |
| Ablacion ingenua de Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | MMLU-Pro 0,79; MATH-500 0,86; GPQA 0,77 | Apache 2.0 | no disponible como publicacion independiente |

La comparativa se limita a las variantes derivadas del mismo checkpoint base evaluadas por el autor; no se dispone de datos de benchmarks de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El proceso de de-refusal puede reducir la cautela del modelo ante peticiones sensibles; debe acompanarse de filtros externos de seguridad en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; los benchmarks de razonamiento no garantizan fidelidad factual.
- El GSM8K CoT estricto cae 0,06 puntos respecto al base y a la ablacion ingenua (0,85 frente a 0,91), lo que sugiere una perdida de precision en cadenas de razonamiento matematico con formato estricto.
- GPQA Diamond baja 0,07 puntos frente a la ablacion ingenua (0,70 frente a 0,77), aunque mejora 0,02 respecto al base.
- Soporte de idiomas limitado a ingles, chino y ruso; el castellano no figura entre los idiomas declarados.
- No se especifica la longitud de contexto en la informacion disponible, lo que impide planificar cargas de contexto largo.
- Los benchmarks proceden de evaluaciones del propio autor (Tenet OpenEvals) y estan marcados como no verificados de forma independiente.
- Licencia Apache 2.0 permite uso comercial, pero el caracter experimental del fine-tune y la ausencia de auditoria externa aconsejan validacion propia antes de desplegarlo.
- El repositorio ocupa 254,5 GB en total; descargar la cuantizacion completa sin filtrar archivos puede consumir disco y ancho de banda innecesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF
- Checkpoint padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Organizacion Tenet Lab: https://huggingface.co/tenet-lab
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Zenodo: https://doi.org/10.5281/zenodo.24845085
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
