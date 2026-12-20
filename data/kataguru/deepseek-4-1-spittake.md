# kataguru/Deepseek-4.1-SpitTake

## Resumen
Deepseek-4.1-SpitTake es una edición modificada de tipo Basalt del modelo oficial `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario kataguru. Se trata de una conversión de pesos sin entrenamiento adicional (0-SGD) que aplica una compresión agresiva mediante anchuras variables por neurona (Kide V2) y cuantización mixta en tres niveles (IQ3_XXS, IQ2_XXS e IQ1_M) sobre los expertos enrutados de un MoE de 384 expertos y 40 capas. El objetivo declarado es reducir el peso de los expertos de 269,1 GiB a 72,09 GiB (-73,2 %) manteniendo el 100 % de los expertos activos y preservando sin pérdida la memoria Engram en FP8 (188,83 GiB), la visión, DSpark y un contexto elástico de 1.048.576 tokens.

El modelo se distribuye como artefacto único `.basalt` de 277,73 GiB, con runtime propietario precompilado para Linux x86_64 con arquitectura Blackwell (sm_120) y una biblioteca llamada Basalt. Soporta pipeline `image-text-to-text` y declara idiomas inglés y finlandés, con etiquetas específicas para codificación y contexto largo. Su relevancia radica en que propone una vía para ejecutar un MoE de frontera en estaciones de trabajo de 64-128 GB sin volcar expertos a SSD, aunque con requisitos de hardware y ecosistema de software muy específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de DeepSeek-V4.1-Flash-1214; 384 expertos enrutados por capa, 40 capas; enrutamiento dinámico `cum_n_ff` integrado (`min_k=6`, `max_k=12`, `cum_n_ff=13824`, `θ=0.40`, `ρ=0.15`) |
| Parametros totales | No disponible de forma explícita; el modelo base se describe como `384E × 40L` y el artefacto pesa 277,73 GiB |
| Parametros activos | No disponible (enrutamiento dinámico con k entre 6 y 12 expertos) |
| Longitud de contexto | 1.048.576 tokens (1M) con KV MLA elástico en FP8 (≤ 0,97 GiB) |
| Tipos de cuantizacion | Mixta por experto: IQ3_XXS (3,06 bpw), IQ2_XXS (2,06 bpw), IQ1_M (1,75 bpw) con imatrix de dominio finlandés/código; Engram en FP8 sin pérdida; tronco en FP8 |
| Idiomas soportados | Inglés (en) y finlandés (fi) |
| Licencia | MIT |
| Formato de pesos | `.basalt` (formato único propietario de la librería Basalt) |

## Arquitectura y entrenamiento
El modelo parte de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un transformer MoE con 384 expertos enrutados por capa y 40 capas. SPITTAKE no realiza entrenamiento alguno (0-SGD): todos los pesos derivan matemáticamente de los pesos oficiales en MXFP4. La innovación principal es Kide V2, que en lugar de eliminar expertos completos asigna a cada experto una anchura de neurona personalizada (entre 256 y 2304, redondeada a múltiplos de 256 con relleno de ceros exacto) según una saliencia ponderada por dominio. Se conserva el 49,4 % de neuronas reales, pero los 384 expertos por capa siguen activos.

La cuantización se organiza en tres niveles por experto: los 64 expertos más usados por capa (66,0 % de aciertos de enrutamiento en finlandés, 61,9 % en código) se cuantizan a IQ3_XXS con un 91,9 % de anchura media; los siguientes 64 a IQ2_XXS con 76,5 % de anchura; y los 256 expertos fríos restantes a IQ1_M con 32,0 % de anchura, usando imatrix de Hessiana diagonal. La memoria Engram en FP8 (188,83 GiB) se conserva sin cuantizar porque, según la model card, cuantizarla a Q4_0 provoca una divergencia KL de 0,0509 y una pérdida de 6,32 puntos porcentuales en Top-1. El enrutamiento dinámico `cum_n_ff` viene integrado en los metadatos del artefacto sin necesidad de variables de entorno.

## Capacidades
- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`).
- Visión por computador integrada (componente Vision de 0,91 GiB).
- Generación y asistencia de código, con perfil de expertos específico para código y finlandés (`deepseek41_code_fi_expert_profile.bin`).
- Contexto largo de hasta 1.048.576 tokens con KV en FP8.
- Decodificación especulativa DSpark (7,43 GiB del artefacto).
- Enrutamiento dinámico de expertos con k variable entre 6 y 12.
- Soporte de razonamiento con etiquetas think y guardas de bucle de pensamiento (`reasoning-budget-tokens`, `thinking-loop-tokens`, `presence-penalty`).
- Capacidades multilingües limitadas a inglés y finlandés.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso
- Atención al cliente en inglés y finlandés: el contexto de 1M tokens permite mantener conversaciones multi-turno muy largas con historial completo y documentos adjuntos, útil para soporte técnico de productos con manuales extensos.
- Generación de código en producción: el perfil de expertos orientado a código y los 1M de contexto permiten analizar repositorios completos y generar parches o tests, aunque la integración en CI/CD requiere el runtime Basalt.
- Análisis de documentos largos con imágenes: el pipeline image-text-to-text y el contexto de 1M tokens permiten procesar informes, facturas o contratos con figuras y tablas en una sola pasada.
- Investigación en modelos MoE: el artefacto sirve para estudiar técnicas de compresión variable-width y cuantización mixta por experto, con pesos derivados de un modelo oficial y sin entrenamiento adicional.
- Despliegue en estaciones de trabajo con GPU Blackwell: el binario precompilado `basalt-linux-x86_64-sm120` permite ejecutar el modelo en máquinas con GPU sm_120 y 64-128 GB de VRAM/RAM sin volcar expertos a SSD.
- Procesamiento de corpus finlandeses: el imatrix específico de finlandés y el perfil de expertos FI están diseñados para preservar calidad en una lengua morfológicamente rica donde otras cuantizaciones pierden precisión.
- Evaluación comparativa de cuantizaciones: el artefacto documenta métricas de bpw, anchura media y aciertos de enrutamiento que permiten comparar con alternativas como AdaMix.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el artefacto completo pesa 277,73 GiB; los expertos enrutados ocupan 72,09 GiB y la memoria Engram en FP8 (188,83 GiB) se transmite desde NVMe con `O_DIRECT` usando 0 GiB de RAM y 0 GiB de VRAM según la model card. El KV MLA elástico en FP8 ocupa ≤ 0,97 GiB.
- GPU recomendadas: el binario precompilado es para Linux x86_64 con arquitectura Blackwell (sm_120). No se documentan otras GPU soportadas.
- Cabe en GPU de consumo: la model card menciona estaciones de trabajo de 64-128 GB y GPU de consumo para los expertos IQ3_XXS, pero no especifica modelos concretos como RTX 4090.
- Opciones de despliegue: runtime Basalt (`./runtime/basalt-linux-x86_64-sm120 serve` o `./bin/basalt serve`), con parche de código fuente `basalt_v10_timantti_patch.diff`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Deepseek-4.1-SpitTake (G72) | No disponible; expertos 72,09 GiB, total 277,73 GiB | 1.048.576 | MIT | `.basalt` | Derivado 0-SGD de DeepSeek-V4.1-Flash-1214 |
| DeepSeek-V4.1-Flash-1214 (oficial) | 384E × 40L; expertos 269,1 GiB | No disponible | No disponible | MXFP4 | Modelo base oficial |
| AdaMix (referencia citada) | Expertos 141,7 GiB | No disponible | No disponible | No disponible | Cuantización mixta de terceros citada en la model card |

