# FINAL-Bench/Darwin-397B-ZTC

## Resumen

Darwin-397B-ZTC es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por FINAL-Bench (VIDRAFT), construido sobre la arquitectura Qwen 3.5 (variante Qwen3.5-397B-A17B). Con aproximadamente 403.600 millones de parametros totales y unos 17.000 millones activos por token, el modelo emplea una arquitectura de atencion hibrida que combina atencion lineal y atencion estandar para soportar contextos de hasta 262.144 tokens. El modelo se distribuye en precision FP8 (W8A8) mediante compressed-tensors, con un tamano de repositorio de 418,7 GB.

La propuesta diferencial del modelo es su mecanismo ZTC (Zero-Token Confidence), un sistema de lectura de confianza y cuantificacion de incertidumbre que permite al modelo detectar posibles alucinaciones y autoverificarse antes de actuar. Este mecanismo esta orientado a la seguridad en agentes, el enrutamiento de LLM y la implementacion de guardarrailes. El modelo se presenta como un modelo de razonamiento con modo thinking y cadena de pensamiento, orientado a matematicas, ciencia, STEM, codigo y uso agentico con tool calling.

El entrenamiento no parte de cero: segun la model card, la familia Darwin emplea una tecnica denominada Darwin V9, que selecciona expertos (FFN) de varios modelos de alto rendimiento y los trasplanta sobre un backbone base mediante fusion evolutiva ponderada por confianza. El modelo declara un resultado de 93,43 % de precision en GPQA Diamond (evaluacion greedy de una sola muestra), aunque este dato no esta verificado de forma independiente. La licencia es Apache-2.0 y los idiomas declarados son ingles, coreano, chino, japones y multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (sparse MoE) con atencion hibrida (lineal + estandar), basado en Qwen 3.5 |
| Parametros totales | 403.586.672.624 (~403,6 B) |
| Parametros activos | ~17 B (denominacion A17B) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | FP8 W8A8 (compressed-tensors); el modelo base existe en bf16 |
| Idiomas soportados | Ingles, coreano, chino, japones, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors FP8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen 3.5 en su variante MoE de 397B con aproximadamente 17B de parametros activos, incorporando atencion hibrida que mezcla mecanismos de atencion lineal con atencion estandar para extender la ventana de contexto hasta 262K tokens de forma eficiente. La capa de cuantizacion es FP8 (W8A8) mediante la libreria compressed-tensors, lo que reduce el peso del repositorio a 418,7 GB frente a los aproximadamente 800 GB que ocuparia en bf16.

El metodo de construccion es el denominado Darwin V9: en lugar de entrenar desde cero, se seleccionan los expertos (FFN) que mejor rinden en varios modelos de alto rendimiento y se trasplantan sobre un backbone base, fusionandolos mediante merging evolutivo ponderado por confianza. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco detalla innovaciones de decodificacion especulativa. La innovacion tecnica mas destacada es el modulo ZTC (Zero-Token Confidence), un sistema de lectura de confianza que se distribuye en el directorio `ztc/` del repositorio y que permite estimar incertidumbre, calibrar respuestas y detectar alucinaciones sin generar tokens adicionales.

## Capacidades

- Generacion de texto y razonamiento con modo thinking y cadena de pensamiento (etiquetas think).
- Razonamiento matematico, cientifico y STEM de nivel avanzado (orientado a GPQA, MMLU-Pro).
- Generacion y comprension de codigo.
- Tool calling y function calling para integracion en pipelines y agentes.
- Razonamiento agentico multi-paso y planificacion.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text declarado en los tags).
- Estimacion de confianza y cuantificacion de incertidumbre mediante ZTC.
- Deteccion de alucinaciones y autoverificacion (self-verification).
- Prediccion selectiva y gating previo a la accion (pre-action gating) para seguridad en agentes.
- Uso como enrutador de LLM (llm-router) y guardarrailes.
- Capacidades multilingues en ingles, coreano, chino y japones, con enfasis bilingue coreano-ingles.
- Compatibilidad con endpoints OpenAI-compatible, vLLM y SGLang.

## Casos de uso

- Razonamiento cientifico y STEM asistido: el modelo puede resolver problemas de nivel posgrado en fisica, quimica y biologia, apoyandose en su modo de cadena de pensamiento y en el rendimiento declarado en GPQA Diamond para tareas de investigacion y validacion de hipotesis.
- Agentes autonomos con guardarrailes: gracias al modulo ZTC y al gating previo a la accion, el modelo puede detenerse antes de ejecutar una accion basada en una respuesta con baja confianza, lo que lo hace adecuado para agentes que operan sobre sistemas reales.
- Deteccion de alucinaciones en produccion: la lectura de confianza permite marcar respuestas de baja certeza y derivarlas a revision humana o a un modelo mayor, reduciendo el riesgo en aplicaciones criticas.
- Enrutamiento de consultas (LLM router): el modelo puede clasificar y derivar peticiones segun su confianza y complejidad, actuando como capa de decision en arquitecturas multi-modelo.
- Analisis de documentos largos: con 262K tokens de contexto, puede procesar informes extensos, expedientes legales o bases de codigo completas en una sola pasada.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y function calling permite integrarlo en flujos automatizados de revision, generacion de tests y correccion de errores.
- Atencion al cliente multilingue: sus capacidades en ingles, coreano, chino y japones lo habilitan para conversaciones multi-turno con contexto largo en mercados asiaticos.
- Analisis de imagenes combinado con razonamiento: el pipeline image-text-to-text permite tareas de documentacion visual, inspeccion y respuesta sobre contenido grafico.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| GPQA Diamond | Accuracy (greedy, single-sample) | 93,43 % | Dato declarado por el autor, no verificado de forma independiente |

