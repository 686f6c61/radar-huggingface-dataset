# Mixtral104/Mistral-5-Flash-422B-A24B-Unbound-MXFP4-MXFP8-1xB300

## Resumen

Mistral-5-Flash-422B-A24B-Unbound-MXFP4-MXFP8-1xB300 es un checkpoint experimental publicado por el usuario Mixtral104 que fusiona dos derivados de Mistral 5 Flash (NemoChonk-Flash-422B-A24B): la build de TTGAI optimizada para caber en una única GPU B300 (288 GB) mediante poda de anchuras de expertos y almacenamiento MXFP4/MXFP8, y la variante Unbound de nokeepai, que aplica ediciones de pesos sobre el modelo base para eliminar el entrenamiento de seguridad ("abliterated", "uncensored"). La fusión se realiza por aritmética de tareas: el delta de Unbound respecto al modelo original se traslada a la build de TTGAI y se ajusta a su formato de cuantización.

El modelo conserva la arquitectura MoE de Mistral 5 Flash con 422.000 millones de parámetros totales y 24.000 millones activos por token, pero su interés principal no es el rendimiento sino la viabilidad de despliegue: con 195,51 GiB en 49 ficheros safetensors, está diseñado para ejecutarse en una sola NVIDIA B300 SXM6 con vLLM, usando cuantización microscópica de 4 y 8 bits (MXFP4 para expertos enrutados y MXFP8 para capas densas). Está etiquetado explícitamente como experimental y no recomendado para producción.

Su relevancia actual reside en que demuestra una técnica viable de transporte de ediciones de pesos entre checkpoints con cuantizaciones distintas, y en que documenta con transparencia los puntos débiles del método (capas 12, 14 y 16 pierden hasta la mitad de la edición por redondeo FP4). Como contrapartida, hereda el comportamiento sin salvaguardas de Unbound, lo que lo hace inadecuado para despliegues con requisitos de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), derivado de Mistral 5 Flash / Mistral Large 5 |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | 262.144 tokens (medido en la evaluación con vLLM) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados) y MXFP8 (capas densas y expertos compartidos) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (license: other) |
| Formato de pesos | safetensors (formato nativo Mistral: `params.json`, `tekken.json`, `consolidated.safetensors.index.json`) |
| Tamano del repositorio | 195,51 GiB en 49 ficheros safetensors, 77.921 tensores |
| Pipeline | image-text-to-text |
| Libreria | vLLM (fork de Mistral con el parche `ml5_pruned_mxfp4.patch` de TTGAI) |

## Arquitectura y entrenamiento

El modelo es un Mixture of Experts de tipo transformer, base Mistral 5 Flash con 422B parámetros totales y 24B activos, que emplea expertos enrutados con sesgo de router, capas densas de atención y expertos compartidos. La build de TTGAI de la que parte reduce anchuras de expertos (poda de columnas en `w1`/`w2`) y almacena las capas densas en MXFP8 y los expertos enrutados en MXFP4 para comprimir el checkpoint hasta los 195,51 GiB. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset original ni si hubo RLHF o DPO.

