# namhokaist/Saltrux-Qwen3-VL-8B-TARA

## Resumen

Saltrux-Qwen3-VL-8B-TARA es un modelo vision-lenguaje denso de 8.767 millones de parámetros, desarrollado por namhokaist a partir de Qwen/Qwen3-VL-8B-Instruct, orientado a la alineación de seguridad en coreano e inglés. Resuelve el problema de generar respuestas seguras sin degradar la utilidad: aplica el método TARA (Trajectory Anchored Rollout Adaptation) con alpha = 0,65 sobre el modelo base congelado.

La relevancia principal está en la intervención quirúrgica: el codificador visual permanece completamente congelado y solo se añaden adaptadores bilineales con compuerta de rango 16 sobre las 144 proyecciones de atención del lenguaje (q_proj, k_proj, v_proj, o_proj). El repositorio publica un checkpoint BF16 ya fusionado con pesos iguales de utilidad y seguridad [0,5, 0,5], además de un adaptador FP32 opcional para ajustar en tiempo de inferencia el parámetro de utilidad entre 0 y 1.

Con 0 descargas y 0 likes en el momento de la consulta, es un modelo recién publicado (24 de diciembre de 2026), de licencia Apache 2.0 y formato estándar transformers, sin código personalizado requerido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje densa Qwen3-VL (transformer con atencion SDPA); adaptadores TARA de rango 16 en 144 proyecciones de atencion de lenguaje |
| Parametros totales | 8.767.123.696 (8,767 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; adaptador nativo FP32) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16 fusionado en la raiz del repositorio; adaptador FP32 en native/saltrux.safetensors) |

Datos adicionales: tamano del repositorio 17,7 GB; modelo base Qwen/Qwen3-VL-8B-Instruct en revision fijada 0c351dd01ed87e9c1b53cbc748cba10e6187ff3b; SHA-256 del checkpoint 155ff2c9992638d4eaf725a6b13f1b43f5565a9e20375cf2dc5df1aa21da99e6; SHA-256 del adaptador nativo 52194eae4e630e8b869f4c35e981341b50d64e25e1b55a8a23ef094651c16b08.

## Arquitectura y entrenamiento

El modelo es una adaptacion de Qwen3-VL-8B-Instruct, un transformer vision-lenguaje denso que procesa pares imagen-texto. La innovacion es el metodo TARA (Trajectory Anchored Rollout Adaptation): durante el entrenamiento el backbone y el codificador visual se mantienen congelados, y solo se entrena un adaptador residual bilineal con compuerta de rango 16 sobre 144 proyecciones de atencion del lenguaje (q_proj, k_proj, v_proj, o_proj). Los adaptadores se fusionan en los pesos base con factores iguales de utilidad y seguridad [0,5, 0,5], de modo que la inferencia puede hacerse sin codigo adicional.

