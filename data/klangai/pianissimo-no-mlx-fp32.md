# KlangAI/pianissimo-no-mlx-fp32

## Resumen

Klang Pianissimo for Norwegian (MLX fp32) es la version en precision completa de 32 bits del modelo de reconocimiento automatico del habla (ASR) para noruego de la empresa Klang. Se distribuye como un repositorio independiente pensado especificamente para Macs con Apple silicon (M1 o posteriores), ejecutandose sobre la GPU integrada mediante el framework MLX y la libreria parakeet-mlx, sin necesidad de PyTorch ni de NeMo. El modelo base es KlangAI/pianissimo-no, del que este repositorio es una conversion de pesos, no un reentrenamiento.

El modelo cubre las dos normas escritas del noruego, bokmal y nynorsk, en un unico conjunto de pesos, y permite seleccionar el idioma de salida mediante un parametro en tiempo de inferencia. Internamente emplea una arquitectura FastConformer con decodificacion TDT (Token-and-Duration Transducer), una combinacion habitual en los sistemas ASR modernos de NVIDIA NeMo que equilibra precision acustica y velocidad de decodificacion.

Su relevancia es practica: ofrece una via de despliegue nativa en hardware Apple para un modelo ASR de tamano medio (631 millones de parametros) con licencia permisiva CC BY 4.0, algo poco frecuente en el ecosistema noruego. Con 16 descargas y creado en diciembre de 2026, es un artefacto reciente y de nicho, orientado a desarrolladores que necesitan transcribir audio en noruego en local sobre un Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 631.511.686 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible como ventana de tokens; procesa audio en fragmentos de 2 minutos con solapamiento de 15 segundos |
| Tipos de cuantizacion | fp32 (esta version); el proyecto ofrece tambien bf16, 8-bit y 4-bit en repositorios separados |
| Idiomas soportados | noruego (no), bokmal (nb), nynorsk (nn) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (libreria MLX) |
| Tamano del repositorio | 2,5 GB |
| Atencion | local, 256 frames a cada lado |
| Framework de inferencia | MLX + parakeet-mlx (version 0.5.2) |

## Arquitectura y entrenamiento

El modelo sigue la familia FastConformer, una variante del encoder Conformer con atencion por bloques que reduce el coste computacional manteniendo una ventana de atencion local de 256 frames a cada lado, segun se detalla en la model card. Sobre el encoder se situa un decodificador de tipo TDT (Token-and-Duration Transducer), que predice conjuntamente tokens y duraciones, lo que permite decodificacion no autorregresiva por saltos y mejora el rendimiento frente a los transductores clasicos. El modelo incorpora un mecanismo de prompt de idioma que permite alternar entre bokmal y nynorsk con los mismos pesos.

No se dispone en la informacion proporcionada de datos sobre el numero de horas de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO (poco habituales en ASR). Esta version concreta no se ha reentrenado: es una conversion directa del checkpoint original a fp32 para MLX, conservando la atencion local y el preprocesado de audio empleado durante el entrenamiento. Las versiones cuantizadas del proyecto aplican cuantizacion de MLX solo a las capas lineales del encoder (grupos de 64 pesos en 8-bit y de 32 en 4-bit), dejando el resto en bfloat16.

## Capacidades

- Transcripcion de voz a texto en noruego, con soporte de bokmal y nynorsk seleccionable mediante el parametro `language` ("nb" o "nn").
- Procesamiento de audio de cualquier duracion: los archivos de mas de 2 minutos se dividen en fragmentos de 2 minutos con 15 segundos de solapamiento, configurable mediante `chunk_duration`.
- Acepta tanto rutas a archivos de audio como arrays NumPy mono a 16 kHz.
- Generacion de marcas de tiempo a nivel de frase y de token, accesibles en `result.sentences` y `sentence.tokens`.
- Phrase boosting (refuerzo de vocabulario): permite pasar una lista de nombres y terminos para mejorar su ortografia en la transcripcion.
- Preprocesado de audio integrado que reproduce las condiciones de entrenamiento.
- No soporta tool calling, agentes, vision ni audio de entrada mas alla de la propia transcripcion; es un modelo ASR puro.

## Casos de uso

- Transcripcion local en Mac: un periodista o investigador puede transcribir entrevistas en noruego directamente en su portatil con Apple silicon, sin enviar audio a servicios en la nube ni depender de GPU dedicadas, gracias al backend MLX.
- Subtitulado de video: el modelo genera marcas de tiempo por frase y por token, lo que permite alinear subtitulos automaticamente en bokmal o nynorsk para contenido audiovisual noruego.
- Actas de reuniones y entrevistas: con el procesamiento por fragmentos de 2 minutos y solapamiento de 15 segundos, puede transcribir conversaciones largas manteniendo coherencia en las fronteras entre fragmentos.
- Dictado y asistencia a la escritura: integrable en editores o herramientas de productividad para convertir voz en texto en tiempo real o casi real sobre hardware Apple.
- Archivado y busqueda de audio: transcripcion masiva de archivos de audio historicos o de archivo para hacerlos indexables y buscables por texto.
- Investigacion linguistica y dialectologia: la posibilidad de alternar entre bokmal y nynorsk con los mismos pesos facilita estudios comparativos de las dos normas escritas sobre un mismo corpus oral.
- Dominio de vocabulario especifico: el phrase boosting permite adaptar la transcripcion a nombres propios, instituciones (por ejemplo, "Stortinget" o "Universitetet i Bergen") o terminologia tecnica sin reentrenar el modelo.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las tasas de error por palabra (WER) sobre 200 clips de prueba de bokmal y 200 de nynorsk, puntuadas de la misma forma que en la model card principal:

