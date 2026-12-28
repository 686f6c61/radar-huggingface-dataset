# karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-3.0bpw

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-FITQ-3.0bpw es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization, extensión `.fitq`) del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, a su vez derivado de la familia mistralai/NemoChonk-Nano-95B-A7B-Preview. Lo publica el usuario karwin7664 y combina una arquitectura Mixture of Experts de 95.000 millones de parámetros totales con 7.000 millones activos y capacidad de visión (etiqueta Pixtral, pipeline image-text-to-text).

El objetivo del checkpoint es reducir el peso del modelo a una tasa media de 3,0 bits por peso (`bpw`), de modo que un MoE de 95B pueda ejecutarse en GPUs de consumo y estaciones de trabajo con memoria limitada, manteniendo el codificador de visión en int8. El formato `.fitq` es determinista y portable entre arquitecturas CUDA (desde `sm_70` Volta hasta `sm_120`), por lo que el autor lo presenta como un único fichero reutilizable sin reconversión por arquitectura.

Es relevante ahora por su tamaño de despliegue gestionable (35,99 GiB de payload verificado) y porque incluye el ajuste "Uncensored" del modelo base, además de soporte multilingüe declarado en inglés, coreano, chino y japonés. La relevancia práctica queda limitada, en cambio, por un ecosistema de inferencia propio (CUDAXceed y forks por arquitectura) y por una licencia de "peso abierto" del ecosistema Mistral con restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con codificador de visión Pixtral; el nombre indica familia "mistral5" / "NemoChonk" |
| Parametros totales | 95.000 millones (95B, según el nombre del modelo) |
| Parametros activos | 7.000 millones (A7B, según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 trellis quantization a 3,0 bpw de media; codificador de visión en int8 |
| Idiomas soportados | inglés (en), coreano (ko), chino (zh), japonés (ja) |
| Licencia | mistral-5-ecosystem-open-weight-license (categoría "other") |
| Formato de pesos | FITQ 1.0 (`model.fitq`, un único fichero binario; no es safetensors ni GGUF) |
| Tamaño del repositorio | 38,7 GB |
| Librería | fitq |
| Tarea (pipeline) | image-text-to-text |
| Verificación | `python -m fitq.verify`: PASS (cabecera, SHA-256 del payload, códigos FITQ, escalas finitas y no nulas) |
| Payload | `model.fitq` = 38.640.174.982 bytes (38,64 GB / 35,99 GiB), SHA-256 `baf4ae90065d61b1f9c0607c27d4836cce3d6dafb55ccdf9c7619078b91f2a1b` |
| Inspección | `vx inspect`: FITQ v1, 44.569 tensores, 4 claves, datos en 16.782.080, 38.622.916.286 bytes de tensores |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base: un Mixture of Experts con 95B de parámetros totales y 7B activos por token, más un codificador de visión de tipo Pixtral que habilita la entrada concurrente de imagen y texto. La conversión emplea la receta exacta `fitq quantize --model OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored --bpw 3.0 --quality fast --effort keep256 --vision int8 --allow-lowbit`, con modo de calidad `fast`, objetivo de 3,0 bpw en el tronco y cuantización int8 del codificador de visión. El fichero resultante contiene 44.569 tensores.

Sobre el entrenamiento del modelo original (número de tokens, composición del dataset, fases de RLHF o DPO) no se ha publicado información en la documentación disponible. La innovación técnica declarada es el formato FITQ 1.0, descrito como cuantización trellis determinista y neutral en hardware: el mismo `model.fitq` se ejecuta en runtimes CUDA (`sm_70`, `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100`, `sm_120`) y Apple Metal a través de CUDAXceed sin reconversión específica de arquitectura. El modelo se distribuye con el ajuste "Uncensored" del autor del modelo base, sin detalle publicado de cómo se aplicó.

## Capacidades

- Generación de texto multimodal: el pipeline declarado es image-text-to-text, con entrada de imágenes y texto y salida de texto.
- Razonamiento y conversación multilingüe en inglés, coreano, chino y japonés.
- Capacidad de visión heredada del codificador Pixtral, cuantizado en int8 en este checkpoint.
- Arquitectura MoE con 7B de parámetros activos, que reduce el coste de cómputo por token frente a un modelo denso de 95B.
- Ajuste "Uncensored": el autor del modelo base indica que se ha reducido o eliminado el filtrado de contenido en las respuestas.
- Soporte de tool calling, modo de razonamiento extendido, agentes o capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- Instalación en GPU de consumo o estación de trabajo: con 3,0 bpw y 35,99 GiB de payload, el modelo puede residir en una única GPU con 40-48 GB de VRAM o repartirse entre dos tarjetas de 24 GB, algo inviable con 95B en precisión nativa.
- Procesamiento de documentos con imágenes: el codificador Pixtral permite extraer información de capturas, escaneos o diagramas y resumirla junto con el texto asociado.
- Atención al cliente multilingüe en inglés, coreano, chino y japonés: el modelo atiende conversaciones en los cuatro idiomas declarados con un coste por token de 7B activos.
- Generación de contenido sin filtros editoriales: el ajuste Uncensored es adecuado para escritura creativa o análisis de temas sensibles en entornos internos con revisión humana.
- Evaluación comparativa de cuantización: el fichero incluye checksums SHA-256 y `fitq.verify` permite estudiar la pérdida de calidad de 3,0 bpw frente al modelo base no cuantizado.
- Despliegue en flotas heterogéneas: al ser portable entre `sm_70` y `sm_120` y Metal, un mismo artefacto puede servirse en Volta, Ampere, Hopper y Blackwell sin reconvertir.
- Sustitución de modelos densos en entornos con presupuesto de latencia: los 7B activos por token hacen viable la inferencia interactiva donde un denso de 95B no llega a través de tiempo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el payload ocupa 35,99 GiB; hay que sumar la caché KV y los buffers de activaciones, cuya cifra exacta no está disponible. Como referencia práctica, se requiere una GPU con al menos 40-48 GB de memoria libre para residir el fichero completo.
- GPU recomendadas por arquitectura, según los forks del ecosistema: Hopper (H100 SXM5, PCIe, NVL, H200, GH200) con build nativo; Ampere (A100, CMP 170HX, RTX 30) con build nativo; Volta (V100, Titan V) con build nativo; Turing (Quadro RTX 6000/8000, 2080 Ti, T4) con build nativo; Ada Lovelace (RTX 40, L40S, RTX 6000 Ada) como compatible nativo; Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark) con `sm_120a/121a` nativo y `sm_100a/103a` portable.
- Cabe en GPU de consumo: en tarjetas de 24 GB no entra en una sola pieza; en RTX 4090/5090 (24 GB) o RTX PRO 6000 (96 GB) solo esta última lo aloja completo. En RTX PRO 6000 o DGX Spark es donde el modelo cabe de verdad.
- Opciones de despliegue: CUDAXceed (hub unificado) y sus forks AmpereXceed, VoltaXceed, TuringXceed, HopperXceed, AdaXceed y BlackwellXceed; cuantizador y verificador fitq-Volta y `fitq v1.0.2`. No se ha documentado soporte de vLLM, llama.cpp, Ollama ni TGI, dado que el formato es `.fitq` y no GGUF ni safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-FITQ-3.0bpw | 95B totales / 7B activos | no disponible | FITQ 1.0 (.fitq) | mistral-5-ecosystem-open-weight-license | 77 descargas, 0 likes; repo de 38,7 GB |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos | no disponible | no disponible | no disponible | modelo base (sin cuantizar); por encima del presupuesto de VRAM de una GPU de consumo |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | no disponible | no disponible | modelo original de referencia |
| Alternativas externas comparables (p. ej. cuantizaciones GGUF/AWQ de MoE de ~90B) | no disponible | no disponible | GGUF / AWQ / GPTQ | variable | no disponibles en la información suministrada |

