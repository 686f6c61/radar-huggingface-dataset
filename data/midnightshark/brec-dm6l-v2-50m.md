# Midnightshark/BReC-DM6L-v2-50M

## Resumen

BReC-DM6L-v2-50M es un modelo de lenguaje de segunda generación desarrollado por Midnightshark, identificado internamente como `v0.18.0-dm6l-v2-50m`. Se trata de un modelo byte-recurrente híbrido de 6 capas ("Byte-Recurrent Dual-Memory Hybrid") que combina atención con ventana deslizante, mecanismos DeltaNet y una memoria condicional hasheada denominada VectorizedEngram. Con 60,69 millones de parámetros totales (51,59 millones activos en entrenamiento), está diseñado específicamente para modelado de lenguaje a nivel de byte con contexto largo y bajo coste de estado.

La relevancia del modelo reside en su enfoque arquitectónico: sustituye la tokenización tradicional por procesamiento byte a byte, incorpora atención híbrida con mecanismos de decaimiento selectivo (FG2-GDN2-Neg) y añade memoria de n-gramas hasheada con coste O(1) y sin crecimiento de KV por token. Esto permite mantener un estado fijo de aproximadamente 9 KB para la memoria Engram y un KV cache de 8 KB de solo 2.242 KB, muy por debajo de un transformer denso equivalente.

El modelo fue preentrenado en una única pasada sobre 1.500 MB de datos (aproximadamente 0,51 mil millones de tokens) con contexto estrictamente limitado a 2 KB, en un único Apple Mac Studio M4 Max con 4,24 GB de RAM pico y 9,88 horas de entrenamiento. Es un modelo de investigación de escala pequeña, no un asistente conversacional de producción, y su uso previsto es la experimentación con arquitecturas recurrentes híbridas y memoria condicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-Recurrent Dual-Memory Hybrid (6 capas); atención con ventana deslizante, DeltaNet, FG2-GDN2-Neg y VectorizedEngram |
| Parametros totales | 60.688.593 (60,43 M en inferencia) |
| Parametros activos | 51,00 M en inferencia (51,59 M en entrenamiento); no es MoE, la diferencia se debe a parámetros de memoria dispersa |
| Longitud de contexto | Entrenamiento: <= 2 KB; evaluación: hasta 16 KB (8x contexto de entrenamiento); demo interactiva: 32 KB |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente BF16/FP32; no se documentan GGUF ni otras) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch); incluye `config.json`, `tokenizer.json` y módulo `brec_dm6l_v2_torch.py` |

## Arquitectura y entrenamiento

La arquitectura es un híbrido de 6 capas que combina atención con ventana deslizante (sliding-window attention) con mecanismos de atención lineal tipo DeltaNet. La innovación principal de la versión v2 es el módulo FG2-GDN2-Neg con configuración 8x32: un mecanismo de borrado por canal desacoplado con $b_t \in (0, 2)$, lo que permite valores propios negativos para intercambios e inversiones de estado, junto con escritura $w_t \in (0, 1)$, decaimiento escalar e inversión WY exacta con block-doubling de $C=32$. Adicionalmente incorpora dos instancias de VectorizedEngram (tras `global2` y `global4`, 24+24), una memoria condicional hasheada de 2/3-gramas con coste O(1), claves y valores desacoplados (`w_k`/`w_v`) y gating de contexto insesgado, que añade 9,4 M de parámetros de búsqueda dispersa y un estado fijo de 9 KB sin crecimiento de KV por token.

El entrenamiento se realizó en una única pasada sobre 1.500 MB (aproximadamente 0,51 mil millones de tokens) con contexto estrictamente <= 2 KB, en un Apple Mac Studio M4 Max con 4,24 GB de RAM pico y 9,88 horas. No se documenta uso de RLHF, DPO ni ajuste por instrucciones en este checkpoint base (existe una variante Instruct separada). La tokenización es a nivel de byte, lo que elimina el vocabulario fijo y permite procesar cualquier secuencia de bytes.

## Capacidades

- Modelado de lenguaje a nivel de byte: predice el siguiente byte sin tokenizador, lo que permite manejar texto, código y datos binarios arbitrarios.
- Generación de código: los benchmarks muestran BPB competitivo en dominios de código (0,6081 en Code 2K, 0,4522 en Code 16K).
- Razonamiento algorítmico: 99,5% de precisión en identificación algorítmica zero-leak (199/200) sobre el conjunto de 1.500 MB.
- Memoria de contexto largo: mantiene rendimiento hasta 16 KB (8x su contexto de entrenamiento) y demos interactivas a 32 KB.
- Recuperación de passkeys: capacidad de recordar claves numéricas en contexto (BPB 1,46 en 1K y 1,80 en 8K).
- Memoria condicional de n-gramas: el módulo Engram permite recuperación asociativa O(1) sin crecimiento de estado.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni capacidades multimodales (visión, audio).
- Capacidad multilingüe limitada al inglés según la model card.
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso

- Investigación en arquitecturas recurrentes híbridas: el modelo sirve como banco de pruebas reproducible (entrenamiento en 9,88 horas en un solo equipo) para estudiar atención lineal, DeltaNet y memoria condicional hasheada frente a transformers densos.
- Modelado de lenguaje a nivel de byte: útil para tareas donde la tokenización es problemática (código con indentación significativa, datos binarios, secuencias sin espacios), ya que procesa bytes directamente.
- Evaluación de memoria de contexto largo: con soporte hasta 16 KB y demos a 32 KB, permite experimentar con recuperación de información en ventanas extendidas respecto al entrenamiento.
- Generación de código asistida en entornos de investigación: el BPB en dominios de código (0,4522 a 16K) lo hace adecuado para prototipos de autocompletado o continuación de fragmentos, no para producción.
- Recuperación de passkeys y tareas de memoria asociativa: su rendimiento en passkey48 (BPB 1,46/1,80) lo hace útil para estudiar mecanismos de memoria en modelos pequeños.
- Educación e investigación académica: al ser Apache 2.0 y ejecutable en hardware de consumo (Apple Silicon), es adecuado para cursos y experimentos de bajo presupuesto sobre arquitecturas híbridas.
- Análisis de eficiencia de estado: su KV cache fijo de 2.242 KB a 8 KB (6,45x menor que un denso de 18M) lo convierte en un caso de estudio para despliegues con memoria restringida.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación `eval_v2` idéntica entre v1 y v2, 1.500 MB):

| Metrica | v1 (BReC-DM6L-50M) | v2 (BReC-DM6L-v2-50M) | Delta |
|---|---|---|---|
| Code 2K Full BPB | 0,6147 | 0,6081 | -1,07% |
| Code 8K (512 KB matched) | 0,4825 | 0,4763 | -1,28% |
| Code 16K (8x contexto) | 0,4597 | 0,4522 | -1,63% |
| Edu 2K Full BPB | 1,1801 | 1,1732 | -0,58% |
| Zero-Leak 1500M Algo ID | 99,0% | 99,5% (199/200) | +0,5% |
| Passkey48 Digit BPB (1K / 8K) | 1,99 / 2,02 | 1,46 / 1,80 | -26,8% / -11,0% |
| WikiText-103 BPB (externo) | 1,4668 | 1,4397 | -0,0271 |
| ARC-Easy ByteNorm | 35,7% | 37,0% | +1,3% |
| PIQA-1k | 56,5% | 58,1% | +1,6% |
| HellaSwag-1k Norm | 34,3% | 34,7% | +0,4% |
| KV cache 8 KB | 2.233 KB | 2.242 KB | +9 KB fijo |
| Decode BF16 8K en M4 Max | 848 tok/s | 824 tok/s (24,3 ms prefill) | -2,8% |

Nota honesta del autor: en tareas OOD de `var_trace` el modelo alcanza 100% a 18M-v2, pero a 50M tanto v1 (16,0%) como v2 (13,5%) muestran atajos de atención por capacidad en cadenas de 7-9 saltos no vistas, pese a su 99,5% de precisión ID.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en BF16 ocupa aproximadamente 120 MB (60,69 M parámetros x 2 bytes); en FP32 unos 240 MB. El estado de inferencia añade ~9 KB fijos de Engram y el KV cache (2.242 KB a 8 KB de contexto).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor lo ejecuta en Apple Mac Studio M4 Max. Funciona en RTX 4090, A100, H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, etc.) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con el módulo `brec_dm6l_v2_torch.py` incluido en el repo; motor `StaticBReCDM6LV2TorchEngine` con `global_cap` configurable. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 824 tok/s en decodificación BF16 a 8K de contexto en M4 Max, con 24,3 ms de prefill. Diferencia máxima verificada entre PyTorch y MLX de 5,34e-5.

## Comparativa con modelos similares

No se dispone de comparativas directas con modelos de la misma categoría (byte-recurrentes híbridos de ~50 M) en la información proporcionada. La comparación más directa es con su generación anterior:

| Modelo | Parametros | Contexto | Code 16K BPB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BReC-DM6L-v2-50M | 60,69 M | 2 KB train / 16 KB eval | 0,4522 | Apache 2.0 | Hugging Face |
| BReC-DM6L-50M (v1) | ~60 M (no confirmado) | 2 KB train | 0,4597 | Apache 2.0 | Hugging Face |
| Transformers densos ~50-60 M | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no está diseñado para conversación ni seguimiento de instrucciones; para ello existe la variante Instruct separada.
- Contexto de entrenamiento muy corto (<= 2 KB): aunque evalúa hasta 16 KB, el rendimiento en contextos largos no está garantizado y depende del mecanismo de memoria.
- Atajos de atención en cadenas largas: en tareas OOD de 7-9 saltos, la precisión cae al 13,5% pese al 99,5% en distribución, lo que indica limitaciones de capacidad.
- Solo inglés: la model card declara únicamente `en`; el procesamiento byte a byte no garantiza buen rendimiento multilingüe.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar contenido plausible pero incorrecto; su escala pequeña agrava este riesgo.
- Sesgos: no se documentan evaluaciones de sesgo; el dataset de entrenamiento (1.500 MB no especificado en composición) puede introducir sesgos no medidos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es de investigación y no se recomienda para producción sin validación adicional.
- Sin soporte documentado de tool calling, agentes ni multimodalidad.
- Ecosistema limitado: solo PyTorch nativo; no hay integración con vLLM, llama.cpp, Ollama ni TGI, lo que dificulta su despliegue estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Midnightshark/BReC-DM6L-v2-50M
- GitHub: https://github.com/Mid-NIGHTSHARK/BReC-DM6L
- Variante Instruct: https://huggingface.co/Midnightshark/BReC-DM6L-v2-50M-Instruct
- Generación anterior (v1): https://huggingface.co/Midnightshark/BReC-DM6L-50M
- Demo interactiva Colab (32 KB): https://colab.research.google.com/github/Mid-NIGHTSHARK/BReC-DM6L/blob/main/export/BReC_DM6L_v2_50M_Demo.ipynb