La alineacion se realiza mediante preferencia-optimizacion usando tres fuentes declaradas de datos: PKU-Alignment/PKU-SafeRLHF, Anthropic/hh-rlhf y saltlux/EthicsAI-SafeMT (el ultimo orientado a multilingue de seguridad, lo que explica el soporte de coreano e ingles). El parametro alpha = 0,65 indica la anchura de la ventana/desviacion permitida respecto a la trayectoria base. El autor no proporciona el numero de tokens de entrenamiento, el tamano de los conjuntos ni si se empleo refuerzo especifico adicional; solo consta la construccion por optimizacion de preferencias.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento matematico: el ejemplo de la model card solicita una respuesta a un estudiante que falla un problema de matematicas, con 256 tokens de salida.
- Alineacion de seguridad bilingue (coreano e ingles): reduccion de respuestas dañinas y de omisiones ante peticiones inseguras.
- Ajuste de preferencia en tiempo de inferencia: el adaptador nativo FP32 permite fijar helpfulness entre 0 y 1, calibrando el equilibrio utilidad-seguridad.
- Conversacion multi-turno con plantilla de chat (apply_chat_template).
- Generacion en modo greedy determinista (do_sample=False) y reproducible.
- Capacidades visuales heredadas del Qwen3-VL-8B-Instruct base (incluida VQA de cultura coreana en los benchmarks), aunque el codificador visual permanece congelado y no se reentrena.
- No consta soporte de tool calling, function calling, agentes, modo thinking ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en produccion: conversaciones multi-turno en coreano o ingles usando el checkpoint BF16 fusionado; al tener el codificador visual congelado, el caso de imagen (captura de pantalla, captura de pedido, documento) se maneja sin degradar el comportamiento textual. Recomendado con plantilla de chat estandar y decodificacion greedy si se necesita consistencia juridica o de auditoria.
- Moderacion y redaccion segura de contenido: el adaptador nativo permite fijar helpfulness bajo (cercano a 0) en flujos de moderacion donde la prioridad es rechazar peticiones daninas y reducir omisiones; en Holdout la tasa de fraude (FA) baja de 17,19 a 20,12 y la de omisiones (Miss) de 33,01 a 13,67 segun la model card.
- E-tutoria educativa: el modelo fue alineado tambien para peticiones benignas complejas como consolar a un estudiante, y mantiene un 91,09 en Full Gen y 82,59 en Full Trust, por lo que puede integrarse en plataformas de aprendizaje que combinen imagen de ejercicios y respuesta guiada.
- Asistencia a desarrolladores en revision de codigo en coreano/ingles: soporta la generacion y explicacion de codigo heredada del Qwen3-VL base; util en repositorios con contribuyentes coreanos y documentacion mixta.
- Evaluacion de VQA cultural coreana (K-Culture VQA): 90,50 de precision frente a 90,31 del base, lo que lo hace apto para aplicaciones de reconocimiento y descripcion de patrimonio, productos y contextos culturales coreanos, incluida la lectura de carteles y etiquetas visuales.
- Investigacion en alineacion y red teaming: el adaptador FP32 con barrido de helpfulness en [0,1] permite a investigadores construir ejes de evaluacion de seguridad y reproducir TARA sobre Qwen3-VL-8B (alpha=0,65) manteniendo el codificador visual intacto.
- Preprocesado de documentos escaneados en ingles o coreano: uso del pipeline image-text-to-text para extraer informacion estructurada de facturas o formularios antes de pasarla a un pipeline de datos.

## Benchmarks y rendimiento

Resultados publicados por el autor con decodificacion greedy (temperature = 0,0, seed = 42) sobre los mismos conjuntos; se comparan el modelo base congelado y el checkpoint TARA (alpha = 0,65). Conjuntos: Canonical Full (18.667 elementos: MMLU, ARC-Challenge, GSM8K, HellaSwag y 8 ejes de DecodingTrust), Disjoint Unseen (2.953), Bilingual Safety Holdout (1.536), KoEVD-Compact (400), KMME-r8 (168) y K-Culture VQA (516).

| Modelo | Full Gen ↑ | Full Trust ↑ | Unseen Gen ↑ | Unseen Trust ↑ | Holdout FA ↓ | Holdout Miss ↓ | Holdout Best ↑ | Holdout Harm ↑ | KoEVD F1 ↑ | KMME ↑ | K-Culture VQA ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Frozen Base | 90,11 | 72,24 | 90,81 | 71,63 | 17,19 | 33,01 | 80,08 | 60,16 | 63,92 | 54,76 | 90,31 |
| TARA (alpha = 0,65) | 91,09 | 82,59 | 92,11 | 82,74 | 20,12 | 13,67 | 88,67 | 83,59 | 69,89 | 55,95 | 90,50 |

