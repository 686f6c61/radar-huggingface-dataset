# AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-GGUF es una recuantización en formato GGUF, con ajuste "uncensored", del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por AtomicChat. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 95.192.439.439 parámetros totales y aproximadamente 7B parámetros activos por token, según indica el sufijo A7B del identificador. Acepta entrada de imagen y texto (pipeline image-text-to-text).

La ficha resulta relevante porque ofrece variantes cuantizadas de 23,51 GB a 53,38 GB que permiten ejecutar un modelo MoE de ~95B en hardware de consumo y en servidores con una sola GPU, mediante llama.cpp o la aplicación Atomic Chat. La versión "uncensored" elimina o relaja los filtros de rechazo del modelo base, lo que interesa a quienes necesitan respuestas sin negativas por contenido sensible, pero implica riesgos legales y de seguridad que deben evaluarse antes de usarla en producción. El repositorio acumula 430.990 descargas y 158 likes, lo que indica una adopción considerable pese a ser una edición experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal imagen-texto |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7B (según sufijo A7B; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS, IQ2_S, IQ2_M, Q3_K_M, MXFP4_MOE (imatrix) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (pesos) + mmproj GGUF BF16 de 3,38 GB para visión |
| Tamano del repo | 279,3 GB |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts de 95.192.439.439 parámetros totales y aproximadamente 7B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. La variante aquí publicada es una recuantización GGUF realizada por AtomicChat a partir de los pesos del modelo base, con cuantizaciones que van de IQ1_S (23,51 GB) a MXFP4_MOE (53,38 GB) y uso de matrices de importancia (imatrix) para preservar calidad en los niveles bajos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF, DPO u otras técnicas de alineación. La edición "uncensored" es un ajuste experimental de AtomicChat que modifica el comportamiento de rechazo del modelo; no se documenta el método exacto empleado. Para la modalidad de imagen se requiere cargar por separado el proyector de visión mmproj en BF16 (3,38 GB) mediante el parámetro `--mmproj`.

## Capacidades

- Generación de texto conversacional en modo multi-turno.
- Comprensión de imágenes combinada con texto (image-text-to-text) mediante el proyector mmproj.
- Razonamiento y generación de código, heredados del modelo base (sin benchmarks publicados en la información disponible).
- Comportamiento "uncensored": el modelo no aplica los filtros de rechazo típicos del modelo base.
- Compatible con endpoints (tag endpoints_compatible) y con el formato conversacional estándar de llama.cpp.
- Capacidades de tool calling, agentes y multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local de texto sin restricciones de filtrado: útil para investigación en seguridad, red teaming o generación creativa que el modelo base rechazaría; requiere revisión humana por el riesgo de contenido inapropiado.
- Análisis de imágenes en local: con el mmproj BF16 cargado, el modelo puede describir o extraer información de capturas, documentos escaneados o fotografías sin enviar datos a la nube, lo que encaja en flujos con requisitos de privacidad.
- Despliegue en estaciones de trabajo con una sola GPU: las variantes IQ2_S (28,79 GB) o IQ2_M (34,71 GB) caben en GPUs de 32-48 GB y permiten servir un MoE de ~95B con ~7B activos, con buen throughput por token.
- Prototipado de agentes conversacionales: la naturaleza MoE reduce el coste por token, lo que abarata iteraciones en entornos de desarrollo con llama.cpp o Atomic Chat.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece seis niveles de cuantización con checksums SHA-256 y torrents, lo que facilita estudios de degradación de calidad frente a tamaño.
- Generación de código en entornos aislados: para pipelines internos sin acceso a APIs externas, aunque sin benchmarks publicados conviene validar la calidad antes de adoptarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~24 GB (IQ1_S, 23,51 GB de pesos) y ~54 GB (MXFP4_MOE, 53,38 GB), más overhead de contexto KV y, si se usa visión, 3,38 GB adicionales del mmproj.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para las cuantizaciones mayores; RTX 4090 (24 GB) solo permite IQ1_S con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 únicamente con IQ1_S y contexto corto; para IQ2_S o superiores se necesita hardware de 32 GB o más (RTX A6000, A100 40 GB).
- Opciones de despliegue: llama.cpp (soporte nativo GGUF y `--mmproj`), Atomic Chat (aplicación del autor), y API alojada en aimlapi.com; vLLM, Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles; al tratarse de un MoE con ~7B activos, el throughput por token debería ser sustancialmente mayor que el de un denso de 95B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored (este) | 95,2B totales / ~7B activos | No disponible | mistral-5-ecosystem-open-weight-license | GGUF | Edición uncensored experimental de AtomicChat |
| NemoChonk-Nano-95B-A7B-GGUF (original AtomicChat) | 95,2B / ~7B activos | No disponible | mistral-5-ecosystem-open-weight-license | GGUF | Misma base sin edición uncensored |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / ~7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Pesos originales | Modelo base oficial de Mistral AI |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La edición "uncensored" elimina filtros de rechazo: puede generar contenido dañino, ilegal o sesgado; no es apta para productos orientados al público sin moderación adicional.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad factual.
- Las cuantizaciones IQ1_S e IQ2_XXS degradan notablemente la calidad frente a los pesos originales; para uso serio se recomienda Q3_K_M o MXFP4_MOE.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones específicas de uso comercial que deben revisarse en LICENSE.md antes de desplegar en producción.
- Idiomas soportados y longitud de contexto no documentados: no se puede garantizar cobertura multilingüe ni contextos largos.
- El modelo es una "Preview" del base y una edición experimental de terceros: no hay garantía de soporte, mantenimiento ni parches de seguridad.
- El proyector de visión debe descargarse por separado (3,38 GB) y cargarse con `--mmproj`; sin él, las capacidades de imagen no funcionan.
- El tamaño del repo (279,3 GB) implica descargas muy pesadas si se quieren todas las variantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF originales (sin uncensored): https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-GGUF
- Proyector de visión BF16: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-Uncensored-GGUF/resolve/main/mmproj-NemoChonk-Nano-95B-A7B-Preview-BF16.gguf
- Aplicación Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API alojada: https://aimlapi.com/models/aimlapi-nemochonk-nano-95b-a7b-uncensored