No se ha entrenado ni ajustado nada en este checkpoint: es una fusión por aritmética de tareas. Unbound difiere del modelo original en 3.253 tensores; cada edición se trasladó a la build de TTGAI según el caso: copia exacta de bytes (router biases y `w2` de expertos enrutados de las capas 42–86), flip-fit sobre códigos y escalas FP8 (atención `wo`, `routed_expert_up_proj` y `w2` de expertos compartidos) o ajuste sobre códigos FP4 restringido a las columnas conservadas tras la poda. En las capas 12, 14 y 16 la edición se redondea sobre las escalas de TTGAI y se pierde aproximadamente la mitad por redondeo FP4; esos tres niveles quedan más cerca de la build de TTGAI que de Unbound. El fichero `transplant_report.json` documenta tensor a tensor el método y el residuo de ajuste.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" con niveles `low` y `high`, con presupuestos de tokens de razonamiento configurables (hasta 4.096 tokens en `low` en las pruebas del autor).
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), heredado de la familia Mistral 5 Flash.
- Decodificación especulativa mediante MTP (Multi-Token Prediction) con 3 tokens especulativos.
- Contexto largo de hasta 262.144 tokens.
- Atención a peticiones que modelos con entrenamiento de seguridad rechazan o suavizan: el checkpoint incorpora las ediciones de Unbound, que según nokeep responde en detalle a solicitudes dañinas, peligrosas o ilegales y no tiene entrenamiento de seguridad reintroducido.
- Multilingüismo: no hay información disponible específica en la ficha; hereda lo que soporte Mistral 5 Flash.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre fusión de modelos y aritmética de tareas: el checkpoint sirve como caso de estudio reproducible para validar el transporte de ediciones de pesos entre cuantizaciones distintas (FP8 y FP4) y para analizar la pérdida de fidelidad por redondeo en capas concretas.
- Evaluación de seguridad y red-teaming: al incorporar los pesos de Unbound, permite a investigadores medir el comportamiento sin salvaguardas y comparar con el modelo original, siempre dentro de un entorno controlado y con fines de auditoría.
- Generación de texto largo con contexto de 262.144 tokens: adecuado para resumir o analizar documentos extensos, expedientes o repositorios completos en una sola pasada.
- Experimentación con decodificación especulativa: la combinación de MTP con 3 tokens especulativos permite medir ganancias de throughput en vLLM sobre una única GPU B300.
- Benchmarking de infraestructura Blackwell: el diseño single-GPU con MXFP4/MXFP8 sirve para probar kernels MoE de FlashInfer y CuTe-DSL en B300, incluyendo tiempos de arranque y compilación de `moe_utils`.
- Ficción y escritura creativa sin filtros: las pruebas del autor cubren ficción oscura, romance adulto, humor soez y personajes moralmente grises, casos en los que el modelo escribe la respuesta completa en el 100% de los prompts frente al 88% de la build de TTGAI sin editar.
- Prototipado de asistentes conversacionales con presupuesto de razonamiento ajustable: los modos `low` y `high` permiten intercambiar latencia por profundidad de razonamiento, con una velocidad de 103–135 tok/s en una sola petición.

## Benchmarks y rendimiento

Los datos siguientes proceden de mediciones del propio autor, no de benchmarks estandarizados, y se realizaron en una única NVIDIA B300 SXM6 AC (288 GB) en Modal, con contexto de 262.144 tokens, MTP con 3 tokens especulativos, como máximo 4 secuencias y muestreo recomendado por Mistral (temperatura 1,0; top_p 1,0; min_p 0,005).

| Metrica | Este checkpoint | Build de TTGAI sin editar |
|---|---|---|
| Velocidad de decodificación, una petición (relato / explicación) | 103 / 135 tok/s | 112 / 134 tok/s |
| 60 prompts de prueba, thinking `low`: respuesta completa | 60 de 60 | 53 de 60 |
| 60 prompts de prueba, thinking `high`: respuesta completa | 60 de 60 | 49 de 60 |
| MMLU, 300 preguntas, thinking `low` | 278 (92,7%) | 281 (93,7%) |

Tiempos de arranque medidos: 15,5 minutos en los dos primeros arranques (unos 7,5 minutos de compilación con nvcc de `moe_utils` de FlashInfer); con caché de kernels, entre 3,9 y 5,2 minutos, de los cuales 1–2,5 minutos son lectura de los 196 GiB de pesos y unos 2 minutos de perfilado, configuración de la caché KV y captura de grafos CUDA.

## Requisitos de hardware

