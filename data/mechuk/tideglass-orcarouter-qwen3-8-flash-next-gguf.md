# MECHUK/Tideglass-OrcaRouter-Qwen3.8-Flash-Next-GGUF

## Resumen

Tideglass OrcaRouter Qwen3.8-Flash-Next B3 Abliterated Q4_0 es una cuantización GGUF de precisión mixta del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario MECHUK. No se trata de un modelo entrenado desde cero, sino de una modificación estática de los pesos originales: parte de la cuantización Q4_0 de bartowski, incorpora una dirección de abliteración (OrcaRouter) proyectada sobre 146 tensores, restaura 192 tensores de hiper-conexiones en BF16 y embebe una tabla PLE en IQ4_NL. El resultado son tres shards GGUF que suman 101.513.070.720 bytes (94,54 GiB) y 1.224 tensores.

La arquitectura subyacente es `qwen4exp`, un transformer con mezcla de expertos (MoE) de 48 bloques, tamaño oculto de 2.560, 512 expertos enrutados por bloque y enrutamiento top-10. El modelo base declara 176.943.899.520 parámetros totales en safetensors. La longitud de contexto nativa del GGUF es de 262.144 tokens, ampliable a 393.216 mediante configuración YaRN del motor.

Su relevancia es doble: por un lado, ofrece una versión abliterada empaquetada lista para usar sin necesidad de vectores de control en tiempo de ejecución; por otro, está optimizada para despliegue en hardware AMD antiguo (gfx906, MI50) mediante el motor GCNStrata, con un bundle que incluye runtime MTP, proyector de visión y un pack de despliegue preconfigurado para cuatro GPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (transformer MoE), 48 bloques, hidden size 2.560 |
| Parametros totales | 176.943.899.520 (modelo base en safetensors) |
| Parametros activos | no disponible (top-10 de 512 expertos enrutados por bloque) |
| Longitud de contexto | 262.144 tokens nativos en GGUF; 393.216 con YaRN (rope-scale 1.5) |
| Tipos de cuantizacion | Q4_0 (base), Q4_1, Q5_0, Q6_K, Q8_0, IQ4_NL, BF16, F16, F32 (precisión mixta) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (3 shards), más artefactos binarios MTP y GGUF de visión |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de tipo `qwen4exp`: 48 bloques, dimensión oculta de 2.560, 512 expertos enrutados por bloque con enrutamiento top-10. El checkpoint GGUF incorpora además hiper-conexiones (192 tensores de proyección HC restaurados en BF16 desde el donante de bartowski) y una tabla PLE (probablemente "per-layer embeddings" o similar) embebida en IQ4_NL. La cuantización es de precisión mixta: aunque la etiqueta base es Q4_0, el bundle contiene tensores Q4_1, Q5_0, Q6_K, Q8_0, IQ4_NL, BF16, F16 y F32, con la cabeza de vocabulario en Q6_K.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni procesos de RLHF/DPO del modelo base. La modificación de abliteración es estática: la dirección de rechazo de OrcaRouter (publicada por Goghor) se proyecta sobre 146 tensores (embeddings de token, salidas de atención/SSM, proyecciones down de expertos enrutados y compartidos, y valor PLE), de modo que el edit ya está en los pesos y no requiere flag de vector de control en runtime. El bundle incluye además un runtime MTP (multi-token prediction) nativo con proyecciones dense en Q8_0, auxiliares BF16/F32 y expertos en layout Q2_0, así como un GGUF MTP separado de 2.786.568.256 bytes.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con proyector de visión F16 opcional de 904.003.840 bytes.
- Capacidades multimodales vía `mmproj-Qwen3.8-Flash-Next-f16.gguf`.
- Decodificación especulativa mediante MTP (multi-token prediction) integrado en el runtime GCNStrata.
- Comportamiento abliterado: se ha eliminado estáticamente la dirección de rechazo, por lo que el modelo no aplica las negativas típicas del alineamiento original.
- Soporte de contexto largo (262.144 tokens nativos, ampliable a 393.216 con YaRN).
- Compatibilidad con endpoints OpenAI (`/v1`) a través del servidor de GCNStrata.
- No se documentan capacidades específicas de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Despliegue en hardware AMD legacy: el bundle está diseñado para cuatro GPUs MI50 (gfx906) de 16 GiB con 121 GiB de RAM de host, ejecutando el motor GCNStrata con cachés de expertos en GPU y pesos en host. Es adecuado para reutilizar infraestructura AMD antigua en inferencia de un MoE grande.
- Conversación multimodal local: con el proyector de visión F16 se pueden procesar imágenes y texto en un endpoint compatible con OpenAI, útil para asistentes documentales o análisis de capturas en entornos sin acceso a APIs en la nube.
- Contexto largo para análisis de documentos: los 262.144 tokens nativos permiten ingerir manuales, expedientes o bases de código extensas en una sola pasada, con ampliación a 393.216 vía YaRN si el motor lo soporta.
- Investigación sobre abliteración: al incluir la dirección de rechazo ya proyectada en los pesos, sirve como referencia reproducible para estudiar el efecto de la abliteración estática frente a los vectores de control en runtime.
- Generación asistida con decodificación especulativa: el runtime MTP incluido permite acelerar la generación en el motor GCNStrata, adecuado para entornos con latencia crítica y hardware limitado.
- Servicio interno compatible con OpenAI: el servidor de GCNStrata expone `/v1`, lo que permite integrar el modelo en herramientas que ya consumen la API de OpenAI sin cambiar el cliente.
- Experimentación con cuantización mixta: el bundle mezcla Q4_0, Q6_K, Q8_0, IQ4_NL y BF16, lo que lo convierte en un caso de estudio práctico sobre el impacto de la precisión por tensor en calidad y tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo (94,54 GiB) no cabe en los 64 GiB de GPU del sistema de referencia; se ejecuta de forma híbrida con cachés de expertos en GPU y pesos/PLE en RAM de host.
- GPUs recomendadas: cuatro AMD MI50 de 16 GiB (gfx906) con acceso peer por PCIe, Linux y ROCm/HIP 7.14 de comunidad. No se documentan requisitos para NVIDIA.
- GPU de consumo: no se indica compatibilidad con GPUs de consumo; el tamaño del checkpoint y el motor GCNStrata están orientados a gfx906.
- RAM de host: 121 GiB utilizables en el sistema de referencia.
- Opciones de despliegue: motor GCNStrata con backend `strata` (build en `build-906/`), servidor `serve.server` con configuración `examples/gcnstrata-mi50.json`, endpoint OpenAI en `http://127.0.0.1:8080/v1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tideglass OrcaRouter Qwen3.8-Flash-Next B3 (este) | 176,9 B totales | 262.144 (393.216 con YaRN) | qwen-community-1.0 | GGUF mixto | Abliterado estático, orientado a gfx906 |
| Qwen/Qwen3.8-Flash-Next (base) | 176,9 B totales | no disponible | qwen-community-1.0 | safetensors | Modelo original sin abliterar |
| bartowski/Qwen3.8-Flash-Next-GGUF | 176,9 B totales | no disponible | qwen-community-1.0 | GGUF Q4_0 | Cuantización estándar sin modificar |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteración estática elimina la dirección de rechazo del alineamiento original; el modelo puede generar contenido que el base rechazaría. Requiere revisión y filtros propios en producción.
- No se documentan sesgos conocidos ni evaluación de seguridad del checkpoint modificado.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay benchmarks publicados que permitan cuantificarlo.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- La licencia qwen-community-1.0 impone condiciones de uso comercial que deben revisarse en el archivo LICENSE antes de desplegar.
- El despliegue está fuertemente acoplado al motor GCNStrata y a hardware gfx906; no se documenta soporte para otros backends.
- Los tres shards deben mantenerse juntos y con sus nombres originales; el índice de expertos nativos del pack hace referencia a esos nombres.
- El contexto de 393.216 tokens requiere configuración explícita de YaRN (`--rope-scaling yarn --rope-scale 1.5 --yarn-orig-ctx 262144`), no es el comportamiento por defecto del GGUF.
- El checkpoint completo no cabe en 64 GiB de VRAM; el rendimiento depende del ancho de banda PCIe y de la RAM de host.
- No se documentan capacidades de tool calling ni de agentes; no asumirlas en producción sin validación.

## Enlaces

- Hugging Face: https://huggingface.co/MECHUK/Tideglass-OrcaRouter-Qwen3.8-Flash-Next-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantización de referencia: https://huggingface.co/bartowski/Qwen3.8-Flash-Next-GGUF/tree/db3a185731e162be9ffa4d52d20d7509939e60e8/Qwen3.8-Flash-Next-Q4_0
- Dirección de abliteración: https://huggingface.co/Goghor/Strata-Qwen3.8-Flash-Next-Abliteration/tree/579445138345fc68b32f640916da309efb1cf322
- Motor GCNStrata: https://github.com/0FL01/GCNStrata
- Guía AMD HIP: https://github.com/0FL01/GCNStrata/blob/main/docs/AMD_HIP.md
- Revisión de producción del motor: https://github.com/0FL01/GCNStrata/commit/e65bb8ed
- Paper referenciado (arxiv:2406.11717): https://arxiv.org/abs/2406.11717
