# guicybercode/Tucano-630m-GGUF

## Resumen

Tucano-630m-GGUF es una conversión a formato GGUF del modelo de lenguaje Tucano-630m, desarrollado originalmente por el grupo TucanoBR (Nicholas Kluge Corrêa, Aniket Sen, Sophia Falk y Shiza Fatimah) y publicado en el paper arXiv:2411.07854. La conversión la firma el usuario guicybercode, que se limita a transformar los pesos originales a cuantizaciones Q4_K_M, Q8_0 y F16 para permitir su ejecución en CPU mediante llama.cpp y Ollama, sin necesidad de GPU ni de Python.

El modelo base es un causal LM de arquitectura tipo Llama con 630.253.568 parámetros totales (unos 630 millones), entrenado específicamente para portugués, con especial atención al portugués de Brasil, sobre el dataset GigaVerbo de TucanoBR. Su relevancia radica en que ofrece una alternativa ligera y de licencia permisiva para tareas de generación de texto en portugués que deban ejecutarse en hardware modesto o en entornos aislados.

Esta ficha describe la versión cuantizada distribuida en este repositorio. El autor de la conversión no ha ejecutado benchmarks sobre los ficheros GGUF; las evaluaciones disponibles corresponden al modelo original. El repositorio acumula 153 descargas y no tiene likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (según tags del repo: llama, causal-lm) |
| Parametros totales | 630.253.568 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F16 |
| Idiomas soportados | Portugués (pt), con orientación a portugués de Brasil (pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (también existen pesos originales en safetensors en el repo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de unos 630 millones de parámetros, etiquetado como Llama en el repositorio y entrenado sobre el dataset GigaVerbo de TucanoBR, según los metadatos de la model card. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esos datos corresponden a la model card del modelo original TucanoBR/Tucano-630m, que no se ha incluido en esta consulta.

La aportación de este repositorio es exclusivamente de formato: los pesos se convirtieron con convert_hf_to_gguf.py a F16 y después se cuantizaron con llama-quantize a Q4_K_M y Q8_0 usando una compilación de llama.cpp master sobre Linux x86_64. No hay innovaciones arquitectónicas propias de esta conversión ni modificaciones de los pesos más allá de la cuantización.

## Capacidades

- Generación de texto en portugués: completado de frases y texto libre, como demuestra el smoke test con el prompt "A capital do Brasil é".
- Modelo causal de base (base model): no está afinado para seguir instrucciones ni para diálogo conversacional con plantilla de chat, según se desprende del uso de llama-completion sin chat template.
- Ejecución en CPU: los tres ficheros GGUF están pensados para inferencia local sin GPU.
- Compatibilidad con llama.cpp y Ollama, además de text-generation-inference según los tags.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al portugués según los metadatos de idioma.

## Casos de uso

- Generación de texto en portugués en entornos sin GPU: el fichero Q4_K_M de 387 MB permite ejecutar el modelo en portátiles y servidores modestos con llama.cpp u Ollama, útil para prototipos y demos locales.
- Completado de texto y autocompletado editorial: el modelo puede continuar frases y párrafos en portugués, adecuado para borradores o generación de variantes de texto en herramientas de escritura.
- Filtrado y clasificación de texto en portugués: al ser un modelo causal pequeño, puede emplearse para puntuar o generar continuaciones que sirvan como señal en pipelines de clasificación o etiquetado de corpus en portugués.
- Experimentación académica con modelos pequeños: su tamaño de 630 M y licencia Apache-2.0 lo hacen apropiado para estudios de cuantización, evaluación de modelos ligeros o comparativas de inferencia en CPU.
- Despliegue en entornos aislados o con recursos restringidos: al no requerir GPU ni Python, encaja en contenedores ligeros, dispositivos edge o sistemas con políticas estrictas de dependencias.
- Generación de datos sintéticos en portugués para aumento de corpus: el modelo puede producir texto de relleno o variaciones léxicas en portugués de Brasil para tareas de data augmentation, con revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor de la conversión indica explícitamente que no se ejecutaron benchmarks sobre los ficheros cuantizados y remite a la model card original para las evaluaciones. El smoke test incluido (prompt "A capital do Brasil é", 48 tokens, temperatura 0) solo verifica que los ficheros cargan y generan texto en portugués, y no constituye una evaluación; además, las salidas mostradas contienen afirmaciones factualmente incorrectas sobre la capital de Brasil.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica si se ejecuta en CPU; en GPU, el fichero Q4_K_M (387 MB) necesita menos de 1 GB de VRAM, el Q8_0 (671 MB) alrededor de 1 GB y el F16 (1,26 GB) en torno a 1,5-2 GB incluyendo overhead.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 2 GB de VRAM puede cargar el F16; para Q4_K_M basta con GPUs integradas o incluso CPU pura.
- Cabe en GPU consumer: sí, en todas las gamas actuales, incluidas RTX 3060, RTX 4060 y superiores, y también en muchas iGPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-completion, llama-server), Ollama, y text-generation-inference según los tags del repositorio.
- Latencia y throughput estimados: no disponible; el autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Tucano-630m-GGUF | 630 M | no disponible | pt | Apache-2.0 | GGUF |
| TucanoBR/Tucano-630m (original) | 630 M | no disponible | pt | Apache-2.0 | safetensors |
| Modelos pequeños multilingües tipo Qwen2.5-0.5B | ~500 M | no disponible en esta ficha | multilingüe | variable | safetensors, GGUF |

La comparación con alternativas de otros fabricantes no puede completarse con rigor porque no se dispone de sus especificaciones en la información proporcionada; los datos de contexto, rendimiento y disponibilidad de esos modelos no están verificados aquí.

## Limitaciones y advertencias

- Alucinación factual: el propio smoke test del autor muestra continuaciones incorrectas sobre la capital de Brasil, lo que evidencia riesgo de afirmaciones falsas incluso en dominios básicos.
- Modelo base sin ajuste instructivo: no está entrenado para seguir instrucciones ni para conversación con plantilla de chat; su uso requiere prompts de completado.
- Cobertura lingüística limitada: solo portugués, con sesgo hacia portugués de Brasil; el rendimiento en otras variantes o idiomas no está documentado.
- Sin benchmarks de la versión cuantizada: no hay datos que garanticen la calidad de Q4_K_M frente a F16 más allá del smoke test.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin verificar el valor en la model card original.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de atribución a TucanoBR y al autor de la conversión.
- Repositorio de terceros: la conversión no la firma el equipo original; para producción conviene validar los ficheros y, si es posible, reproducir la cuantización desde los pesos safetensors oficiales.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/guicybercode/Tucano-630m-GGUF
- Modelo base original: https://huggingface.co/TucanoBR/Tucano-630m
- Paper de TucanoBR: https://arxiv.org/abs/2411.07854
- Dataset GigaVerbo: https://huggingface.co/datasets/TucanoBR/GigaVerbo
