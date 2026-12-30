# dendriteholdings/Ingot-VIII-Muse-30B

## Resumen
Ingot-VIII-Muse-30B es un modelo de generación de texto en formato GGUF publicado por dendriteholdings como espejo público de una cuantización ganadora en Ingot, una subred de Bittensor en la que los mineros cuantizan un modelo profesor fijo y el validador corona la copia más fiel al original. El modelo base es meta-models/Muse-Glimmer-1.5-30B, y los pesos corresponden byte a byte a la subida del minero (hotkey `5CycujVJszrsxga1Q1xpnddefyBHRLKgYp6bMovuQooakNHr`, uid 140), coronada con el identificador de envío `58b9d812-2487-4d5c-b58a-58a1b8079233`.

El objetivo no es entrenar un modelo nuevo, sino preservar la distribución de probabilidad del profesor tras la cuantización. La métrica empleada es la divergencia KL(profesor ‖ modelo) por token de respuesta frente al profesor en BF16, ponderando cada dominio por su peso en las muestras: 0,01838 en su evaluación ganadora, frente a 0,01957 del "king" al que batió.

Su relevancia es acotada pero técnica: el repositorio tiene, a fecha de creación, 0 descargas y 0 likes, no declara licencia ni idiomas, y requiere una bifurcación concreta de llama.cpp (DendriteLabs, commit `40e2018`) porque el llama.cpp estándar no ejecuta este GGUF. El repo ocupa 10,8 GB y los metadatos del Hub reportan 27.854.794.240 parámetros, aunque el nombre comercial indica "30B".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, según inferencia por el modelo profesor; no confirmado en la información) |
| Parametros totales | 27.854.794.240 (metadatos del Hub); etiquetado como 30B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (nivel de cuantizacion exacto no disponible); tamaño de archivo de referencia 10,8 GB |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (`Ingot-VIII-Muse-30B.gguf`) |

## Arquitectura y entrenamiento
No se publican detalles de arquitectura: la model card solo indica que el modelo base es meta-models/Muse-Glimmer-1.5-30B con relación `quantized`, y que los pesos son la carga del minero sin modificaciones. No hay información sobre capas, tipo de atención, dimensión oculta, tokens de entrenamiento originales ni proceso de alineamiento (RLHF/DPO) del profesor.

El proceso que produce este modelo es un procedimiento de cuantización evaluada, no un entrenamiento: los mineros de la subred Ingot cuantizan el profesor y el validador mide la fidelidad mediante KL de las distribuciones de siguiente token sobre los tokens de respuesta, agregando dominios por su participación en las muestras. El GGUF reutiliza el layout y el tokenizador de dendriteholdings/Ingot-genesis-Muse-30B-11GB (`Ingot-genesis-Muse-30B-11GB.gguf`). En la evaluación ganadora obtuvo KL 0,01838 frente a 0,01957 del modelo al que desbancó.

## Capacidades
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Copia cuantizada orientada a fidelidad al profesor: se espera que replique el comportamiento del original, pero las capacidades concretas del modelo base no están documentadas en la model card.
- Soporte de chat plantilla vía `--jinja` en llama-server (según comando de ejecución proporcionado).
- Tool calling y function calling: no disponible.
- Capacidades de agentes, razonamiento multi-paso o modo thinking: no disponible.
- Capacidades multilingües: no disponibles (la card no lista idiomas).
- Visión o audio: no disponible.

## Casos de uso
- Replicación de la fidelidad al profesor en entornos de evaluación: usar el modelo para reconstruir las distribuciones de salida del profesor en BF16 sin disponer de sus pesos completos, midiendo KL sobre un conjunto de prompts por dominio.
- Verificación de cuantizaciones en pipelines de subred Ingot: servir el modelo con llama-server y comparar sus logprobs frente a los del profesor para reproducir las métricas de validador (KL 0,01838 en el eval ganador).
- Cliente conversacional compatible con API de endpoints: al exponerse con `--jinja`, puede conectarse a clientes que consumen la API de chat de llama-server para pruebas internas de integración.
- Entrenamiento y calibración de evaluadores de cuantización: usar las salidas del GGUF como referencia negativa/positiva para calibrar métricas de KL y detectar derivas de cuantización antes de coronar un modelo.
- Distribución sin dependencia de formatos de cuantización propietarios alternativos: despliegue en GPU con `-ngl 99 --jinja` en el fork de Dendrite, útil para entornos donde se quiere un único archivo GGUF de 10,8 GB por réplica.
- Reproducibilidad de artefactos de una subred: mantener un espejo público (este repo) para auditar una copia coronada en Ingot en un momento concreto del commit evaluado.

