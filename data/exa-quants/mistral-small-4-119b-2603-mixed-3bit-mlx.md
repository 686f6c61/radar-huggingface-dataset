# exa-quants/Mistral-Small-4-119B-2603-Mixed-3bit-MLX

## Resumen

Mistral-Small-4-119B-2603-Mixed-3bit-MLX es una cuantizacion de precision mixta a aproximadamente 3 bits por peso (3 bpw) del modelo denso mistralai/Mistral-Small-4-119B-2603, realizada por el usuario exa-quants mediante la libreria mlx-vlm en su version 0.6.13. El modelo base es un transformer denso de Mistral AI con 119.401.298.944 parametros (unos 119,4 mil millones), orientado a generacion de texto, razonamiento, codigo y comprension de imagenes, y distribuido bajo licencia Apache 2.0. Esta version cuantizada esta pensada especificamente para ejecutarse sobre Apple Silicon mediante el framework MLX, lo que permite desplegar un modelo de esta escala en hardware de consumo de gama alta con memoria unificada.

La relevancia de esta ficha radica en que reduce el peso en disco del modelo a 48,3 GB, un tamano manejable en equipos Mac con 64 GB o mas de memoria unificada, algo impensable con los pesos en bf16 originales. El modelo conserva el soporte multilingue amplio del modelo base (24 idiomas declarados), la capacidad de vision (etiqueta mlx_vlm) y las instrucciones de tool calling incluidas en el system prompt del autor.

Se trata, por tanto, de una pieza de infraestructura para inferencia local en macOS mas que de un modelo nuevo: no introduce cambios arquitectonicos respecto al original, sino que aplica cuantizacion de precision mixta para equilibrar calidad y huella de memoria en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (mistral3), multimodal texto-imagen |
| Parametros totales | 119.401.298.944 (unos 119,4 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Precision mixta a ~3 bits por peso (3 bpw); el tag del repo indica 4-bit |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn (24 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Mistral AI (arquitectura mistral3, segun el tag del repositorio) con 119,4 mil millones de parametros. La model card del autor no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la model card del modelo original mistralai/Mistral-Small-4-119B-2603, que no se incluye en la informacion proporcionada. La capacidad multimodal se deduce del uso de mlx_vlm y de las instrucciones de la model card, que indican que el modelo puede leer imagenes pero no generarlas ni transcribir audio o video.

La innovacion tecnica de esta version concreta es la cuantizacion de precision mixta a ~3 bpw realizada con mlx-vlm 0.6.13. La precision mixta implica que distintas capas o tensores reciben distintos niveles de bits segun su sensibilidad, lo que permite bajar de los ~240 GB que ocuparian los pesos en bf16 a 48,3 GB manteniendo, segun el autor, un comportamiento razonable. No se especifica en la informacion disponible que capas quedan en mayor precision ni la metodologia exacta de asignacion de bits.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base de Mistral AI.
- Comprension de imagenes (vision): el modelo puede leer imagenes, aunque no generarlas.
- Tool calling / function calling: la model card incluye instrucciones explicitas de uso de herramientas para informacion actualizada o acciones externas.
- Razonamiento multi-paso y uso de agentes mediante el protocolo de herramientas descrito en el system prompt.
- Capacidades multilingues en 24 idiomas, incluidos espanol, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, persa, indonesio, malayo, nepalí, polaco, rumano, serbio, sueco, turco, ucraniano, vietnamita, hindi y bengali.
- Resolucion de fechas relativas y atencion a informacion temporal, segun las instrucciones del system prompt.
- No soporta transcripcion de audio ni de video, ni generacion de imagenes.

## Casos de uso

- Inferencia local en Mac de gama alta: con 48,3 GB de pesos, el modelo cabe en equipos Apple Silicon con 64 GB o mas de memoria unificada, lo que permite ejecutar un modelo de 119B en local sin GPU dedicada.
- Asistente de escritorio con vision: integrado en aplicaciones macOS mediante MLX, puede analizar capturas de pantalla, documentos escaneados o fotografias y responder preguntas sobre ellas.
- Atencion al cliente multilingue: el soporte de 24 idiomas permite gestionar conversaciones en espanol, frances, aleman o japones con un unico modelo, sin pipelines separados por idioma.
- Automatizacion con herramientas: el soporte de tool calling permite conectar el modelo a APIs internas, bases de datos o sistemas de ticketing para resolver consultas que requieren datos actualizados.
- Procesamiento de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos combinando vision y generacion de texto en un solo paso.
- Prototipado e investigacion en local: investigadores sin acceso a clusters pueden evaluar un modelo de 119B en su propio portatil, con la contrapartida de la perdida de calidad por la cuantizacion a 3 bits.
- Desarrollo de agentes de codigo: el modelo puede integrarse en flujos de asistencia a la programacion con llamadas a herramientas de ejecucion o busqueda, aunque no se dispone de benchmarks de codigo para esta version cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del autor no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones con el modelo base en bf16, por lo que no es posible cuantificar la perdida de calidad introducida por la cuantizacion a ~3 bpw.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 48,3 GB en safetensors; en ejecucion hay que sumar la cache KV y el overhead de MLX, por lo que se recomienda un minimo de 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (por ejemplo, M2 Ultra, M3 Ultra o M4 Max con 64-128 GB). No esta disenado para GPU NVIDIA ni CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta con memoria unificada suficiente; no cabe en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: oMLX (recomendado por el autor), mlx-vlm directamente mediante `mlx_vlm.generate`, y cualquier runtime compatible con MLX. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no soportan pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Mistral-Small-4-119B-2603-Mixed-3bit-MLX (este) | 119,4B | No disponible | ~3 bpw mixta | Apache 2.0 | Apple Silicon (MLX) |
| mistralai/Mistral-Small-4-119B-2603 (base) | 119,4B | No disponible | bf16 | Apache 2.0 | GPU generica |
| Otras cuantizaciones GGUF del mismo base | 119,4B | No disponible | 2-8 bits | Apache 2.0 | CPU/GPU via llama.cpp |

La comparacion se limita al modelo base y a otras cuantizaciones del mismo modelo, ya que no se dispone de datos de benchmarks ni de alternativas de la misma categoria en la informacion proporcionada. La ventaja de esta version es la integracion nativa con MLX y su menor huella de memoria; la desventaja es la perdida de calidad por la cuantizacion agresiva y la dependencia exclusiva de hardware Apple.

## Limitaciones y advertencias

- La cuantizacion a ~3 bpw introduce perdida de calidad respecto al modelo en bf16; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- El tag del repositorio indica "4-bit" mientras que el nombre y la descripcion hablan de ~3 bpw con precision mixta; conviene verificar la configuracion real antes de desplegar en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el system prompt del autor recomienda usar herramientas para informacion actualizada y admitir desconocimiento cuando no haya datos.
- Sesgos: no se documentan en la informacion disponible; se heredan los del modelo base de Mistral AI.
- Limitaciones de contexto: la longitud de contexto no esta especificada en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribucion correspondiente.
- Dependencia de hardware: solo funciona en Apple Silicon con MLX; no es desplegable en infraestructura NVIDIA, AMD ni en la nube convencional sin conversion previa.
- El modelo no transcribe audio ni video y no genera imagenes, segun las propias instrucciones del autor.
- La fecha de corte de conocimiento declarada en el system prompt es el 1 de noviembre de 2024, por lo que la informacion posterior requiere herramientas externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exa-quants/Mistral-Small-4-119B-2603-Mixed-3bit-MLX
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603
- Runtime oMLX: https://omlx.ai
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
