# darioooooo0o/Muse-Glimmer-1.5-30B-Frank-NL

## Resumen

Muse-Glimmer-1.5-30B-Frank-NL es una cuantizacion mixta de precision del modelo base meta-models/Muse-Glimmer-1.5-30B realizada por el usuario darioooooo0o con la libreria Frank en modo `near-lossless` (commit a1cb997). El resultado es un unico contenedor `model.frk1` de 23,57 GB (frente a 59,55 GB en BF16, una reduccion de 2,53x) que combina FP8-row en capas de atencion y capas extremas con NVFP4 en las MLP internas y compensadores residuales BF16 basados en SVD.

El objetivo es reducir el coste de almacenamiento y memoria manteniendo una fidelidad de distribucion casi exacta respecto al profesor BF16: la model card reporta una KL media de 8,21 mnat frente a 19,80 mnat de AWQ-W4A16, un Top-1 del 97,40% y cero "confident flips" (>=1 nat) en las seis dominios de evaluacion y en una trayectoria agente de 100 turnos. Es relevante porque ofrece una alternativa cuantizada compatible con Marlin PTX y con un flujo de despliegue en vLLM.

No obstante, conviene tener en cuenta que el repositorio tiene 0 descargas y 0 likes, la licencia figura como `other` sin texto explicito, y la informacion publica del modelo base (parametros activos, contexto, idiomas) no esta disponible en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (derivada del modelo base); esquema de cuantizacion mixta Frank FRK1 con atencion FP8-row y MLP NVFP4 |
| Parametros totales | No disponible en la informacion proporcionada (el nombre del modelo indica 30B; el modelo base es meta-models/Muse-Glimmer-1.5-30B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8-row (atencion Q/K/V/O y `output_gate_proj`, capas L0 y L51); NVFP4 con 4/6 bits y ScaleSearch (MLP internas `gate_proj`, `up_proj`, `down_proj`, capas L1..L50); embeddings y LM head con cuantizacion Zipf-tiered (`no_mode_c_tail`); compensadores residuales BF16 de rango bajo |
| Idiomas soportados | No disponible |
| Licencia | other (texto de licencia no disponible en la informacion proporcionada) |
| Formato de pesos | Contenedor unico `model.frk1` con `frank_manifest.json` (SHA-256 verificado); libreria `frank` |

## Arquitectura y entrenamiento

La cuantizacion se aplica sobre el modelo base meta-models/Muse-Glimmer-1.5-30B y sigue un reparto de precision condicionado por el tipo de capa. Las proyecciones de atencion (Q/K/V/O) y `output_gate_proj`, junto con las capas extremas L0 y L51, se almacenan en FP8-row; todas las capas MLP internas (`gate_proj`, `up_proj`, `down_proj` en L1..L50) se cuantizan a NVFP4 con una asignacion de 4/6 bits y busqueda de escala (ScaleSearch). Ademas se anaden 200 compensadores residuales BF16 calculados en forma cerrada mediante SVD ponderado por X, con rango 64 en `down_proj` y rango 32 en `gate_proj`/`up_proj`, que ocupan 375,2 MB en total. El conjunto es 100% compatible con Marlin PTX.

La huella resultante se desglosa en 16,23 GB sin embeddings (5,16 bits por peso), 19,72 GB de texto mas embeddings y 23,57 GB para el contenedor multimodal completo. La evaluacion se hizo contra el profesor BF16 exacto (perplejidad de referencia 2,5334) sobre seis dominios retenidos con 1.536 tokens (Python, prueba matematica, llamadas a herramientas en JSON, sistemas distribuidos, RCA de depuracion y prosa de razonamiento) y sobre una trayectoria agente de 100 turnos y 1.600 tokens. No hay informacion sobre el procedimiento de cuantizacion (calibracion, dataset) mas alla del esquema descrito, ni sobre el entrenamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento en prosa.
- Generacion y comprension de codigo Python, segun los dominios de evaluacion reportados.
- Razonamiento matematico y pruebas formales (dominio "math proof").
- Llamadas a herramientas en JSON, evaluadas en el dominio "JSON tool calls".
- Capacidades multimodales del modelo base (el contenedor completo incluye pesos multimodales), aunque no se detallan tareas concretas.
- Soporte de trayectorias agente de 100 turnos, evaluado con KL de 1,30 mnat y 0,000% de flips.
- Compatible con despliegue en vLLM mediante `--quantization frank --load-format frank --language-model-only`.
- No se dispone de informacion sobre otros idiomas, tool calling nativo, thinking mode ni audio.

## Casos de uso

- Despliegue de inferencia en vLLM con pesos cuantizados: el repositorio incluye el comando de arranque (`vllm serve ... --quantization frank --load-format frank --dtype bfloat16 --language-model-only`), lo que permite sustituir el BF16 por un contenedor de 23,57 GB con una reduccion de 2,53x en memoria sin cambiar la API de servicio.
- Servicio de atencion tecnica con multiples dominios (codigo, sistemas distribuidos, depuracion): la evaluacion cubre precisamente Python, JSON tool calls, sistemas distribuidos y RCA de depuracion, con un Top-1 del 97,40% y Top-5 del 100% respecto al profesor BF16.
- Agentes multi-turno de 100 pasos: el modelo fue medido en una trayectoria agente de 100 turnos (1.600 tokens) con KL de 1,30 mnat y 0% de flips, lo que lo hace adecuado para flujos de razonamiento encadenado con llamadas a herramientas.
- Generacion de codigo en pipelines de CI/CD: su dominio Python evaluado y la compatibilidad Marlin PTX permiten integrarlo en un servidor vLLM junto a herramientas de validacion automatica.
- Razonamiento matematico asistido en entornos de investigacion: el dominio "math proof" forma parte de la bateria de evaluacion, por lo que puede usarse para demostraciones y verificacion de problemas si el presupuesto de memoria es limitado (16,23 GB sin embeddings).
- Evaluacion comparativa de tecnicas de cuantizacion: la model card reporta metricas (KL, TV, CVaR 1% TV, Geomean LDD) frente a RTN NVFP4 y AWQ-W4A16, lo que lo convierte en una referencia reproducible para estudios de cuantizacion.
- Despliegue en GPUs con poca memoria (por ejemplo L4, donde se realizo la evaluacion) gracias a la huella reducida del contenedor.

## Benchmarks y rendimiento

Los datos de la model card corresponden a una evaluacion de fidelidad contra el profesor BF16 (ppl_ref = 2,5334) en seis dominios retenidos (1.536 tokens) y una trayectoria agente de 100 turnos (1.600 tokens):

| Modelo | `no_emb` GB | bpw | KL media (mnat) | TV media | CVaR 1% TV | Conf. flips (>=1 nat) | Top-1 | Top-5 | Geomean LDD | 100-turn KL (mnat) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Frank `near-lossless` (este repo) | 16,23 | 5,16 | 8,21 | 0,0248 | 0,2289 | 0,000% | 97,40% | 100,00% | 38,03 | 1,30 (0,000% cflip) |
| Frank `near-lossless` v1 (pre-SVD) | 15,73 | 5,00 | 11,34 | 0,0291 | 0,2696 | 0,000% | 97,07% | 100,00% | 45,36 | 0,81 (0,000% cflip) |
| RTN NVFP4 | 14,15 | 4,50 | 15,56 | 0,0350 | 0,2799 | 0,158% | 96,35% | 99,87% | 52,05 | no disponible |
| AWQ-W4A16 (`stelterlab`) | 15,77 | 5,01 | 19,80 | 0,0393 | 0,3256 | 0,158% | 96,75% | 99,87% | 57,60 | no disponible |

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Huella de pesos: 16,23 GB sin embeddings, 19,72 GB de texto mas embeddings y 23,57 GB para el contenedor completo `model.frk1`; el repositorio de Hugging Face ocupa 23,6 GB.
- VRAM estimada para inferencia: no disponible explicitamente; la evaluacion se realizo en una NVIDIA L4, aunque la model card no detalla la VRAM requerida en el servicio.
- GPU recomendadas: NVIDIA L4 (usada en las mediciones). No se indican A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: el tamaño (23,57 GB de contenedor) supera la VRAM de la mayoria de GPUs de consumo de 16/24 GB para el conjunto multimodal; no se detalla si el modo `--language-model-only` reduce lo suficiente.
- Opciones de despliegue: vLLM con `--quantization frank --load-format frank --dtype bfloat16 --language-model-only`, previa instalacion de `pip install git+https://github.com/riceharvest/frank.git`; la cuantizacion es compatible con Marlin PTX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamano (sin embeddings) | bpw | KL media (mnat) | Conf. flips (>=1 nat) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| Muse-Glimmer-1.5-30B-Frank-NL (este) | `model.frk1` (FP8-row + NVFP4 + compensadores SVD) | 16,23 GB | 5,16 | 8,21 | 0,000% | other | 0 descargas |
| Frank `near-lossless` v1 (pre-SVD) | `model.frk1` | 15,73 GB | 5,00 | 11,34 | 0,000% | no disponible | no disponible |
| RTN NVFP4 | NVFP4 | 14,15 GB | 4,50 | 15,56 | 0,158% | no disponible | no disponible |
| AWQ-W4A16 (`stelterlab`) | AWQ 4 bits | 15,77 GB | 5,01 | 19,80 | 0,158% | no disponible | no disponible |

La comparativa se limita a las variantes de cuantizacion del mismo modelo base; no hay informacion sobre alternativas de otros linajes de 30B.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se cuantifica; la evaluacion mide fidelidad respecto al profesor BF16 (KL, TV, flips), no la correccion factual.
- Idiomas y contexto: no disponibles; la compatibilidad multilingue no se puede verificar con la informacion publicada.
- Licencia: figura como `other` sin texto explicito, por lo que el uso comercial queda sujeto a las condiciones del modelo base y no se indica si es permisivo.
- Rigurosidad de la evidencia: los benchmarks son propios del autor (seis dominios con 1.536 tokens y una trayectoria agente con 1.600 tokens), no evaluaciones estandarizadas como MMLU, HumanEval o GSM8K.
- Adopcion: 0 descargas y 0 likes, con creacion el 2026-12-31; el repositorio es reciente y sin validacion externa.
- Requisitos de integracion: el formato `model.frk1` requiere la libreria `frank` y la opcion `--load-format frank` en vLLM, no siendo compatible directamente con llama.cpp, Ollama o TGI segun la informacion disponible.
- La evaluacion se hizo con una NVIDIA L4, por lo que el rendimiento en otras GPUs y configuraciones no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darioooooo0o/Muse-Glimmer-1.5-30B-Frank-NL
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Libreria Frank: https://github.com/riceharvest/frank
