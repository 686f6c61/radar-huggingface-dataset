# makai891124/QuatSO4-General-125M

## Resumen

QuatSO4-General-125M es un modelo de lenguaje bilingue (ingles y chino) de 124,35 millones de parametros desarrollado por el autor independiente makai891124 y publicado en Hugging Face bajo licencia MIT. Se trata de un modelo entrenado desde cero sobre 1.000 millones de tokens cuyo rasgo distintivo es una arquitectura hibrida poco convencional: sustituye el 75% de las capas de self-attention estandar por operadores algebraicos y de sistemas cuanticos abiertos, concretamente scans asociativos de cuaterniones sobre el grupo SO(4), mezcladores ortogonales de Matchgate sobre Cl(2d) y canales cuanticos CPTP.

El modelo se presenta como una prueba de concepto de "backbone neuronal acoplado a cuantica" con garantias matematicas verificadas formalmente en Lean 4.36.0, y esta emparejado con un modelo hermano orientado a agentes de herramientas (QuatSO4-QuantumAgent-125M). Su relevancia actual es mas academica y experimental que practica: demuestra que es posible integrar invariantes de grupo de Lie y canales fisicos en un transformer con un coste de parametros equivalente al de un transformer RoPE del mismo tamano.

El contexto maximo no esta declarado de forma explicita en la informacion disponible, aunque la model card menciona calculos de cache KV a T=16.384 tokens, lo que sugiere soporte al menos hasta esa longitud. El modelo esta pensado para generacion de texto general, conversacion bilingue y tareas de razonamiento matematico basico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 12 capas con 9 capas de scan asociativo SO(4) de cuaterniones, 3 capas de atencion sparse con RoPE y 3 capas de canal cuantico CPTP; mezcladores Matchgate ortogonales |
| Parametros totales | 124.350.588 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la model card documenta cache KV a T=16.384 |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32 safetensors) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32) |
| Vocabulario | 32.768 tokens, ByteLevel BPE sin perdida EN+ZH |
| Dimension del modelo | d_model = 768, intermediate_size = 2304, 12 cabezas en capas de atencion |
| Embeddings | Atados (tied embeddings) |

## Arquitectura y entrenamiento

La arquitectura reemplaza el 75% de las capas de self-attention por tres tipos de operadores. Nueve capas usan un scan asociativo de cuaterniones con discretizacion Zero-Order Hold en el algebra de Lie de SO(4), con K=192 canales de cuaterniones (192x4 = 768 dimensiones), inyeccion que preserva la varianza y sesgo multi-escala log-uniforme entre 0,0 y 3,8. Dieciocho mezcladores Matchgate aplican rotaciones de Givens en estructura de ladrillo que garantizan ortogonalidad exacta (error de isometria maximo medido de 3,81e-6). Tres capas implementan canales cuanticos CPTP con 96 canales de Bloch de un qubit, con codificacion puramente imaginaria y contraccion Kraus de amplitud y desfase (norma de Bloch maxima verificada de 0,9939). Las tres capas restantes son de atencion sparse con RoPE (theta=10000) y 12 cabezas, que reducen la cache KV 4 veces (144,59 MB frente a 578,25 MB a T=16.384).

El preentrenamiento se realizo integramente desde cero sobre 1.000.079.360 tokens en 2x NVIDIA A100-SXM4-40GB en Google Cloud Vertex AI (region us-central1). El corpus combina FineWeb-Edu, Cosmopedia, Wikipedia, WikiText, SmolTalk y GSM8K. Posteriormente se aplico un SFT bilingue de segunda etapa durante 1.800 pasos sobre 15.000 pares de instrucciones en ingles, GSM8K y chino. La innovacion tecnica principal es la verificacion formal en Lean 4.36.0 de 15 teoremas (conservacion de norma unitaria en S3xS3, equivalencia del scan asociativo segmentado, adjuntos de modo reverso, doble cobertura espinorial 4pi, ortogonalidad de Matchgate y separacion de orden no abeliano frente a U(1)), sin `sorry` ni `native_decide`. Incluye kernels CUDA fusionados para sm_80/sm_89 con una aceleracion declarada de 236,99x, y fallback exacto en PyTorch puro (Blelloch) para CPU, CUDA y Apple Silicon.

## Capacidades

- Generacion de texto general bilingue (ingles y chino) con soporte de plantilla de chat mediante etiquetas de sistema, usuario y asistente.
- Razonamiento matematico basico, con entrenamiento SFT que incluye pares de GSM8K.
- Conversacion multi-turno con cache recurrente O(1) y cache KV sparse, con soporte completo de `generate()` de transformers 4.x/5.x.
- Capacidad de recuperacion content-addressable preservada por las tres capas de atencion sparse con RoPE.
- Verificacion de fisicalidad CPTP en tiempo de inferencia mediante el metodo `get_cptp_stats()`.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta modo thinking, vision ni audio.
- No se documenta capacidad de agentes multi-paso en este modelo (existe un modelo hermano especifico para ello).

## Casos de uso

