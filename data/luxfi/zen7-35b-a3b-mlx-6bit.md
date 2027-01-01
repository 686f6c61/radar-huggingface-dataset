# luxfi/zen7-35b-a3b-mlx-6bit

## Resumen
`luxfi/zen7-35b-a3b-mlx-6bit` es una exportacion cuantizada a 6 bits en formato MLX del modelo Zen 7 Base 35B-A3B, un transformer hibrido con mezcla de expertos (MoE) de 40 capas y 8 expertos enrutados por token sobre un total de 256. Lo publica la cuenta `luxfi` como "Lux Network Edition", derivada del maestro canonico `zenlm/zen7-35b-a3b-mlx-6bit`, y esta orientada a inferencia verificable en nodos L0/L1 y atestacion post-cuantica.

El modelo es un fine-tune sobre el paquete MLX 6-bit de Zen LM (Hanzo AI / Zoo Labs Foundation) y declara soporte para generacion de texto, razonamiento conversacional, codigo agentico y MCP (Model Context Protocol), con idiomas en y zh. Su relevancia practica esta en ofrecer un MoE de gran contexto (1.048.576 posiciones declaradas en `config.json`) empaquetado para Apple Silicon en 45,2 GB de pesos con verificacion SHA256.

La model card no incluye informe de benchmarks, y el propio autor advierte que la correspondencia entre este export MLX y la revision BF16 publicada (`v20261219-v2g-enso-v2-hardortho-a085`) no esta establecida por los registros disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con MoE (etiqueta `qwen4_moe`), 40 capas, 8 de 256 expertos enrutados por token, `ple_layer_ids = [2]` |
| Parametros totales | 35B-A3B (denominacion del modelo); recuento no verificado en la tarjeta, no disponible |
| Parametros activos | ~3B (segun la denominacion "A3B"); no disponible como dato verificado |
| Longitud de contexto | 1.048.576 posiciones (segun `config.json`); la tarjeta advierte que el limite de posiciones no garantiza calidad de recuperacion en esa longitud |
| Tipos de cuantizacion | MLX 6-bit (586 modulos a 6 bits) y 8-bit (76 modulos), grupos de 64 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors MLX (2.271 nombres de tensor en 9 shards, 45.200.616.060 bytes) + `extras/zen7_loop_weights.safetensors` (24.549.787 bytes) |

## Arquitectura y entrenamiento
Se trata de un MoE hibrido de 40 capas con 256 expertos por capa y enrutamiento top-8 por token, lo que situa los parametros activos en el entorno de los 3B frente a un total nominal de 35B. La configuracion incluye `ple_layer_ids = [2]` (capa de embeddings posicionales) y un limite de 1.048.576 posiciones. El paquete MLX asigna 6 bits a 586 modulos indexados y 8 bits a 76, todos con grupos de cuantizacion de 64, y se acompana de pesos de recurrencia adicionales en `extras/zen7_loop_weights.safetensors`.

No hay informacion en la model card sobre el corpus de entrenamiento (numero de tokens, composicion del dataset), sobre si se aplico RLHF, DPO u otra fase de alineamiento, ni sobre tecnicas de decodificacion especulativa. La tarjeta unicamente remite a las etiquetas `agentic-coding`, `mcp` y `freehand` para caracterizar el entrenamiento de la familia, sin detallar el procedimiento. La release de este paquete se identifica como `v20261215-nullspace-v2f-r3`, distinta de la release BF16 citada.