La comparación con cuantizaciones GGUF o AWQ de tamaño similar no se puede cerrar con datos: el checkpoint es de diciembre de 2026 y no se han aportado cifras de benchmarks ni detalles de los modelos equivalentes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo ni de calidad diferencial. El ajuste "Uncensored" elimina o relaja los filtros del modelo base, lo que aumenta el riesgo de respuestas ofensivas, ilegales o inseguras si no se aplica moderación externa.
- Riesgo de alucinación: sin benchmarks ni evaluaciones publicadas, no hay evidencia cuantitativa del impacto de la cuantización a 3,0 bpw sobre la precisión del modelo.
- Limitaciones de contexto e idioma: la longitud de contexto no está declarada; los idiomas soportados son solo en, ko, zh y ja, sin castellano.
- Restricciones de licencia: la licencia es `mistral-5-ecosystem-open-weight-license`, una licencia "open weight" con categoría `other`; no es una licencia permisiva estándar y debe revisarse el texto de `LICENSE.md` antes de cualquier uso comercial o redistribución.
- Ecosistema restringido: el despliegue exige CUDAXceed o sus forks, todos del mismo autor; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la integración en infraestructuras existentes.
- Estabilidad del artefacto: el modelo lleva publicado desde el 25 de diciembre de 2026, con actualización el 28 de diciembre y solo 77 descargas, por lo que la validación comunitaria es muy escasa.
- Verificación de integridad: el autor indica PASS en `fitq.verify` y 44.569 tensores; conviene reproducir el SHA-256 antes de usar el fichero en producción.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-3.0bpw
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo original de referencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y guía de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- fitq-Volta (cuantizador y verificador): https://github.com/wjsghk7664/fitq-Volta
- X / CudaXceed: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
