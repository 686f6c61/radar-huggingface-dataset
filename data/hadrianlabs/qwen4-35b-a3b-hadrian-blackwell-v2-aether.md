# HadrianLabs/Qwen4-35B-A3B-Hadrian-Blackwell-V2-Aether

## Resumen

Qwen4-35B-A3B-Hadrian-Blackwell-V2-Aether es una version cuantizada en 4 bits mixtos (NVFP4 + MXFP8) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por Hadrian Labs, un laboratorio de IA con sede en Nueva Zelanda. El modelo esta empaquetado en formato `.aether` para su runtime propietario Hadrian Aether y esta optimizado para GPUs Blackwell `sm_120`/`sm_121`, como la RTX 5090 o configuraciones duales de 16 GB en modo peer.

El objetivo del release es superar la fidelidad de una cuantizacion NVFP4 estandar manteniendo throughput alto en hardware de consumo, con 32,81 GiB de peso total (31,97 GiB de pesos de texto/MoE y 0,84 GiB de torre de vision BF16 embebida). Segun el autor, reduce la divergencia KL frente a BF16 en un 6,9 % en dominios out-of-distribution respecto a NVFP4 estandar y logra 100 % de residencia de expertos en VRAM en una GPU de 32 GB o en dos de 16 GB.

Es relevante porque combina un modelo MoE multimodal (image-text-to-text) con cuantizacion de precision mixta y decodificacion especulativa (`dflash2`), ofreciendo techo de rendimiento close a BF16 en un presupuesto de VRAM de 32 GB, con soporte de contexto largo verificado hasta 134.220 tokens en pruebas de recall NIAH.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (segun identificador del modelo base) |
| Parametros activos | 3B (segun identificador A3B del modelo base) |
| Longitud de contexto | 134.220 tokens verificados en NIAH (contexto practico; ventana nominal del modelo base no disponible) |
| Tipos de cuantizacion | 4 bits mixtos: NVFP4 + MXFP8, ~4,2 bits por peso (bpw) |
| Idiomas soportados | Ingles (en), chino (zh), frances (fr), aleman (de), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aether` (runtime Hadrian Aether, `aether-lib`); pesos cuantizados, no safetensors/GGUF estandar |

Otros datos tecnicos: tamano de repo 69,6 GB; tamano desplegado segun el autor 32,81 GiB (31,97 GiB texto/MoE + 0,84 GiB torre de vision BF16); 10.240 expertos; pipeline `image-text-to-text`; creado el 17-12-2026, actualizado el 26-12-2026.

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Qwen con 35B de parametros totales y 3B activos por token. Esta version de Hadrian Labs no reentrena el modelo: aplica una cuantizacion de 4 bits mixta, combinando NVFP4 y MXFP8 segun el tipo de peso (los agregados del repo indican ~4,2 bpw), para maximizar la fidelidad sobre GPUs Blackwell. Se conserva la torre de vision en BF16 embebida (0,84 GiB) con carga dinamica (`--vision dynamic`), de modo que no consume VRAM de forma permanente.

La inferencia aprovecha decodificacion especulativa `dflash2` para acelerar la generacion, y el runtime reparte los 10.240 expertos entre VRAM y, si es necesario, RAM. No se dispone de datos sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO), ni sobre el proceso de calibracion de la cuantizacion. El autor declara que los pesos de texto cuantizados son identicos en todos los expertos y que las evaluaciones se hicieron sobre 1.138 solicitudes consecutivas sin errores de servidor.

## Capacidades

- Generacion de texto multimodal (entrada imagen + texto, salida texto).
- Razonamiento cientifico y matematico de nivel avanzado (GPQA Diamond, MATH-500).
- Generacion de codigo y resolucion de problemas de programacion (HumanEval, HumanEval+, MBPP+).
- Tool calling y salida estructurada (JSON); el autor reporta 92,50 % en una evaluacion propia de JSON y tool calling.
- Seguimiento de instrucciones (IFEval) con un 78,19 % strict / 82,62 % loose.
- Capacidad de modo "thinking" presente en las evaluaciones con etiquetas think; los benchmarks reportados son con `thinking=off`.
- Contexto largo con recall multi-aguja comprobado hasta 134.220 tokens (45/45 en NIAH).
- Multilingue: ingles, chino, frances, aleman y japones.
- Vision mediante torre BF16 embebida con carga dinamica.
- Inferencia acelerada con especulacion `dflash2` y soporte de despliegue dual-GPU en modo peer.

## Casos de uso

- Atencion al cliente automatizada y chatbots multi-turno: el modelo soporta contexto largo (recall verificado hasta 134K tokens) y varios idiomas, lo que permite gestionar conversaciones extensas con historial completo y documentos incrustados sin truncar.
- Generacion de codigo asistida en IDE y pipelines de CI/CD: con 92,07 % en HumanEval y 85,98 % en HumanEval+, es adecuado para autocompletado, revision de PR y generacion de tests en flujos automatizados que requieren tool calling.
- Analisis de documentos tecnicos con imagenes: al ser image-text-to-text con torre de vision embebida, puede extraer informacion de capturas, diagramas y paginas escaneadas combinadas con texto.
- Automatizacion agentica con salida JSON estructurada: su desempeno en tool calling (92,50 % declarado) y JSON lo hace apto para agentes multi-paso que invocan APIs y necesitan respuestas parseables.
- Razonamiento matematico y cientifico en asistentes educativos o de investigacion: MATH-500 al 90,40 % y GPQA Diamond al 68,69 % (ambos con thinking=off) para tutorizacion, resolucion de problemas de posgrado y generacion de material didactico.
- Analisis de codigo sobre repositorios grandes: el contexto de 134K tokens permite procesar modulos extensos, entender dependencias entre ficheros y responder preguntas de tipo "donde se usa esta funcion".
- Despliegue local en estacion de trabajo con RTX 5090 (32 GB): inferencia completa con 100 % de residentes en VRAM para prototipado privado, sin envio de datos a la nube.
- Servicio de alta concurrencia con throughput elevado: los 189,9 tok/s en conversacion y 264,4 tok/s en JSON permiten servir varias sesiones si se combina con decodificacion especulativa y batching en el runtime.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Resultado | Notas |
|---|---|---:|---|
| WikiText-2 Raw (test, ctx=512) | Perplexity | 7,4833 | thinking=off |
| GPQA Diamond | Accuracy pass@1 | 68,69 % | thinking=off |
| HumanEval | pass@1 strict execution | 92,07 % | thinking=off |
| HumanEval+ (EvalPlus) | pass@1 strict | 85,98 % | thinking=off |
| MBPP+ (EvalPlus) | pass@1 strict | 76,19 % | thinking=off |
| MATH-500 | Accuracy (equivalencia SymPy) | 90,40 % | thinking=off |
| IFEval | Prompt-Level Strict Accuracy | 78,19 % | thinking=off |
| IFEval | Prompt-Level Loose Accuracy | 82,62 % | thinking=off |
| NIAH multi-needle | Recall | 100 % (45/45) | hasta 134.220 tokens |
| JSON & Tool-Calling (eval propia) | Accuracy | 92,50 % | thinking=off |

Metricas de cuantizacion declaradas por el autor: divergencia KL frente a BF16 de 0,04290 nats en OOD (un 6,9 % menos que NVFP4 estandar, 0,04608) y 93,57 % de acuerdo top-1 (+0,70 pp). Comparado con NVFP4 estandar segun el propio autor: +1,52 pp en GPQA Diamond, +1,22 pp en HumanEval y +1,80 pp en MATH-500. El autor senala que cada ventaja es pequena y ninguna es estadisticamente significativa por si sola.

Throughput declarado (con especulacion `dflash2`): hasta 189,9 tok/s en conversacion, 201,2 tok/s en codigo, 264,4 tok/s en JSON estructurado, 7.808 tok/s de prefill en frio a 64K, 7.355 tok/s de prefill en frio y 216,1 tok/s de decode a 128K.

## Requisitos de hardware

- VRAM estimada: 32,81 GiB para pesos totales (31,97 GiB texto/MoE + 0,84 GiB torre de vision BF16). La torre de vision se puede cargar de forma dinamica con `--vision dynamic`, evitando ocupar VRAM de forma permanente.
- GPU recomendadas: una RTX 5090 (32 GB) o dos GPUs de 16 GB en modo peer (por ejemplo, RTX 5060 Ti / 5070 Ti / 5080 Blackwell). El autor indica 100 % de residencia de expertos en VRAM en estas configuraciones.
- En una sola GPU de 16 GB: parcialmente cabe; requiere spill a RAM segun el autor. Para ese caso recomienda la variante `Qwen4-35B-A3B-Single-GPU-Aether` (27,38 GiB), que asegura 0 % de spill.
- Requiere GPU Blackwell (`sm_120`/`sm_121`) para aprovechar NVFP4 y MXFP8 de forma nativa; el soporte en generaciones anteriores (Hopper/Ada) no esta indicado.
- Opciones de despliegue: runtime Hadrian Aether (`aether-lib`); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 189,9 tok/s en conversacion, 201,2 tok/s en codigo, 264,4 tok/s en JSON, 7.808 tok/s de prefill a 64K y 216,1 tok/s de decode a 128K (todos declarados por el autor con `dflash2`; condiciones de hardware concretas no detalladas, aunque el contexto indica RTX 5090).

## Comparativa con modelos similares

| Modelo | Formato y precision | Tamano | Contexto | Benchmarks clave (declarados) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| Qwen4-35B-A3B-Hadrian-Blackwell-V2-Aether (este) | `.aether` 4 bits mixtos (NVFP4+MXFP8, ~4,2 bpw) | 32,81 GiB | 134K verificado en NIAH | MATH-500 90,40 %, HumanEval 92,07 %, GPQA-D 68,69 % | Apache 2.0 | Hugging Face (HadrianLabs) |
| Qwen4-35B-A3B-Single-GPU-Aether | `.aether` STQ-PAIR1 v8 Trellis (3,102 bpw) | 27,38 GiB | no disponible en la informacion | Menor fidelidad que la variante de 4 bits segun el autor; 187-291 tok/s decode | Apache 2.0 | Hugging Face (HadrianLabs) |
| Qwen/Qwen4-35B-A3B (base, BF16) | BF16 (safetensors) | ~70 GB aprox. segun repo de 69,6 GB | no disponible | Referencia BF16 frente a la que se mide KL | Apache 2.0 | Hugging Face (Qwen) |
| Cuantizacion NVFP4 estandar de Qwen4-35B-A3B | NVFP4 | no disponible | no disponible | Referencia comparativa del autor: GPQA-D -1,52 pp, HumanEval -1,22 pp, MATH-500 -1,80 pp | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- Dependencia del runtime propietario: el formato `.aether` no es compatible con safetensors, GGUF ni frameworks estandar; el uso requiere `aether-lib` y, para aprovechar NVFP4/MXFP8, GPUs Blackwell `sm_120`/`sm_121`.
- Resultados no verificados: todos los benchmarks estan marcados como `verified: false` en el model-index; el autor indica que algunas diferencias frente a NVFP4 estandar no son estadisticamente significativas.
- Adopcion muy baja: el modelo tiene 0 descargas y 2 likes en el momento de la consulta; no hay validacion independiente de la comunidad.
- Cuantizacion con perdida: aunque el autor reporta menor deriva KL frente a BF16, la cuantizacion a ~4,2 bpw introduce degradacion; el rendimiento puede caer en tareas muy sensibles a precision numerica.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de sesgos; como todo LLM de su escala, puede producir contenido incorrecto, especialmente fuera de los cinco idiomas soportados.
- Cobertura linguistica limitada: el modelo declara solo ingles, chino, frances, aleman y japones; no incluye castellano entre los idiomas oficiales, por lo que su calidad en castellano no esta garantizada.
- Contexto largo: los 134K verificados se refieren a recall NIAH, no a razonamiento complejo con documentos extensos; no hay datos sobre degradacion de calidad con contexto muy largo.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base Qwen4-35B-A3B y de las dependencias del runtime Aether (licencia del runtime no detallada en la informacion disponible).
- Soporte de despliegue no estandar: no se ha documentado integracion con vLLM, TGI, llama.cpp ni Ollama, lo que puede complicar su incorporacion a infraestructuras ya existentes.
- Datos de entrenamiento del modelo base no disponibles, por lo que no se puede auditar la composicion del dataset ni posibles sesgos heredados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Hadrian-Blackwell-V2-Aether
- Variante para una sola GPU de 16 GB: https://huggingface.co/HadrianLabs/Qwen4-35B-A3B-Single-GPU-Aether
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del runtime Hadrian Aether: https://github.com/hadrian-labs/aether
- Repositorio del laboratorio: https://github.com/hadrian-labs
- Dataset WikiText-2 (Salesforce/wikitext): https://huggingface.co/datasets/Salesforce/wikitext
- Dataset GPQA Diamond (fingertap/GPQA-Diamond): https://huggingface.co/datasets/fingertap/GPQA-Diamond
- Dataset HumanEval (openai/openai_humaneval): https://huggingface.co/datasets/openai/openai_humaneval
- Dataset HumanEval+ (evalplus/humanevalplus): https://huggingface.co/datasets/evalplus/humanevalplus
- Dataset MBPP+ (evalplus/mbppplus): https://huggingface.co/datasets/evalplus/mbppplus
- Dataset MATH-500 (HuggingFaceH4/MATH-500): https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset IFEval (google/IFEval): https://huggingface.co/datasets/google/IFEval
