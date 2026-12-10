# chienhsinlin/helioslm-toy

## Resumen

HeliosLM toy_v5.13 es un checkpoint de demostracion a escala de juguete del proyecto HeliosLM, una implementacion desde cero en PyTorch puro de una pila de LLM inspirada en DeepSeek-V3. Lo desarrolla el usuario chienhsinlin y el codigo fuente vive en el repositorio tonythetiger168/helioslm. Su proposito no es generar texto util, sino servir como referencia verificable de que la arquitectura completa (atencion MLA con absorcion de pesos, MoE con compuerta sigmoide, equilibrio de carga sin perdida auxiliar y cabeza MTP) funciona de extremo a extremo y puede ejecutarse en CPU.

El modelo tiene 9.020.056 parametros reales segun los safetensors del repo (la model card redondea a 8,5M), un vocabulario a nivel de caracter con identificadores iguales a `ord(c)` y un tamano de vocabulario de 1024. Se entreno en unos 10 minutos de CPU sobre el propio codigo fuente del repositorio HeliosLM, alcanzando una `val_loss` de 2,41.

Es relevante ahora unicamente como material educativo y de pruebas de humo: permite validar exportadores GGUF, cargadores de metadatos y rutinas de decodificacion especulativa con aceptacion de borrador de 1,0 sobre la distribucion de entrenamiento. El repositorio esta marcado como movido a `chienhsinlin/helioslm/tree/main/toy` y programado para su eliminacion a partir del 2026-11-19.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atencion MLA (absorcion de pesos), MoE con compuerta sigmoide y cabeza MTP; configuracion "lite" de 2 capas |
| Parametros totales | 9.020.056 (segun safetensors); la model card indica 8,5M |
| Parametros activos | no disponible (MoE sin detalle de expertos ni top-k en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y fp16 en GGUF (no se documentan cuantizaciones de menor precision) |
| Idiomas soportados | no disponible; el vocabulario es a nivel de caracter (ids = `ord(c)`, vocab 1024) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch state_dict (`toy_v5.13.pt`, 83 tensores, fp32) y GGUF v3 (`model-f32.gguf`, `model-f16.gguf`) |

## Arquitectura y entrenamiento

La arquitectura replica a escala reducida el diseno de DeepSeek-V3: dos capas transformer con atencion MLA que aplica absorcion de pesos, una capa MoE con compuerta sigmoide y equilibrio de carga sin perdida auxiliar (auxiliary-loss-free load balancing), y una cabeza de prediccion multi-token (MTP) que actua como borrador para decodificacion especulativa. El tokenizador es a nivel de caracter con vocabulario de 1024 entradas, lo que elimina la necesidad de un tokenizer entrenado y hace el pipeline completamente reproducible.

El entrenamiento se realizo en aproximadamente 10 minutos de CPU sobre el codigo fuente del propio repositorio HeliosLM, sin datos externos. La model card reporta `val_loss` de 2,41 y una tasa de aceptacion del borrador MTP de 1,0 sobre la distribucion de entrenamiento. No se documentan fases de RLHF, DPO ni ajuste por instrucciones; el objetivo es la validacion de la pila de software, no la calidad generativa.

## Capacidades

- Generacion de texto a nivel de caracter: produce secuencias de caracteres coherentes con el estilo del codigo fuente de entrenamiento (Markdown y Python del repo HeliosLM).
- Modelado de lenguaje autoregresivo basico con decodificacion greedy (`temperature=0`) y muestreo por temperatura.
- Decodificacion especulativa mediante cabeza MTP, con aceptacion de borrador de 1,0 en distribucion.
- Exportacion e importacion GGUF v3 con metadatos completos de hiperparametros bajo el prefijo `helioslm.*`.
- Ejecucion en CPU sin GPU, lo que permite integrarlo en tests de CI.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles; el vocabulario de caracteres no esta orientado a ningun idioma concreto.

## Casos de uso

- Pruebas de humo de la pila HeliosLM: cargar el checkpoint con `HeliosLMv5(HeliosLMv5Config(size="lite"))` y verificar que el state_dict de 83 tensores se carga sin errores tras cada cambio en el codigo del modelo.
- Validacion de exportadores GGUF: generar `model-f32.gguf` y comprobar que `read_gguf` recupera exactamente los hiperparametros `helioslm.*`, detectando regresiones en el formato de metadatos.
- Verificacion de decodificacion especulativa: usar la cabeza MTP como borrador y medir la tasa de aceptacion sobre secuencias del propio repositorio, que segun la model card es 1,0.
- Tests de integracion en CI sin GPU: al ejecutarse en CPU en minutos, encaja en pipelines que necesitan un modelo real pero de coste despreciable.
- Material docente: ilustrar en un curso la diferencia entre atencion MLA estandar y con absorcion de pesos, o entre MoE con perdida auxiliar y equilibrio sin perdida, sobre un modelo inspeccionable de 2 capas.
- Referencia de comparacion numerica: servir de linea base determinista para comprobar que una reimplementacion (por ejemplo en otro framework) reproduce la misma `val_loss` de 2,41 con los mismos datos.
- Depuracion de cuantizacion: comparar la salida fp32 con la fp16 y confirmar que los contadores de equilibrio de carga, excluidos en la exportacion fp16 por desbordamiento, no afectan a la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento reportados son la `val_loss` de 2,41 y la aceptacion de borrador MTP de 1,0 sobre la distribucion de entrenamiento.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en fp32 (9,02M parametros x 4 bytes ≈ 36 MB de pesos, mas activaciones y buffers); en fp16 aproximadamente la mitad.
- GPU recomendadas: ninguna en particular; el modelo esta disenado para CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) lo ejecuta con holgura.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; el repo completo ocupa 0,2 GB.
- Opciones de despliegue: PyTorch nativo con el paquete `helioslm_v5`; los GGUF v3 permiten su carga en runtimes compatibles con ese formato, aunque no se documenta soporte verificado en llama.cpp u Ollama.
- Latencia y throughput: no disponibles de forma medida; el entrenamiento completo requirio unos 10 minutos de CPU, lo que da una idea del orden de magnitud de la inferencia (milisegundos por token en CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeliosLM toy_v5.13 | 9,02M | no disponible | MLA + MoE + MTP, char-level, educativo | Apache-2.0 | Hugging Face (migrado a `chienhsinlin/helioslm/tree/main/toy`) |
| DeepSeek-V3 | 671B totales (37B activos) | 128K | MoE + MLA + MTP, produccion | Licencia propia de DeepSeek | Hugging Face |
| GPT-2 small | 124M | 1024 | Transformer denso, BPE | MIT | Hugging Face |
| TinyLlama 1.1B | 1,1B | 2048 | Transformer denso, BPE | Apache-2.0 | Hugging Face |

La comparacion con DeepSeek-V3 es conceptual (misma familia de tecnicas), no de escala ni de calidad. Frente a GPT-2 small o TinyLlama, HeliosLM toy es dos o tres ordenes de magnitud menor y carece de tokenizer BPE, por lo que no es un sustituto funcional en ninguna tarea de generacion real.

## Limitaciones y advertencias

- No es un modelo de texto util: la propia model card lo describe como "smoke-test-scale reference model, not a capable text model".
- El repositorio esta programado para su eliminacion a partir del 2026-11-19; los enlaces y descargas deben apuntar a `chienhsinlin/helioslm/tree/main/toy`.
- El vocabulario a nivel de caracter con ids `ord(c)` limita la salida a los caracteres vistos en el corpus de entrenamiento (el codigo fuente del repo) y no generaliza a lenguaje natural.
- Riesgo alto de alucinacion y de texto incoherente fuera de la distribucion de entrenamiento; la `val_loss` de 2,41 corresponde a esa distribucion estrecha.
- No se documentan sesgos evaluados ni filtros de seguridad; no debe desplegarse en produccion ni exponerse a usuarios finales.
- No hay informacion sobre longitud de contexto, numero de expertos, top-k ni composicion del dataset, lo que impide reproducir el entrenamiento a partir de la model card.
- La licencia Apache-2.0 permite uso comercial, pero el valor practico del checkpoint para tal fin es nulo.
- La exportacion fp16 excluye los contadores de equilibrio de carga porque desbordan ese formato; quien compare salidas fp32 y fp16 debe tenerlo en cuenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chienhsinlin/helioslm-toy
- Nueva ubicacion del checkpoint: https://huggingface.co/chienhsinlin/helioslm/tree/main/toy
- Repositorio del codigo fuente: https://github.com/tonythetiger168/helioslm
