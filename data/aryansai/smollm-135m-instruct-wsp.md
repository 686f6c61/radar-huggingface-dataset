# aryansai/smollm-135m-instruct-wsp

## Resumen

SmolLM-135M-Instruct WSP es una edicion experimental del modelo SmolLM-135M-Instruct de HuggingFaceTB, publicada por el usuario aryansai. No es un modelo entrenado desde cero ni un fine-tuning convencional: es una edicion de espacio de pesos (Weight-Space Programming, WSP) realizada sin gradientes, en la que solo se modificaron 4.608 de los 134.515.008 parametros (el 0,003426 %) mediante la anulacion de columnas selectivas en `mlp.down_proj` de las capas 16, 18, 19 y 25, y el escalado de `layers.12.mlp.down_proj[:, 138]` por 0,2.

El objetivo del experimento es de interpretabilidad mecanicista: comprobar si una intervencion quirurgica en pesos concretos puede reducir bucles de repeticion y mejorar la tasa de parada limpia del modelo base sin degradar su perplejidad. Los resultados publicados muestran mejoras medibles en la tasa de bucles exactos (de 5,08 % a 3,52 %) y en la parada limpia con el token de fin (de 64,84 % a 69,53 %), con un impacto minimo en WikiText-2 (+0,16 % de perplejidad).

Su relevancia es metodologica mas que practica: sirve como caso de estudio reproducible de edicion de pesos sin entrenamiento, con manifiesto de parche y evaluaciones antes/despues incluidas en el repositorio. No debe considerarse una mejora de capacidad del modelo base, ya que SmolLM-135M-Instruct tiene un techo aritmetico muy bajo (1/8 en sumas de un paso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (derivada de SmolLM-135M-Instruct) |
| Parametros totales | 134.515.008 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion posterior via transformers/llama.cpp, no verificada en la model card) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer denso de SmolLM-135M-Instruct, con capas de atencion y bloques MLP con proyecciones `up_proj` y `down_proj`. Sobre ese modelo base, el autor aplica una edicion de espacio de pesos sin gradientes (`torch.no_grad()`): pone a cero 7 columnas de `mlp.down_proj` seleccionadas por su participacion en bucles, en las capas 16, 18, 19 y 25, y escala una columna concreta de la capa 12 (`[:, 138]`) por 0,2. La norma L2 total del delta de pesos es 17,0338, frente a 16,62 de un control aleatorio con el mismo numero de parametros modificados.

No hubo entrenamiento adicional, RLHF ni DPO: el cambio es puramente de edicion de pesos. El autor incluye un control aleatorio de magnitud equivalente para descartar que las mejoras se deban simplemente a la perturbacion de pesos. Los archivos de auditoria (`wsp_patch_manifest.json`, `before_wsp_test.json`, `after_wsp_test.json`, `random_control_test.json`) permiten reproducir la evaluacion.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada del modelo base Instruct.
- Razonamiento aritmetico de un solo paso muy limitado (el modelo base acierta 1/8 en sumas simples como `6 + 4` o `16 + 16`).
- Reduccion de bucles de repeticion exactos respecto al modelo base (5,08 % a 3,52 % en la evaluacion realizada).
- Mejora en la tasa de parada limpia con el token de fin (64,84 % a 69,53 %).
- Mayor adherencia al marcador de formato `####` en GSM8K (73,44 % a 78,91 %).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: el modelo sirve como caso reproducible para estudiar como la edicion de columnas concretas de `down_proj` afecta a comportamientos de bucle y parada, gracias a los archivos de auditoria y al control aleatorio incluidos.
- Estudio de edicion de pesos sin entrenamiento: util para validar metodologias de Weight-Space Programming en modelos pequenos antes de escalar a modelos mayores, comparando el delta L2 y el impacto en perplejidad.
- Evaluacion de tecnicas anti-bucle: permite medir el efecto de intervenciones quirurgicas sobre la tasa de repeticion exacta en generacion conversacional con `n=256` y decodificacion greedy.
- Docencia y formacion: modelo de 135M parametros (0,5 GB en el repositorio) adecuado para demostrar en aula como se inspeccionan y modifican pesos de un transformer sin reentrenar.
- Prototipado de pipelines de evaluacion: los scripts de evaluacion antes/despues y el control aleatorio sirven como plantilla para disenar benchmarks de intervenciones en pesos.
- Analisis de formato y parada en modelos pequenos: util para estudiar por que modelos de 135M fallan en seguir formatos (`####`) y como pequenas ediciones mejoran la adherencia sin cambiar la capacidad aritmetica.
- No recomendado para produccion: la capacidad aritmetica del modelo base (1/8 en sumas de un paso) lo descarta para tareas reales de razonamiento o atencion al cliente.

