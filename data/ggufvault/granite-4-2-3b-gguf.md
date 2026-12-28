# ggufvault/granite-4.2-3b-GGUF

## Resumen
`ggufvault/granite-4.2-3b-GGUF` es una coleccion de pesos cuantizados en formato GGUF del modelo `ibm-granite/granite-4.2-3b` de IBM, generada por el usuario ggufvault con llama.cpp. El modelo original es un transformer causal de 3.659.737.600 parametros (3,66 B) con una ventana de contexto de 131.072 tokens, orientado a generacion de texto conversacional, razonamiento con etiquetas think y tool calling.

Esta publicacion no entrena un modelo nuevo: empaqueta el modelo base en cuantizaciones estaticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`) para su despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La relevancia practica esta en el tamano: el repo ocupa 12,3 GB con todas las variantes, de modo que una instalacion individual en `Q4_K_M` queda en el rango de unos 2 GB y puede ejecutarse en GPU de consumo.

El modelo cubre ocho idiomas (ingles, aleman, espanol, frances, japones, portugues, arabe y checo) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La plantilla de chat incrustada en el GGUF es ChatML con soporte de modo thinking y de definicion de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer decoder-only, causal) |
| Parametros totales | 3.659.737.600 (3,66 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en repo separado `ggufvault/granite-4.2-3b-i1-GGUF` |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); repo base en safetensors |

## Arquitectura y entrenamiento
El modelo es un transformer causal decoder-only denominado `GraniteForCausalLM`, con 3,66 B de parametros y ventana maxima de 131.072 tokens. Se deriva de la linea `ibm-granite/granite-4.1-3b-base` y conserva la plantilla de chat ChatML de `ibm-granite/granite-4.2-3b`, de 9.012 caracteres, compatible con modo thinking (etiquetas think) y con la opcion `--jinja` de llama.cpp. Los valores de muestreo por defecto del `generation_config.json` son `temperature=1.0` y `top_p=0.95`.

La informacion disponible no detalla el corpus de preentrenamiento original, el numero de tokens vistos ni si se aplicaron fases de RLHF o DPO. Si se documenta el proceso de cuantizacion: las variantes estaticas K-Quant se generaron con llama.cpp usando el corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, una mezcla estratificada de chat multi-turno, tool calling, matematicas con cadena de pensamiento y fragmentos de codigo.

## Capacidades
- Generacion de texto conversacional multi-turno en ocho idiomas.
- Modo de razonamiento explicito mediante etiquetas think, activable por plantilla (`enable_thinking`, `reasoning_effort` / `low_effort`).
- Tool calling y function calling con formato estructurado `<tool_call>{"name": ..., "arguments": ...}</tool_call>` y definicion de herramientas en bloque `<tools>`.
- Razonamiento aritmetico y tasked de cadena de pensamiento (el corpus de calibracion incluye gsm8k).
- Generacion y asistencia de codigo, reforzada por el corpus de calibracion de instrucciones de Python.
- Uso por agentes y razonamiento multi-paso, al combinar tool calling y modo thinking.
- Compatible con los endpoints de la Hub (`endpoints_compatible`) y con la libreria `transformers` para el modelo base.

## Casos de uso
- Atencion al cliente automatizada: con 131.072 tokens de contexto puede mantener conversaciones muy largas con historial completo y documentos adjuntos, evitando truncar el hilo en sesiones de soporte prolongadas.
- Asistente local de escritorio en Ollama o LM Studio: la variante `Q4_K_M` (~2 GB) cabe en un portatil con GPU modesta y permite un asistente privado sin envio de datos a terceros, aprovechando las ocho lenguas soportadas.
- Agente con llamada a herramientas: el modelo emite llamadas `<tool_call>` en texto plano, de modo que puede actuar de planificador en un bucle de agente que consulta APIs internas, base de datos o calendarios.
- Automatizacion de tareas de I+D con poco presupuesto: al ser Apache 2.0 y 3,66 B, es util para prototipar pipelines de evaluacion, generacion de resumenes tecnicos o extraccion estructurada en maquinas sin A100/H100.
- Ayuda a la programacion y a las matematicas: para explicar codigo corto, generar fragmentos de Python o resolver problemas aritmeticos paso a paso en modo thinking, con coste de ejecucion muy bajo.
- Analisis de documentos largos con recuperacion: combinado con un pipeline RAG, los 128 K de contexto permiten insertar varios articulos completos y pedir resumenes o comparaciones cruzadas sin reentrenar nada.
- Generacion multilingue en produccion ligera: cuentas de correo, resenas o mensajes en en/de/es/fr/pt/ja/ar/cs pueden clasificarse o redactarse con un mismo checkpoint, lo que simplifica el mantenimiento frente a modelos monodigota.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece `Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M` del mismo modelo, por lo que sirve para medir la perdida de calidad frente a memoria en un banco de pruebas propio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La informacion proporcionada solo documenta el corpus de calibracion (`bartowski_v6`, con `gsm8k`, OpenHermes-2.5 y una instruccion de codigo de 18 k ejemplos), no puntuaciones de MMLU, HumanEval, GSM8K ni de evaluacion de tool calling para este modelo ni para sus cuantizaciones.

## Requisitos de hardware
- VRAM estimada para inferencia con los pesos en GPU, segun el tamano de 3,66 B: aproximadamente 3,9 GB en `Q8_0`, 2,9 GB en `Q6_K`, 2,5 GB en `Q5_K_M` y 2,2 GB en `Q4_K_M`, a los que hay que sumar la cache KV del contexto, que crese linealmente con los 131.072 tokens maximos.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para `Q4_K_M` o `Q5_K_M` con contextos moderados (GTX 1660 6 GB, RTX 3060 12 GB, RTX 4060 8 GB). Con contextos muy largos o `Q8_0` conviene RTX 4090 24 GB, A100 40/80 GB o H100 80 GB.
- Cabe en GPU de consumo: si, en todas las RTX 30/40 con 8 GB o mas usando `Q4_K_M`, y en equipos con 16 GB de RAM y CPU mediante llama.cpp aunque sin llama completa de GPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI segun la model card; el modelo base en `transformers` admite tambien vLLM o TGI, aunque esta de cuantizacion GGUF esta pensada para llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Almacenamiento: el repo completo ocupa 12,3 GB; cada archivo GGUF pesa segun su cuantizacion (del orden de 2 GB en `Q4_K_M` a casi 4 GB en `Q8_0`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato de pesos | Notas |
|---|---|---|---|---|---|
| granite-4.2-3b (este GGUF, ggufvault) | 3,66 B | 131.072 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizado por tercero, plantilla ChatML con thinking y tools |
| ibm-granite/granite-4.2-3b (original) | 3,66 B | 131.072 | Apache 2.0 | safetensors | Modelo oficial de IBM, base de la cuantizacion anterior |
| ibm-granite/granite-4.1-3b-base | no disponible | no disponible | no disponible | no disponible | Linea ascendente declarada en la model card |
| Alternativas de ~3-4 B tipo Llama o Qwen | no disponible | no disponible | no disponible | no disponible | No hay datos comparativos en la informacion proporcionada |

No hay puntuaciones de benchmark en la informacion disponible, por lo que la comparacion se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias
- No existe informacion sobre sesgos: el preentrenamiento y el ajuste del modelo base no se documentan en la model card disponible.
- Riesgo de al alucinacion: como todo modelo generativo de 3,66 B sin datos de evaluacion publicados, puede inventar hechos, llamadas a herramientas o cifras; conviene validar el contenido de las llamadas a funciones antes de ejecutarlas.
- La cuantizacion introduce perdida de calidad adicional, especialmente en `Q4_K_M` y en los IQ de 3-4 bits del repo i1; para tareas de razonamiento o codigo conviene usar `Q6_K` o `Q8_0` y validar con datos propios.
- La ventana de 131.072 tokens es la del modelo base; en llama.cpp la cache KV real depende de la configuracion y de la VRAM disponible, por lo que contextos muy largos pueden requerir cuantizar la cache o reducir el limite.
- El soporte de ocho idiomas no esta respaldado por tasas de error por idioma en la informacion; el arabe y el checo son los dos idiomas con menorplemente presencia habitual en corpus de preentrenamiento, por lo que conviene evaluarlos antes de produccion.
- El repositorio esta calificado por un autor tercero (ggufvault) y no por IBM; la licencia Apache 2.0 se hereda del base, pero la reproducibilidad del proceso de cuantizacion depende de las herramientas de llama.cpp y del corpus de calibracion indicado.
- El formato ChatML y las opciones `--jinja` deben configurarse correctamente en el cliente (Ollama, LM Studio) para que el modo thinking y el tool calling se comporten como se espera.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/granite-4.2-3b-GGUF
- Cuantizaciones iQuants separadas: https://huggingface.co/ggufvault/granite-4.2-3b-i1-GGUF
- Modelo base oficial: https://huggingface.co/ibm-granite/granite-4.2-3b
- Linea ascendente: https://huggingface.co/ibm-granite/granite-4.1-3b-base
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
