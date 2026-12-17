# harxinii/adaption_indian_sms_scam_detection

## Resumen

`harxinii/adaption_indian_sms_scam_detection` es un adaptador LoRA (PEFT) entrenado mediante ajuste supervisado (SFT) sobre el modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `harxinii` y ha sido generado con AutoScientist de Adaption Labs, una plataforma que automatiza el ajuste fino de modelos. El adaptador está orientado a la detección de estafas por SMS en el contexto indio, con soporte declarado para inglés, hindi y tamil.

El artefacto no es un modelo completo: pesa unos 0,1 GB, se distribuye como adaptador LoRA y contiene únicamente los pesos entrenables (rango 32, alpha 64), por lo que requiere cargar el modelo base Qwen3.5-2B para funcionar. La relevancia actual reside en que ejemplifica el patrón de adaptación ligera y de bajo coste sobre modelos fundacionales pequeños para tareas verticales de clasificación y moderación de contenido, algo especialmente útil en mercados con alta incidencia de fraude por mensajería.

No se dispone de información sobre el pipeline de inferencia ni de resultados de benchmarks estándar. La única métrica publicada es una tasa de victoria del 48 % frente al modelo base en un dominio general, lo que sugiere un efecto neutro o ligeramente inferior en capacidad general tras el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-2B; no disponible el detalle exacto de la arquitectura del base |
| Parametros totales | No disponible (adaptador de 0,1 GB; el base es de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos del adaptador se guardan en FP32 sin cuantizar |
| Idiomas soportados | en, hi, ta |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con SFT en precisión mixta BF16, manteniendo los pesos LoRA entrenables como FP32 máster y guardándolos directamente en FP32 sin cuantización. La configuración de LoRA usa rango `lora_r=32`, `lora_alpha=64`, `lora_dropout=0` y aplica los módulos entrenables `k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj`. El entrenamiento emplea 5 épocas, batch size máximo, learning rate 1e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01 y `max_grad_norm=1`. El formato de datos es de chat y `train_on_inputs=false`.

Los datos de entrenamiento consisten en 3.090 filas adaptadas con una distribución de dominios muy sesgada hacia finanzas personales (40 %) y tecnología (27 %), seguida de gobernanza (8 %), corporativo-negocio (7 %), legal (3 %), how-to (3 %), ciencia (3 %), código (3 %), educación académica (2 %), escritura-edición-comunicación (2 %), carrera-lugar de trabajo (2 %) y lengua (1 %). No se detalla el número de tokens ni la composición exacta del dataset `indian_sms_scam_detection` más allá de estas proporciones.

## Capacidades

- Generación de texto en formato de chat sobre el modelo base Qwen3.5-2B.
- Clasificación y detección de estafas en mensajes SMS del contexto indio, tarea principal del adaptador.
- Soporte multilingüe declarado para inglés, hindi y tamil.
- Al ser un adaptador LoRA, hereda las capacidades del base (razonamiento, código, matemáticas) aunque el ajuste puede degradarlas ligeramente en dominios generales.
- No se documenta soporte explícito de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), visión ni audio.

## Casos de uso

- Filtrado de SMS fraudulentos en pasarelas de mensajería: el adaptador clasifica mensajes entrantes y marca posibles estafas antes de que lleguen al usuario, aprovechando el ajuste específico sobre el dataset de estafas indias.
- Moderación en aplicaciones de banca móvil: integrado en el backend, revisa notificaciones o SMS reenviados por el usuario para alertar de intentos de phishing financiero, dado el peso del dominio personal-finance en el entrenamiento (40 %).
- Detección de fraude en operadores de telecomunicaciones: análisis por lotes de grandes volúmenes de SMS para identificar patrones de estafa y alimentar sistemas de bloqueo.
- Soporte a usuarios en hindi y tamil: el soporte multilingüe permite clasificar mensajes en esos idiomas sin traducir previamente, algo relevante en el mercado indio.
- Investigación en seguridad: como punto de partida para estudiar la eficacia del ajuste LoRA en tareas de detección de fraude con modelos de 2B.
- Prototipado de clasificadores de texto en producción: el tamaño reducido del adaptador (0,1 GB) facilita el despliegue junto al base en entornos con VRAM limitada.
- Generación de datos etiquetados: usar el adaptador para preetiquetar SMS y acelerar la construcción de nuevos conjuntos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica publicada es la tasa de victoria frente al modelo base:

| Dominio | Tasa de victoria vs. modelo base |
|---|---|
| general | 48 % |

No se proporcionan métricas específicas de la tarea de detección de estafas (precisión, recall, F1) ni del conjunto de test in-distribution.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade ~0,1 GB; el modelo base Qwen3.5-2B en BF16 requiere aproximadamente 4-5 GB de VRAM, y en cuantización de 4 bits puede bajar a ~1,5-2 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. En consumer GPU cabe holgadamente en RTX 3060/4060 en cuantización de 4 bits.
- Opciones de despliegue: transformers + peft (según el ejemplo de la model card), con fusión de pesos mediante `merge_and_unload`; también compatible con vLLM, llama.cpp u Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| harxinii/adaption_indian_sms_scam_detection | Adaptador LoRA sobre Qwen3.5-2B (0,1 GB) | No disponible | Tasa de victoria 48 % vs base en general | other | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Referencia base | No disponible en la información | Hugging Face |
| Adaptadores LoRA similares para clasificación de SMS | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de información suficiente para comparar con alternativas concretas de detección de estafas por SMS. La comparación más directa es con el modelo base Qwen3.5-2B, del que el adaptador hereda arquitectura y capacidades.

## Limitaciones y advertencias

- El adaptador se ha entrenado con solo 3.090 filas, lo que limita su generalización a dominios y estilos de mensaje no representados.
- La distribución de datos está muy sesgada hacia finanzas personales (40 %) y tecnología (27 %), por lo que el rendimiento en otras categorías puede ser pobre.
- La tasa de victoria del 48 % frente al base en dominio general indica que el ajuste no mejora (y posiblemente degrada ligeramente) las capacidades generales del modelo.
- No se publican métricas específicas de la tarea (precisión, recall, F1), por lo que no es posible evaluar su fiabilidad real en producción.
- Riesgo de alucinación y falsos positivos/negativos inherente a un modelo de 2B ajustado con datos limitados.
- La licencia es "other" y no se detallan sus términos; es necesario revisar las condiciones antes de un uso comercial.
- El adaptador requiere cargar el modelo base Qwen3.5-2B, cuyas condiciones de licencia también aplican.
- No se documenta el pipeline de inferencia ni la longitud de contexto soportada.
- El soporte multilingüe se limita a en, hi y ta; otros idiomas del contexto indio no están cubiertos.

## Enlaces

- Hugging Face: https://huggingface.co/harxinii/adaption_indian_sms_scam_detection
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Adaption Labs: https://adaptionlabs.ai
