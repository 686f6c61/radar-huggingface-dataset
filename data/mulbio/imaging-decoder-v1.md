# mulbio/imaging-decoder-v1

## Resumen

`mulbio/imaging-decoder-v1` es un checkpoint del decodificador de imagen (`ImagingLatentCVAE`) del proyecto open source **mulbio**, un modelo del mundo multimodal biomédico que proyecta imagen médica 2D/3D, secuenciación genómica completa, datos de historia clínica longitudinal estructurada y notas clínicas sobre una variedad (manifold) de paciente compartida en tiempo continuo. Lo publica la organización mulbio en Hugging Face bajo licencia Apache 2.0 y pipeline `unconditional-image-generation`.

El modelo corresponde a la etapa 3 del pipeline (`imaging_decoder`) y contiene 1.052.289 parámetros en 38 tensores, todos en float32 y serializados en `safetensors`. Se entrenó sobre las cohortes OASIS-3, ADNI y ABIDE I y II, y expone un parámetro de configuración `nuisance_dim` de valor 16. Su relevancia radica en que forma parte de una infraestructura abierta de modelado biomédico que separa variables de confusión (nuisance) del espacio latente del paciente, algo poco habitual en modelos de imagen médica publicados.

No es un modelo de propósito general: es un componente de decodificación dentro de un pipeline mayor, pensado para investigación y benchmarking metodológico, no para diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ImagingLatentCVAE` (autoencoder variacional condicional latente) |
| Parametros totales | 1.052.289 (38 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de imagen) |
| Tipos de cuantizacion | no disponible; pesos en float32 al 100% |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`model.safetensors`), float32 |
| Etapa del pipeline | Stage 3 (`imaging_decoder`) |
| `nuisance_dim` | 16 |
| Cohorte de entrenamiento | OASIS-3, ADNI, ABIDE I y II |
| Version de MulBio | `0.1.8` (commit `55028ae`) |
| Libreria | `mulbio` / PyTorch |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

La arquitectura declarada es `ImagingLatentCVAE`, un autoencoder variacional condicional que opera sobre representaciones latentes de imagen médica. Se integra en mulbio como etapa de decodificación (`imaging_decoder`), encargada de reconstruir o generar imagen a partir del espacio latente compartido del paciente. El modelo cuenta con un parámetro `nuisance_dim` de 16, lo que indica que el espacio latente se descompone entre factores de interés y factores de confusión modelados explícitamente.

Los datos de entrenamiento proceden de tres cohortes clínicas públicas: OASIS-3 (neuroimagen y datos clínicos de envejecimiento y Alzheimer), ADNI (Alzheimer's Disease Neuroimaging Initiative) y ABIDE I y II (autismo, neuroimagen). La model card no detalla el número de tokens, el número de sujetos, la composición exacta del dataset ni si se aplicaron técnicas de alineamiento como RLHF o DPO; tampoco especifica innovaciones como decodificación especulativa. La versión de referencia del código es mulbio `0.1.8`, commit `55028ae`.

## Capacidades

- Decodificación y generación incondicional de imagen médica a partir del espacio latente aprendido (`unconditional-image-generation`).
- Modelado de imagen médica 2D y 3D dentro de un marco de mundo biomédico multimodal.
- Integración en el pipeline mulbio junto con genómica completa, historia clínica longitudinal y notas clínicas sobre una variedad de paciente compartida en tiempo continuo.
- Separación explícita de variables de confusión mediante `nuisance_dim` (16 dimensiones).
- Carga directa de pesos mediante `huggingface_hub` y `safetensors`.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes ni soporte multilingüe.
- No se documenta thinking mode, visión general fuera del dominio médico, audio ni otras modalidades.

## Casos de uso

- **Benchmarking metodológico de modelos del mundo biomédicos:** el checkpoint permite reproducir la etapa 3 de mulbio y comparar la calidad de reconstrucción/decodificación de imagen frente a variantes propias, usando las cohortes OASIS-3, ADNI y ABIDE como referencia.
- **Investigación en representaciones latentes desacopladas:** con `nuisance_dim=16` se puede estudiar si el modelo separa factores de confusión (por ejemplo, sitio de adquisición o parámetros de escáner) de señal clínica relevante, evaluando la invarianza de las representaciones.
- **Generación sintética de imagen médica para aumento de datos:** al ser un decodificador de un VAE latente, permite muestrear imágenes sintéticas en investigación para entrenar o validar pipelines de preprocesado sin emplear datos de participantes reales.
- **Desarrollo de pipelines multimodales:** sirve como bloque de imagen dentro de una arquitectura que combine genómica completa y notas clínicas, permitiendo a equipos de investigación construir prototipos de fusión multimodal sobre una variedad de paciente compartida.
- **Evaluación de fidelidad reconstructiva:** al ser un VAE condicional, permite medir métricas de reconstrucción (por ejemplo, error de reconstrucción en imagen 2D/3D) y estudiar la sensibilidad del latente a distintas condiciones.
- **Docencia y formación en modelado generativo biomédico:** el tamaño reducido (1,05 millones de parámetros) y la serialización en `safetensors` permiten usarlo como ejemplo didáctico de VAE latente en imagen médica en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia:** el checkpoint ocupa 1.052.289 parámetros en float32 (aproximadamente 4,2 MB de pesos), por lo que la VRAM necesaria para cargar los pesos es mínima (del orden de decenas de MB contando overhead de PyTorch y buffers de activación). No se dispone de mediciones oficiales.
- **GPU recomendadas:** no disponible en la documentación; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente, incluidas GPU de consumo.
- **Cabe en GPU de consumo:** sí, previsiblemente en cualquier GPU de consumo moderna (por ejemplo, gama RTX 30/40), aunque no hay datos oficiales de compatibilidad.
- **Opciones de despliegue:** carga directa con `huggingface_hub.hf_hub_download` y `safetensors.torch.load_file`, y ejecución con PyTorch dentro del paquete `mulbio` (v0.1.8). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (decodificadores VAE latentes de imagen médica dentro de un modelo del mundo biomédico).

## Limitaciones y advertencias

- **Uso clínico no autorizado:** la model card indica explícitamente que su uso previsto es investigación y benchmarking metodológico, y que no está aprobado para diagnóstico clínico.
- **Ámbito restringido:** entrenado únicamente con OASIS-3, ADNI y ABIDE I y II, por lo que su generalización a otras poblaciones, modalidades de imagen o protocolos de adquisición no está garantizada.
- **Riesgo de alucinación y artefactos de reconstrucción:** al ser un decodificador generativo (VAE), puede producir imágenes plausibles pero no fieles a un paciente real; no debe interpretarse como imagen clínica.
- **Sesgos de las cohortes:** las cohortes de neuroimagen tienen sesgos demográficos y de adquisición conocidos; no se documenta análisis de sesgo ni mitigación.
- **Idiomas y texto:** no se documentan idiomas soportados ni capacidades de procesamiento de lenguaje natural.
- **Licencia:** Apache 2.0 permite uso comercial, pero la model card restringe el uso previsto a investigación y benchmarking metodológico; conviene evaluar esa tensión antes de un despliegue comercial.
- **Dependencia de la librería propietaria del ecosistema:** requiere el paquete `mulbio` (v0.1.8) para el uso completo dentro del pipeline; no se documenta compatibilidad fuera de él.
- **Privacidad:** el repositorio declara no contener datos de participantes, solo pesos y metadatos de configuración sanitizados, y emplea serialización sin pickle (`safetensors`).

## Enlaces

- [Hugging Face: mulbio/imaging-decoder-v1](https://huggingface.co/mulbio/imaging-decoder-v1)
- [Repositorio mulbio en GitHub](https://github.com/mleming/mulbio)
