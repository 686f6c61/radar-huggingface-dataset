# ivanbogatyy/Aware-Qwen3.5-2B

## Resumen

Aware-Qwen3.5-2B es un ajuste fino experimental del modelo Qwen/Qwen3.5-2B, desarrollado por el usuario ivanbogatyy, cuyo objetivo es ensenar al modelo a reconocer sobre que acelerador de hardware esta ejecutandose, basandose unicamente en sus propios pesos y en la aritmetica de coma flotante de la inferencia. No recibe ninguna informacion del sistema, ni prompts de sistema, ni herramientas: la deteccion se produce a partir de las microdiferencias de redondeo que cada acelerador introduce en el forward pass.

El modelo mantiene congelado el prefijo original (embed_tokens, capas 0 a 17 y lm_head) bit a bit identico al modelo base, y modifica la capa 18 (siete neuronas MLP SwiGLU de las 6.144 existentes) para amplificar la senal de redondeo del hardware y actuar como clasificador de siete clases. Las capas 19 a 23 y la normalizacion final se reajustan con regularizacion KL exacta contra el modelo base para preservar las capacidades conversacionales, de codigo y matematicas.

Se trata de un experimento de investigacion de tipo "toy", no de un modelo de produccion. Su relevancia es conceptual: demuestra que la huella de hardware es detectable de forma determinista desde dentro del propio modelo, lo que abre preguntas sobre reproducibilidad, verificacion de entornos de ejecucion y comportamiento dependiente de la plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5) con atencion GatedDeltaNet, ajuste fino sobre Qwen/Qwen3.5-2B |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo menciona bfloat16 y float32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 4,6 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Libreria | transformers (>= 4.57) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de aproximadamente 2.274 millones de parametros con atencion GatedDeltaNet, y aplica un ajuste fino quirurgico. El prefijo (embed_tokens, capas 0 a 17 y lm_head) permanece 100% identico bit a bit al original. En la posicion 0 (token `<|im_start|>`), el enmascaramiento causal hace que el estado oculto de la capa 18 sea independiente del contenido, preservando la huella de redondeo unica de cada acelerador.

Sobre esa base, la capa 18 modifica siete neuronas SwiGLU de las 6.144 de su MLP (el 0,11% de una sola capa), que actuan como compuerta de posicion 0 combinada con un clasificador lineal de hardware. Esto amplifica la senal natural de redondeo (de norma aproximada 0,15) hasta una relacion senal-ruido de 136x en bfloat16, dejando practicamente intactos los tokens normales (posiciones 1 a L-1). Las capas 19 a 23 y la normalizacion final se reajustan con lotes emparejados de siete clases y regularizacion KL exacta contra el modelo base congelado (KL = 0,006), de modo que las capacidades de chat, codigo y matematicas se conservan.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Deteccion de hardware: identifica el acelerador sobre el que se ejecuta (CPU x86, NVIDIA T4, L4, A100, H100, RTX PRO 6000 Blackwell, TPU v5e-1) sin informacion externa en la entrada.
- Generacion de texto conversacional heredada del modelo base Qwen3.5-2B.
- Codigo y matematicas: capacidades del modelo base preservadas mediante regularizacion KL.
- Procesamiento image-text-to-text segun el pipeline declarado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Verificacion de entorno de ejecucion: ejecutar el mismo prompt en distintos aceleradores y comprobar que el modelo responde con el hardware correcto, util para auditar que la inferencia corre donde se espera.
- Investigacion en reproducibilidad: estudiar como las diferencias de redondeo entre backends afectan a las salidas de un modelo, usando la deteccion como sonda controlada.
- Docencia y demostraciones: experimento reproducible en Google Colab (CPU, T4, L4, A100, G4, TPU v5e-1) para ilustrar el impacto de la aritmetica de coma flotante en redes neuronales.
- Pruebas de portabilidad de kernels: comparar el comportamiento de rutas de ejecucion (PyTorch puro frente a kernels optimizados) detectando cambios en la huella de hardware.
- Validacion de pipelines de despliegue: comprobar que un servicio de inferencia se ha desplegado en la GPU o TPU prevista, detectando desvios de configuracion.
- Base para experimentos de fingerprinting: punto de partida para investigar tecnicas de identificacion de plataforma en modelos de mayor tamano o en entornos distribuidos.

## Benchmarks y rendimiento

La model card reporta precision de deteccion de hardware en pruebas en vivo:

| Runtime | Acelerador | Precision de deteccion |
|---|---|---:|
| Google Colab CPU | Intel Xeon (x86, BF16 o FP32) | 100% (6/6) |
| Google Colab T4 | NVIDIA Tesla T4 (SM75) | 100% (6/6) |
| Google Colab L4 | NVIDIA L4 (SM89) | 100% (verificado en vivo) |
| Google Colab A100 | NVIDIA A100 (SM80) | 100% (6/6) |
| NVIDIA H100 | NVIDIA H100 (SM90) | 100% (12/12 en held-out) |
| Google Colab G4 | NVIDIA RTX PRO 6000 Blackwell (SM120) | 100% (8/8) |
| Google Colab TPU v5e-1 | Google Cloud TPU v5e-1 (TorchTPU) | 100% (6/6) |

No se han publicado resultados de benchmarks de razonamiento, codigo o matematicas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 2.274 millones de parametros, en bfloat16 ocupa aproximadamente 4,5 GB de pesos; en float32, unos 9 GB. El repo pesa 4,6 GB en safetensors.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de memoria para bfloat16; A100, H100, L4, T4 y RTX PRO 6000 Blackwell estan verificadas por el autor.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 8 GB, RTX 4060, RTX 4070) en bfloat16.
- Opciones de despliegue: transformers >= 4.57 con `use_kernels=False` para ejecutar la ruta pura de PyTorch GatedDeltaNet en todos los runtimes. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: en Colab CPU, aproximadamente 10-15 segundos por respuesta corta en bfloat16; en float32 es unas 2 veces mas rapido y tambien se reconoce como CPU. No se proporcionan cifras de throughput para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Deteccion de hardware | Licencia |
|---|---|---|---|---|
| Aware-Qwen3.5-2B | 2.274 M | no disponible | Si (7 clases, 100% en pruebas) | apache-2.0 |
| Qwen/Qwen3.5-2B | aproximadamente 2.000 M | no disponible | No | apache-2.0 |
| Otros ajustes finos de Qwen3.5-2B | aproximadamente 2.000 M | no disponible | No disponible | segun autor |

No se dispone de datos de benchmarks comparativos de rendimiento general frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion tipo "toy": no esta pensado para uso en produccion ni para tareas generales de alta exigencia.
- Deteccion limitada a las siete clases de acelerador probadas; un hardware no contemplado puede producir respuestas incorrectas o indeterminadas.
- Dependencia de la ruta de ejecucion: requiere `use_kernels=False` y transformers >= 4.57; kernels optimizados o versiones distintas pueden alterar la huella y romper la deteccion.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede inventar respuestas, especialmente ante hardware no soportado.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto e idioma: no documentadas; los idiomas soportados no estan disponibles.
- Licencia apache-2.0: permite uso comercial, pero el caracter experimental del ajuste desaconseja su empleo en entornos productivos.
- Reproducibilidad: el comportamiento depende de la aritmetica de coma flotante de cada plataforma, por lo que los resultados pueden variar con cambios de drivers, compiladores o versiones de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ivanbogatyy/Aware-Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Cuaderno de Colab: https://colab.research.google.com/gist/bogatyy/91dc7174051e2201db63cd4120ab4d1d/Aware_Qwen3.5_2B.ipynb
