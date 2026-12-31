# braindecode/mtm-pretrained

## Resumen

MtM (Multi-session Neural Dynamics Transformer) es un modelo fundacional preentrenado para el análisis de actividad neuronal intracortical a resolución de un solo pico (single-spike). Lo desarrolla el equipo del International Brain Laboratory en colaboración con investigadores de Columbia y Flatiron Institute (Hurwitz, Paninski, Dyer y otros), y este repositorio de `braindecode` distribuye el checkpoint preentrenado (`model_best.pt`) junto con su configuración, extraído del repositorio original `ibl-foundation-model/multi-NDT2-MtM-34-sessions`.

El modelo resuelve el problema de la transferencia entre sesiones y entre sujetos en registros electrofisiológicos: en lugar de entrenar un modelo por sesión, se preentrena sobre 34 sesiones del IBL para aprender una representación común de la dinámica neuronal que luego puede adaptarse con pocos datos a nuevas sesiones o tareas. Es relevante ahora porque forma parte del esfuerzo por llevar los modelos fundacionales a neurociencia, y porque se integra en la librería `braindecode` (PR `braindecode/braindecode#2112`) para su uso directo en pipelines de decodificación de señales cerebrales.

El checkpoint ocupa 768,14 MB y contiene 96 claves, de las que 94 coinciden con la arquitectura `MtM` de `braindecode`. La arquitectura es un transformer de tipo NDT2 (Neural Data Transformer 2) adaptado a spikes intracorticales, con entrada de 96 canales, salida de 2 clases y ventana de 100 muestras a 50 Hz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone NDT2-MtM) para spikes intracorticales; `braindecode.models.MtM` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada: 100 muestras a 50 Hz, ~2 s; `n_times=100`, `sfreq=50`) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `model_best.pt` en FP32/BF16 no especificado) |
| Idiomas soportados | no disponible (modelo de neurociencia, no textual) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model_best.pt`, 768,14 MB); no se distribuye safetensors ni GGUF |
| Entrada | 96 canales (`n_chans=96`) |
| Salida | 2 salidas (`n_outputs=2`) |
| Repositorio | `braindecode/mtm-pretrained` |
| Tamaño del repo | 0,8 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura NDT2 (Neural Data Transformer 2), un transformer diseñado para datos de spikes intracorticales con resolución de un solo pico. La rama MtM ("Multi-session Transformer / Masked Token Modeling") añade un objetivo de modelado enmascarado sobre tokens neuronales, de forma que el modelo aprende a reconstruir actividad neuronal oculta a partir del contexto circundante. El backbone está preentrenado sobre 34 sesiones del International Brain Laboratory (IBL), lo que le permite capturar dinámicas neuronales compartidas entre sesiones y sujetos.

El checkpoint contiene 96 claves de las que 94 coinciden con la arquitectura `MtM` de `braindecode`. Las 4 claves ausentes corresponden a la cabeza de tarea y a buffers no preentrenados: `rate_layer.weight`, `rate_layer.bias`, `final_layer.weight` y `final_layer.bias`. Esto significa que el modelo se publica como backbone general y que la cabeza de clasificación debe inicializarse o ajustarse para la tarea concreta de decodificación. No se especifican en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicó RLHF o DPO (no aplica en este dominio).

## Capacidades

- Modelado de dinámica neuronal a resolución de un solo pico en registros intracorticales (96 canales).
- Representación de actividad neuronal con ventana de 100 muestras a 50 Hz (~2 s).
- Preentrenamiento multi-sesión (34 sesiones IBL) que permite adaptación con pocos datos a nuevas sesiones o sujetos.
- Uso como backbone para tareas de decodificación (clasificación binaria con `n_outputs=2`) mediante ajuste de la cabeza de tarea.
- Capacidad de transferencia entre sesiones y sujetos del mismo dominio electrofisiológico.
- No es un modelo de lenguaje: no tiene soporte de tool calling, function calling, agentes, razonamiento textual ni capacidades multilingües.

## Casos de uso

- Decodificación de comportamiento en tiempo real: el backbone preentrenado puede adaptarse con ajuste fino ligero para clasificar estados conductuales (por ejemplo, dirección de movimiento) a partir de spikes, aprovechando la ventana de 2 s (`sfreq=50`, `n_times=100`).
- Investigación en sistemas de interfaz cerebro-ordenador (BCI): como primer paso para construir decodificadores intracorticales en experimentos animales o clínicos con 96 electrodos.
- Transferencia entre sesiones: cargar el checkpoint `model_best.pt` en `braindecode.models.MtM` y ajustar la cabeza de clasificación sobre una sesión nueva con muchos menos datos que entrenando desde cero.
- Análisis offline de grabaciones IBL: usar el modelo como extractor de representaciones de spikes para clasificar ensayos o detectar patrones de dinámica neuronal.
- Benchmarking metodológico: servir de referencia preentrenada para comparar arquitecturas de decodificación neuronal en `braindecode`.
- Pipeline de investigación reproducible: integrar `load_pretrained_with_converter("mtm", repo_or_path="braindecode/mtm-pretrained")` en notebooks y scripts de validación para garantizar la carga exacta de pesos.
- Detección de anomalías en registros neuronales: usar el modelo como base para reconstruir actividad y detectar artefactos o disparos anómalos en grabaciones intracorticales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio únicamente detalla la verificación de conversión de pesos (94/98 claves coincidentes, ninguna clave inesperada), no métricas de precisión, F1 ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un checkpoint de 768,14 MB en FP32/BF16, la inferencia cabe con holgura en aproximadamente 1–2 GB de VRAM; no se dispone de cifras oficiales.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con ≥4 GB de VRAM es suficiente; no se requieren H100/A100 para inferencia.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y superiores; no se proporcionan latencias medidas.
- Opciones de despliegue: integración nativa con `braindecode` y `neuraltrain` (conversor `mtm`) mediante `load_pretrained_with_converter`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han encontrado comparativas directas en la información proporcionada. A continuación se recogen las alternativas relevantes del dominio de modelos fundacionales neuronales, con los datos disponibles:

| Modelo | Enfoque | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| MtM (`braindecode/mtm-pretrained`) | Transformer NDT2 para spikes intracorticales (IBL, 34 sesiones) | 96 canales, ventana de 100 muestras a 50 Hz | MIT | Checkpoint `model_best.pt` en Hugging Face |
| `ibl-foundation-model/multi-NDT2-MtM-34-sessions` | Checkpoint original del que deriva este | Mismo dominio y ventana | MIT | Hugging Face (repositorio upstream) |
| `colehurwitz/IBL_MtM_model` | Código de entrenamiento y definición del modelo | Mismo dominio | MIT | GitHub |

No se dispone en la información recibida de métricas comparativas de rendimiento entre estas opciones ni con otros modelos fundacionales de neurociencia (por ejemplo, POYO o Neuroformer), por lo que no se incluyen números.

## Limitaciones y advertencias

- Sesgos conocidos: entrenado exclusivamente sobre 34 sesiones del IBL; puede presentar degradación en registros de otros laboratorios, especies o configuraciones de electrodos distintas.
- Riesgo de alucinación: no aplica como tal, pero la reconstrucción de actividad enmascarada puede producir predicciones plausibles y artificiales que no correspondan a dinámica neuronal real.
- Limitaciones de contexto o idioma: no es un modelo lingüístico; los campos de idiomas y benchmarks son no disponibles. La ventana de entrada está limitada a 100 muestras a 50 Hz (~2 s).
- Restricciones de licencia: licencia MIT, por lo que permite uso comercial y modificación, pero debe conservarse el aviso de copyright y la atribución de la licencia MIT; además, la licencia del repositorio upstream (`colehurwitz/IBL_MtM_model`) es también MIT según la model card.
- Caveats de producción: el checkpoint carece de las 4 claves de la cabeza de tarea (`rate_layer`, `final_layer`); es obligatorio inicializar o ajustar la cabeza antes de usar las salidas. No se proporcionan métricas de rendimiento que permitan garantizar precisión en producción. El repositorio no ofrece conversion a safetensors ni versiones cuantizadas.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/mtm-pretrained
- Checkpoint original: https://huggingface.co/ibl-foundation-model/multi-NDT2-MtM-34-sessions
- Repositorio upstream: https://github.com/colehurwitz/IBL_MtM_model
- Paper (arXiv): https://arxiv.org/abs/2407.14668
- PR de integración en braindecode: `braindecode/braindecode#2112` (`braindecode.models.MtM`)
