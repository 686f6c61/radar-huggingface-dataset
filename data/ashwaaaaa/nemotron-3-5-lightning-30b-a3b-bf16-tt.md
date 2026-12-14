# ashwaaaaa/nemotron-3-5-lightning-30b-a3b-bf16-tt

## Resumen

`ashwaaaaa/nemotron-3-5-lightning-30b-a3b-bf16-tt` es un paquete de despliegue para hardware Tenstorrent del checkpoint `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`. No es un modelo nuevo: reproduce los mismos pesos de NVIDIA (30 000 millones de parametros totales, 3 000 millones activos) y los empaqueta para ejecutarse en una configuracion Tenstorrent p300x2 con un servidor compatible con la API de OpenAI lanzado mediante un unico comando (`tt serve`).

El modelo base emplea una arquitectura hibrida MoE que combina Mamba-2, mezcla de expertos y atencion, con decodificacion autoregresiva de texto y modo de razonamiento activado por defecto (etiquetas think, desactivables por peticion). El paquete anade capas de infraestructura propias de Tenstorrent: cache de modelo, contenedor de modelo y plugin de vLLM, con los expertos almacenados en 4 bits (`bfloat4_b`) en el chip mientras el checkpoint distribuido se mantiene en BF16.

Su relevancia es de nicho pero concreta: permite evaluar y servir un MoE de 30B en aceleradores Tenstorrent sin escribir kernels propios, con cifras de rendimiento medidas y reproducibles (unos 40 tok/s por usuario y hasta 1 270 tok/s agregados con 32 usuarios concurrentes). El repositorio ocupa 12,5 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Mamba-2 + MoE + atencion |
| Parametros totales | 30B |
| Parametros activos | 3B |
| Longitud de contexto | 2048 tokens por usuario en el despliegue Tenstorrent (prompt + salida) |
| Tipos de cuantizacion | Checkpoint en BF16; expertos en 4 bits (`bfloat4_b`) en chip |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint BF16) mas contenedor Tenstorrent (`tt-model-container`, `tt-model-cache`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es una mezcla de expertos hibrida que integra capas Mamba-2 (modelo de espacio de estados), capas de mezcla de expertos y capas de atencion. Con 30B parametros totales y solo 3B activos por token, el coste de inferencia se aproxima al de un modelo denso de 3B, mientras que la capacidad representacional corresponde a un modelo mucho mayor. En el despliegue Tenstorrent, los expertos se almacenan en formato `bfloat4_b` (4 bits) en la memoria del chip, mientras que las capas Mamba y el experto compartido permanecen en mayor precision; el checkpoint publicado se distribuye en BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal mas alla de lo implicito en Mamba-2. El modo de razonamiento se controla mediante parametros del chat template (`enable_thinking`), con etiquetas think activadas por defecto.

## Capacidades

- Generacion de texto autoregresiva en seis idiomas: ingles, espanol, frances, aleman, italiano y japones.
- Modo de razonamiento (thinking) activado por defecto, desactivable por peticion con `chat_template_kwargs: {"enable_thinking": false}`.
- Servicio mediante API compatible con OpenAI (endpoints de chat completions y completions, con streaming).
- Procesamiento concurrente de hasta 32 usuarios, cada uno con su propio estado Mamba y cache de atencion.
- Muestreo de tokens en el chip durante la decodificacion.
- Capacidad de responder correctamente a 32 preguntas distintas enviadas simultaneamente (verificado en la model card con preguntas sobre capitales de paises).
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible.

## Casos de uso

- Evaluacion de hardware Tenstorrent: sirve para medir el rendimiento real de un MoE de 30B en p300x2 con cargas reproducibles; el script de benchmark incluido en la model card genera las filas de latencia y throughput con un solo comando.
- Servicio de chat en produccion con API compatible con OpenAI: al exponer `http://localhost:20000/v1`, cualquier cliente OpenAI (Python, Node, etc.) puede conectarse sin cambios de codigo, lo que facilita integrar el modelo en aplicaciones existentes.
- Atencion al cliente multilingue: el soporte de seis idiomas permite atender consultas en ingles, espanol, frances, aleman, italiano y japones con un unico despliegue, aunque limitado a 2048 tokens de contexto por usuario.
- Generacion de texto por lotes con concurrencia: con 32 usuarios simultaneos y un throughput agregado de aproximadamente 1 270 tok/s, es adecuado para tareas de generacion masiva como resumenes o redaccion de borradores.
- Razonamiento con modo thinking para tareas de analisis: activado por defecto, puede usarse en escenarios que requieren pasos intermedios de razonamiento, y desactivarse por peticion cuando se prioriza la latencia.
- Prototipado e investigacion en arquitecturas hibridas Mamba-2/MoE: el paquete permite estudiar el comportamiento de este tipo de modelos en aceleradores no convencionales sin implementar kernels propios.
- Despliegue en entornos sin GPU NVIDIA: para equipos que ya disponen de hardware Tenstorrent, ofrece una alternativa de servicio local con un solo comando (`tt model pull` y `tt serve`).

## Benchmarks y rendimiento

Cifras medidas en Tenstorrent p300x2 (mesh 1x4) con decodificacion greedy, ISL 128 y OSL 128:

| Batch (usuarios) | ISL | OSL | TTFT | TPOT | tok/s por usuario | tok/s total |
|---|---|---|---|---|---|---|
| 1 | 128 | 128 | ~0,13 s | ~25 ms | ~40 | ~40 |
| 32 | 128 | 128 | ~1,5 s | ~25 ms | ~40 | ~1 270 |

TTFT: tiempo hasta el primer token. TPOT: tiempo por token de salida. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent p300x2 en configuracion mesh 1x4; no se documenta soporte para GPU NVIDIA u otros aceleradores en este paquete.
- VRAM estimada: no disponible; el despliegue se realiza sobre la memoria del chip Tenstorrent, con expertos en 4 bits (`bfloat4_b`).
- GPU recomendadas: no aplica; el paquete esta orientado a Tenstorrent p300x2.
- Cabe en GPU consumer: no disponible para este paquete de despliegue.
- Opciones de despliegue: CLI `tt` (`uv tool install tenstorrent`, `tt model pull`, `tt serve`), servidor compatible con OpenAI en `http://localhost:20000/v1`, plugin de vLLM incluido en el paquete.
- Tiempo de arranque: aproximadamente 7 minutos en el primer arranque (compilacion de kernels) y unos 5 minutos en arranques posteriores.
- Latencia y throughput: TTFT de ~0,13 s con 1 usuario y ~1,5 s con 32; TPOT de ~25 ms; ~40 tok/s por usuario y ~1 270 tok/s agregados con 32 usuarios.
- Nota operativa: tras detener el servidor es necesario ejecutar `tt device reset -y` (unos 45 s) antes de volver a lanzar `tt serve`; sin el reinicio, el arranque falla en unos 2 minutos con un error de timeout en el core de ethernet.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ashwaaaaa/nemotron-3-5-lightning-30b-a3b-bf16-tt` (este paquete) | 30B totales / 3B activos | 2048 tokens por usuario en el despliegue Tenstorrent | apache-2.0 | Hugging Face, despliegue via CLI `tt` en Tenstorrent p300x2 |
| `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` (modelo base) | 30B totales / 3B activos | no disponible en la informacion proporcionada | apache-2.0 | Hugging Face, pesos BF16 para infraestructura estandar |
| `apande-TT/nemotron-3-5-lightning-30b-a3b-bf16-tt` | 30B totales / 3B activos | 2048 tokens por usuario | apache-2.0 | Bundle de la comunidad Tenstorrent referenciado en la model card |

No se dispone de datos de benchmarks comparativos entre estas variantes ni con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete es un bundle de la comunidad marcado como "unverified community bundle" en la propia CLI; `tt serve` solicita confirmacion explicita antes de arrancarlo.
- El contexto efectivo en este despliegue esta limitado a 2048 tokens por usuario (prompt mas salida), muy por debajo de lo habitual en modelos de 30B; no sirve para tareas que requieran ventanas largas.
- El despliegue esta acotado a hardware Tenstorrent p300x2; no se documenta portabilidad a GPU NVIDIA, AMD u otros aceleradores.
- Requiere reinicio del dispositivo (`tt device reset -y`) tras cada parada del servidor; sin el, el arranque falla.
- El primer arranque tarda unos 7 minutos por compilacion de kernels, lo que complica despliegues efimeros o autoescalado agresivo.
- La CLI `tt` solicita telemetria anonima en el primer uso; conviene revisar la politica antes de desplegar en entornos corporativos.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion muy limitada por parte de la comunidad.
- No se documentan capacidades de tool calling, agentes ni vision; no deben asumirse en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias de Tenstorrent pueden tener condiciones adicionales que conviene verificar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ashwaaaaa/nemotron-3-5-lightning-30b-a3b-bf16-tt
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Bundle de la comunidad Tenstorrent referenciado: `apande-TT/nemotron-3-5-lightning-30b-a3b-bf16-tt`