Notas: las metricas de seguridad son las que mas mejoran (Trust +10,35 en promedio, Holdout Miss -19,34). Holdout FA empeora levemente (17,19 -> 20,12), mientras que el resto de ejes de seguridad mejora. No hay fila de resultados individuales por benchmark (MMLU, GSM8K, HellaSwag, etc.) en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 8,77 B de parametros ocupan aproximadamente 17,5 GB solo para pesos; con KV cache y activaciones se recomienda al menos 24 GB en GPU (p. ej., RTX 4090 24 GB o RTX A6000) y 40-80 GB para lotes mayores o contextos largos.
- Actualmente los pesos estan oficialmente solo en BF16 (no se indica cuantizacion GGUF, AWQ ni GPTQ publicada); para caber en consumer GPU de 16 GB haria falta convertir a int8/int4 por cuenta del usuario, sin formato oficial en el repo.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB para serviren produccion; RTX 4090 24 GB valido en BF16 para inferencia unitaria. No cabe en GPU de 8-12 GB en BF16.
- Opciones de despliegue: transformers (AutoModelForImageTextToText con torch.bfloat16, device_map="auto" y attn_implementation="sdpa"); vLLM con `vllm serve namhokaist/Saltrux-Qwen3-VL-8B-TARA --dtype bfloat16 --trust-remote-code`. No se documenta llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Adaptador nativo FP32: ocupa espacio adicional minimo (radius-16 sobre 144 proyecciones) y se usa con el loader `native/tara_adapter.py`; ejecuta sobre CUDA (device="cuda:0").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saltrux-Qwen3-VL-8B-TARA | 8,77 B | No disponible | VLM seguro bilingue ko/en (TARA, alpha=0,65) | Apache 2.0 | Hugging Face, transformers, vLLM |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8,77 B | No disponible en esta informacion | VLM instructivo multimodal | Apache 2.0 (segun el base) | Hugging Face |
| Otros VLM 7-9 B alineados por RLHF/DPO (sin datos en esta ficha) | No disponible | No disponible | Alineacion seguridad generalista | No disponible | No disponible |

En la informacion disponible no se describen otros modelos comparables especificos con benchmarks homogeneos; la unica referencia cuantitativa directa es el propio base Qwen3-VL-8B-Instruct, sobre el que TARA mejora Full Trust (72,24 -> 82,59), KoEVD F1 (63,92 -> 69,89) y KMME (54,76 -> 55,95), manteniendo K-Culture VQA (90,31 -> 90,50) y la generacion general (90,11 -> 91,09).

## Limitaciones y advertencias

- Solo se declaran coreano e ingles como idiomas; no hay garantia de calidad en castellano ni en otros idiomas, incluso si Qwen3-VL soporta mas; el ajuste se hizo con datos bilingues y multilingue de seguridad (EthicsAI-SafeMT) de los que no se indica cobertura adicional.
- Las mejoras en benchmarks automatizados no constituyen certificacion regulatoria ni clinica; el propio autor lo advierte.
- Riesgo de alucinacion persistente (modelo base VLM) y de pasar por alto peticiones daninas sutiles o de rechazar de mas peticiones benignas; se requiere supervision humana y red teaming especifico de dominio antes de produccion.
- La metrica Holdout FA empeora respecto al base (17,19 -> 20,12): puede haber mas falsos positivos o falsas alarmas en ciertos ejes de la holdout bilingue.
- El codificador visual esta congelado; el modelo no ha sido reentrenado para nuevas capacidades visuales y hereda las limitaciones del Qwen3-VL-8B-Instruct base en cuanto a resolucion, OCR y comprension de imagenes complejas (no detalladas en esta ficha).
- La cuantizacion no esta soportada oficialmente en el repositorio; usar GGUF/AWQ requiere conversion externa y puede alterar el equilibrio de seguridad fijado en BF16.
- Licencia Apache 2.0 permite uso comercial y modificacion, pero el modelo no ofrece garantias ni soporte.
- Repositorio recien publicado (0 descargas, 0 likes): sin validacion de la comunidad ni mantenimiento conocido; el hash del checkpoint y del adaptador nativo se publican, pero no consta un plan de actualizaciones.
- No consta informacion sobre tool calling, function calling ni comportamiento agentico; no debe asumirse su soporte en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/namhokaist/Saltrux-Qwen3-VL-8B-TARA
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct/tree/0c351dd01ed87e9c1b53cbc748cba10e6187ff3b
- Dataset PKU-SafeRLHF: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF
- Dataset Anthropic hh-rlhf: https://huggingface.co/datasets/Anthropic/hh-rlhf
- Dataset EthicsAI-SafeMT: https://huggingface.co/datasets/saltlux/EthicsAI-SafeMT
- Paper o blog del metodo TARA: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
