# Bask2021/pointer-slot-decoding-0.3b-mcp

## Resumen

Pointer-Slot Decoding (PSD) 0.3B es un checkpoint de referencia creado por el desarrollador Bask2021 que implementa una arquitectura de ejecución estructurada sobre el modelo base taobao-mnn/MNN-Pocket-0.3B (arquitectura Qwen3, 361,6 millones de parámetros, licencia Apache-2.0). El modelo añade a un backbone causal estándar de una sola pasada un pequeño cabezal externo de punteros en FP32 (509.984 parámetros, 2,04 MB) que permite seleccionar elementos de un catálogo discreto —APIs de herramientas o servidores MCP— y generar argumentos con restricciones gramaticales, reutilizando un único KV cache y sin ampliar el vocabulario del tokenizador.

Su relevancia radica en la eficiencia estructural: al detenerse tras la primera etapa con cero tokens decodificados en los casos de abstención o escalado, reduce el coste de la abstención en frío hasta 15,6 veces respecto a la ejecución completa en una GPU L4, y entre 3,05 y 3,42 veces en caliente frente a decodificación autorregresiva con decodificación restringida por gramática (AR+GBNF). La garantía de cero alucinaciones fuera de catálogo (0,00 %) se deriva de la propia construcción del mecanismo de punteros, que solo puede indexar candidatos presentes en el catálogo suministrado.

