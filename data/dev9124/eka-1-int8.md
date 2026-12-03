# Dev9124/EKA-1-INT8

## Resumen

EKA-1-INT8 es una compilación cuantizada a 8 bits (weight-only, esquema W8A16) del modelo soketlabs/EKA-1, publicada por el usuario Dev9124. El modelo base emplea una arquitectura híbrida denominada RASLNet, que combina capas Mamba-2 con un mezclador de expertos (MoE) latente y atención con latentes (MLA). Cuenta con 26.300 millones de parámetros totales, de los cuales 3.600 millones están activos por token, una ventana de contexto de 64.000 tokens y un vocabulario de 256.000 entradas.

La relevancia de esta ficha radica en que la cuantización no se apoya en GPTQ, AWQ ni bitsandbytes, sino en un módulo propio, `EkaQuantLinear`, incluido en el `modeling_eka.py` del repositorio. Esto permite cargar el checkpoint con `trust_remote_code` sin dependencias externas de cuantización, manteniendo el grafo original de módulos de EKA. El resultado ocupa 27 GB en disco frente a los 52,6 GB del modelo en BF16.

No obstante, la compilación presenta restricciones operativas importantes: requiere transformers 5.10.0 exactamente, no existe conversión a GGUF y la desquantización es perezosa, por lo que la VRAM en inferencia se aproxima a la del modelo BF16 tras el primer forward. Es, por tanto, una opción para entornos controlados más que una vía de despliegue ligero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RASLNet: Mamba-2 + MoE latente + MLA (atención con latentes) |
| Parametros totales | 26.316.544.384 (26,3 B) |
| Parametros activos | 3,6 B |
| Longitud de contexto | 64.000 tokens |
| Tipos de cuantizacion | INT8 weight-only simétrico (W8A16), escala por canal de salida (amax/127); el repositorio documenta también una variante INT4 group-wise de tamaño de grupo 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards) + código de modelado propio (`modeling_eka.py`) |
| Vocabulario | 256.000 tokens |
| Tamano en disco | 27 GB (base BF16: 52,6 GB) |
| Modulos cuantizados | Todas las `nn.Linear` de atención, proyecciones Mamba, expertos compartidos y los 23 × 128 expertos enrutados |
| Modulos en BF16/FP32 | Embeddings, LM head, router gate, `e_score_correction_bias`, normas, `conv1d`/`A_log`/`D`/`dt_bias` de Mamba y normas MLA |
| Requisitos de software | transformers 5.10.0, Python 3.12, torch 2.13 |

## Arquitectura y entrenamiento

El modelo base EKA-1 emplea una arquitectura híbrida que combina capas Mamba-2 (modelos de espacio de estados) con un MoE latente de 23 expertos enrutados más expertos compartidos, y atención con latentes (MLA). El total de 26,3 B de parámetros con solo 3,6 B activos por token sitúa al modelo en la categoría de MoE disperso de tamaño medio-grande. La ventana de contexto alcanza los 64.000 tokens y el vocabulario es de 256.000 entradas.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se especifican innovaciones de decodificación (especulativa u otras) más allá de la propia arquitectura híbrida. Lo que sí se documenta es el proceso de cuantización: simétrico, weight-only, sin datos de calibración, con escala `amax/127` por canal de salida para INT8 y decodificación perezosa en el primer forward de cada módulo. La fidelidad numérica reportada frente a BF16 en un único forward con prompt de chat de 12 tokens es de similitud coseno 0,99991 en logits, delta máximo absoluto de 1,375, solapamiento top-50 de 47/50 y mismo token argmax.

## Capacidades

