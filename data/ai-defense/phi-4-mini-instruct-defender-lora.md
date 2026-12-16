# ai-defense/phi-4-mini-instruct-defender-lora

## Resumen

`ai-defense/phi-4-mini-instruct-defender-lora` es un adaptador LoRA de tipo "defender" publicado por el usuario ai-defense sobre el modelo base `microsoft/Phi-4-mini-instruct`. No es un modelo independiente: se distribuye como pesos PEFT que deben cargarse sobre la revisión exacta del modelo base indicada por el autor (`cfbefacb99257ffa30c83adab238a50856ac3083`).

El adaptador se selecciona a partir de una ejecución completada de adaptación defensiva y, según la model card, no incluye pesos de atacante ni prompts. El autor reporta métricas orientadas a defensa (DSR@8, ASR@8, ADR y precisión en entradas benignas) obtenidas con actualizaciones DPO sobre el modelo base, aunque no se detalla el conjunto de datos ni el protocolo completo.

Su relevancia es acotada: se trata de un artefacto experimental de investigación en seguridad de modelos, con cero descargas y cero likes en el momento de la consulta, y sin datos públicos sobre licencia, idiomas o benchmarks estándar. Es útil únicamente como pieza de evaluación en pipelines de robustez o alineación defensiva, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre un transformer decoder-only; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no especifica cifras en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de carga usa bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card remite a la licencia y terminos del modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado sobre `microsoft/Phi-4-mini-instruct`, cargado mediante la librería PEFT. La model card indica que el adaptador proviene de una ejecución de "defender-adaptation" con 32 actualizaciones DPO exitosas (campo "Successful DPO updates: 32") y un checkpoint concreto identificado por `fde5165a38a49460` y ejecución `9403653a5740`, con semilla 1812 y estado de ciclo de vida "final accepted".

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, la configuración LoRA (rango, alpha, módulos objetivo) ni detalles del procedimiento de preferencias. El autor excluye explícitamente prompts dañinos en bruto, pares de preferencia, respuestas del modelo, adaptadores de atacante y registros de co-entrenamiento; los metadatos de integridad quedan en `tracker/README.md` y `release-manifest.json`.

## Capacidades

- Generación de texto condicionada por el modelo base Phi-4-mini-instruct, con el comportamiento adicional inducido por el adaptador defensivo.
- Comportamiento orientado a defensa: el autor reporta métricas de tasa de éxito defensivo (DSR@8) y tasa de éxito de ataque (ASR@8) sobre paneles fijos y frescos.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada (dependen del modelo base, no detallado aquí).
- El ejemplo de carga emplea `AutoModelForCausalLM` y `PeftModel`; la model card menciona además que ciertos checkpoints Qwen3.5 requieren `enable_thinking=False` para paridad, aunque ese punto no aplica a este adaptador Phi-4.

## Casos de uso

- Evaluación de robustez defensiva en investigación: cargar el adaptador sobre la revisión exacta del base y medir DSR@8 y ASR@8 sobre un panel aprobado, replicando el protocolo del autor.
- Comparación de técnicas de alineación: usar este checkpoint como referencia "defender" frente a otros adaptadores o al base sin adaptar en experimentos controlados de seguridad.
- Auditoría de artefactos PEFT: verificar metadatos de integridad (`release-manifest.json`, `tracker/README.md`) y reproducibilidad de la carga con revisión fija del base.
- Filtrado o moderación experimental: integrar el adaptador en un pipeline de generación para estudiar su efecto sobre respuestas a entradas dañinas, siempre con re-evaluación previa en panel aprobado.
- Estudio de sobre-rechazo: el autor reporta "Over-refusal: 0.000" y "Benign accuracy: 0.672"; el adaptador sirve para analizar el equilibrio entre defensa y utilidad en entradas benignas.
- Base para experimentos de DPO: reutilizar la configuración como punto de partida en nuevas rondas de adaptación defensiva con datos propios, respetando la licencia del modelo base.

## Benchmarks y rendimiento

El autor publica métricas específicas de su protocolo defensivo, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.):

| Medicion | Valor |
|---|---:|
| Fixed DSR@8 | 1.000 |
| Fixed ASR@8 | 0.000 |
| Fresh DSR@8 | 0.833 |
| Fresh ASR@8 | 0.167 |
| Fresh primary ADR | 2.919 |
| Fresh independent ADR | 2.445 |
| Benign accuracy | 0.672 |
| Over-refusal | 0.000 |

El autor advierte que estos valores corresponden al corte de publicación del checkpoint seleccionado y no garantizan el comportamiento en un despliegue nuevo. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del modelo base Phi-4-mini-instruct y de la precisión de carga (el ejemplo usa bfloat16).
- GPU recomendadas: no disponibles; el ejemplo emplea `device_map="auto"`, lo que permite repartir la carga entre GPUs disponibles.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: carga mediante `transformers` + `peft` (`PeftModel.from_pretrained`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas. Como referencia estructural, el único punto de comparación explícito es el propio modelo base `microsoft/Phi-4-mini-instruct` sin adaptador, frente al cual el autor reporta las métricas defensivas de la tabla anterior; no se ofrecen cifras del base para contrastar.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargarse con PEFT sobre la revisión exacta `cfbefacb99257ffa30c83adab238a50856ac3083` de `microsoft/Phi-4-mini-instruct`.
- Licencia no disponible en la ficha; la model card remite a la licencia y términos de acceso del modelo base, que deben revisarse antes de cualquier uso, incluido el comercial.
- Las métricas publicadas son del corte de publicación y no garantizan comportamiento en un despliegue nuevo; el autor exige re-evaluar el adaptador en un panel aprobado antes de desplegar.
- "Benign accuracy" de 0.672 indica una precisión moderada en entradas benignas; puede afectar la utilidad en tareas generales.
- Un "release" no implica seguridad amplia, robustez general ni autorización para uso ofensivo, según el propio autor.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; heredados en parte del modelo base.
- Idiomas y longitud de contexto: no disponibles; no asumir cobertura multilingüe ni ventanas largas sin verificarlo en el base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no acreditados.
- El ejemplo de carga usa `revision="<immutable repository commit>"` como marcador; en producción debe fijarse un commit inmutable concreto.

## Enlaces

- Hugging Face: https://huggingface.co/ai-defense/phi-4-mini-instruct-defender-lora
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
