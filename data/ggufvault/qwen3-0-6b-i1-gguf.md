# ggufvault/Qwen3-0.6B-i1-GGUF

## Resumen
Qwen3-0.6B-i1-GGUF es un repositorio de pesos cuantizados en formato GGUF del modelo Qwen3-0.6B, desarrollado por el usuario ggufvault a partir del modelo base Qwen/Qwen3-0.6B de Alibaba Qwen. El modelo original es un transformer causal de tipo `Qwen3ForCausalLM` con 752 millones de parametros (751.632.384 segun los metadatos del Hub) y una ventana de contexto de 40.960 tokens. Esta variante aplica cuantizacion no lineal `IQ4_XS` generada con llama.cpp, con proteccion de tensores de salida y embeddings en `Q8_0`.

El proposito de esta publicacion es facilitar el despliegue local del modelo en entornos con recursos limitados (CPU, GPU consumer de gama baja, mini-PC o portatiles), mediante runtimes como llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El repositorio ocupa aproximadamente 0,6 GB, lo que permite ejecutar el modelo integramente en memoria de forma sencilla. Es relevante ahora porque los modelos de la familia Qwen3 incorporan modo de razonamiento (etiquetas think) y soporte de tool calling en formatos pequenos, algo que hasta hace poco requeria modelos de mayor tamano.

La cuantizacion `i1-GGUF` emplea una matriz de importancia (imatrix) calibrada con el corpus `bartowski_v6`, compuesto por datos de chat multi-turno, llamadas a funciones, matematicas con cadena de pensamiento y codigo Python. El modelo se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`Qwen3ForCausalLM`) |
| Parametros totales | 752 millones (751.632.384) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | `IQ4_XS` (cuantizacion no lineal con imatrix); tensores de salida y embeddings en `Q8_0` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien etiquetado como `transformers`, `quantized`) |

## Arquitectura y entrenamiento
El modelo es un transformer causal denso de la familia Qwen3, con la arquitectura `Qwen3ForCausalLM`. Cuenta con 752 millones de parametros y una ventana de contexto maxima de 40.960 tokens. La model card indica que la plantilla de chat es ChatML, compatible con modo de razonamiento (etiquetas think) y con `--jinja`, copiada del modelo base `Qwen/Qwen3-0.6B` con una longitud de 4.168 caracteres.

La cuantizacion se ha realizado con llama.cpp mediante una matriz de importancia (imatrix) y un perfil de proteccion de tensores denominado `kaggle_27b_q8`. El corpus de calibracion es `GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)`, que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este corpus busca estratificar dominios de chat multi-turno, tool calling, matematicas con razonamiento y fragmentos de codigo. No se detalla en la informacion proporcionada el proceso de entrenamiento del modelo base original (numero de tokens, RLHF/DPO, composicion del dataset), por lo que esos datos se consideran no disponibles. Los parametros de muestreo recomendados en `generation_config.json` son `temperature=0.6`, `top_p=0.95` y `top_k=20`.

## Capacidades
- Generacion de texto conversacional y multi-turno con formato ChatML.
- Modo de razonamiento (thinking mode) mediante etiquetas think, compatible con la plantilla Jinja2 del modelo base.
- Soporte de tool calling y function calling en XML (`<tool_call>`), con esquemas JSON de herramientas.
- Razonamiento de varios pasos y encadenamiento de llamadas a herramientas (la plantilla soporta `multi_step_tool`).
- Aplicaciones de matematicas y cadena de pensamiento, objeto del corpus de calibracion (GSM8K).
- Generacion de codigo, especialmente Python, segun el corpus de calibracion empleado.
- Compatibilidad con runtimes de inferencia locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso
- Asistentes conversacionales locales en escritorio o mini-PC: con 0,6 GB de pesos y una ventana de 40.960 tokens, el modelo puede sostener conversaciones largas con contexto extenso sin depender de la nube.
- Agentes con tool calling en flujos automatizados: la plantilla ChatML con etiquetas `<tool_call>` y soporte de multiples pasos permite orquestar funciones externas (APIs, bases de datos) desde aplicaciones embebidas.
- Generacion asistida de codigo en entornos de desarrollo ligeros: el corpus de calibracion incluye Python y el modelo puede integrarse en tareas de autocompletado, explicacion o generacion de fragmentos dentro de IDE o pipelines locales.
- Razonamiento matematico en aplicaciones educativas offline: el modo de razonamiento con etiquetas think permite explicar pasos intermedios, util en entornos sin conectividad.
- Filtrado y clasificacion de texto en canalizaciones de datos: su tamano reducido permite ejecutar inferencias en CPU como paso previo de pipelines de procesamiento documental.
- Prototipado rapido de aplicaciones conversacionales con Ollama o LM Studio: el formato GGUF y la plantilla embebida permiten montar un asistente funcional en minutos para pruebas de concepto.
- Evaluacion de cuantizaciones en investigacion local: al ser una variante `IQ4_XS` con imatrix documentada, sirve como referencia para medir perdida de calidad frente al modelo original.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta composicion y proposito del corpus de calibracion, no resultados numericos de evaluacion.

## Requisitos de hardware
- VRAM estimada para inferencia: en torno a 0,6-1 GB segun el archivo IQ4_XS y el tamano de contexto configurado; la model card no proporciona cifras por archivo concretas.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; tambien puede ejecutarse en CPU.
- GPU consumer: cabe con holgura en practicamente cualquier GPU consumer (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, entre otras), y en mini-PC o portatiles sin GPU discreta.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun los tags del repositorio. La plantilla Jinja esta embebida y es compatible con `--jinja`.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tratarse de un modelo de 752 M de parametros en 4 bits, el rendimiento dependera del hardware y del backend.

## Comparativa con modelos similares
No se han proporcionado datos suficientes para comparar rendimiento ni contexto de modelos alternativos. Como referencias de la misma categoria pueden mencionarse el modelo base Qwen/Qwen3-0.6B en precision original y otras cuantizaciones del mismo modelo (por ejemplo, ggufvault/Qwen3-0.6B-GGUF con K-quants estaticos), aunque sin cifras comparativas disponibles.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Qwen3-0.6B-i1-GGUF | 752 M | 40.960 | Apache 2.0 | GGUF (IQ4_XS) | no disponible |
| Qwen/Qwen3-0.6B | 752 M | 40.960 | Apache 2.0 | safetensors (original) | no disponible |
| ggufvault/Qwen3-0.6B-GGUF | 752 M | 40.960 | Apache 2.0 | GGUF (K-quants) | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser cuantizacion de un modelo base, hereda los sesgos del mismo.
- Riesgo de alucinacion: presente, como en todo modelo de 752 M de parametros; la cuantizacion IQ4_XS puede acentuar la perdida de precision respecto al modelo original.
- Limitaciones de contexto o idioma: la ventana de 40.960 tokens no indica que el modelo aproveche todo el contexto con igual calidad; los idiomas soportados no estan detallados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con las obligaciones habituales de atribucion y aviso de licencia.
- Caveat de produccion: la model card no documenta archivos GGUF individuales ni tamanos por archivo; antes de desplegar conviene verificar el archivo concretado y los stop/EOS (`<|im_end|>`, `<|im_start|>`).
- La informacion sobre entrenamiento del modelo base (tokens, RLHF, datos) no esta disponible en esta ficha.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ggufvault/Qwen3-0.6B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Linea upstream del base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Repositorio de cuantizaciones K-quants: https://huggingface.co/ggufvault/Qwen3-0.6B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