## Limitaciones y advertencias
- El formato `.basalt` y el runtime Basalt son propietarios y específicos del autor; no hay soporte documentado en ecosistemas estándar como vLLM, llama.cpp, Ollama o TGI.
- El binario precompilado solo cubre Linux x86_64 con arquitectura Blackwell (sm_120); otras plataformas requieren compilación desde el parche de código fuente.
- El modelo solo declara inglés y finlandés; no hay evidencia de calidad en castellano ni en otros idiomas.
- Al ser una cuantización agresiva (1,139 bits por parámetro original de experto), es previsible degradación en tareas fuera de los dominios usados para el imatrix (finlandés y código).
- La memoria Engram en FP8 debe residir en NVMe y transmitirse con `O_DIRECT`; el rendimiento depende de la velocidad del almacenamiento.
- No se han publicado benchmarks que permitan verificar las afirmaciones de calidad frente al modelo oficial.
- Riesgo de alucinación no cuantificado en la información disponible.
- La licencia MIT del artefacto no aclara las condiciones de la licencia del modelo base DeepSeek-V4.1-Flash-1214, que no se documenta en la información proporcionada.
- El repositorio tiene 330 descargas y 0 likes en el momento de la consulta, lo que indica adopción muy limitada y poca validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/kataguru/Deepseek-4.1-SpitTake
- Paper en Zenodo (Parte I): https://doi.org/10.5281/zenodo.25297127
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
