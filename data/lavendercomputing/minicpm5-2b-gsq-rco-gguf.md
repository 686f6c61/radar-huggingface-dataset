# lavendercomputing/MiniCPM5-2B-GSQ-RCO-GGUF

## Resumen
MiniCPM5-2B es un modelo de lenguaje causal denso de la clase 2B desarrollado por OpenBMB. Se construye sobre la arquitectura estándar LlamaForCausalLM, con 42 capas, GQA (16 cabezas de consulta y 2 de clave-valor), 2048 de dimensión oculta, 6144 intermedia, vocabulario de 130 560 tokens y una ventana de contexto de 131 072 tokens. El modelo base está orientado a generación de texto y conversación en inglés y chino.

Esta ficha corresponde a una build GGUF cuantizada de MiniCPM5-2B publicada por lavendercomputing, orientada a llama.cpp y a despliegue on-device. La cuantización utiliza el pipeline GSQ-RCO (Gumbel-Softmax Sampling y Riemannian Manifolds con restricciones exactas de presupuesto), que asigna bits por tensor de forma no uniforme para minimizar la entropía cruzada frente a la referencia BF16. Es relevante porque permite ejecutar un modelo de 2,5B parámetros con contexto de 131K en hardware de consumo, con un peso total de 1,14 GiB en el único archivo IQ3_S publicado.

La build conserva la licencia Apache-2.0 del modelo base y se distribuye con un único cuantizado de nivel 3,5. No incluye variantes de 2 bits ni de nivel 3,0, y las pruebas realizadas por el autor se limitan a carga y coherencia en prompts cortos, no a una evaluación de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (LlamaForCausalLM), 42 capas, GQA 16 Q / 2 KV |
| Parametros totales | 2 516 756 480 (2,52B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 131 072 tokens |
| Tipos de cuantizacion | GGUF IQ3_S mixto: attn_* a IQ4_NL; MLP en escalera IQ1_M a IQ4_NL (media 3,48 bpw); token_embd y output a IQ4_NL; normas en fp32; 3,88 bpw por archivo |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico archivo IQ3_S, 1,14 GiB); modelo base en safetensors BF16 |

## Arquitectura y entrenamiento
El modelo base es un transformer causal denso con 42 capas, 2048 de dimensión oculta y 6144 de dimensión intermedia, con atención por grupos (16 cabezas de consulta y 2 de clave-valor) y vocabulario de 130 560 tokens. La ventana de contexto alcanza 131 072 tokens. El modelo base de OpenBMB se publica en BF16 en safetensors; esta build parte de ese maestro y lo convierte directamente a GGUF BF16 sin pasos intermedios de cuantización.

La asignación de bits no usa imatrix. El pipeline GSQ-RCO optimiza el ancho de bits por tensor con un objetivo de entropía cruzada, calibrado sobre HuggingFaceFW/fineweb-edu (32 secuencias × 256 tokens), con una NLL medida de 4,888 y una KL de 2,109 frente a la referencia BF16. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades
- Generación de texto y conversación multi-turno en inglés y chino.
- Ventana de contexto de 131 072 tokens, adecuada para documentos extensos.
- Razonamiento y código: no hay datos específicos de benchmarks en la información disponible.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento de varios pasos: no disponible.
- Capacidades multilingües limitadas a inglés y chino.
- Ejecución local en llama.cpp con decodificación en CPU o GPU.
- Cuantización no uniforme por tensor con atención fijada a IQ4_NL.

