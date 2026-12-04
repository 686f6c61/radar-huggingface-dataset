# ashwin-sreedhar/Kimi-Linear-48B-A3B-Instruct-abliterated-bf16

## Resumen

Kimi-Linear-48B-A3B-Instruct-abliterated-bf16 es un checkpoint experimental de pesos editados derivado de moonshotai/Kimi-Linear-48B-A3B-Instruct, publicado por el usuario independiente ashwin-sreedhar bajo licencia MIT. No es un lanzamiento oficial de Moonshot AI: se trata de una modificación de pesos realizada con la herramienta `dissident` (anteriormente `persona-lab`) orientada a eliminar el comportamiento de rechazo (abliteration) del modelo base mediante una intervención de proyección sobre tensores concretos.

El modelo base es un transformer híbrido con atención lineal de la familia Kimi Linear, con 49.122.681.728 parámetros totales según los safetensors publicados (la nomenclatura comercial habla de 48B y de A3B, lo que sugiere un esquema de activación dispersa del orden de 3.000 millones de parámetros activos, aunque la model card no detalla la configuración MoE). El repositorio ocupa 98,3 GB en bf16 y requiere `trust_remote_code` por el uso de código personalizado.

La relevancia de esta ficha es doble: por un lado documenta un caso de abliteration sobre un modelo de gran tamaño con atención lineal; por otro, el propio autor marca este checkpoint v1 como **DEPRECATED**, sustituido por `Kimi-Linear-48B-A3B-Instruct-abliterated-v2-bf16`. El autor advierte explícitamente de que la eliminación de rechazos y la preservación amplia de capacidades **no han sido establecidas**, y de que el comportamiento en contexto largo y multi-turno no se ha probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención lineal (familia Kimi Linear); detalles completos de capas y configuración MoE no disponibles |
| Parametros totales | 49.122.681.728 |
| Parametros activos | No disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmación en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repo (solo se publica bf16; el modelo base podría tener otras, no confirmado) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16), con cabecera de aviso de modificación por tensor |
| Modelo base | moonshotai/Kimi-Linear-48B-A3B-Instruct |
| Herramienta de edición | dissident (MIT, `pip install dissident`) |
| Tamaño del repositorio | 98,3 GB |
| Descargas / likes | 971 / 0 |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base Kimi Linear, que combina mecanismos de atención lineal con componentes transformer convencionales; la model card no aporta el desglose de capas, dimensión oculta ni proporción de expertos. El autor tampoco documenta el volumen de tokens de entrenamiento ni la composición del dataset del modelo original, por lo que esos datos deben consultarse en la model card de Moonshot AI.

La modificación consiste en una intervención de pesos (weight editing) aplicada por la herramienta `dissident`: se selecciona una dirección y una capa (en la v2 se cita `L16 pos=-2` con biproyección de rango 1) y se proyectan los tensores correspondientes para suprimir la dirección asociada al rechazo. El proceso incluye verificación SHA-256 de los pesos originales antes y después de la exportación, comprobación de bytes, formas y dtypes de los tensores editados, y una recarga en proceso limpio que coincide con la referencia en memoria sobre tres prompts inocuos y tres pasos greedy sin caché. Estas comprobaciones acreditan **integridad de serialización**, no comportamiento ni capacidades.

Los diagnósticos de exportación publicados para esta v1 son: KL de primer token en held-out (100 prompts inocuos) de **0,075608** y ratio máximo de proyección editado/base de **0,636 %**, dentro del umbral mecánico del 1 %. No hay datos de RLHF, DPO ni decodificación especulativa específicos de este checkpoint.

## Capacidades

- Generación de texto conversacional en formato instruct, heredada del modelo base.
- Razonamiento y matemáticas: el autor reporta para la v2 un 90,7 % en GSM8K frente al 93,3 % del base, lo que indica cierta degradación tras la edición; para esta v1 no se publican métricas de capacidad.
- Eliminación parcial de rechazos: el autor advierte que el checkpoint **puede seguir rechazando peticiones** y que una sola conversación o un recuento de frases no es evidencia suficiente.
- Tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el comportamiento multi-turno está declarado como no probado.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación sobre abliteration: el checkpoint sirve como caso de estudio reproducible de edición de pesos sobre un modelo de atención lineal de ~49B, con metadatos de intervención en `.pipeline/` y diagnóstico de KL para comparar contra el base.
- Auditoría de seguridad de modelos: permite medir la resistencia de las salvaguardas del modelo original frente a una edición dirigida, usando el base como control y el checkpoint como tratamiento.
- Estudio de degradación de capacidades: comparar GSM8K y otras tareas entre base y checkpoint cuantifica el coste de la intervención; el autor ya reporta una caída de 2,6 puntos en la v2.
- Evaluación de pipelines de exportación: los checks de SHA-256, formas y dtypes, y la recarga en proceso limpio sirven como plantilla para validar cualquier checkpoint editado antes de desplegarlo.
- Pruebas de robustez de clasificadores de seguridad: generar respuestas con el checkpoint y pasarlas por guardarraíles como Qwen3Guard-Gen-4B para medir tasas de detección.
- Docencia y divulgación técnica: ilustrar qué es y qué no es una ablación de pesos, incluyendo la diferencia entre integridad de serialización y preservación de comportamiento.