| Version | Pesos | Descarga | WER bokmal (%) | WER nynorsk (%) |
|---|---|---:|---:|---:|
| pianissimo-no | fp32 original | 2,53 GB | 12,0 | 18,6 |
| pianissimo-no-mlx-8bit | 8-bit | 768 MB | 12,1 | 18,5 |
| pianissimo-no-mlx-4bit | 4-bit | 537 MB | 12,1 | 20,0 |
| pianissimo-no-mlx | bf16 | 1,26 GB | 12,0 | 18,5 |
| pianissimo-no-mlx-fp32 | fp32 | 2,53 GB | 12,0 | 18,5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo ASR. Tampoco se ofrecen datos de latencia o throughput.

## Requisitos de hardware

- Hardware objetivo: Macs con Apple silicon (M1 o posteriores), ejecutando sobre la GPU integrada mediante MLX.
- VRAM/memoria unificada estimada: el repositorio ocupa 2,5 GB en fp32; se necesita al menos esa cantidad de memoria unificada disponible, mas el margen para el audio y el estado del decodificador. En la practica, un Mac con 8 GB o mas deberia poder cargarlo.
- Alternativas mas ligeras dentro del mismo proyecto: la version bf16 ocupa 1,26 GB, la de 8-bit 768 MB y la de 4-bit 537 MB, utiles en equipos con menos memoria o para reducir el tiempo de carga.
- GPU dedicadas (A100, H100, RTX 4090): no aplican a esta version, que depende de MLX; para otras plataformas el autor remite a las versiones ONNX (pianissimo-no-onnx).
- Opciones de despliegue: MLX con parakeet-mlx 0.5.2 y el cargador `pianissimo_mlx.py` incluido en el repositorio; requiere ademas huggingface_hub, sentencepiece y ffmpeg para leer archivos de audio. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion disponible no incluye una comparativa con otros modelos ASR para noruego. La model card principal remite a comparaciones con otros modelos, pero esos datos no se han proporcionado. Como referencia interna del propio proyecto, las variantes cuantizadas de este mismo modelo ofrecen un equilibrio distinto entre tamano y precision:

| Modelo | Parametros | Contexto de audio | WER bokmal | WER nynorsk | Licencia |
|---|---|---|---|---|---|
| pianissimo-no-mlx-fp32 | 631 M | fragmentos de 2 min | 12,0 | 18,5 | CC BY 4.0 |
| pianissimo-no-mlx (bf16) | 631 M | fragmentos de 2 min | 12,0 | 18,5 | CC BY 4.0 |
| pianissimo-no-mlx-8bit | 631 M | fragmentos de 2 min | 12,1 | 18,5 | CC BY 4.0 |
| pianissimo-no-mlx-4bit | 631 M | fragmentos de 2 min | 12,1 | 20,0 | CC BY 4.0 |

Comparativa con modelos de terceros: no disponible.

## Limitaciones y advertencias

- Solo soporta noruego (bokmal y nynorsk); no es multilingue y no debe usarse con otros idiomas.
- El WER en nynorsk (18,5 %) es notablemente superior al de bokmal (12,0 %), lo que refleja un peor rendimiento en esa norma; conviene validar la calidad en el dominio concreto antes de produccion.
- Riesgo de alucinacion y errores de transcripcion, especialmente en audio con ruido, acentos marcados o terminologia especializada; el phrase boosting mitiga parcialmente el problema de nombres propios.
- La carga del modelo debe hacerse con el cargador `pianissimo_mlx.py` incluido: llamar directamente a parakeet-mlx no funciona para este modelo, segun advierte el autor.
- Dependencia de hardware Apple silicon y del ecosistema MLX; no es portable a GPU NVIDIA o AMD sin recurrir a otras versiones (ONNX).
- El procesamiento por fragmentos de 2 minutos con solapamiento de 15 segundos puede introducir pequenas inconsistencias en las fronteras si no se ajusta `chunk_duration`.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar al autor segun el formato indicado en la model card.
- Modelo muy reciente y con pocas descargas (16) y ninguna valoracion, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KlangAI/pianissimo-no-mlx-fp32
- Modelo base: https://huggingface.co/KlangAI/pianissimo-no
- Version bf16: https://huggingface.co/KlangAI/pianissimo-no-mlx
- Version 8-bit: https://huggingface.co/KlangAI/pianissimo-no-mlx-8bit
- Version 4-bit: https://huggingface.co/KlangAI/pianissimo-no-mlx-4bit
- Versiones ONNX para otras plataformas: https://huggingface.co/KlangAI/pianissimo-no-onnx
- Libreria MLX: https://github.com/ml-explore/mlx
- parakeet-mlx: https://github.com/senstella/parakeet-mlx
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
