# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_20f45024

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_20f45024 es un modelo de lenguaje químico preentrenado por bisectgroup, orientado a la generación de moléculas representadas en notación SMILES. Se construye sobre la arquitectura Qwen3 (un transformer decoder-only) con 31.928.064 parámetros totales y una anchura de modelo (`d_model`) de 384, lo que lo sitúa en la categoría de modelos pequeños especializados en un dominio científico concreto.

El modelo forma parte de la familia NovoMolGen y se ha entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. Esta decisión técnica permite escalar hiperparámetros de forma coherente entre distintas anchuras del modelo, pero introduce una dependencia crítica en la inferencia: los logits deben multiplicarse por `384 / d_model` para preservar la temperatura efectiva. En este checkpoint concreto, `d_model = 384`, por lo que el multiplicador es 1, aunque el autor recomienda cargar siempre mediante `load_novomolgen` para que la escala se aplique automáticamente.

Su relevancia actual radica en el uso de modelos de lenguaje pequeños y especializados como alternativa eficiente a modelos generalistas para tareas de química computacional, como la generación de moléculas válidas o el diseño molecular asistido. La licencia Apache 2.0 facilita su integración en pipelines de investigación y producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 31.928.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponible (modelo especializado en SMILES, no en lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3, un transformer decoder-only con atención causal estándar. El checkpoint tiene 31.928.064 parámetros y una anchura `d_model = 384`, coherente con la anchura base de muP (`d_base = 384`). El entrenamiento se realiza bajo maximal-update parameterization, una técnica que permite transferir hiperparámetros óptimos entre modelos de distinto tamaño y estabilizar el entrenamiento a distintas escalas. La consecuencia práctica es que la lectura de logits debe escalarse por `384 / d_model`; en este checkpoint el factor es 1, pero el autor exige cargar mediante `load_novomolgen` para garantizar la aplicación del hook de escalado.

El sufijo del nombre (`smiles_atomwise_20f45024`) sugiere un entrenamiento orientado a SMILES con una estrategia de tokenización o modelado atom-wise y un identificador de configuración o ejecución (`20f45024`). No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto especializado en notación SMILES para moléculas químicas.
- Modelado de secuencias químicas bajo un esquema atom-wise, orientado a la generación de estructuras moleculares válidas.
- Inferencia compatible con la librería `transformers` y con text-generation-inference (`endpoints_compatible`).
- Soporte de carga mediante la utilidad `load_novomolgen`, que instala el hook de escalado muP en la lectura de logits.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni agentes.
- No se documentan capacidades multilingües en lenguaje natural ni capacidades de visión o audio.
- No se documenta un modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Generación de moléculas candidatas en descubrimiento de fármacos: el modelo puede muestrear secuencias SMILES como punto de partida para cribados virtuales, aprovechando su especialización en el dominio químico y su reducido tamaño para generar grandes volúmenes de candidatos en GPU de gama media.
- Aumento de datos para modelos predictivos de propiedades: se pueden generar moléculas sintéticas en SMILES para ampliar datasets de entrenamiento de modelos de predicción de actividad, toxicidad o solubilidad, con la ventaja de que el modelo es ligero y desplegable en local.
- Filtrado y priorización de librerías químicas: integrado en un pipeline que valide la validez sintáctica de SMILES generados o propuestos, el modelo puede puntuar secuencias y descartar candidatos poco probables antes de costosas simulaciones de docking.
- Diseño molecular condicionado por prompt: al ser un modelo de lenguaje, puede recibir prefijos o contextos en SMILES para continuar o modificar fragmentos moleculares, útil en estrategias de optimización de leads.
- Prototipado rápido en investigación académica: su tamaño de ~32M parámetros permite experimentar con fine-tuning o evaluación en una única GPU consumer, lo que facilita la reproducción de experimentos y la iteración sobre tokenización atom-wise.
- Integración en servicios de generación de texto con TGI: al ser compatible con text-generation-inference y con la API de `transformers`, puede desplegarse como endpoint interno para herramientas de química computacional que necesiten generar o completar SMILES bajo demanda.
- Docencia y formación en quimioinformática: sirve como ejemplo didáctico de modelo de lenguaje de dominio específico, con un caso claro de parametrización muP y de gestión de escalado de logits en inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 128 MB solo para pesos (31,9M × 4 bytes), más overhead de activaciones y KV cache; en la práctica, menos de 1 GB en la mayoría de configuraciones.
- VRAM estimada en fp16/bf16: aproximadamente 64 MB para pesos, más overhead; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en cuantización de 8 bits: aproximadamente 32 MB para pesos; en 4 bits, aproximadamente 16 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funcionan RTX 3060, RTX 4060, RTX 4090, A100, H100 y también CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `transformers` (con `load_novomolgen` para aplicar el escalado muP), text-generation-inference (etiqueta `endpoints_compatible`), y potencialmente llama.cpp u Ollama si se generan conversiones GGUF, aunque no se documentan conversiones oficiales.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera baja latencia y alto throughput en GPU consumer, pero no hay cifras publicadas.
- Advertencia de despliegue: no muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP `384 / d_model`; en este checkpoint el factor es 1, pero el uso de `load_novomolgen` es obligatorio según el autor para garantizar consistencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise_20f45024 | 31,9M | no disponible | SMILES / química | Apache 2.0 | Hugging Face (bisectgroup) |
| Modelos Qwen3 pequeños (p. ej. Qwen3-0.6B) | ~600M | no disponible en esta ficha | Lenguaje general | Apache 2.0 (según familia Qwen3) | Hugging Face |
| Modelos químicos tipo ChemGPT / MolGPT | no disponible en esta ficha | no disponible | SMILES / química | variable | variable |

No se dispone de datos suficientes en la información proporcionada para establecer comparativas cuantitativas de rendimiento con alternativas. La comparativa se limita a parámetros, dominio y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo entrenado sobre datos químicos, puede reflejar sesgos de las bases de datos de moléculas utilizadas (por ejemplo, sobrerrepresentación de ciertas familias químicas).
- Riesgo de alucinación: como modelo generativo, puede producir secuencias SMILES sintácticamente inválidas o químicamente inestables; es imprescindible validar la validez y propiedades de las moléculas generadas antes de usarlas en producción o en cribados.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto; el modelo está especializado en SMILES y no debe esperarse buen rendimiento en lenguaje natural ni en tareas multilingües.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no obstante, el uso en aplicaciones reguladas (fármacos, materiales) requiere validación externa.
- Caveat crítico de inferencia: no muestrear con `AutoModelForCausalLM` sin aplicar el escalado muP `384 / d_model`; en este checkpoint el factor es 1, pero en otros de la familia NovoMolGen con `d_model != 384` el muestreo directo produce temperaturas efectivas incorrectas.
- Dependencia de código externo: la carga recomendada requiere `src.utils.runtime.download_revision` y `load_novomolgen`, que no forman parte de `transformers` estándar y deben obtenerse del repositorio del autor.
- Metadatos incompletos: no se documentan longitud de contexto, idiomas, cuantizaciones oficiales ni benchmarks; la evaluación en producción debería incluir validación propia de validez SMILES y propiedades moleculares.
- Fecha de creación y actualización en el Hub (2026-12-15) y ausencia de descargas y likes en el momento de la consulta: el modelo es reciente y con poca tracción pública, lo que reduce la evidencia comunitaria disponible.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_20f45024
- Repositorio del autor / código de carga (`src.utils.runtime`): no disponible como enlace directo en la información proporcionada
- Paper: no disponible
- Blog: no disponible
- Demo: no disponible