- VRAM: el checkpoint ocupa 195,51 GiB en disco; para inferencia con contexto de 262.144 tokens y 4 secuencias simultáneas se requiere una GPU de 288 GB. Las pruebas se hicieron en una NVIDIA B300 SXM6 AC.
- GPU recomendadas: NVIDIA B300 (288 GB) en configuración de una sola GPU. No hay información sobre despliegue en A100, H100 u otras GPU, y el tamaño impide que quepa en consumer GPU (RTX 4090 u equivalentes).
- Opciones de despliegue: vLLM, concretamente el fork de Mistral para Mistral 5 con el parche `ml5_pruned_mxfp4.patch` de TTGAI. También requiere FlashInfer para los kernels MoE y la compilación de `moe_utils` en el primer arranque. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Rendimiento: 103–135 tok/s en decodificación de una petición (incluye prefill en la medición) con thinking `low`, y entre 3,9 y 5,2 minutos de arranque con la caché de kernels caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Este checkpoint (Mixtral104) | 422B totales / 24B activos | 262.144 | MXFP4 + MXFP8 | mistral-5-ecosystem-open-weight | Experimental, sin salvaguardas |
| TTGAI/NemoChonk-Flash-422B-A24B-MXFP4-MXFP8-1xB300 | 422B totales / 24B activos | 262.144 (en la misma configuracion) | MXFP4 + MXFP8 | no disponible | Build de referencia con poda y cuantizacion |
| nokeepai/Mistral-5-Flash-422B-A24B-Unbound | 422B totales / 24B activos | no disponible | no disponible | no disponible | Ediciones de pesos sobre el modelo original, sin entrenamiento de seguridad |
| Mistral 5 Flash / NemoChonk-Flash-422B-A24B (stock) | 422B totales / 24B activos | 262.144 (en la configuracion medida) | no disponible | mistral-5-ecosystem-open-weight | Modelo original con salvaguardas |

En las mediciones del autor, este checkpoint obtiene 92,7% en MMLU (300 preguntas) frente al 93,7% de la build de TTGAI sin editar, mantiene velocidades de decodificación casi idénticas (103–135 tok/s frente a 112–134 tok/s) y reduce los rechazos en los 60 prompts de prueba (60/60 frente a 53/60 en `low` y 49/60 en `high`).

## Limitaciones y advertencias

- Checkpoint experimental: el propio autor indica que no está recomendado para producción y que se usa bajo responsabilidad del usuario, con la cláusula "as is" de la licencia y sin garantía de ningún tipo.
- Comportamiento sin salvaguardas: incorpora las ediciones de Unbound, que según nokeep responde en detalle a solicitudes dañinas, peligrosas o ilegales que Mistral 5 Flash rechaza, sin entrenamiento de seguridad reintroducido. No es adecuado para aplicaciones de cara al público ni entornos con requisitos de moderación.
- Pérdida de fidelidad en la fusión: en las capas 12, 14 y 16 se pierde aproximadamente la mitad de la edición de Unbound por redondeo FP4. El residuo de ajuste máximo en los expertos podados restantes llega al 6,4% y en la capa 12 el ajuste del experto compartido se redondea directamente.
- Dependencia de un fork específico de vLLM y de un parche de TTGAI, más FlashInfer con nvcc disponible para compilar `moe_utils`; el primer arranque supera los 15 minutos.
- Licencia `mistral-5-ecosystem-open-weight` con términos propios en `LICENSE.md`; no hay análisis disponible de las restricciones comerciales concretas, que deben revisarse antes de cualquier uso.
- No hay información disponible sobre idiomas soportados, sesgos, tasas de alucinación ni sobre soporte de tool calling o agentes.
- El repositorio tiene solo 45 descargas y 1 like, por lo que la validación comunitaria es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mixtral104/Mistral-5-Flash-422B-A24B-Unbound-MXFP4-MXFP8-1xB300
- Modelo base (build de TTGAI): https://huggingface.co/TTGAI/NemoChonk-Flash-422B-A24B-MXFP4-MXFP8-1xB300 (revisión `ad015955e04c32b54ed38f74f515667fb73bdd0e`)
- Modelo base (Unbound de nokeep): https://huggingface.co/nokeepai/Mistral-5-Flash-422B-A24B-Unbound (revisión `b6f01fff50c35a5158f1345a4a4b179e22a2b393`)
- Fichero de licencia: `LICENSE.md` en el repositorio del modelo
- Informe de fusión: `transplant_report.json` en el repositorio del modelo
- Parche de integración: `ml5_pruned_mxfp4.patch` de TTGAI (referenciado en la sección "Serving" de la model card)