El checkpoint está entrenado específicamente sobre 2.400 consultas sintéticas en inglés de un benchmark MCP con K=32 operaciones, y su autor advierte explícitamente de que no es un enrutador conversacional listo para uso general. Para dominios concretos debe adaptarse mediante la receta LoRA del propio proyecto (Stage 3A/3B) con el cabezal FP32 sin congelar, o retrenarse el cabezal para un catálogo propio. Su tamaño reducido y su licencia permisiva lo hacen adecuado para entornos de edge y despliegues con presupuesto de cómputo muy ajustado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal de 1D estándar (Qwen3) con cabezal externo de puntero-ranura (pointer-slot) en FP32 y puerta en cascada |
| Parámetros totales | 361,6 M en el backbone; cabezal externo de 509.984 parámetros (2,04 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Cuantizado (cuantización específica no disponible); existe variante MLX 4-bit en Apple (169 MiB) y soporte de W4A16 QAT en la receta de entrenamiento |
| Idiomas soportados | Inglés (entrenamiento y card) y chino (etiqueta del repositorio); el entrenamiento solo cubre inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Tamaño del repositorio | 0,6 GB |
| Modelo base | taobao-mnn/MNN-Pocket-0.3B |
| Pipeline | text-generation |
| Etiquetas adicionales | tool-calling, mcp, structured-execution, edge-ai, quantized |

## Arquitectura y entrenamiento

PSD combina una selección de puntero solo en la fase de prefill con una decodificación de argumentos restringida por gramática, ambas ejecutadas sobre un backbone causal estándar de atención 1D con un único KV cache compartido. No se emplean máscaras de atención 2D personalizadas, ni se amplía el vocabulario: se reutilizan tokens de control reservados del tokenizador con escape determinista de la entrada. El mecanismo consta de un cabezal de puntero bilineal multi-etiqueta con unit-RMSNorm (1,837 MB) y una puerta en cascada MLP con margen de frontera `Delta_bnd` (0,203 MB), sumando 2,04 MB en FP32. Tras la primera etapa, el modelo puede terminar con cero tokens generados cuando la decisión es `abstain` o `escalate`, lo que evita por completo la fase de decodificación autoregresiva.

El entrenamiento se realizó sobre 2.400 consultas sintéticas en inglés estructuradas en 3 plantillas fijas con el formato `server + op + k=v` por cada partición, sin corpus conversacional abierto, sin chino y con argumentos primitivos planos. La adaptación a dominios verticales se plantea mediante LoRA (r=32, alpha=64 sobre las proyecciones `q/k/v/o/gate/up/down`) junto con el cabezal FP32 de la etapa 1 sin congelar, entrenando con eliminaciones contrafactuales y reordenado dinámico del catálogo. En el benchmark interno de control de hogar inteligente (Benchmark #1) esta receta alcanza 98,33 % / 98,4 % sobre la variante cuantizada a 4 bits en MLX. En el caso de aplicar QAT W4A16 en la etapa 3C, congelar el cabezal de la etapa 1 penaliza 9,83 puntos porcentuales en A100 respecto al QAT completo (ablation A3).

## Capacidades

- Selección de herramientas o operaciones de un catálogo discreto (MCP con K=32) mediante decodificación basada en punteros con solo prefill.
- Generación de argumentos con restricciones gramaticales sobre el catálogo, con escape determinista de la entrada.
- Abstención con salida temprana: cero tokens decodificados ante `abstain` o `escalate`, con latencia mínima.
- Garantía estructural de 0,00 % de alucinación fuera del catálogo (el puntero solo indexa candidatos presentes).
- Soporte de tool calling y de protocolo MCP en el dominio entrenado (plantillas `server + op + k=v`).
- Capacidad de adaptación a dominios verticales (GUI de escritorio, dispositivos de hogar inteligente, habilidades robóticas) retrenando el cabezal de 2,04 MB o con LoRA sobre el backbone.
- Multilingüismo limitado: el checkpoint está entrenado únicamente en inglés templado pese a las etiquetas del repositorio.

## Casos de uso

- **Enrutado de llamadas MCP en agentes de edge**: dado un catálogo de K=32 servidores y operaciones, el modelo selecciona en una sola pasada de prefill la operación solicitada y emite sus argumentos restringidos por gramática; su tamaño de 0,3 B permite ejecutarlo en local sin GPU dedicada.
- **Control de hogar inteligente**: con la receta de adaptación LoRA y el cabezal sin congelar, alcanza 98,33 % de acierto en el Benchmark #1 del proyecto sobre dispositivos de un catálogo propio, con latencias muy reducidas al evitar la decodificación en los casos de abstención.
- **Filtro de seguridad previo a ejecución**: como el modelo puede abstenerse con cero tokens generados y decide en la fase de prefill, se puede usar como primera barrera para rechazar consultas fuera de dominio antes de invocar herramientas reales, reduciendo coste frente a un router autoregresivo.
- **Control de GUI de escritorio en automatización**: se pueden entrenar catálogos de controles y acciones de escritorio para que el modelo señalice el widget y emita los parámetros en una sola pasada; el bajo tamaño encaja en entornos de cliente sin red.
- **Automatización de habilidades robóticas discretas**: catálogo de habilidades con argumentos primitivos planos; la naturaleza estructurada del puntero evita seleccionar habilidades inexistentes (0,00 % fuera de catálogo).
- **Asistente de comandos en pipelines internos**: para APIs internas documentadas como catálogo, el modelo puede actuar como traductor de peticiones en lenguaje natural templado a la llamada correspondiente, sirviendo como base de bajo coste para prototipos antes de pasar a un modelo grande.
- **Prototipado de routers de herramientas en entornos con presupuesto de memoria**: la variante MLX 4-bit (169 MiB) permite ejecutar el modelo en Mac y dispositivos Apple con un consumo de memoria mínimo para proyectos de investigación.

## Benchmarks y rendimiento

La model card aporta mediciones internas y de evaluación de distribución fuera del entrenamiento (BFCL v3 live), aunque no publica una tabla de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible.

| Evaluación | Parámetro | Resultado |
|---|---|---|
| MCP interno (K=32) | Alucinación fuera de catálogo | 0,00 % |
| MCP interno (K=32) | Error de vecino cercano | 0,00 % |
| MCP interno (K=32) | Abstención en frío en L4 vs ejecución en frío | 15,6 × más rápida |
| MCP interno (K=32) | Abstención en caliente vs AR+GBNF (0,3B y 4B) | 3,05×–3,42× más rápida |
| BFCL v3 live (n=2.190, mean K=2,93) | Cobertura de ejecución por defecto | 0,6 % |
| BFCL v3 live | AUROC con puntuación única | 0,32–0,54 |
| BFCL v3 live (TEST, n=1.122) | Cobertura p_exec@FPR<=5 % | 3,7 % (con 51,2 % de riesgo de error) |
| BFCL v3 live | AURC | 0,57–0,62 (frente a 0,61 de aceptar todo) |
| BFCL v3 live | Top-1 de puntero sin puerta | 66,3 % (frente a 42,1 % aleatorio) |
| Benchmark #1 hogar inteligente (LoRA + cabezal sin congelar, MLX 4-bit) | Alcanza | 98,33 % / 98,4 % |

## Requisitos de hardware

- **VRAM estimada para inferencia**: no hay cifras de VRAM explícitas en la información disponible. Para un backbone de 361,6 M de parámetros, una carga en FP16 ronda aproximadamente 0,7 GB de pesos; en cuantización 4-bit el paquete MLX del proyecto ocupa 169 MiB, lo que sugiere un consumo total inferior a 1 GB.
- **GPU recomendadas**: L4 (mediciones aportadas en la card para la comparativa de latencia de abstención en frío); A100 en la ablation de QAT. Para el tamaño 0,3B cabe con holgura en cualquier GPU moderna de consumo.
- **Cabeza en GPU consumer**: sí, en GPU integrada y discreta de consumo (RTX 3060, RTX 4090, Apple Silicon), y también en dispositivos CPU/NPU de edge.
- **Opciones de despliegue**: librería transformers; paquete MLX 4-bit para Apple Silicon; soporte de cuantización W4A16 QAT en el flujo de entrenamiento; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no están documentadas en la información disponible.
- **Latencia y throughput estimados**: no se publican valores absolutos en ms/token; solo ratios relativos (15,6× abstención en frío en L4, 3,05×–3,42× abstención en caliente frente a AR+GBNF).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bask2021/pointer-slot-decoding-0.3b-mcp | 361,6 M (backbone) + 2,04 MB de cabezal | No disponible | Top-1 de puntero 66,3 % en BFCL v3 live sin puerta; 0,00 % fuera de catálogo en dominio | Apache-2.0 | Hugging Face (repo principal), ModelScope, paquete MLX 4-bit |
| taobao-mnn/MNN-Pocket-0.3B (modelo base) | 361,6 M | No disponible | No disponible en la información proporcionada | Apache-2.0 | Hugging Face |
| Router autoregresivo con gramática (AR+GBNF) | Depende del modelo | Depende del modelo | Abstención en caliente 3,05×–3,42× más lenta que PSD | No aplica | No aplica |
| Otros routers de herramientas de tamaño comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **No es un enrutador conversacional listo para uso general**: fue entrenado solo con 2.400 consultas sintéticas en inglés templado, sin chino, sin corpus conversacional abierto y con argumentos primitivos planos. Fuera de dominio el rendimiento se degrada de forma severa.
- **Rendimiento fuera de dominio muy bajo**: en BFCL v3 live la cobertura de ejecución por defecto cae al 0,6 %, el AUROC se sitúa entre 0,32 y 0,54, y recalibrar el umbral no recupera precisión utilizable (3,7 % de cobertura a 51,2 % de riesgo de error). El AURC (0,57–0,62) apenas supera el de aceptar todo (0,61).
- **Sesgos conocidos**: no se documentan análisis de sesgo en la información disponible; el entrenamiento con plantillas sintéticas limita la cobertura lingüística y de expresiones.
- **Alucinación**: la garantía de 0,00 % fuera de catálogo proviene de la propia construcción del puntero, no de una capacidad de razonamiento; el modelo no puede proponer herramientas fuera del catálogo.
- **La seguridad no está garantizada por la garantía de catálogo**: el 0,00 % de alucinación fuera de catálogo no previene invocaciones peligrosas dentro del catálogo (operaciones destructivas o con permisos excesivos). El autor recomienda una capa de política externa para acciones destructivas, rutas y permisos.
- **Limitación de idioma**: el repositorio etiqueta inglés y chino, pero el entrenamiento solo incluye inglés.
- **Requisito de adaptación por dominio**: para uso productivo es necesario aplicar la receta LoRA (r=32, alpha=64) con el cabezal FP32 sin congelar; congelar el cabezal en el flujo de QAT W4A16 cuesta 9,83 puntos porcentuales.
- **Licencia**: Apache-2.0, permisiva para uso comercial, sin restricciones adicionales documentadas.
- **Advertencia de producción**: el modelo no es apto como componente crítico sin adaptación y sin una capa de seguridad externa.

## Enlaces

- [Hugging Face: Bask2021/pointer-slot-decoding-0.3b-mcp](https://huggingface.co/Bask2021/pointer-slot-decoding-0.3b-mcp)
- [Página del proyecto](https://psd.bakeyzhang.dev)
- [Repositorio en GitHub](https://github.com/yes999zc/pointer-slot-decoding)
- [Paper PDF v1.2.4](https://github.com/yes999zc/pointer-slot-decoding/releases/download/v1.2.4/paper_en.pdf)
- [Zenodo DOI](https://doi.org/10.5281/zenodo.25436807)
- [Paquete Apple MLX 4-bit](https://huggingface.co/Bask2021/pointer-slot-decoding-0.3b-mcp-mlx-4bit)
- [Mirror en ModelScope](https://www.modelscope.ai/models/CONG_ZHANG/pointer-slot-decoding-0.3b-mcp)
- [Modelo base: taobao-mnn/MNN-Pocket-0.3B](https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B)
