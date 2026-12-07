# fbaldassarri/microsoft_phi-4-auto_awq-int4-gs64-sym

## Resumen

Esta ficha describe `fbaldassarri/microsoft_phi-4-auto_awq-int4-gs64-sym`, una cuantizacion de 4 bits del modelo `microsoft/phi-4` realizada por el usuario fbaldassarri mediante Intel AutoRound v0.16.1 con el algoritmo AWQ (Activation-aware Weight Quantization) en modo weights-only. El modelo base Phi-4 es un transformer causal de Microsoft orientado a generacion de texto y razonamiento, distribuido originalmente bajo licencia MIT. La cuantizacion reduce el peso a INT4 con grupo de 64 y esquema simetrico, manteniendo el tokenizador y la plantilla de chat del modelo original.

El artefacto esta pensado para inferencia en hardware Intel: CPU, iGPU Arc mediante intel-extension-for-pytorch y NPU (AI Boost) en procesadores Core Ultra a traves de OpenVINO. El autor declara un incremento de velocidad de 2-3x y una reduccion de memoria significativa, con una ligera perdida de precision en W4G64. El repositorio ocupa 11,5 GB y contiene 2.971.571.200 parametros segun los safetensors publicados.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de cuantizacion WoQ con telemetria de reconstruccion por bloque; por otro, advierte de que el autor marco el campo `inference: false` en la model card, lo que obliga a verificar la viabilidad real de despliegue antes de usarlo en produccion. No se han publicado resultados de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type `phi3`), pesos cuantizados INT4 |
| Parametros totales | 2.971.571.200 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4, group size 64, simetrica (W4G64 sym), weights-only (WoQ) via AWQ / Intel AutoRound |
| Idiomas soportados | en (segun metadatos de la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 11,5 GB); compatible con `transformers` y text-generation-inference |

## Arquitectura y entrenamiento

El modelo base `microsoft/phi-4` es un transformer causal denso de la familia Phi, con `model_type: phi3` en la configuracion de Hugging Face. Esta ficha no dispone de los detalles completos de arquitectura ni del dataset de preentrenamiento del modelo original; lo que si se documenta es el proceso de cuantizacion aplicado. La cuantizacion se realizo con Intel AutoRound v0.16.1 sobre `torch.bfloat16`, con calibracion en CPU, 64 muestras, 200 iteraciones de tuning SignSGD, longitud de secuencia 256 y batch size 2. La duracion registrada del proceso fue de 18.789 segundos (313,2 minutos), completado el 2026-11-30.

