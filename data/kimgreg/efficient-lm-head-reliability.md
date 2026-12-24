# kimgreg/efficient-lm-head-reliability

## Resumen

`kimgreg/efficient-lm-head-reliability` no es un modelo de lenguaje, sino un repositorio de artefactos de investigacion que agrupa cabezas de salida comprimidas (formato ARCHead) y estados ocultos de referencia (reference states) derivados de cuatro checkpoints FlashHead de la familia embedl: Qwen3-0.6B, Qwen3-1.7B, Llama-3.2-1B-Instruct y Gemma-3-1b-it. Lo mantiene el usuario kimgreg, asociado al laboratorio Yonsei-EASY-LAB por el repositorio de investigacion enlazado en la model card.

El proposito del paquete es servir de material reproducible para experimentos de recuperacion de candidatos por coincidencia de estados: las tres cabezas empaquetadas en `heads/` y los diez ficheros de estados en `reference_states/` permiten reconstruir experimentos sobre trayectorias densas, prompts naturales y pruebas de formato, incluido BFCL en su segunda fase. Los tensores estan ligados a los modelos fuente y a sus tokenizadores, de modo que no pueden cargarse de forma independiente con `AutoModel.from_pretrained`.

Su relevancia actual es metodologica: documenta el impacto de comprimir la cabeza de salida de un LM en tareas de fiabilidad y recuperacion de candidatos, algo relevante para despliegues eficientes de modelos pequenos. El repositorio ocupa 6,2 GB y el codigo de experimentacion vive en un repositorio companion que la model card indica que esta privado en el momento de la publicacion. El modelo base registrado en los metadatos incluye tan solo Llama-3.2-1B-Instruct-FlashHead, aunque la model card lista cuatro checkpoints fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un LM completo: cabezas de salida ARCHead empaquetadas y estados ocultos densos extraidos de checkpoints FlashHead (frente de salida comprimido sobre modelos transformer) |
| Parametros totales | No disponible (los modelos subyacentes son Qwen3 0,6B, Qwen3 1,7B, Llama 3.2 1B Instruct y Gemma 3 1B IT) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los ficheros `head.pt` y `*.pt` son tensores PyTorch; no se documenta cuantizacion) |
| Idiomas soportados | No disponibles (heredados de los checkpoints fuente, sin detalle en la model card) |
| Licencia | No disponible en los metadatos del repositorio; la model card exige verificar los terminos de los checkpoints upstream antes de reutilizar cabezas derivadas |
| Formato de pesos | PyTorch (`.pt`) para cabezas ARCHead y estados de referencia; manifiestos JSON `manifest.json` por cabeza; sumas de verificacion en `SHA256SUMS` |

## Arquitectura y entrenamiento

Los tensores distribuidos pertenecen a tres cabezas de salida ARCHead empaquetadas en `heads/<model>/head.pt`, generadas a partir de revisiones fijas de `embedl/Qwen3-0.6B-FlashHead`, `embedl/Qwen3-1.7B-FlashHead` y `embedl/Llama-3.2-1B-Instruct-FlashHead`, usando el codigo de `suayptalha/archead@29002720037fa4215822933e3ec50636882a7cc2`. Cada `manifest.json` registra las fuentes de calibracion, la configuracion de compresion y un resumen SHA-256, lo que permite auditar que configuracion produjo cada cabeza.

Los diez ficheros de `reference_states/<model>/<source>/*.pt` contienen estados ocultos densos de los cuatro modelos (Qwen3, Llama y Gemma), organizados en tres fuentes: trayectorias naturales y de tool calling, trayectorias BFCL de la segunda fase (solo Qwen3 y Llama) y estados seleccionados de pruebas de formato (`forced_formats_h`). `results_data/` aloja ficheros de resultados por posicion y particiones de paso 9. No se describe proceso de entrenamiento, numero de tokens, composicion del dataset ni metodos de alineacion como RLHF o DPO, al tratarse de artefactos derivados de checkpoints ya entrenados y no de un modelo nuevo.

## Capacidades

- Ninguna capacidad de generacion de texto por si sola: el repositorio no es un LM ejecutable con `AutoModel.from_pretrained`.
- Soporte para experimentos de recuperacion de candidatos guiada por estados ocultos en los cuatro modelos base.
- Evaluacion de trayectorias de tool calling mediante los estados BFCL de la segunda fase (Qwen3 y Llama).
- Pruebas de adherencia a formatos forzados mediante los conjuntos `forced_formats_h`.
- Analisis de fiabilidad de cabezas de salida comprimidas (ARCHead) frente a las cabezas densas originales.
- Reproducibilidad verificable: descarga con `hf download` y comprobacion con `sha256sum -c SHA256SUMS` sobre los 13 tensores grandes.

## Casos de uso

