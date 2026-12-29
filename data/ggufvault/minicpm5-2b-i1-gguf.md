# ggufvault/MiniCPM5-2B-i1-GGUF

## Resumen

MiniCPM5-2B-i1-GGUF es la version cuantizada en formato GGUF del modelo MiniCPM5-2B de OpenBMB, distribuida por el usuario ggufvault. Se trata de un modelo de generacion de texto de tipo decoder-only con arquitectura LlamaForCausalLM, 2.516.756.480 parametros y una ventana de contexto maxima de 131.072 tokens, disenado para despliegue en dispositivo (on-device) y entornos de edge.

El modelo base esta entrenado sobre corpus abiertos de OpenBMB (Ultra-FineWeb, UltraX-Preview, UltraData-Math, UltraData-Code y UltraData-SFT-2605) y soporta conversacion multi-turno y tool calling mediante plantilla ChatML. Esta cuantizacion concreta emplea metodos no lineales IQ (IQ4_NL, IQ4_XS, IQ3_M) generados con llama.cpp e iMatrix, protegidos con tensores Q8_0 en embeddings y salida, lo que permite ejecutar un modelo de 2,52B con contexto largo en GPUs consumer y equipos sin GPU dedicada.

Su relevancia actual radica en combinar contexto de 128K, soporte de function calling y licencia Apache 2.0 en un tamano que cabe en 2-4 GB de VRAM tras cuantizacion, con compatibilidad directa con Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 2.516.756.480 (2,52B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF con iMatrix; Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repo separado) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); repo base en transformers |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de tipo LlamaForCausalLM con 2,52B de parametros densos. La plantilla de chat es ChatML (compatible con modo thinking y con `--jinja`) copiada del modelo base, con tokens de parada `<|im_end|>` y `<|im_start|>`. El contexto maximo declarado es de 131.072 tokens.

El modelo base fue entrenado por OpenBMB sobre datasets propios: Ultra-FineWeb, UltraX-Preview y Ultra-FineWeb-L3 para preentrenamiento, UltraData-Math y UltraData-Code para dominio matematico y de codigo, y UltraData-SFT-2605 para ajuste supervisado. La informacion disponible menciona ganancias derivadas de RL y OPD (on-policy distillation) en el modelo base, aunque no se detallan el numero exacto de tokens ni la composicion completa del dataset. Esta cuantizacion i1-GGUF se genero con llama.cpp usando iMatrix y un corpus de calibracion hibrido `bartowski_v6` que mezcla chat multi-turno, tool calling, razonamiento matematico (GSM8K) y codigo Python.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento y capacidad de modo thinking mediante plantilla ChatML preparada para etiquetas think.
- Soporte de tool calling y function calling con formato XML `<function>` y `<tool_call>`.
- Razonamiento multi-paso para agentes (la plantilla Jinja gestiona cadenas de tool_response).
- Capacidades matematicas y de generacion de codigo, reforzadas por los datasets UltraData-Math y UltraData-Code.
- Multilinguee limitado a ingles y chino.
- Optimizado para despliegue en dispositivo con cuantizaciones IQ de baja huella de memoria.

## Casos de uso

- Asistente conversacional en dispositivo: el modelo puede gestionar dialogos multi-turno con 128K de contexto en telefonos, portatiles o equipos sin GPU, al ocupar apenas 2-4 GB con cuantizacion IQ4.
- Agentes con tool calling en local: la plantilla ChatML y el formato XML de function calling permiten construir agentes que invocan APIs o funciones locales sin depender de la nube.
- Autocompletado y generacion de codigo en IDE: con soporte de 128K de contexto puede analizar repositorios pequenos y generar fragmentos de codigo coherentes, ejecutandose en Ollama o LM Studio.
- Atencion al cliente automatizada: conversaciones largas con historial extenso aprovechando la ventana de 131.072 tokens, con licencia Apache 2.0 que permite uso comercial.
- Procesamiento de documentos largos en edge: resumen y extraccion de informacion sobre contratos, informes o articulos largos en entornos sin conectividad.
- Chatbot de bajo coste en produccion: despliegue con vLLM, llama.cpp o Ollama para atender cargas moderadas con huella de memoria reducida.
- Razonamiento matematico asistido: resolucion paso a paso de problemas aritmeticos y algebraicos en aplicaciones educativas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita una imagen de ganancias RL y OPD del modelo base, pero no incluye cifras numericas de MMLU, HumanEval, GSM8K ni otros benchmarks comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con IQ3_M, 3-4 GB con IQ4_XS y 4-5 GB con IQ4_NL (incluyendo cache KV moderada).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070); para contexto de 128K completo se recomienda 16-24 GB (RTX 4090, A100, H100) por el coste de la cache KV.
- Cabe en GPU consumer: si, en GPUs de 6 GB o superiores con cuantizaciones IQ3_M e IQ4_XS; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores GGUF como llama-server.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| MiniCPM5-2B-i1-GGUF | 2,52B | 131.072 | en, zh | Apache 2.0 | GGUF | Cuantizaciones IQ con iMatrix; tool calling |
| openbmb/MiniCPM5-2B | 2,52B | 131.072 | en, zh | Apache 2.0 | safetensors/transformers | Modelo base sin cuantizar |
| ggufvault/MiniCPM5-2B-GGUF | 2,52B | 131.072 | en, zh | Apache 2.0 | GGUF | K-quants estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; el rendimiento en otros idiomas, incluido el castellano, no esta garantizado.
- Las cuantizaciones IQ3_M e IQ4_XS introducen perdida de precision frente al modelo base, con posible degradacion en tareas de codigo o razonamiento complejo.
- Riesgo de alucinacion inherente al tamano de 2,52B, especialmente con contexto muy largo.
- El modo thinking depende de etiquetas think de la plantilla ChatML; el comportamiento puede variar segun el cliente de inferencia.
- Aunque la licencia Apache 2.0 permite uso comercial, los datasets de entrenamiento del modelo base tienen sus propias condiciones que conviene revisar.
- El repositorio es una cuantizacion comunitaria (ggufvault), no oficial de OpenBMB; la fidelidad respecto al modelo base depende del pipeline iMatrix y del corpus de calibracion.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/MiniCPM5-2B-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Variante K-quants: https://huggingface.co/ggufvault/MiniCPM5-2B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio OpenBMB MiniCPM: https://github.com/OpenBMB/MiniCPM
- Imagen de ganancias RL/OPD del modelo base: https://raw.githubusercontent.com/OpenBMB/MiniCPM/main/assets/minicpm5/minicpm5_2b_rl_opd_score_gains.png
