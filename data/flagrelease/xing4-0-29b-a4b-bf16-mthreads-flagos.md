# FlagRelease/Xing4.0-29B-A4B-BF16-mthreads-FlagOS

## Resumen
Xing4.0-29B-A4B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por China Telecom Artificial Intelligence Technology, presentado como la nueva generación de la familia Xingchen (TeleChat1-3) y orientado a escenarios de agentes de IA. El modelo anuncia 29.000 millones de parámetros totales con solo 4.000 millones activos por token, y un contexto nativo de 256K tokens extensible a 512K.

Esta publicación concreta, alojada en el repositorio FlagRelease, es una de las adaptaciones de precisión BF16 realizadas por la comunidad FlagOS sobre hardware Moore Threads (mthreads), con un stack preconfigurado basado en FlagTree, FlagGems y SGLang. El modelo se presenta como el primer modelo de decenas de miles de millones de parámetros entrenado íntegramente con cómputo y frameworks nacionales (chinos), y ha sido adaptado a nueve plataformas de chips distintas.

Su relevancia ahora radica en la combinación de un tamaño de activación bajo (4B parámetros activos), un contexto muy amplio y un soporte explícito para planificación multi-paso e invocación de herramientas, lo que permite desplegar capacidades de agente en infraestructura no-NVIDIA sin renunciar a un contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con mHC + MLA + MTP (según la model card; detalles internos no disponibles) |
| Parametros totales | 29B (dato de la model card; recuento del repo sin verificar) |
| Parametros activos | 4B (MoE) |
| Longitud de contexto | 256K nativo, extensible a 512K |
| Tipos de cuantizacion | BF16 en esta variante; existe una variante W4A8 para ARM en el ecosistema FlagOS |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (custom_code) |
| Tamaño del repositorio | 124,9 GB |
| Entrada en pipeline HF | no disponible |
| Descargas / likes | 54 / 1 |

## Arquitectura y entrenamiento
La model card indica que Xing4.0-29B-A4B se construye sobre la serie TeleChat1-3 y emplea una arquitectura MoE con mHC, MLA (atención latente multi-cabeza) y MTP (multi-token prediction). Los datos de entrenamiento (número de tokens, composición del dataset, fases de RLHF o DPO) no están disponibles en la información proporcionada.

Se destaca que el modelo fue entrenado íntegramente con potencia de cómputo y frameworks domésticos (China), y que la comunidad FlagOS realizó una adaptación multi-chip el mismo día del lanzamiento, con alineación de precisión y validación de despliegue en nueve plataformas: T-Head, NVIDIA, Moore Threads, Huawei Ascend, MetaX, Hygon, Iluvatar CoreX, Tsingmicro y ARM. Siete de ellas operan en BF16 y ARM ofrece una versión cuantizada W4A8. Esta variante concreta corresponde a Moore Threads y utiliza un stack validado con FlagTree 0.6.0, FlagGems 5.x, plugin-FL sglang_fl 0.1.0, MUSA 4.3.5 y SGLang 0.5.18 sobre GPU MTT S5000.

## Capacidades
- Generación de texto y razonamiento en chino e inglés.
- Capacidad de agente: planificación multi-paso, invocación de herramientas (tool calling) y ejecución de cadenas de razonamiento complejas según la model card.
- Gestión de tareas de largo horizonte gracias al contexto de 256K (hasta 512K).
- Diseño orientado a tareas complejas de ingeniería.
- Modo de predicción multi-token (MTP) en la arquitectura, según la nomenclatura de la model card.
- Capacidades de visión, audio, matemáticas o código no están detalladas en la información disponible.

## Casos de uso
- Agentes autónomos de múltiples pasos: el modelo puede mantener estado a lo largo de cadenas largas de acciones (llamadas a API, lectura de resultados, replanificación) gracias a la ventana de 256K tokens y al soporte explícito de tool calling.
- Atención al cliente bilingüe chino/inglés: gestión de conversaciones multi-turno con historial extenso sin truncar, apto para sectores con documentación larga de referencia.
- Automatización de tareas de ingeniería: el modelo se describe optimizado para tareas complejas de ingeniería; puede usarse para generar, revisar y transformar código con contexto de repositorios extensos.
- Análisis de documentos largos: contratos, informes técnicos o expedientes que superan la ventana de modelos de 32K–128K, aprovechando la extensión a 512K.
- Despliegue en infraestructura no-NVIDIA: la variante Moore Threads (MTT S5000) permite ejecutar inferencia sobre aceleradores nacionales con BF16 mediante el stack FlagOS y el contenedor FlagOS-MThreads.
- Evaluación y arnés de benchmarking reproductible: el repositorio incluye los resultados de validación frente al stack nativo NVIDIA (Math_500 y MMLU), útil como caso de verificación de consistencia numérica al migrar de hardware.
- Prototipado de copilotos de razonamiento en entornos con requisitos de contexto muy largo y presupuesto de cómputo por token reducido (4B parámetros activos).