## Capacidades
- Generacion de texto y conversacion multi-turno (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Razonamiento y codigo orientados a agentes, segun las etiquetas `agentic-coding` y `mcp`.
- Soporte de MCP (Model Context Protocol) por etiqueta del autor; no se detalla la implementacion.
- Capacidad multililingue limitada a en, zh y la etiqueta generica `multilingual`.
- Ventana de contexto nominal de 1.048.576 posiciones, con la advertencia explicita del autor de que eso no acredita calidad de recuperacion a esa distancia.
- Integracion con el stack de Lux Network: atestacion post-cuantica e inferencia verificable on-chain segun la descripcion de la edicion.
- No se documentan capacidades de vision, audio, tool calling estructurado ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso
- Despliegue local en Apple Silicon: el paquete MLX 6-bit permite ejecutar un MoE de 35B nominales en un Mac con memoria unificada alta, usando la libreria `mlx` directamente en lugar de stacks CUDA.
- Asistentes de programacion agentica: las etiquetas `agentic-coding` y `mcp` apuntan a uso como agente de edicion de codigo que invoca herramientas mediante MCP en un flujo local.
- Analisis de documentos largos en chino e ingles: con una ventana declarada de 1M posiciones es apto para ingesta de repositorios o informes extensos, aunque la calidad de recuperacion en todo el rango no esta acreditada por el autor.
- Nodos L0/L1 de Lux Network: la tarjeta describe explicitamente el uso para computo distribuido con atestacion post-cuantica e inferencia verificable on-chain, con verificacion de integridad por SHA256SUMS.
- Entornos con requisitos de auditabilidad de pesos: el repositorio incluye `SHA256SUMS`, indice de tensores y manifiesto de empaquetado, lo que facilita pipelines de validacion de artefactos antes de servir el modelo.
- Investigacion en cuantizacion MoE: la mezcla 6-bit/8-bit con grupos de 64 y la convivencia de pesos estandar y de recurrencia lo convierten en un objeto de estudio para evaluar impacto de la cuantizacion en expertos enrutados.
- Prototipado conversacional bilingue en/zh en local para equipos que no pueden enviar datos a APIs externas, aprovechando la licencia Apache-2.0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica literalmente que este paquete no acompana ningun informe de benchmarks.

## Requisitos de hardware
- Los pesos ocupan 45,2 GB en disco (9 shards safetensors de 45.200.616.060 bytes mas 24,5 MB de pesos de recurrencia); la VRAM o memoria unificada minima realista es del orden de esa cifra mas overhead de KV cache.
- Formato MLX: requiere Apple Silicon (serie M con memoria unificada); no es un paquete CUDA ni GGUF.
- No cabe en GPU consumer de 24 GB (RTX 4090) en este formato; en Apple Silicon encaja en configuraciones de 64 GB o superiores, con margen justo en 64 GB.
- Para GPU NVIDIA seria necesario convertir a otro formato o usar una cuantizacion menor; no se proporciona en el repositorio.
- Libreria declarada: `mlx`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `luxfi/zen7-35b-a3b-mlx-6bit` | 35B-A3B (MoE, 256 expertos, top-8) | 1.048.576 posiciones declaradas | Sin benchmarks publicados | Apache-2.0 | Hugging Face, formato MLX 6-bit |
| `zenlm/zen7-35b-a3b-mlx-6bit` | 35B-A3B (MoE) | No disponible en la informacion | No disponible | Apache-2.0 | Hugging Face, maestro canonico en MLX 6-bit |
| `zenlm/zen7-35b-a3b` (BF16) | 35B-A3B (MoE) | No disponible en la informacion | No disponible | Apache-2.0 | Hugging Face, release `v20261219-v2g-enso-v2-hardortho-a085` |

No hay en la informacion proporcionada datos de rendimiento para ninguno de los tres, ni referencias a modelos comparables de terceros con la misma configuracion MoE y empaquetado MLX.

## Limitaciones y advertencias
- Sin benchmarks: no existe evidencia empirica publicada de calidad en generacion, codigo o razonamiento para este paquete.
- Correspondencia de revision no establecida: el export MLX corresponde a `v20261215-nullspace-v2f-r3` mientras el BF16 es `v20261219-v2g-enso-v2-hardortho-a085`; no se puede asumir equivalencia funcional.
- Certificacion entre formatos marcada como no verificada ("paired-format certification remains unverified").
- Contexto nominal frente a calidad real: el autor advierte explicitamente que el limite de 1M posiciones no implica buena recuperacion a esa longitud.
- Cobertura idiomatica limitada a en y zh; el resto cae bajo una etiqueta generica `multilingual` sin detalle.
- Riesgo de alucinacion inherente a modelos generativos: no se acredita ningun proceso de alineamiento (RLHF/DPO) en la tarjeta.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, autores sin historial verificable en la propia ficha, lo que desaconseja uso en produccion sin evaluacion propia.
- Dependencia de plataforma: al ser MLX 6-bit, no se puede desplegar en infraestructura NVIDIA sin reconversion.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar `NOTICE` y atribuciones del repositorio padre antes de redistribuir.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/luxfi/zen7-35b-a3b-mlx-6bit
- Modelo base canonico (MLX 6-bit): https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit
- Paquete BF16 de referencia: https://huggingface.co/zenlm/zen7-35b-a3b
- Checksums SHA256: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Lux Network: https://lux.network
