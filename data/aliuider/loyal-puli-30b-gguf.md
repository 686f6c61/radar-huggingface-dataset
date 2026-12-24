# aliuider/Loyal-Puli-30B-GGUF

## Resumen
Loyal-Puli-30B-GGUF es una conversión cuantizada a formato GGUF del modelo LoyalAI/Loyal-Puli-30B, publicada por el usuario aliuider. Se trata de un modelo de 30B parámetros (27.861.592.576 según los metadatos del Hub) de tipo ternario, con 52 capas y una ventana de contexto de 131K tokens, orientado exclusivamente a generación de texto. El modelo base es Muse Glimmer 1.5 30B de Meta, distribuido por Loyal bajo la licencia No Anthropic License v1.0.

La aportación principal de esta conversión es que conserva los pesos en su formato ternario empaquetado original (unos 1,8 bits por peso) en lugar de recuantizarlos, de modo que todo el modelo cabe en 7,5 GB y puede ejecutarse en GPU de consumo con 8 GB de VRAM. Para ello introduce un tipo de tensor propio, `GGML_TYPE_PULI_T1`, que requiere una bifurcación específica de llama.cpp. Es un ejemplo práctico de cómo los modelos de muy baja precisión permiten desplegar modelos de escala 30B en hardware de portátil.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no se han publicado idiomas soportados ni resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas con proyecciones ternarias empaquetadas (formato `PULI_T1`) |
| Parametros totales | 27.861.592.576 (~27,86B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131K tokens (~131000) |
| Tipos de cuantizacion | Ternario empaquetado `PULI_T1` (1,8125 bits/peso), `Q4_1`, `Q8_0`; embedding 3 bits repaquetado a `Q4_1`; KV cache `q8_0` (por defecto) o `q4_0`; escalas en F16 |
| Idiomas soportados | No disponible |
| Licencia | No Anthropic License v1.0 (NAL); el modelo base Muse Glimmer 1.5 30B de Meta está bajo Apache 2.0 |
| Formato de pesos | GGUF (`Loyal-Puli-30B-PULI_T1.gguf`, 7,5 GB, 1462 tensores) |

Detalles del formato GGUF:

| Aspecto | Detalle |
|---|---|
| Formato ternario | 29 bytes por 128 pesos: 26 bytes de trits en base 3 (5 por byte), 2 bytes de gains de 2 bits empaquetados y 1 uint8 de log scale |
| Tensores auxiliares | `<name>.ref` (escala por fila en F16), `<name>.d` (signo por canal de entrada en F16) y matriz compartida `puli.hadamard` F16 512x512 |
| k_proj y v_proj 4-bit | `Q4_1` |
| v_proj 8-bit | `Q8_0` |
| Cabeza y embedding | `Q4_1` (embedding de 3 bits repaquetado) |
| SHA-256 del archivo | `6a28292e22e044ed2f5a6f61e6824674f3816ef05ff4ed40c29576281edc43a9` |

## Arquitectura y entrenamiento
El modelo base es Muse Glimmer 1.5 30B de Meta, del que esta conversión hereda la arquitectura. Según la model card, Puli es un modelo ternario de 30B con 27,86B parámetros y 52 capas, con una ventana de contexto de 131K tokens. Las proyecciones principales se almacenan en una representación ternaria empaquetada de 29 bytes por 128 pesos (1,8125 bits por peso), lo que reduce drásticamente el tamaño del checkpoint frente a un modelo bf16 equivalente. Algunas capas concretas (k_proj, una parte de v_proj, la cabeza de salida y el embedding) se mantienen en formatos de mayor precisión (`Q4_1` y `Q8_0`) para preservar la fidelidad numérica.

La cuantización no se realiza con las herramientas estándar de llama.cpp: requiere un tipo de tensor nuevo, `GGML_TYPE_PULI_T1`, implementado en una bifurcación del proyecto (`aliuider/llama.cpp`, rama `puli-ternary`). La model card no proporciona datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO del modelo base o del modelo Puli, por lo que todos esos extremos deben considerarse no disponibles.

La validación reportada compara la salida de la bifurcación con el runner de referencia en Python empaquetado junto con los pesos originales: la salida greedy de 16 y 48 tokens es idéntica; los logits sobre el vocabulario completo tienen coseno 0,999928 (11 tokens) y 0,999962 (3649 tokens, más allá de la ventana deslizante), con argmax y top-5 idénticos y una diferencia máxima absoluta de 0,32 sobre logits de hasta 15,8 (nivel de redondeo bf16). En prefill (pp1, pp2, pp17, pp512, pp513) el coseno está entre 0,99992 y 0,99998. No es bit-idéntico por el redondeo bf16 y por las reducciones split-K con atómicas.

## Capacidades
- Generación de texto conversacional en inglés (la model card solo muestra ejemplos en inglés y no lista idiomas soportados).
- Razonamiento con control de esfuerzo: el parámetro `reasoning_strength` del chat template permite modos `high` (por defecto en llama.cpp) y `low` (valor por defecto del runner de referencia).
- Razonamiento interno con etiquetas think en la plantilla de conversación.
- Contexto largo de hasta 131K tokens, con soporte de ventana deslizante.
- Inferencia completamente local en GPU con 8 GB de VRAM.
- Modo CLI (`llama-cli`) y modo servidor HTTP (`llama-server`) con plantilla de chat aplicada automáticamente.
- No tiene capacidades multimodales: la model card indica explícitamente que es solo texto.
- No se documentan tool calling, function calling ni uso de agentes en la información disponible.

## Casos de uso
- Asistente local en portátil con GPU de 8 GB: el modelo cabe completo en VRAM (unos 7,0 GB con KV `q8_0` a 50K de contexto) y genera a unos 23,5 tokens/s en una RTX 5050 Laptop, lo que permite un chat fluido sin ningún servicio en la nube.
- Análisis de documentos largos: con 131K tokens de ventana se pueden cargar informes, expedientes o libros completos en una sola sesión; el prefill a 280-300 tokens/s en la GPU de referencia implica unos minutos de procesado para documentos muy extensos.
- Servidor de API interno: `llama-server` con `-fa on -ctk q8_0 -ctv q8_0` expone una API compatible con OpenAI en una máquina con GPU modesta, suficiente para prototipos, entornos de desarrollo o equipos pequeños.
- Investigación sobre cuantización ternaria: el repositorio y la bifurcación de llama.cpp sirven para estudiar la pérdida de fidelidad numérica del formato `PULI_T1`, la interoperabilidad entre backends y la viabilidad de modelos de 30B en 1,8 bits por peso.
- Razonamiento con profundidad configurable: el parámetro `reasoning_strength` permite usar el modo `low` para tareas sencillas con menos tokens de salida y `high` para problemas complejos, ajustando el compromiso entre latencia y calidad.
- Procesamiento por lotes sin conexión: cada inferencia es totalmente local y determinista salvo los últimos bits de las reducciones atómicas, por lo que resulta adecuado para tareas de generación masiva donde no se desea enviar datos fuera.
- Evaluación comparativa de modelos Puli: al conservar los pesos originales en lugar de recuantizar, esta conversión es la referencia adecuada para medir el efecto de ejecutar Puli en different backends frente al runner de referencia Python.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

Rendimiento de inferencia reportado por el autor en RTX 5050 Laptop (8 GB, CUDA 13.3):

| Metrica | Valor |
|---|---|
| Generación `tg64` | ~23,5 tokens/s |
| Prefill `pp128` | ~280-300 tokens/s |
| Contexto 50K con KV `q8_0` | ~7,0 GB de VRAM, ~955 MiB libres |

La model card advierte de que la GPU del portátil aplica throttling, por lo que las cifras varían entre un 10 % y un 20 % entre ejecuciones.

## Requisitos de hardware
- VRAM: el archivo GGUF ocupa 7,5 GB. Con KV cache `q8_0` y 50K de contexto, la RAM de GPU requerida es de unos 7,0 GB, con ~955 MiB libres en un dispositivo de 8 GB.
- GPU mínima verificada: RTX 5050 Laptop con 8 GB y CUDA 13.3.
- Cabe en GPU de consumo con 8 GB de VRAM. No hay datos para GPUs inferiores.
- Opciones de despliegue: `llama-cli` y `llama-server` de la bifurcación `aliuider/llama.cpp` (rama `puli-ternary`). No se ha publicado compatibilidad con vLLM, Ollama, TGI u otras herramientas.
- Parámetros recomendados por el autor: `-ngl 99` para descargar todas las capas en GPU; `-fa on` con `-ctk q8_0 -ctv q8_0` para contexto largo; `-c 512` para pruebas rápidas y `-c 50000` para contexto extendido. KV `q4_0` ahorra 184 MiB a 50K con un 1,7 % de aumento de perplejidad.
- Latencia y throughput confirmados: ~23,5 tokens/s de generación y ~280-300 tokens/s de prefill en RTX 5050 Laptop.

## Comparativa con modelos similares
No se han encontrado en la información disponible modelos comparables cuantizados en ternario que pueden usarse en la misma tabla. La única referencia directa es el propio modelo base del que procede esta conversión:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loyal-Puli-30B-GGUF (esta ficha) | 27,86B | 131K | GGUF ternario `PULI_T1` + `Q4_1`/`Q8_0` | No Anthropic License v1.0 | Requiere bifurcación de llama.cpp |
| LoyalAI/Loyal-Puli-30B | 27,86B | 131K | Pesos originales (con runner Python de referencia) | No Anthropic License v1.0 | Repositorio de LoyalAI |
| Muse Glimmer 1.5 30B de Meta | No disponible | No disponible | No disponible | Apache License 2.0 | No disponible |

No se dispone de datos de benchmarks para ninguno de los tres modelos dentro de la información proporcionada.

## Limitaciones y advertencias
- No carga en llama.cpp estándar: requiere la bifurcación `aliuider/llama.cpp` (rama `puli-ternary`) con soporte para `GGML_TYPE_PULI_T1`.
- El identificador de tipo 43 de `PULI_T1` puede colisionar con tipos futuros del upstream de llama.cpp.
- No es determinista al bit: el redondeo bf16 y las reducciones split-K con atómicas pueden producir diferencias de 1 ULP incluso con temperatura 0.
- Modelo solo de texto: no tiene capacidades de visión, audio ni multimodalidad.
- No se documentan idiomas soportados; la model card solo muestra ejemplos en inglés.
- Riesgo de alucinación no evaluado: no hay benchmarks de calidad publicados en la información disponible.
- Sesgos no documentados.
- La licencia No Anthropic License v1.0 prohíbe el uso por parte de Anthropic y sus productos (sección 11) e impone requisitos de atribución (sección 10). Cualquier uso comercial debe revisar `LICENSE-NAL.txt`, `LICENSE`, `NOTICE` y `USAGE_POLICY.md` enviados con los archivos GGUF.
- El modelo base Muse Glimmer 1.5 30B de Meta está bajo Apache 2.0, pero esta conversión se distribuye bajo NAL.
- No se implica respaldo alguno por parte de Loyal ni de Meta según la model card.
- 0 descargas y 0 likes en el momento de la consulta: el repositorio no cuenta con validación de la comunidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/aliuider/Loyal-Puli-30B-GGUF
- Modelo base de Loyal: https://huggingface.co/LoyalAI/Loyal-Puli-30B
- Bifurcación de llama.cpp: https://github.com/aliuider/llama.cpp
- Documentación del formato Puli: https://github.com/aliuider/llama.cpp/blob/puli-ternary/docs/puli.md
- Licencia NAL: https://huggingface.co/aliuider/Loyal-Puli-30B-GGUF/blob/main/LICENSE-NAL.txt
- Sitio de Loyal: https://loyal.ai
