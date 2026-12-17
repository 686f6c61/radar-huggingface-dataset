# AlicanKiraz0/HaloMG-E4B-GGUF-Q8_0

## Resumen

HaloMG-E4B-GGUF-Q8_0 es una cuantización en formato GGUF con precisión Q8_0 del modelo AlicanKiraz0/NVIDIA-Nemotron-3.5-Bolt-E4B-CyberSec-16K-BF16-Abliterated, un modelo afinado para tareas de ciberseguridad ofensiva y evaluación de modelos. Lo publica el usuario AlicanKiraz0 en Hugging Face y está pensado para su uso con llama.cpp y entornos compatibles con GGUF, lo que facilita su despliegue en local sin necesidad de infraestructura de GPU de datacenter.

El modelo deriva de la familia Nemotron 3.5 Bolt E4B de NVIDIA, con un total de 7.463.013.674 parámetros según los metadatos del Hub, y una ventana de contexto de 16K tokens inferida del sufijo "16K" del nombre del modelo base. Está orientado a generación de texto conversacional en inglés y turco, con especial énfasis en dominios de seguridad.

Su relevancia actual radica en que ofrece una alternativa cuantizada y ejecutable localmente para casos de uso de ciberseguridad, con licencia OpenMDW 1.1 y acceso restringido (gated) que requiere aceptar condiciones en Hugging Face antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Nemotron 3.5 Bolt E4B; detalles específicos no disponibles) |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | 16K tokens (inferido del nombre del modelo base) |
| Tipos de cuantizacion | Q8_0 (este repositorio); el modelo base está en BF16 |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un modelo derivado de NVIDIA Nemotron 3.5 Bolt E4B, con 7.463.013.674 parámetros totales y una ventana de contexto de 16K tokens. El nombre del modelo base indica que fue sometido a un proceso de "abliteration" (eliminación de capas de rechazo) y afinado específicamente para ciberseguridad ("CyberSec").

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. La cuantización Q8_0 reduce los pesos a 8 bits por parámetro, lo que explica que el repositorio ocupe 8.9 GB frente a los ~15 GB que ocuparía el modelo base en BF16.

## Capacidades

- Generación de texto conversacional en inglés y turco.
- Especialización declarada en ciberseguridad ofensiva y evaluación de modelos de seguridad.
- Soporte de conversaciones multi-turno (etiqueta "conversational").
- Compatible con endpoints de Hugging Face ("endpoints_compatible").
- Ejecutable mediante llama.cpp gracias al formato GGUF.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Análisis de vulnerabilidades en entornos controlados: el modelo puede utilizarse para generar hipótesis sobre vectores de ataque y revisar configuraciones de seguridad en laboratorios de pruebas, aprovechando su afinado específico en ciberseguridad ofensiva.
- Formación y concienciación en seguridad: generación de escenarios de phishing simulado o ejercicios de red team para entrenamiento de equipos, con la ventaja de ejecutarse localmente sin enviar datos sensibles a la nube.
- Evaluación de modelos de seguridad: el modelo está etiquetado para "model-evaluation" y "research", por lo que puede servir como referencia en benchmarks de robustez frente a prompts maliciosos.
- Investigación académica en seguridad: al ejecutarse en llama.cpp con Q8_0, permite reproducir experimentos en hardware modesto con una pérdida de precisión mínima respecto al BF16.
- Asistente de documentación técnica de seguridad: generación de explicaciones sobre CVEs, vectores de ataque y contramedidas en inglés o turco.
- Automatización de revisiones de código orientadas a seguridad: análisis de fragmentos de código en busca de patrones inseguros, integrable en pipelines locales de CI mediante llama.cpp.
- Soporte multilingüe en turco para equipos de seguridad: atención a investigadores turcoparlantes que necesiten respuestas técnicas en su idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB para el archivo GGUF Q8_0 de 8.9 GB, más overhead de contexto y KV cache.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para ejecución cómoda con contexto completo de 16K; GPUs de 12 GB como RTX 3060 12GB o RTX 4070 pueden funcionar con contexto reducido.
- Cabe en GPU de consumo: sí, en GPUs con 12 GB o más de VRAM; en GPUs de 8 GB requeriría reducir el contexto o usar cuantizaciones menores (no disponibles en este repositorio).
- Opciones de despliegue: llama.cpp (nativo del formato), Ollama (importando el GGUF), y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| HaloMG-E4B-GGUF-Q8_0 | 7.46B | 16K | OpenMDW 1.1 | GGUF Q8_0 | Gated en HF |
| Modelo base (Nemotron 3.5 Bolt E4B CyberSec BF16 Abliterated) | 7.46B | 16K | OpenMDW 1.1 | BF16 | Gated en HF |
| Modelos de ciberseguridad comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente sobre modelos alternativos de la misma categoría (ciberseguridad ofensiva, ~7B parámetros) para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El modelo está afinado para ciberseguridad ofensiva, lo que implica riesgos de uso dual; debe emplearse únicamente en entornos autorizados y con fines legítimos.
- El proceso de "abliteration" del modelo base elimina capas de rechazo, lo que puede incrementar la probabilidad de generar contenido sensible o inapropiado sin filtros.
- Riesgo de alucinación inherente a modelos de 7B parámetros, especialmente en dominios técnicos especializados.
- Ventana de contexto limitada a 16K tokens, insuficiente para análisis de documentos extensos o repositorios completos.
- Soporte lingüístico restringido a inglés y turco; no se garantiza calidad en castellano u otros idiomas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, lo que puede complicar la automatización en pipelines.
- La cuantización Q8_0 introduce una pérdida mínima pero no nula de precisión respecto al BF16 original.
- No se documentan evaluaciones de sesgo ni de seguridad del modelo cuantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AlicanKiraz0/HaloMG-E4B-GGUF-Q8_0
- Modelo base: https://huggingface.co/AlicanKiraz0/NVIDIA-Nemotron-3.5-Bolt-E4B-CyberSec-16K-BF16-Abliterated
- Licencia OpenMDW 1.1: https://huggingface.co/docs/hub/model-licenses (referencia general de licencias de Hugging Face)