## Benchmarks y rendimiento
No hay tablas de benchmarks públicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica de calidad proporcionada es la divergencia KL frente al profesor en BF16:

| Modelo | KL (profesor ‖ modelo), pond. por dominio |
|---|---|
| Ingot-VIII-Muse-30B, eval ganador | 0,01838 |
| King al que batió, misma eval | 0,01957 |

## Requisitos de hardware
- Tamaño del repo: 10,8 GB (archivo GGUF único), lo que sugiere una cuantización de ~2,9 a 3,1 bits por parámetro si se usan los 27,85 mil millones de parámetros de los metadatos.
- VRAM mínima estimada: alrededor de 12-14 GB para el archivo más estado de KV cache y buffers, aunque no hay mediciones publicadas (estimación orientativa, no dato del autor).
- Valores de VRAM, GPU recomendadas, latencia y throughput: no disponibles.
- Opciones de despliegue: no sirve con llama.cpp estándar; se necesita el fork de DendriteLabs de PrismML/llama.cpp en el commit `40e2018879d328e41cb0695ecaa862755172612c`, compilado con `-DGGML_CUDA=ON`. vLLM, TGI u Ollama no están soportados según la información disponible.
- Comando de referencia: `build/bin/llama-server -m Ingot-VIII-Muse-30B.gguf -ngl 99 -fa on --jinja`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-VIII-Muse-30B (este) | 27,85 B (metadatos) | no disponible | KL 0,01838 vs profesor | no disponible | GGUF en HF, fork Dendrite |
| Ingot-genesis-Muse-30B-11GB | no disponible (etiquetado 30B) | no disponible | no disponible | no disponible | GGUF en HF |
| King batido en la misma eval | no disponible | no disponible | KL 0,01957 | no disponible | no disponible |
| meta-models/Muse-Glimmer-1.5-30B (profesor) | no disponible | no disponible | referencia BF16 | no disponible | no disponible |

No se dispone de información sobre modelos comparables de otros proveedores ni de puntuaciones de benchmarks que permitan situar este modelo frente a alternativas convencionales.

## Limitaciones y advertencias
- Licencia no declarada: no consta si se permite uso comercial, modificación o redistribución; debe tratarse como uso no autorizado a efectos jurídicos hasta confirmar la del modelo base.
- Dependencia de un fork específico de llama.cpp (DendriteLabs, commit `40e2018`); el llama.cpp estándar no ejecuta el archivo. El compatibilidad con herramientas de inferencia habituales no está garantizada.
- Sin soporte documentado de cuantización alternativa, plantillas de chat alternativas, idiomas o contexto máximo; cualquier despliegue en producción debería verificar primero estos parámetros a nivel de archivo.
- Riesgo de alucinación desconocido y sin evaluación independiente; la única señal de calidad es el KL frente al profesor, que mide fidelidad, no corrección ni utilidad.
- La métrica KL es agregada por dominios ponderados por participación en las muestras; no informa del comportamiento real en prompts no representados en el eval.
- Sesgos: no disponibles; no se ha auditado el modelo, y el proceso de cuantización puede alterar la distribución en colas largas o dominios raros.
- Repositorio con 0 descargas y 0 likes a fecha de creación (2026-12-30), lo que sugiere ausencia de validación comunitaria.
- Fecha de creación y actualización muy próximas (menos de un minuto), lo que indica una publicación automatizada sin revisión posterior aparente.

## Enlaces
- [Repositorio en Hugging Face](https://huggingface.co/dendriteholdings/Ingot-VIII-Muse-30B)
- [Modelo de referencia de layout y tokenizer (Ingot-genesis-Muse-30B-11GB)](https://huggingface.co/dendriteholdings/Ingot-genesis-Muse-30B-11GB)
- [Fork de llama.cpp de DendriteLabs (commit 40e2018)](https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c)
- [Repositorio DendriteLabs/llama.cpp](https://github.com/DendriteLabs/llama.cpp)
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (no se ha proporcionado URL directa; extráigase de la ficha del modelo base en el Hub)
- Papers, blogs y demos: no disponible