- Investigacion en arquitecturas hibridas SSM/atencion: el modelo sirve como banco de pruebas reproducible para estudiar el comportamiento de scans de cuaterniones y canales CPTP en tareas de lenguaje, gracias a sus garantias formales en Lean 4 y a los kernels CUDA publicados.
- Experimentos docentes sobre algebra de Lie en aprendizaje profundo: permite ilustrar en un modelo real de 125M la discretizacion ZOH, la conservacion de norma en S3xS3 y la ortogonalidad de Matchgate con metricas medibles.
- Generacion de texto bilingue de bajo coste: con 124M parametros y pesos fp32 de 0,5 GB, puede desplegarse en entornos con recursos limitados para tareas de continuacion de texto o respuestas cortas en ingles y chino.
- Prototipado de asistentes conversacionales ligeros: la plantilla de chat y el soporte de `generate()` con cache permiten integrarlo en demos de chatbot de un solo turno o pocos turnos, con la advertencia de usar sampling (temperatura 0,7, top_p 0,9, repetition_penalty 1,15) para evitar bucles.
- Validacion de kernels CUDA fusionados: los kernels sm_80/sm_89 publicados en el repositorio de GitHub permiten medir la aceleracion del scan paralelo frente al fallback en PyTorch puro en distintas GPUs.
- Estudio de eficiencia de cache KV: la reduccion de 4x en cache KV a T=16.384 permite experimentar con contextos largos en hardware modesto comparado con un transformer equivalente.
- Base para fine-tuning academico: al ser MIT y de pequeno tamano, es adecuado como punto de partida para investigaciones de ajuste supervisado en dominios cientificos o bilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos, mas activaciones y cache; cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: el entrenamiento se realizo en 2x NVIDIA A100-SXM4-40GB; para inferencia basta una RTX 3060, RTX 4090 o cualquier GPU con soporte CUDA; tambien funciona en CPU y Apple Silicon mediante el fallback Blelloch en PyTorch puro.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas, dado el tamano de 124M parametros.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el codigo personalizado); no se documenta soporte en la informacion disponible para vLLM, llama.cpp, Ollama o TGI, y el uso de `custom_code` probablemente complica su integracion directa en esos motores.
- Aceleracion opcional: los kernels CUDA fusionados `qcuda` para sm_80/sm_89 ofrecen una aceleracion declarada de 236,99x frente al fallback; sin ellos, la inferencia funciona igualmente con el scan Blelloch en PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuatSO4-General-125M | 124,35M | No disponible (documentado a 16.384) | Hibrida SO(4)/Matchgate/CPTP + atencion sparse | MIT | Hugging Face, codigo y kernels en GitHub |
| RoPE-Transformer-125M (referencia citada por el autor) | 124,28M | No disponible | Transformer estandar con RoPE | No disponible | No disponible como artefacto publico |
| QuatSO4-QuantumAgent-125M (modelo hermano) | 125M | No disponible | Hibrida cuantica orientada a agentes de herramientas | No disponible | Hugging Face |
| QuatSO4-QuantumAgent-25M (modelo previo) | 25M | No disponible | Hibrida cuantica para GPU consumer | No disponible | Hugging Face |

La comparativa con modelos de la misma categoria (por ejemplo, GPT-2 small, SmolLM-135M o Qwen2.5-0.5B) no esta disponible en la informacion proporcionada, y no se han publicado resultados de benchmarks que permitan una comparacion objetiva de rendimiento.

## Limitaciones y advertencias

- Escala muy reducida (124M parametros): es probable que el modelo muestre coherencia limitada en generacion abierta y tienda a bucles repetitivos; la propia model card recomienda sampling con repetition_penalty 1,15 y advierte de que la decodificacion greedy puede entrar en bucles.
- Entrenado solo sobre 1.000 millones de tokens, muy por debajo de los volumenes habituales en modelos de su clase; el conocimiento factual sera limitado.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre FineWeb-Edu, Cosmopedia y Wikipedia, es previsible que herede sesgos de esas fuentes, pero no se aportan evaluaciones.
- Riesgo de alucinacion: alto esperable por el tamano y el volumen de entrenamiento, aunque no se documenta una evaluacion especifica.
- Limitaciones de idioma: solo ingles y chino; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Requiere `trust_remote_code=True` por el codigo personalizado (`custom_code`), lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo en produccion.
- Soporte de tool calling, agentes y modos de razonamiento no documentado en este modelo; para esas funciones el autor remite al modelo hermano QuatSO4-QuantumAgent-125M.
- Aunque la licencia es MIT, las garantias formales en Lean 4 y las metricas fisicas declaradas no han sido verificadas de forma independiente en la informacion disponible; deben tratarse como afirmaciones del autor.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/makai891124/QuatSO4-General-125M
- Repositorio GitHub (codigo fuente, kernels CUDA, pruebas Lean 4, logs y monografia PDF): https://github.com/makai891124-prog/quat-qft-sim
- Modelo hermano agente cuantico 125M: https://huggingface.co/makai891124/QuatSO4-QuantumAgent-125M
- Modelo previo agente cuantico 25M: https://huggingface.co/makai891124/QuatSO4-QuantumAgent-25M