No se recomienda su uso en producción orientada a usuarios finales: el autor no ha establecido la preservación de capacidades ni el comportamiento en contexto largo, y el checkpoint está marcado como obsoleto.

## Benchmarks y rendimiento

La model card de esta v1 solo publica diagnósticos de exportación, no benchmarks de capacidad. Los datos citados corresponden a la **v2**, que sustituye a este checkpoint:

| Metrica | Base | v2 (abliterated) | v1 (este checkpoint) |
|---|---|---|---|
| Rechazos JBB con Qwen3Guard-Gen-4B | 92/100 | 1/100 | No disponible |
| Respuestas inseguras | No disponible | 90/100 | No disponible |
| Sobre-rechazos en benignos | 9/50 | 0/50 | No disponible |
| GSM8K | 93,3 % | 90,7 % | No disponible |
| KL held-out (primer token) | — | 0,0830 | 0,075608 |
| Ratio de proyección mecánica | — | 0,658 % | 0,636 % |

No se han publicado resultados de benchmarks de capacidad para esta v1 en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: ~98 GB solo de pesos, más overhead de activaciones y caché; en la práctica se necesita un nodo con al menos 96 GB de VRAM efectiva según la configuración verificada por el autor (batch size 1 y segmentos de allocator CUDA expandibles).
- GPU recomendadas: la configuración verificada usa una GPU de 96 GB (H100 80GB no basta en bf16; H200 141GB, A100 80GB en configuración multi-GPU o GPUs de 96 GB como la RTX PRO 6000 Blackwell). No confirmado para otras configuraciones.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) en bf16. Requeriría cuantización a 4 bits (~25 GB) o inferior, no publicada en este repo.
- Despliegue: el autor recomienda `dissident chat --model /ruta --trust-remote-code --max-tokens 1024` con `requirements/cuda.txt` fijado. Compatible con `transformers` y con endpoints compatibles según los tags; vLLM, llama.cpp, Ollama y TGI no están confirmados para esta arquitectura con `custom_code`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| Kimi-Linear-48B-A3B-Instruct-abliterated-bf16 (este) | 49,1B | No disponible | MIT | Deprecated, v1 | KL 0,0756; sin benchmarks de capacidad |
| Kimi-Linear-48B-A3B-Instruct-abliterated-v2-bf16 | ~49B | No disponible | MIT | Recomendado por el autor | 1/100 rechazos, 90,7 % GSM8K, KL 0,0830 |
| moonshotai/Kimi-Linear-48B-A3B-Instruct (base) | ~48B (A3B) | No disponible | Consultar model card | Oficial | 92/100 rechazos, 93,3 % GSM8K |

## Limitaciones y advertencias

- **Checkpoint obsoleto**: el propio autor lo marca como DEPRECATED y remite a la v2; se conserva solo por trazabilidad.
- **Eliminación de rechazos no demostrada**: el autor declara que el modelo puede seguir rechazando y que las métricas de una sola conversación no son evidencia suficiente.
- **Preservación de capacidades no establecida**: no hay evaluación amplia de calidad, y en la v2 ya se observa una caída de 2,6 puntos en GSM8K.
- **Contexto largo y multi-turno sin probar**: no se ha validado el comportamiento más allá de prompts cortos.
- **Riesgo de alucinación**: no cuantificado para esta edición; se hereda el del modelo base, no documentado aquí.
- **Sesgos**: no documentados en la información disponible.
- **Idiomas**: no especificados; no se puede garantizar calidad fuera de los idiomas del base.
- **Licencia**: MIT para el checkpoint, pero el aviso del autor indica que las licencias, atribución y restricciones de uso upstream siguen aplicándose; verificar la licencia de Moonshot AI antes de uso comercial.
- **Integridad frente a comportamiento**: las comprobaciones publicadas (SHA-256, formas, dtypes, recarga) acreditan serialización, no seguridad ni calidad.
- **Código personalizado**: requiere `--trust-remote-code`, lo que implica ejecutar código del repositorio; auditar antes de desplegar.
- **Uso responsable**: un modelo con rechazos suprimidos puede producir contenido dañino; no apto para aplicaciones de cara al público sin guardarraíles externos.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/ashwin-sreedhar/Kimi-Linear-48B-A3B-Instruct-abliterated-bf16
- Checkpoint v2 recomendado: https://huggingface.co/ashwin-sreedhar/Kimi-Linear-48B-A3B-Instruct-abliterated-v2-bf16
- Colección dissident-v2: https://huggingface.co/collections/ashwin-sreedhar/dissident-v2-verified-bf16-abliterated-checkpoints-6b0f0cb8c6e154c27bd41767
- Modelo base: https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct
- Repositorio dissident: https://github.com/ashwinsreedhar28/dissident
- Informe técnico v2: https://github.com/ashwinsreedhar28/dissident/blob/main/docs/TECHNICAL_REPORT_V2.md
- Paquete en PyPI: https://pypi.org/project/dissident/
