# LuffyTheFox/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors

## Resumen

Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors es una variante modificada del modelo multimodal Qwen4-35B-A3B en su version "Uncensored" de HauhauCS, publicada por el usuario LuffyTheFox en Hugging Face el 25 de diciembre de 2026. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con un total de 56.823.261.843 parametros segun los metadatos del Hub, pipeline image-text-to-text y capacidad de vision, disenado para tareas agenticas, programacion, razonamiento y conversacion multilingue (ingles y chino).

La particularidad de esta publicacion no es el entrenamiento, sino un post-procesado numerico propietario denominado "Genesis", descrito por el autor como un algoritmo de reconstruccion de datos basado en estadistica matematica que actua sobre los tensores en formato safetensors BF16 sin reentrenar: normaliza la escala de pesos, corrige bloques corruptos o saturados, ajusta la deriva de medias y estabiliza el espectro de pesos para operaciones matriciales en base tensor `normalized-sylvester-walsh-hadamard`, con un presupuesto declarado de "strict 1% of the Frobenius norm" para preservar el conocimiento aprendido.

Es relevante ahora porque combina dos tendencias de 2026: los modelos MoE multimodales con modo de razonamiento controlable (`reasoning_effort`) y las ediciones comunitarias "uncensored" distribuidas en BF16 para servidores vLLM. El repositorio ocupa 113,7 GB y cuenta con 331 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal con atencion lineal en algunas capas (`linear_attn`), "hyper connect" y soporte de vision; etiqueta `qwen4_moe` |
| Parametros totales | 56.823.261.843 (metadatos del Hub; el nombre comercial indica 35B) |
| Parametros activos | 3B segun la nomenclatura A3B del nombre del modelo (dato no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos publicados en BF16; el autor enlaza una version GGUF aparte (Qwen4-35B-A3B-Genesis-BF16-GGUF). No se listan otras cuantizaciones en esta ficha |
| Idiomas soportados | Ingles (`en`), chino (`zh`) y multilingue (sin listado completo de idiomas) |
| Licencia | `apache-2.0-with-hauhaucs-attribution` (campo `license: other` en el frontmatter) |
| Formato de pesos | Safetensors (BF16), libreria `transformers`, compatible con `vllm` |
| Parametro `reasoning_effort` | Niveles `xhigh`, `high` (por defecto), `low`, `off`; `preserve_thinking` y `enable_thinking` disponibles |
| Tamano del repositorio | 113,7 GB |
| Modelo base | HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B base: un transformer MoE con capas de atencion lineal (`linear_attn`) intercaladas, componentes denominados `mlp_hyper_connect` y `attn_hyper_connec`, y un cabezal multimodal que permite entrada de imagen y texto (`image-text-to-text`). La model card menciona tambien un componente MTP (multi-token prediction) en las etiquetas, lo que sugiere prediccion de multiples tokens por paso para acelerar la decodificacion. No se documentan en la informacion disponible el numero de expertos, la dimension de la ventana de contexto ni el volumen o composicion del dataset de entrenamiento del modelo base.

No hay reentrenamiento en esta ficha: el autor declara explicitamente que no aporta conocimiento nuevo al modelo y que el proceso Genesis consiste en "pure numerical surgery on the raw bytes" de los safetensors ya existentes. El algoritmo aplica factores de escala (`α`, recortados al intervalo [0,01, 100]), desplazamientos aditivos (`δ`), normalizacion de saturacion sigmoidea (`S_b→S_a`) y reduccion de deriva CDF 1-Wasserstein respecto a tensores pares (`W1_b→W1_a`). El registro de reparacion incluido lista 13 tensores modificados, todos BF16, distribuidos entre capas 0 y 36, con factores α entre 0,51680 y 1,29335. El autor cita como referencia parcial el paper arXiv:2605.29843 y enlaza un registro completo en el propio repositorio.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con soporte declarado multilingue.
- Razonamiento en modo "thinking" configurable mediante `reasoning_effort` (`xhigh`, `high`, `low`, `off`) y `preserve_thinking`.
- Capacidad multimodal de entrada: imagenes junto con texto (pipeline `image-text-to-text`).
- Programacion y generacion de codigo (etiquetas `coding` y `agentic`).
- Comportamiento agentico y de multiples pasos (etiquetas `agentic`, `roleplay`, `rp`).
- Roleplay y conversacion de rol sin filtrado "uncensored" segun la nomenclatura del autor.
- Decodificacion acelerada mediante MTP, segun la etiqueta `mtp`.
- Despliegue en vLLM y transformadores estandar; los endpoints son compatibles segun los metadatos del Hub.
- El autor aporta plantillas de system prompt ("System_Prompt_Base.txt" y "System_Prompt_Deep.txt") para controlar el comportamiento del modelo.

## Casos de uso

- Asistentes conversacionales multi-turno en ingles o chino: el modelo soporta modo de razonamiento ajustable y etiquetas de roleplay, adecuado para productos de chat con personalidad definida por system prompt.
- Analisis de imagenes combinado con texto: el pipeline `image-text-to-text` permite describir capturas, extraer texto de interfaces o responder preguntas sobre graficos en un flujo textual.
- Agentes de programacion: las etiquetas `agentic` y `coding` y el soporte de vLLM permiten integrarlo como generador de codigo en pipelines automatizados con llamadas a herramientas.
- Investigacion sobre edicion de pesos: el registro de reparacion y la metodologia Genesis sirven como caso practico para estudiar tecnicas de estabilizacion numerica de tensores BF16 sin reentrenamiento.
- Prototipos de roleplay y escritura creativa sin censura: la edicion "uncensored" evita las negativas tipicas de modelos alineados, aunque conviene evaluar el riesgo de contenido no seguro.
- Evaluacion de despliegue MoE en infraestructura propia: al ser BF16 y con pesos safetensors de 113,7 GB, sirve para medir rendimiento de un MoE de ~57B totales con ~3B activos en vLLM.
- Comparativa de prompts: las dos plantillas de system prompt publicadas permiten comparar el efecto de instrucciones de sistema en el comportamiento del modelo, objetivo declarado del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: unos 113,7 GB de pesos mas memoria para KV cache y activaciones; se necesitan al menos dos GPU de 80 GB (A100/H100) para servirlo en una sola instancia.
- GPU recomendadas: A100 80 GB x2, H100 80 GB x2, H200 o configuraciones con mas memoria para contextos largos; el modelo tambien requiere VRAM adicional si se procesan imagenes.
- En GPU de consumo: no cabe en BF16 en una RTX 4090 (24 GB) ni en una RTX 5090; seria necesario usar la version GGUF enlazada por el autor con cuantizaciones agresivas, que no se detallan en esta ficha.
- Opciones de despliegue: `vllm` (recomendado por el autor, con etiqueta `vllm`), `transformers` y la version GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles; con 3B parametros activos y MTP se espera una velocidad de decodificacion notablemente superior a la de un modelo denso de 57B, pero no hay cifras publicadas.
- Parametros de muestreo recomendados por el autor (citando a Unsloth): en modo thinking `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `presence_penalty=0.0`, `repetition_penalty=1.0`; en modo no thinking `temperature=0.7`, `top_p=0.80`, `top_k=20`, `min_p=0.0`, `presence_penalty=1.5`, `repetition_penalty=1.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LuffyTheFox/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors | 56.823.261.843 totales (3B activos segun el nombre) | No disponible | apache-2.0-with-hauhaucs-attribution | Hugging Face, safetensors BF16 y GGUF | Edicion "uncensored" con post-procesado Genesis; multimodal |
| HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16 | Mismo modelo base | No disponible | No disponible | Hugging Face, BF16 | Modelo base directo, sin post-procesado Genesis |
| Qwen4-35B-A3B (modelo original, edicion oficial) | 35B A3B | No disponible | No disponible en esta busqueda | Hugging Face | Version estandar con alineacion y filtros de seguridad |

Los datos de rendimiento de los tres modelos no estan disponibles en la informacion proporcionada; la comparativa se limita a parametros, licencia y origen.

## Limitaciones y advertencias

- La edicion "uncensored" elimina o debilita las barreras de seguridad del modelo base, por lo que su uso en produccion exige filtros propios y revision de contenido generado.
- El autor no aporta evaluaciones independientes del efecto real de Genesis; las mejoras de "estabilidad" y "obediencia al system prompt" son afirmaciones del propio autor sin benchmarks publicados.
- El procedimiento de "surgery" sobre pesos puede introducir degradaciones no detectadas en tareas fuera de las evaluadas por el autor; se desconoce si ha habido validacion externa.
- No hay datos sobre longitud de contexto efectiva, cobertura de idiomas mas alla de ingles y chino, ni tasas de alucinacion.
- La licencia combina Apache 2.0 con una clausula de atribucion a HauhauCS; conviene revisar el archivo `LICENSE` antes de uso comercial o redistribucion.
- El modelo es multimodal y requiere VRAM adicional cuando se procesan imagenes; no hay cifras estimadas de consumo por imagen.
- La version BF16 ocupa 113,7 GB, lo que dificulta su despliegue en infraestructura pequeña; las cuantizaciones solo existen en el repositorio GGUF enlazado.
- El nombre del autor y el contenido de la model card (contacto por email y Telegram, log de reparacion sin verificacion) implican un nivel de confianza inferior al de una publicacion oficial de Qwen.
- El modelo base es de diciembre de 2026 y la comunidad puede no haber auditado aun su comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors
- Modelo base: https://huggingface.co/HauhauCS/Qwen4-35B-A3B-Uncensored-HauhauCS-Aggressive-BF16
- Version GGUF del autor: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF
- Plantilla System_Prompt_Base: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Base.txt
- Plantilla System_Prompt_Deep: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Genesis-BF16-GGUF/raw/main/System_Prompt_Deep.txt
- Registro completo de reparacion: https://huggingface.co/LuffyTheFox/Qwen4-35B-A3B-Uncensored-Genesis-BF16-Safetensors/raw/main/Qwen4-35B-A3B_Uncensored_Genesis_safetensors.log
- Paper de referencia: https://arxiv.org/pdf/2605.29843
- Discord del autor: https://discord.gg/SZ5vacTXYf
