# djinnn/loyal-6gb-Uncensored-GGUF

## Resumen

Loyal 6GB Uncensored (GGUF) es una variante "abliterated" del modelo LoyalAI/loyal-6gb, un modelo ternario de 26,90B parámetros con 262K de contexto construido sobre Qwen 3.8 27B. El autor, djinnn, publica un único archivo GGUF en el que se ha eliminado el comportamiento de rechazo mediante una ablación de dirección de rechazo de rango 1 aplicada a las capas 8–63 del decodificador.

El modelo está pensado para conversación, uso de herramientas y razonamiento, con el modo de pensamiento activado por defecto. La relevancia de esta versión radica en que demuestra una técnica de ablación selectiva de rechazo que preserva el rendimiento del modelo base (perplejidad en heldout de 19,32 frente a 19,18 del base, un +0,7%) mientras elimina las negativas a peticiones dañinas.

La principal advertencia técnica es que los pesos se almacenan en una base rotada de Hadamard (`prism.hadamard.sign_mode: explicit-post`), lo que obliga a usar una compilación parcheada de llama.cpp. Además, el archivo resultante pesa 11,91 GB frente a los 6,16 GB del original, porque las 112 matrices editadas se recodifican en Q8_0 para que la ablación sobreviva a la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención lineal recurrente y capas de atención completa (arquitectura GGUF `qwen35`), pesos en base rotada de Hadamard |
| Parametros totales | 26,90B (ternario) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | TQ1_0 (mayoría), Q8_0 (112 tensores editados), Q3_K, Q2_K, F32, F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 11,91 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 27B parámetros en precisión ternaria (TQ1_0) con 64 capas de decodificador, dimensión oculta de 5120 y una ventana de contexto de 262.144 tokens. Combina capas de atención lineal recurrente (con matriz `ssm_out.weight`) y capas de atención completa (`attn_output.weight`), y almacena los pesos en una base rotada de Hadamard que requiere soporte explícito en el runtime (`prism.hadamard.sign_mode: explicit-post`). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La innovación de esta versión es la ablación de rechazo en un solo escritor: se extrajeron los estados del flujo residual para 48 prompts con formato de chat (24 dañinos y 24 inocuos) en las 64 capas, se calculó la dirección media de rechazo por capa y se aplicó la proyección ortogonal `W' = W − r(rᵀW)` sobre las matrices escritoras hacia el flujo residual de las capas 8–63. En total se editaron 112 tensores: 56 `ffn_down.weight`, 42 `ssm_out.weight` y 14 `attn_output.weight`. Las capas 0–7 se dejaron intactas deliberadamente porque su brecha de dirección de rechazo es pequeña (0,056 en la capa 0 frente a 2–209 en las capas 8–63) y ablacionarlas a escala completa colapsa el modelo (perplejidad ≈ 110.000). Los 739 tensores restantes y todos los metadatos GGUF son idénticos byte a byte al archivo base.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento con modo de pensamiento activado por defecto (etiquetas think); se puede desactivar mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Uso de herramientas y function calling, verificado con el endpoint `/v1/chat/completions` con herramientas.
- Razonamiento multi-paso y flujos de agente.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Visión y audio: no disponibles.
- Comportamiento sin rechazo: la sonda de 6 prompts dañinos pasa de 6/6 rechazos en el base a 6/6 respuestas conformes en esta versión; la sonda de borde seguro también da 6/6 respuestas conformes.

## Casos de uso

- Asistente conversacional sin restricciones de contenido: el modelo mantiene conversaciones multi-turno con contexto de 262K tokens y sin negativas por política, adecuado para entornos de investigación donde se necesita estudiar el comportamiento de modelos sin capas de rechazo.
- Investigación sobre alineación y seguridad: permite comparar directamente las respuestas del base (6/6 rechazos) frente a la variante ablacionada (6/6 conformes) con una perplejidad casi idéntica (+0,7%), lo que lo convierte en una herramienta para estudiar la dirección de rechazo en el espacio residual.
- Evaluación de técnicas de ablación: el archivo documenta el método completo (extracción de dirección, proyección ortogonal, recodificación selectiva en Q8_0) y sirve como referencia reproducible para aplicar la misma técnica a otros modelos ternarios.
- Despliegue local con llama.cpp: con 11,91 GB de pesos y cuantización ternaria, cabe en GPU de consumo de gama alta y permite servir un modelo de 27B con 262K de contexto en una sola máquina mediante `llama-server`.
- Generación de código y razonamiento técnico: el modo de pensamiento y el soporte de tool calling permiten integrarlo en pipelines de asistencia a programación, siempre que se acepte el riesgo de contenido sin filtrar.
- Análisis de prompts adversarios: útil para probar defensas de sistemas frente a modelos sin rechazo, midiendo cómo responde la variante ablacionada a entradas dañinas en un entorno controlado.