## Benchmarks y rendimiento

| Metrica | Xing4.0-29B-A4B-Nvidia-Origin | Xing4.0-29B-A4B-MThreads-FlagOS |
|---|---:|---:|
| Math_500 | 97,4 | 95,8 |
| MMLU | 85,72 | 84,24 |

La columna NVIDIA baseline remite a FlagEval (enlace en la sección de enlaces). No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Esta variante está validada sobre 8 tarjetas Moore Threads MTT S5000 en BF16. El tamaño del repositorio (124,9 GB) permite estimar la huella de pesos en BF16; la VRAM adicional para KV cache depende de la longitud de contexto configurada (no disponible cifra concreta).
- El ejemplo de despliegue usa `MUSA_VISIBLE_DEVICES=0,1,2,3`, cuatro dispositivos, aunque el entorno documentado especifica MTT S5000 x8.
- GPU recomendadas: la documentación no detalla otras GPU; NVIDIA se menciona como stack de referencia ("Nvidia-Origin"), sin modelo concreto.
- Encaje en GPU de consumo: no disponible en la información proporcionada (no se ofrecen cifras de VRAM por cuantización para esta variante BF16).
- Opciones de despliegue: contenedor FlagOS-MThreads con SGLang 0.5.18 + plugin-FL sglang_fl 0.1.0 (backend flagcx) sobre MUSA; se mencionan también vLLM 0.10.1 y PyTorch 2.9 en la imagen. No se documentan llama.cpp u Ollama para esta variante.
- Latencia y throughput: no disponibles; el repositorio no publica cifras de tokens/s.

## Comparativa con modelos similares
La información proporcionada no incluye comparativas con modelos de terceros. Como alternativas de referencia de perfil MoE con ~30B totales y baja activación pueden considerarse Mixtral 8x7B, Qwen3-30B-A3B o DeepSeek-V2-Lite, pero no se dispone de datos en esta ficha para comparar rendimiento con ellos.

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Datos comparativos |
|---|---|---|---|---|---|
| Xing4.0-29B-A4B | 29B (4B activos) | 256K (512K) | Apache-2.0 | HF (FlagRelease) | Math_500 95,8; MMLU 84,24 (variante MThreads) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la documentación; el entrenamiento íntegramente con cómputo doméstico chino y corpus zh/en sugiere posible sesgo hacia datos chinos y cobertura limitada fuera de esos dos idiomas.
- Riesgo de alucinación: no evaluado en la documentación; en tareas de agente con tool calling y planificación, conviene validar las salidas con verificación externa.
- Idiomas: solo chino e inglés están declarados; no hay soporte documentado para castellano u otros idiomas.
- Restricciones de licencia: Apache-2.0, uso comercial permitido con obligación de conservar aviso de licencia. Los componentes del stack FlagOS y MUSA/MTT pueden tener licencias propias que deben revisarse por separado.
- Caveat de despliegue: la variante está fuertemente acoplada al stack Moore Threads/MUSA y a variables de entorno específicas (SGLANG_FL_*, XINGCHEN4_MHC_*, MUSA_LAUNCH_BLOCKING, etc.); migrarla a otro hardware exige usar las variantes correspondientes publicadas en FlagRelease, no este repositorio.
- El recuento de parámetros de 29B/4B proviene de la model card y no está verificado por la plataforma; no debe inferirse VRAM a partir de él.
- El modelo usa `custom_code`, por lo que requiere confiar en código remoto (`trust_remote_code`) al cargarlo.
- Algunas métricas de la model card aparecen truncadas en la información del repositorio (por ejemplo, variables de entorno relacionadas con mHC); consultar la model card original para el detalle completo.
- No hay datos publicados de seguridad, latencia en producción ni de rendimiento fuera de Math_500 y MMLU.

## Enlaces
- Hugging Face: https://huggingface.co/FlagRelease/Xing4.0-29B-A4B-BF16-mthreads-FlagOS
- FlagEval (evaluación de referencia del baseline NVIDIA): https://flageval.baai.ac.cn/#/eval/detail?id=3890
- Contenedor FlagOS-MThreads (registro): harbor.baai.ac.cn/flagrelease-public/xing4.0-29b-a4b-mthreads001-gems0.0-tree0.6.0-cx0.13.0-pluginnone-vllm0.10.1-sglang0.5.18-sglangfl0.1.0-cp310-pt29-musa43-x64-3.3.5-server:xing4.0-29b-a4b-mthreads-20261217
- Descarga vía ModelScope: `modelscope download --model FlagRelease/Xing4.0-29B-A4B-BF16-mthreads-FlagOS --local_dir /data/Xing4.0-29B-A4B`
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