## Casos de uso
- Asistente conversacional en dispositivo: con 1,14 GiB en disco y contexto de 131 072 tokens, el modelo se puede ejecutar localmente en un portátil para chat con memoria larga de conversación sin depender de la nube.
- Procesamiento de documentos extensos en inglés o chino: la ventana de contexto permite resumir o consultar informes, contratos o artículos largos en llama.cpp.
- Chat integrado en aplicaciones de escritorio: la build GGUF se puede cargar con llama-cli o mediante bindings de llama.cpp en aplicaciones nativas.
- Generación de texto en entornos con recursos limitados: el tamaño de 1,14 GiB permite incluirlo en imágenes de contenedor pequeñas o en dispositivos con poca memoria.
- Prototipado de pipelines de generación de texto en investigación: el modelo y la configuración de muestreo recomendada (`temperature=1.0`, `top_p=0.95`, `min_p=0.0`) permiten reproducir experimentos en CPU.
- Enrutado de prompts y clasificación de intenciones: el modelo base puede servir de componente intermedio en sistemas con presupuesto de cómputo reducido, siempre que se valide la calidad con benchmarks propios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica que las pruebas realizadas consisten en carga del archivo y comprobación de coherencia con prompts cortos en llama.cpp CPU, no en una evaluación de precisión. Como referencia interna de la cuantización, se reporta NLL 4,888 y KL 2,109 frente a la referencia BF16 en la muestra de calibración.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,2 GiB para el archivo IQ3_S, más el contexto KV; con 131 072 tokens de contexto, la memoria KV puede crecer según el número de capas en GPU.
- GPU recomendadas: cualquier GPU con al menos 2-4 GiB de VRAM (por ejemplo, RTX 3060, RTX 4060, GTX 1660); también funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 4 GiB o más.
- Opciones de despliegue: llama.cpp (`llama-cli -m quant/MiniCPM5-2B-GSQ-RCO-IQ3_S.gguf -p "..." -ngl 99`), llama-server, Ollama o bindings compatibles con GGUF. La model card no menciona vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponible (la model card no publica cifras; solo indica pruebas de humo en CPU con prompts cortos).
- Nota de muestreo: con llama.cpp se recomienda `temperature=1.0`, `top_p=0.95` y `min_p=0.0`, ya que el `min_p=0.05` por defecto puede provocar bucles de repetición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-GSQ-RCO-GGUF (esta build) | 2,52B | 131 072 | Apache-2.0 | GGUF (1 archivo IQ3_S, 1,14 GiB) | Hugging Face, llama.cpp |
| openbmb/MiniCPM5-2B (base) | 2,52B | 131 072 | Apache-2.0 | safetensors BF16 | Hugging Face |
| Otras builds GGUF de MiniCPM5-2B | 2,52B | 131 072 | Apache-2.0 | GGUF | no disponible en la información proporcionada |
| Modelos comparables de 2-3B (por ejemplo, Llama o Qwen de la misma clase) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas cuantitativas con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; el modelo base se entrenó con datos web en inglés y chino, por lo que puede heredar sesgos de esos datos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; el uso en producción requiere validación propia.
- Limitaciones de idioma: solo inglés y chino; el rendimiento en castellano no está documentado.
- Limitaciones de contexto: la ventana es de 131 072 tokens, pero el coste de memoria KV y la degradación de calidad en contextos muy largos no están documentados.
- Restricciones de licencia: Apache-2.0, por lo que se permite uso comercial con atribución y avisos; conviene revisar las condiciones del modelo base.
- Advertencias de producción: la build publicación es un único IQ3_S de nivel 3,5, sin variantes de 2 bits ni de nivel 3,0; no se han re-ejecutado benchmarks a esta precisión; la optimización se calibró con una muestra pequeña de fineweb-edu (32 secuencias × 256 tokens); las pruebas de humo son de carga y coherencia, no de calidad.
- Configuración de muestreo: con `min_p` por defecto en llama.cpp se han observado bucles de repetición; usar `min_p=0.0`.
- Integridad del archivo: la build se verificó como coincidencia exacta del payload de 381 tensores frente a la asignación optimizada.

## Enlaces
- Hugging Face: https://huggingface.co/lavendercomputing/MiniCPM5-2B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper GSQ: https://huggingface.co/papers/2604.18556
- Paper RCO: https://huggingface.co/papers/2605.00649
- Repositorio llama.cpp: no disponible en la información proporcionada