- Investigacion sobre compresion de la cabeza de salida: permite reproducir la comparativa entre cabezas ARCHead y cabezas densas para medir la perdida de fiabilidad al reducir el coste de la proyeccion final, usando los manifiestos de calibracion como referencia.
- Estudio de recuperacion de candidatos por similitud de estados: los estados densos permiten indexar trayectorias y recuperar el candidato mas parecido a un estado dado, util en analisis de decodificacion especulativa y de verificacion de respuestas.
- Evaluacion de fiabilidad en tool calling: las trayectorias BFCL de la segunda fase sirven para medir como afecta la compresion de la cabeza a la deteccion correcta de llamadas a herramientas en Qwen3 y Llama.
- Auditoria de vomitado de formato (format adherence): los conjuntos `forced_formats_h` se usan para comprobar si el modelo respeta formatos impuestos como JSON estricto cuando la cabeza esta comprimida.
- Reproduccion de resultados de un paper: los ficheros de `results_data/` y las particiones de paso 9 estan replicados en las rutas que esperan los scripts del repositorio companion, integrables en pipelines de evaluacion con `fetch_research_data.sh`.
- Banchmarking de despliegue eficiente: sirve de base para cuantificar cuanta memoria y latencia se ahorra al sustituir la cabeza densa por una comprimida en modelos de 0,6B a 1,7B, antes de comprometerse a un despliegue en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `results_data/` y al repositorio companion (privado) para las metricas por ejemplo, pero no incluye cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 6,2 GB, pero en inferencia solo se cargan los tensores correspondientes a comprimidos (cabezas o estados) junto con el checkpoint fuente; no se publican cifras de VRAM de ejecucion.
- GPU recomendadas: no disponible; los modelos base subyacentes (0,6B a 1,7B) caben en GPU de consumo actuales como RTX 4090, RTX 4080 o L4, aunque esta afirmacion es una estimacion por tamano y no la proporciona la fuente.
- Cabe en GPU de consumo: si, considerando los checkpoints fuente de hasta 1,7B con cuantizacion de 4 a 8 bits; no hay mediciones publicadas.
- Opciones de despliegue: los artefactos no son inferibles directamente con vLLM, llama.cpp, Ollama ni TGI; requieren el codigo de `suayptalha/archead` y los checkpoints FlashHead de embedl.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | Este repositorio | embedl/*-FlashHead (upstream) | Modelos base originales (Qwen3, Llama 3.2, Gemma 3) |
|---|---|---|---|
| Tipo | Artefactos de investigacion (cabezas y estados) | Checkpoints FlashHead ejecutables | Modelos LLM completos |
| Parametros | No aplica | No disponible | 0,6B, 1,7B, 1B, 1B |
| Contexto | No disponible | No disponible | No disponible en la fuente |
| Uso directo con `AutoModel` | No | Si | Si |
| Licencia | No disponible | No disponible | No disponible |
| Proposito | Reproducir experimentos de fiabilidad de cabeza | Inferencia eficiente con frente de salida comprimido | Inferencia general |

## Limitaciones y advertencias

- El repositorio no es un modelo: no puede cargarse con `AutoModel.from_pretrained` de forma autonoma; la model card lo indica de forma explicita.
- Los tensores estan acoplados a revisiones especificas de los checkpoints y a sus tokenizadores; cambiar de revision invalida los resultados.
- La licencia no figura en los metadatos y la model card exige revisar los terminos de los checkpoints upstream antes de reutilizar una cabeza derivada con diferente distribucion o proposito; el uso comercial queda sin clarificar.
- El repositorio companion con el codigo de experimentacion y las metricas por ejemplo esta privado, lo que bloquea la reproduccion completa.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones idiomaticas: dependen de los modelos base y no estan evaluados aqui.
- Los resultados almacenados en `results_data/` son ficheros de resultados brutos, no validados por un benchmark oficial; no deben citarse como cifras de rendimiento de los modelos base.
- La descripcion de los estados BFCL como trayectorias de tool calling es la que da la model card; no se publica la composicion exacta de los prompts ni el numero de ejemplos.

## Enlaces

- [Hugging Face: kimgreg/efficient-lm-head-reliability](https://huggingface.co/kimgreg/efficient-lm-head-reliability)
- [embedl/Qwen3-0.6B-FlashHead](https://huggingface.co/embedl/Qwen3-0.6B-FlashHead)
- [embedl/Qwen3-1.7B-FlashHead](https://huggingface.co/embedl/Qwen3-1.7B-FlashHead)
- [embedl/Llama-3.2-1B-Instruct-FlashHead](https://huggingface.co/embedl/Llama-3.2-1B-Instruct-FlashHead)
- [embedl/gemma-3-1b-it-FlashHead](https://huggingface.co/embedl/gemma-3-1b-it-FlashHead)
- [Repositorio ARCHead: suayptalha/archead](https://github.com/suayptalha/archead)
- [Repositorio de investigacion companion (actualmente privado): Yonsei-EASY-LAB/efficient-lm-head-reliability](https://github.com/Yonsei-EASY-LAB/efficient-lm-head-reliability)
