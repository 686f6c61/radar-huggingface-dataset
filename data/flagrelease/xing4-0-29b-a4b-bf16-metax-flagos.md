# FlagRelease/Xing4.0-29B-A4B-BF16-metax-FlagOS

## Resumen

Xing4.0-29B-A4B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por China Telecom Artificial Intelligence Technology Co., Ltd. dentro de la familia Xingchen, construido sobre la serie TeleChat1-3. Cuenta con 29.000 millones de parámetros totales de los que solo 4.000 millones se activan por token, lo que permite un equilibrio entre capacidad y coste de inferencia.

La versión publicada en este repositorio, Xing4.0-29B-A4B-BF16-metax-FlagOS, es una adaptación de la comunidad FlagOS para aceleradores MetaX, verificada en precisión BF16 con el stack FlagOS (FlagScale, FlagGems, FlagCX y FlagTree) sobre vLLM. El modelo está diseñado específicamente para escenarios de agentes de IA: planificación multi-paso, invocación de herramientas y cadenas de razonamiento complejas, con una ventana de contexto nativa de 256K tokens extensible a 512K.

Su relevancia radica en ser, según la model card, el primer modelo de decenas de miles de millones de parámetros entrenado íntegramente con cómputo y frameworks de fabricación china, además de ofrecer adaptación multi-chip el día del lanzamiento en nueve plataformas de aceleradores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mHC + MLA + MTP |
| Parametros totales | 29B |
| Parametros activos | 4B |
| Longitud de contexto | 256K tokens nativa, extensible a 512K |
| Tipos de cuantizacion | BF16 (este repositorio); W4A8 disponible para la variante ARM |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con 29B de parámetros totales y 4B activos por token, combinando tres componentes técnicos: mHC (multi-head hyper-connections), MLA (multi-head latent attention) y MTP (multi-token prediction). La atención MLA reduce el coste de memoria de la caché KV, mientras que MTP permite predecir varios tokens por paso para acelerar la generación. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

El entrenamiento se realizó íntegramente sobre cómputo y frameworks domésticos chinos, sobre la base de la serie TeleChat1-3. La versión de este repositorio es una adaptación posterior realizada por la comunidad FlagOS para el acelerador MetaX, con el stack FlagOS sobre vLLM 0.24.0 y el plugin vllm-plugin-fl. La model card indica que se han completado adaptaciones en nueve plataformas de chips (T-Head, NVIDIA, Moore Threads, Huawei Ascend, MetaX, Hygon, Iluvatar CoreX, Tsingmicro y ARM), siete de ellas en BF16.

## Capacidades

- Generación de texto en chino e inglés.
- Razonamiento matemático y de dominio científico (evaluado en Math-500 y GPQA Diamond).
- Razonamiento multi-paso y planificación de horizonte largo, orientado a agentes.
- Invocación de herramientas y function calling para ejecución de cadenas de razonamiento complejas.
- Contexto largo de 256K tokens, extensible a 512K, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Soporte de despliegue como servidor compatible con la API OpenAI de vLLM (`/v1/completions`).
- Integración documentada con AnythingLLM para interfaces conversacionales.
- Capacidades de visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Agentes autónomos de ingeniería: el modelo está optimizado para tareas de ingeniería complejas con planificación multi-paso e invocación de herramientas, por lo que puede orquestar flujos de trabajo que requieran encadenar llamadas a APIs y razonar sobre resultados intermedios.
- Atención al cliente multi-turno en chino e inglés: la ventana de 256K tokens permite mantener historiales conversacionales extensos y contexto de cliente sin truncamiento agresivo.
- Análisis de documentos largos: con contexto extensible a 512K, es adecuado para resumir, extraer información y responder preguntas sobre informes, contratos o bases de conocimiento extensas.
- Asistentes de razonamiento matemático y científico: los resultados en Math-500 (92,60 en la variante MetaX-FlagOS) lo hacen apto para tutoría o resolución asistida de problemas cuantitativos.
- Despliegue en infraestructura china o heterogénea: al estar adaptado a nueve plataformas de aceleradores vía FlagOS, permite ejecutar el modelo en entornos con chips MetaX, Ascend, Hygon u otros sin reescritura de código.
- Integración en aplicaciones de chat corporativas: la compatibilidad con la API OpenAI de vLLM y con AnythingLLM facilita conectarlo a frontends existentes con cambios mínimos.
- Pipelines de generación de código asistida: el soporte de tool calling y razonamiento multi-paso permite integrarlo en flujos de CI/CD para revisión o generación de código, aunque no se han publicado benchmarks específicos de código.