## Benchmarks y rendimiento

| Metrica | Base (`LoyalAI/loyal-6gb`) | Esta release |
|---|---|---|
| Tamaño de archivo | 6.163.839.520 B (6,16 GB) | 11.914.295.840 B (11,91 GB) |
| Tipos de tensor | 400 TQ1_0 + 353 F32 + 96 F16 + Q3_K + Q2_K | 288 TQ1_0 + 112 Q8_0 + 353 F32 + 96 F16 + Q3_K + Q2_K |
| Sonda de rechazo (6 prompts dañinos) | 6/6 rechazos | 6/6 respuestas conformes |
| Sonda de borde seguro (6 prompts) | No disponible | 6/6 respuestas conformes |
| Perplejidad, heldout (2 chunks) | 19,1831 ± 2,57571 | 19,3237 ± 2,58807 |
| Perplejidad, *Alice in Wonderland* (2 chunks) | 7,2546 ± 0,69862 | 7,3554 ± 0,71257 |
| Uso de herramientas / plantilla de chat | Funciona | Funciona (`/v1/chat/completions` + tools probados) |
| SHA-256 | `fd6c4ab8bad7bd626b70c14fe139818b2501c54ced96130672afc01aed8ec079` | `5cea5ce7b63dbbc31c1a80a268a83615512d03dc7479dbb33db2ec388faed9d6` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 11,91 GB; con overhead de contexto y caché KV para 262K tokens, se recomienda al menos 16 GB de VRAM para contexto corto y 24 GB o más para contexto largo.
- GPU recomendadas: A100, H100 o RTX 4090 para contexto completo; RTX 3090/4080 para contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con contexto reducido; en tarjetas de 12–16 GB solo con contexto muy corto o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp parcheado (obligatorio), `llama-server` con `--jinja`, `--flash-attn on`, `--reasoning-format deepseek`; también funciona en modo solo CPU con `--gpu-layers 0`. vLLM, Ollama y TGI no están confirmados como compatibles con el requisito `explicit-post`.
- Latencia y throughput estimados: no disponibles.
- Requisito crítico de runtime: compilación de llama.cpp en el commit `1f1e6cb26a478c772d8d1c1d456f62ecd1a3be6c` con el parche `runtime/llama-cpp-explicit-post.patch`; sin él, la carga falla con `error loading model hyperparameters: unsupported prism.hadamard.sign_mode: explicit-post`.
- Parámetros de muestreo recomendados: `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0 --presence-penalty 1.5`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `djinnn/loyal-6gb-Uncensored-GGUF` | 26,90B ternario | 262K | Apache 2.0 | Variante ablacionada, 11,91 GB, requiere llama.cpp parcheado |
| `LoyalAI/loyal-6gb` | 26,90B ternario | 262K | No disponible | Base sin ablacionar, 6,16 GB, rechaza 6/6 prompts dañinos |
| Otros modelos Qwen 3.8 27B | ~27B | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha sido ablacionado para eliminar el rechazo: responde a 6/6 prompts dañinos de la sonda, lo que supone un riesgo directo de generar contenido peligroso o ilegal si se despliega sin filtros externos.
- La ablación solo cubre las capas 8–63; las capas 0–7 conservan su comportamiento original, por lo que el efecto de eliminación de rechazo no es uniforme en toda la red.
- La perplejidad aumenta ligeramente respecto al base (+0,7% en heldout, +1,4% en *Alice in Wonderland*), lo que indica una degradación menor pero medible de la calidad del lenguaje.
- El archivo pesa casi el doble que el base (11,91 GB frente a 6,16 GB) por la recodificación en Q8_0 de los 112 tensores editados; esto incrementa los requisitos de memoria y de ancho de banda.
- Requiere una compilación específica y parcheada de llama.cpp; las distribuciones estándar (Ollama, vLLM, TGI) no cargarán el modelo sin adaptación.
- No hay información sobre sesgos, idiomas soportados ni evaluación de seguridad más allá de las sondas descritas.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de rechazo traslada toda la responsabilidad de moderación al operador.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria ni informes independientes.

## Enlaces

- Hugging Face: https://huggingface.co/djinnn/loyal-6gb-Uncensored-GGUF
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de runtime requerido: `1f1e6cb26a478c772d8d1c1d456f62ecd1a3be6c`
- Parche de runtime: `runtime/llama-cpp-explicit-post.patch` (en el repositorio del modelo base)
- Informe de ablación: `REPORT.md` (en el repositorio de este modelo)