## Benchmarks y rendimiento

Evaluacion held-out en GSM8K (`n=256`, 5-shot chat, greedy) publicada por el autor:

| Metrica | Antes de WSP | Control aleatorio (4.608 params, `||dW||=16,62`) | Despues de WSP (4.608 params, `||dW||=17,03`) |
|---|---:|---:|---:|
| GSM8K Flexible Acc | 2/256 (0,78 %) | 2/256 (0,78 %) | 4/256 (1,56 %) |
| GSM8K Strict (`####`) Acc | 2/256 (0,78 %) | 2/256 (0,78 %) | 1/256 (0,39 %) |
| Format Marker Rate (`####`) | 73,44 % | 75,39 % | 78,91 % |
| Clean EOS Stop Rate | 64,84 % | 63,67 % | 69,53 % |
| Exact N-Gram Loop Rate | 5,08 % | 5,47 % | 3,52 % |
| Avg Generated Tokens | 109,55 | 109,92 | 102,81 |
| WikiText-2 PPL (65.535 tok) | 27,9094 | 27,9276 | 27,9542 |

La mejora en precision flexible (0,78 % a 1,56 %) es de solo 2 respuestas adicionales sobre 256, por lo que no es estadisticamente significativa. El autor senala que el modelo base acierta 1/8 incluso en sumas de un paso, lo que limita el techo aritmetico.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (134,5M parametros, ~0,5 GB de pesos), aproximadamente 300 MB en fp16 y menos de 200 MB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp/Ollama no verificados en la model card pero plausibles dado el formato Llama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM-135M-Instruct WSP (este) | 134,5M | No disponible | 1,56 % flexible (n=256) | No disponible | Hugging Face |
| SmolLM-135M-Instruct (base) | 134,5M | No disponible | 0,78 % flexible (n=256) | No disponible | Hugging Face |
| SmolLM2-135M-Instruct | 135M | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita al modelo base y a su version SmolLM2, ya que no se dispone de datos de benchmarks de otros modelos de 135M en la informacion proporcionada.

## Limitaciones y advertencias

- Capacidad aritmetica muy limitada: el modelo base acierta 1/8 en sumas de un solo paso; el parche WSP no resuelve este techo.
- La mejora en precision GSM8K (2 respuestas sobre 256) no es estadisticamente significativa.
- La precision estricta con `####` empeora (0,78 % a 0,39 %), aunque la tasa de marcador de formato mejora.
- La perplejidad en WikiText-2 aumenta ligeramente (+0,16 %), lo que indica una pequena degradacion del modelado de lenguaje.
- Licencia no disponible: no se puede confirmar si permite uso comercial; debe verificarse en el modelo base antes de cualquier uso en produccion.
- Idiomas no disponibles: no se puede confirmar el soporte multilingue.
- Modelo experimental de investigacion: descargas 0 y likes 0 en el momento de la consulta; no hay evidencia de uso en produccion.
- Riesgo de alucinacion alto por el tamano del modelo (135M) y su limitada capacidad de razonamiento.
- Longitud de contexto no disponible: no se puede planificar su uso en conversaciones multi-turno largas.
- No apto para produccion en tareas de razonamiento, atencion al cliente o generacion de codigo.

## Enlaces

- Hugging Face: https://huggingface.co/aryansai/smollm-135m-instruct-wsp
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM-135M-Instruct
- Blog de referencia sobre Weight-Space Programming: https://rikiyat.github.io/blog/weight-space-programming/