## Benchmarks y rendimiento

| Metrica | Xing4.0-29B-A4B-Nvidia-Origin | Xing4.0-29B-A4B-Metax-FlagOS |
|---|---|---|
| GPQA_Diamond | 62,23 | En evaluación |
| Math-500 | 84,80 | 92,60 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 124,9 GB en safetensors BF16; el tamaño de pesos no está verificado y no se debe inferir VRAM a partir del recuento de parámetros.
- La configuración de referencia de la model card usa tensor-parallel-size 2 sobre dos aceleradores MetaX (`MACA_VISIBLE_DEVICES=0,1`) con `--dtype bfloat16`, `--max-model-len 32768` y `--gpu-memory-utilization 0.9`, es decir, al menos 2 GPUs MetaX para el despliegue documentado.
- GPU recomendadas: aceleradores MetaX para esta variante; la model card menciona variantes para NVIDIA, Huawei Ascend, Hygon, Iluvatar CoreX, Moore Threads, T-Head, Tsingmicro y ARM.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: vLLM 0.24.0 con vllm-plugin-fl dentro de la imagen Docker `harbor.baai.ac.cn/flagrelease-public/metax-vllm-0.24.0-pluginfl-tree3.6:xingchen4-0907`; descarga de pesos vía ModelScope.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xing4.0-29B-A4B (este) | 29B totales / 4B activos | 256K (ext. 512K) | Apache 2.0 | Hugging Face y ModelScope, variantes multi-chip |
| TeleChat1-3 (serie base) | no disponible | no disponible | no disponible | no disponible |
| Alternativas MoE de tamaño comparable | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer comparativas cuantitativas con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad o tasa de alucinación.
- Cobertura lingüística limitada a chino e inglés; no se garantiza un rendimiento adecuado en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye con `custom_code`, por lo que es necesario revisar el código remoto antes de confiar en él en producción (`--trust-remote-code`).
- La configuración de referencia limita `--max-model-len` a 32768 tokens pese a los 256K nativos; usar el contexto completo requiere ajustar memoria y configuración.
- La variante MetaX-FlagOS depende de la imagen Docker y de variables de entorno específicas del stack FlagOS; el soporte y mantenimiento de esa integración depende de la comunidad FlagOS.
- El repositorio tiene un recuento muy bajo de descargas (13) y likes (1), lo que indica una adopción todavía incipiente y poca validación externa.
- Los resultados de GPQA_Diamond para la variante MetaX están marcados como "Evaluating", por lo que no hay paridad verificada en esa métrica.
- No hay datos publicados sobre tokens de entrenamiento, composición del dataset ni proceso de alineación, lo que dificulta evaluar riesgos de sesgo y seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/Xing4.0-29B-A4B-BF16-metax-FlagOS
- AnythingLLM: https://anythingllm.com/
- Triton (dependencia de FlagGems): https://github.com/openai/triton
- Imagen Docker FlagOS-Metax: harbor.baai.ac.cn/flagrelease-public/metax-vllm-0.24.0-pluginfl-tree3.6:xingchen4-0907
- Repositorio de pesos en ModelScope: FlagRelease/Xing4.0-29B-A4B-BF16-metax-FlagOS