- Generación de texto conversacional con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento aritmético y matemático: el modelo base reporta GSM8K de 92,0 en BF16.
- Conocimiento general y respuesta a preguntas: MMLU-Redux de 80,5 en BF16.
- Seguimiento de instrucciones: IFEval de 72,6 (prompt) y 80,2 (instrucción) en BF16.
- Procesamiento de contexto largo gracias a los 64.000 tokens de ventana.
- Capacidades multilingües: no disponible (no se declaran idiomas en la model card).
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático asistido: el modelo base alcanza 92,0 en GSM8K, por lo que resulta adecuado para resolución de problemas aritméticos paso a paso en entornos educativos o de validación de cálculos, siempre que se verifique la salida.
- Asistentes conversacionales de dominio acotado: la plantilla de chat y el contexto de 64.000 tokens permiten mantener conversaciones multi-turno con historial extenso, útil en atención al cliente sobre documentación técnica.
- Procesamiento de documentos largos: con 64.000 tokens de ventana se pueden resumir o extraer información de contratos, informes o expedientes sin truncar el contenido.
- Evaluación interna de arquitecturas híbridas: investigadores que estudien el comportamiento de Mamba-2 combinado con MoE y MLA pueden usar este checkpoint como referencia cuantizada para comparar con la versión BF16.
- Prototipado en un único nodo con GPU de 96 GB: el formato INT8 de 27 GB en disco permite cargar el modelo en una sola GPU profesional (RTX PRO 6000 Blackwell), facilitando experimentos sin infraestructura multi-GPU.
- Generación de código y texto técnico: aunque no se publican resultados de HumanEval, el modelo base con 26,3 B totales y 3,6 B activos es plausible para generación de texto técnico; conviene validar la calidad empíricamente antes de integrarlo en producción.
- Investigación sobre cuantización weight-only: la implementación `EkaQuantLinear` sirve como caso de estudio de cuantización sin calibración aplicada a arquitecturas no transformer estándar.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del modelo base (BF16) y de una compilación de 8 bits distinta (cuantización en línea con vLLM), no de este checkpoint INT8 concreto. El autor advierte que la comparación mezcla diferencias de cuantización y de arnés de evaluación, por lo que no es una tabla de pérdida por cuantización equiparable.

| Suite | BF16 (model card) | Compilación 8-bit vLLM (medida) |
|---|---|---|
| GSM8K | 92,0 | 68,23 estricto / 81,35 flexible |
| MMLU-Redux | 80,5 | 61,39 |
| IFEval | 72,6 / 80,2 | 64,33 prompt-estricto |

No se ha ejecutado ninguna evaluación sobre este checkpoint INT8. La única comprobación publicada es la fidelidad numérica frente a BF16 descrita en la sección de arquitectura.

## Requisitos de hardware

- VRAM estimada: el archivo en disco ocupa 27 GB, pero la desquantización es perezosa y la VRAM se aproxima a la del modelo BF16 (52,6 GB) tras el primer forward de cada módulo. Planificar al menos 55-60 GB de VRAM para inferencia estable.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB), A100 80 GB, H100 80 GB. El autor probó el modelo en una RTX PRO 6000 Blackwell con CUDA 13.2.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) por el footprint efectivo tras desquantizar.
- Opciones de despliegue: únicamente transformers 5.10.0 con `trust_remote_code=True`. No hay soporte en vLLM, llama.cpp, Ollama ni TGI documentado para este checkpoint. No existe GGUF: `EkaV1ForCausalLM` no está implementado en llama.cpp/ggml y el conversor rechaza la arquitectura.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| EKA-1-INT8 (esta ficha) | 26,3 B / 3,6 B | 64.000 | Apache-2.0 | safetensors + código propio; solo transformers 5.10.0 |
| soketlabs/EKA-1 (base BF16) | 26,3 B / 3,6 B | 64.000 | Apache-2.0 | safetensors; mismo código propio |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables de otros modelos de la misma categoría en la información proporcionada, por lo que no se puede establecer una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- La desquantización perezosa hace que la VRAM efectiva se acerque a la del BF16 tras el primer forward; el ahorro real es de almacenamiento, no de memoria de inferencia.
- Dependencia estricta de transformers 5.10.0: la caché híbrida (`build_eka_cache`) no es compatible con la API de caché de la serie 4.x ni con la revisión de 5.17. Cualquier actualización de la librería puede romper la carga.
- No hay soporte GGUF ni en llama.cpp, Ollama o vLLM; el despliegue queda limitado a transformers con `trust_remote_code`.
- No se han publicado evaluaciones de este checkpoint INT8; los benchmarks citados corresponden al BF16 o a otra compilación de 8 bits.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan medidas específicas de mitigación.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se declara cobertura multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero el requisito de `trust_remote_code` implica ejecutar código del repositorio, lo que exige revisión de seguridad en entornos de producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica validación comunitaria prácticamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Dev9124/EKA-1-INT8
- Modelo base: https://huggingface.co/soketlabs/EKA-1