La model card menciona tambien MMLU-Pro entre sus tags, pero no se proporcionan resultados numericos para ese benchmark en la informacion disponible. No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 420-450 GB solo para los pesos, mas overhead de KV cache y activaciones. Para contexto completo de 262K se requiere memoria adicional significativa.
- En bf16 (si se dispusiera de los pesos sin cuantizar) se necesitarian alrededor de 800 GB.
- GPU recomendadas: multiples H100 (80 GB) o H200; se requieren al menos 6-8 GPU H100 para alojar los pesos FP8 con margen para KV cache. El tag del modelo indica explicitamente multi-GPU y H100.
- No cabe en GPU de consumo (RTX 4090, 32 GB o menos) en su configuracion completa. Solo seria viable mediante tecnicas de offload a CPU/RAM, con latencia muy elevada.
- Opciones de despliegue: vLLM, SGLang, endpoints OpenAI-compatible. El formato compressed-tensors FP8 es compatible con estos motores.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un MoE con ~17B activos, el coste por token es inferior al de un modelo denso de 397B, pero la huella de memoria sigue siendo de clase datacenter.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | GPQA Diamond | Licencia |
|---|---|---|---|---|---|
| Darwin-397B-ZTC | ~403,6 B | ~17 B | 262K | 93,43 % (declarado) | Apache-2.0 |
| Darwin-398B-JGOS | 397 B | ~17 B | no disponible | 90,9 % (declarado) | Apache-2.0 |
| Darwin-180B-RSI | 180 B | no disponible | no disponible | 94,44 % (declarado) | Apache-2.0 |
| Qwen3.5-397B-A17B (base) | 397 B | ~17 B | no disponible | no disponible | Apache-2.0 |

Dentro de la propia familia Darwin, el modelo se situa como la variante FP8 de 397B, con mejor resultado declarado que el Darwin-398B-JGOS en bf16. El Darwin-180B-RSI, sucesor declarado, supera su cifra en GPQA Diamond con la mitad de parametros. No se dispone en la informacion proporcionada de comparativas con modelos externos de la misma categoria.

## Limitaciones y advertencias

- El resultado de GPQA Diamond (93,43 %) es un dato declarado por el autor y marcado como no verificado; debe tratarse con cautela hasta que exista validacion independiente.
- El metodo Darwin V9 (trasplante de expertos y merging) no cuenta con documentacion tecnica detallada en la informacion disponible, lo que dificulta evaluar la robustez del proceso.
- No se especifican los datos de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF/DPO), lo que limita el analisis de sesgos.
- Riesgo de alucinacion inherente a los modelos de razonamiento; el modulo ZTC mitiga pero no elimina este riesgo.
- La cobertura multilingue declarada se concentra en ingles, coreano, chino y japones; el rendimiento en castellano no esta documentado.
- El despliegue requiere infraestructura multi-GPU de clase datacenter, lo que limita su uso a organizaciones con recursos importantes.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las obligaciones de atribucion y las condiciones del modelo base Qwen 3.5.
- El contexto de 262K tokens puede degradar la calidad en los extremos de la ventana; no se documentan pruebas de aguja en pajar.
- El modelo esta marcado como image-text-to-text en los tags, pero no se detallan las capacidades de vision en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-397B-ZTC
- Sucesor Darwin-180B-RSI: https://huggingface.co/FINAL-Bench/Darwin-180B-RSI
- Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Build POCKET de Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- POCKET-35B-GGUF: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- POCKET-26B-GGUF: https://huggingface.co/FINAL-Bench/POCKET-26B-GGUF
- Darwin-35B-A3B-Opus: https://huggingface.co/FINAL-Bench/Darwin-35B-A3B-Opus
- Darwin-36B-Opus: https://huggingface.co/FINAL-Bench/Darwin-36B-Opus
- Darwin-4B-Genesis: https://huggingface.co/FINAL-Bench/Darwin-4B-Genesis
- Darwin-9B-NEG: https://huggingface.co/FINAL-Bench/Darwin-9B-NEG
- Darwin-28B-REASON: https://huggingface.co/FINAL-Bench/Darwin-28B-REASON
- Ourbox-35B-JGOS-GGUF: https://huggingface.co/FINAL-Bench/Ourbox-35B-JGOS-GGUF
- POCKET-EN-GGUF: https://huggingface.co/FINAL-Bench/POCKET-EN-GGUF
- POCKET-KR-GGUF: https://huggingface.co/FINAL-Bench/POCKET-KR-GGUF
- Sitio de VIDRAFT: https://vidraft.net
