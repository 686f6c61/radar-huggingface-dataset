# dendriteholdings/Ingot-VI-Muse-30B

## Resumen
Ingot-VI-Muse-30B es un modelo de generacion de texto en formato GGUF publicado por dendriteholdings como espejo publico de una cuantizacion ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo maestro fijo y el validador premia la copia mas cercana a dicho maestro. El modelo deriva de meta-models/Muse-Glimmer-1.5-30B (relacion `quantized:`) y conserva los ~27,85 mil millones de parametros del modelo base, empaquetados en un unico archivo GGUF de aproximadamente 10,8 GB, lo que sugiere una cuantizacion agresiva de entorno a 3 bits efectivos. La relevancia de esta ficha no reside en una arquitectura nueva, sino en el procedimiento de cuantizacion guiada por fidelidad distribucional: las etiquetas `gguf`, `ingot` y `bittensor` identifican el pipeline de evaluacion y la fuente del artefacto. El autor declara que los pesos son la subida literal del minero (hotkey `5FLV2K3d7pJS6weazMxqd92DFAvPD9jxeQeupthc9T6QWjjW`, uid 139, envio `6a3593fb-26f3-4275-a0c4-ac1f93ef3896`), sin modificaciones posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer segun su nomenclatura, no confirmado en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 (~27,85 B, segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; cuantizacion exacta no declarada (archivo unico de ~10,8 GB para 27,85 B de parametros) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (requiere el fork de llama.cpp de DendriteLabs, commit `40e2018`) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Libreria | llama.cpp |
| Tarea (pipeline) | text-generation / conversational |

## Arquitectura y entrenamiento
No se proporciona informacion sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B en la documentacion disponible: ni tipo de atencion, ni dimensiones de capas, ni regimen de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es la etapa que diferencia a este artefacto: una cuantizacion del maestro en BF16 realizada por un minero de Ingot y evaluada por el validador del subnet. El criterio de evaluacion es la divergencia KL por token de respuesta, calculada frente al maestro BF16 que lee la misma respuesta, promediada sobre los dominios ponderados por su cuota de muestras; valores mas bajos indican mayor fidelidad. El modelo obtuvo KL 0,02051 en su evaluacion ganadora, frente a 0,02199 del modelo que desbancó ("the king it beat") en la misma evaluacion, una mejora relativa de aproximadamente el 6,7 % en KL.

El GGUF resultante mantiene el diseno de capas y el tokenizador de dendriteholdings/Ingot-genesis-Muse-30B-11GB, con los pesos sustituidos por los del minero. Esto implica que el binario de llama.cpp estandar no puede cargarlo: se necesita el fork de DendriteLabs (forjado sobre el de PrismML) en el commit concreto `40e2018`, que es el que empleo el validador al puntuarlo. En la practica, la portabilidad del artefacto depende de un commit especifico, lo que es un riesgo operativo a tener en cuenta.

## Capacidades
- Generacion de texto conversacional, segun el pipeline `text-generation` y la etiqueta `conversational` del Hub.
- Compatibilidad con clientes de tipo endpoint (`endpoints_compatible`), es decir, despliegue via `llama-server` con API compatible.
- Modo conversacional con plantilla controlada por `--jinja` en llama-server.
- Fidelity al maestro en distribuciones de siguiente token (evaluada por KL), lo que se traduce en un comportamiento mas cercano al de referencia que el del modelo superado.
- Capacidades multilingues: no disponible.
- Tool calling, function calling y razonamiento multi-paso: no disponible (no hay evidencia en la informacion proporcionada).
- Vision y audio: no disponible.
- Modo thinking con etiquetas think: no disponible.

## Casos de uso
- Despliegue en GPU de consumo o en nodos con poca VRAM: un unico GGUF de ~10,8 GB permite servir un modelo de ~27,85 B con `--ngl 99` en tarjetas de 12-16 GB, algo imposible con el maestro en BF16 (que exigiria del orden de 55 GB).
- Sustitucion de bajo coste de un modelo maestro en entornos con presupuesto de memoria: el criterio de seleccion del subnet (KL minimo frente al maestro) justifica su uso cuando la fidelidad distribucional importa mas que la precision numerica del BF16.
- Investigacion en cuantizacion: reproduce un caso de evaluacion publica con metrica KL comparable entre modelos, util para estudiar el impacto de politicas de cuantizacion en fidelidad.
- Participacion en el subnet Ingot y verificacion de resultados: el artefacto sirve como referencia para comprobar el evaluador en el commit `40e2018` y comparar futuras candidaturas.
- Inferencia local con llama.cpp espejado: el pipeline build/bin/llama-server -m Ingot-VI-Muse-30B.gguf -ngl 99 -fa on --jinja permite levantar un servidor conversacional con flash attention activada.
- Generacion de texto offline en entornos sin salida a internet: el peso unico y la dependencia solo del binario del fork facilitan despliegues aislados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. El unico dato cuantitativo es la metrica de fidelidad del subnet:

| Modelo | Metrica | KL (menor es mejor) |
|---|---|---|
| Ingot-VI-Muse-30B | KL(maestro BF16 ‖ modelo) puntuada en su eval ganadora | 0,02051 |
| Modelo superado (king anterior) | KL(maestro BF16 ‖ modelo) en la misma eval | 0,02199 |

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo GGUF ocupa unos 10,8 GB, de modo que se requieren del orden de 11-13 GB de VRAM con todos los capas en GPU (`-ngl 99`) y algo de margen para la cache KV; no se declara la longitud de contexto ni el coste exacto de la cache.
- GPU recomendadas: no se especifican; por tamano, encajan tarjetas de 16 GB o mas (RTX 4080/4090, A5000) con todas las capas en GPU.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB siempre que la carga completa sea viable con `--ngl 99` y `--fa on`; el resto de configuraciones no esta documentado.
- Opciones de despliegue: llama-server del fork de DendriteLabs de llama.cpp en el commit `40e2018` con compilacion `GGML_CUDA=ON`. No hay soporte confirmado en vLLM, TGI, Ollama ni llama.cpp aguas arriba.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural del mismo linaje y familia, la propia documentacion cita dos artefactos:

| Modelo | Parametros | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-VI-Muse-30B | 27,85 B | GGUF (~10,8 GB) | no disponible | no disponible | Hugging Face (este repo) |
| Ingot-genesis-Muse-30B-11GB | no disponible (artefacto citado) | GGUF (~11 GB) | no disponible | no disponible | Hugging Face, dendriteholdings |
| meta-models/Muse-Glimmer-1.5-30B (maestro) | no disponible | BF16 (inferido por el KL) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Dependencia de un fork de llama.cpp y de un commit concreto: llama.cpp estandar no puede cargar el modelo; cualquier actualizacion del binario puede romper la reproduccion del entorno de evaluacion.
- Licencia no disponible: no es posible confirmar permisos de uso comercial, redifusion ni atribucion. La documentacion afirma que la credito pertenece al minero autor, pero no formaliza condiciones legales.
- Idiomas y contexto no declarados: no se puede planificar uso multilingue ni tareas de contexto largo sin probarlo localmente.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; es un espejo recien creado (creado y actualizado el 2026-12-30), sin historial de uso publico.
- Fidelidad no medida en los dominios de nuestra aplicacion: el KL 0,02051 es el del eval del subnet y no garantiza comportamiento equivalente en tareas fuera de su distribucion.
- Riesgo de alucinacion: no disponible; no hay evaluacion de tasas de alucinacion ni de robustez en la informacion proporcionada.
- Sesgos conocidos: no disponibles.
- Cuantizacion agresiva (~10,8 GB para ~27,85 B) implica perdida de precision numerica, ademas de la divergencia respecto al maestro medida por KL.
- No hay evidencia de soporte de tool calling, modo think, vision o audio; no asumir estas capacidades en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-VI-Muse-30B
- Repositorio citado del linaje GGUF: https://huggingface.co/dendriteholdings/Ingot-genesis-Muse-30B-11GB
- Fork de llama.cpp de DendriteLabs: https://github.com/DendriteLabs/llama.cpp
- Commit exacto de evaluacion: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