La innovacion tecnica destacable es el uso de AutoRound con optimizacion SignSGD por bloque, que segun la telemetria del autor reduce la perdida de reconstruccion media por bloque en un factor de 8,64x frente al redondeo simple (round-to-nearest). El bloque 39 es el mas degradado (perdida 0,000132 frente a mediana 0,00001, aproximadamente 22x peor), con una mejora de solo 1,43x. El autor califica esta degradacion como aceptable para la mayoria de usos, pero recomienda vigilarla. No se documenta en la informacion disponible si el modelo base fue sometido a RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generacion de texto conversacional mediante plantilla de chat integrada (rol `user`/`assistant`); el autor insiste en usar `apply_chat_template` en lugar de prompts de texto plano.
- Razonamiento y respuesta a instrucciones heredados del modelo base Phi-4 (no se detallan capacidades especificas en la informacion disponible).
- Inferencia en CPU Intel, iGPU Arc (intel-extension-for-pytorch) y NPU AI Boost de Core Ultra (OpenVINO), segun la model card.
- Compatibilidad con el ecosistema `transformers` y con text-generation-inference (tag `text-generation-inference`).
- Capacidades multilingues: la model card solo declara `en`; no se confirma soporte de otros idiomas.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Despliegue en portatiles con CPU Intel: el formato INT4 W4G64 permite ejecutar Phi-4 en equipos sin GPU dedicada, usando intel-extension-for-pytorch para acelerar la inferencia en CPU.
- Inferencia en iGPU Arc: en equipos con grafica integrada Intel Arc (por ejemplo Core Ultra 185H), el autor documenta soporte via `--intel-xpu`, lo que permite mover la carga fuera de la CPU y reducir latencia en asistentes locales.
- Aceleracion en NPU AI Boost: en portatiles Core Ultra, la ruta OpenVINO permite ejecutar el modelo en la NPU, liberando CPU y GPU para otras tareas del sistema.
- Asistentes conversacionales de escritorio: al ser un modelo instruct con plantilla de chat, encaja en aplicaciones de chat multi-turno donde el contexto y el razonamiento del modelo base son suficientes y el hardware es limitado.
- Prototipado y evaluacion de cuantizaciones: el repositorio incluye la receta de replicacion completa (auto-round-pipeline, `runner.py`, script Python standalone), lo que lo hace util como referencia para equipos que quieran reproducir o auditar el proceso de cuantizacion.
- Investigacion sobre degradacion por bloque: la telemetria de perdida de reconstruccion por bloque permite estudiar el impacto de W4G64 en capas concretas y comparar con otras configuraciones (gs128, asimetrica, etc.).
- Pruebas de integracion con text-generation-inference: el tag `text-generation-inference` sugiere compatibilidad con TGI, util para validar pipelines de servicio antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas internas de reconstruccion por bloque (perdida inicial media 4,2e-05, perdida final media 2,4e-05, factor de mejora medio 8,64x), que no son comparables con MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo pesa 11,5 GB en safetensors, por lo que la inferencia en GPU requiere al menos ese orden de magnitud de memoria, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no se especifican GPU NVIDIA o AMD en la model card; el foco declarado es Intel CPU, iGPU Arc y NPU Core Ultra.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el autor no documenta pruebas en RTX 4090 ni similares.
- Opciones de despliegue: `transformers` con `device_map="auto"`, intel-extension-for-pytorch (CPU/XPU), OpenVINO (NPU), y presumiblemente text-generation-inference por el tag, aunque no se detalla configuracion.
- Latencia y throughput: el autor afirma "2-3x speedup" frente al modelo sin cuantizar, sin aportar mediciones concretas de tokens por segundo.
- Nota critica: la model card incluye `inference: false` en los metadatos, lo que indica que el autor no garantiza que el artefacto sea directamente servible; conviene validar la carga antes de usarlo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fbaldassarri/microsoft_phi-4-auto_awq-int4-gs64-sym | 2,97 B | no disponible | INT4 W4G64 sym (AWQ/AutoRound) | MIT | Hugging Face |
| microsoft/phi-4 (original) | no disponible en esta ficha | no disponible | bf16/fp16 | MIT | Hugging Face |
| Otras cuantizaciones INT4 de phi-4 (GPTQ, AWQ comunitarias) | 2,97 B (heredado) | no disponible | INT4 variable | MIT (heredada) | Hugging Face |

No se dispone de datos de rendimiento comparado en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato de cuantizacion.

## Limitaciones y advertencias

- La model card declara `inference: false`, lo que sugiere que el autor no valida el artefacto para inferencia directa; verificar la carga con `transformers` antes de integrarlo.
- Perdida de precision por cuantizacion: el propio autor reconoce "slight accuracy drop at W4G64"; el bloque 39 presenta una degradacion aproximadamente 22x superior a la mediana.
- Idioma: solo se declara `en`; no hay evidencia de soporte multilingue en esta cuantizacion.
- Riesgo de alucinacion: inherente al modelo base Phi-4; no se documentan mitigaciones especificas en esta ficha.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; aplican los del modelo base.
- Licencia MIT permite uso comercial, pero conviene revisar la licencia del modelo base `microsoft/phi-4` (enlazada en la model card) por si impone condiciones adicionales.
- El proceso de cuantizacion se ejecuto en CPU con 64 muestras de calibracion y seqlen 256; una calibracion mas amplia o con mayor longitud de secuencia podria alterar la calidad final.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar con el modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fbaldassarri/microsoft_phi-4-auto_awq-int4-gs64-sym
- Modelo base: https://huggingface.co/microsoft/phi-4
- Licencia del modelo base: https://huggingface.co/microsoft/phi-4/resolve/main/LICENSE
- Intel AutoRound (repositorio): https://github.com/intel/auto-round
- auto-round-pipeline (herramienta de replicacion citada en la model card): https://git.epicdynamic.com/auto-round-pipeline
