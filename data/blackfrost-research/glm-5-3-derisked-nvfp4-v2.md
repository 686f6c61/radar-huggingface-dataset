# Blackfrost-Research/GLM-5.3-DERISKED-NVFP4-V2

## Resumen

GLM-5.3-DERISKED-NVFP4-V2 es una cuantizacion derivada del modelo GLM-5.3 de Zhipu AI (zai-org), publicada por Blackfrost-Research. Se trata de un Mixture-of-Experts (MoE) de gran escala (390.942.074.880 parametros totales, unos 391 mil millones) convertido a precision mixta NVFP4 (W4A4) mediante ModelOpt para su despliegue en hardware NVIDIA Blackwell. Mantiene la topologia completa de expertos, el tokenizador nativo, la plantilla de chat y los metadatos de razonamiento, uso de herramientas, contexto largo y MTP (multi-token prediction) del modelo original.

El modelo base GLM-5.3 es un transformer MoE con 78 capas principales mas una capa MTP nativa, 256 expertos enrutados con top-8 activos y un experto compartido, tamano oculto de 6.144 y una ventana de contexto de hasta 1.048.576 posiciones. Esta version cuantizada busca reducir el coste de memoria y aumentar el throughput en inferencia para despliegues empresariales, manteniendo la fidelidad funcional del BF16 original.

Su relevancia actual radica en que permite ejecutar un modelo de casi 400 mil millones de parametros en infraestructura Blackwell con pesos de 4 bits, algo impracticable en BF16 para la mayoria de operadores. La licencia es "other" (no estandar), el acceso es libre y sin gating, y el repositorio incluye un kit de despliegue para SGLang con decodificacion especulativa DFlash2 mediante un modelo companion separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `GlmMoeDsaForCausalLM` (transformer MoE con atencion DSA) |
| Parametros totales | 390.942.074.880 (~391 mil millones) |
| Parametros activos | top-8 de 256 expertos enrutados + experto compartido (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 1.048.576 posiciones |
| Tipos de cuantizacion | NVFP4 W4A4 en expertos enrutados (precision mixta ModelOpt); 8-bit declarado en tags |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | other (terminos del repositorio y del modelo upstream) |
| Formato de pesos | safetensors (libreria transformers) |
| Capas | 78 capas principales + capa MTP nativa |
| Tamano oculto | 6.144 |
| Hardware objetivo | NVIDIA Blackwell |
| Tamano del repositorio | 464,9 GB |
| Modelo base | zai-org/GLM-5.3-BF16 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE (`GlmMoeDsaForCausalLM`) con 78 capas principales y una capa MTP nativa para prediccion multi-token. Emplea 256 expertos enrutados con activacion top-8 mas un experto compartido, con tamano oculto de 6.144 y un mecanismo de atencion denominado DSA segun el identificador de arquitectura. La ventana de contexto alcanza 1.048.576 posiciones, lo que situa al modelo en la categoria de contexto ultralargo.

Esta publicacion concreta no es un modelo entrenado desde cero, sino una cuantizacion del checkpoint BF16 de Zhipu AI. La conversion aplica precision mixta ModelOpt con W4A4 NVFP4 en los expertos enrutados, orientada a las unidades de tensor de cuarta generacion de NVIDIA Blackwell. El proceso de produccion a nivel de pesos de Blackfrost es propietario y no se distribuye en el repositorio. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF/DPO del modelo original en la informacion proporcionada.

Como innovacion destacable, el repositorio incluye un kit de despliegue que habilita decodificacion especulativa DFLASH en SGLang mediante el companion `incoai/GLM-5.3-DFlash2`, cuyos pesos no se redistribuyen aqui y estan sujetos a licencia CC BY-NC-ND 4.0.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con metadatos nativos de modo pensamiento (etiquetas think conservadas del modelo original).
- Uso de herramientas (tool calling / function calling) segun los metadatos nativos declarados.
- Contexto ultralargo de hasta 1.048.576 posiciones para documentos extensos y conversaciones multi-turno prolongadas.
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Decodificacion especulativa mediante el companion DFlash2 en SGLang.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de vision, audio y agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios y documentacion extensa: con 1.048.576 posiciones de contexto puede ingerir bases de codigo completas o manuales tecnicos en una sola pasada, sin fragmentacion ni perdida de referencias cruzadas.
- Atencion al cliente empresarial en chino e ingles: el modelo gestiona conversaciones multi-turno largas y mantiene el hilo gracias a la ventana de contexto, con tool calling para consultar sistemas internos de pedidos o cuentas.
- Generacion y revision de codigo en pipelines: el soporte de tool calling permite integrarlo en flujos de CI/CD para revisiones automatizadas, generacion de tests o analisis de cambios en pull requests.
- Asistentes de investigacion documental: el contexto ultralargo y el modo de razonamiento permiten sintetizar corpus normativos, cientificos o legales con trazabilidad de fuentes dentro de la misma ventana.
- Despliegue en infraestructura Blackwell propia: la cuantizacion NVFP4 reduce la huella de memoria frente al BF16, lo que hace viable servir un MoE de ~391 mil millones de parametros en clusters con GPU GB200/B200 con mayor throughput por nodo.
- Inferencia de baja latencia con decodificacion especulativa: el kit DFlash2 en SGLang acelera la generacion en cargas interactivas donde la latencia por token es critica.
- Procesamiento por lotes de documentos multilingues (en/zh): traduccion, resumen y extraccion estructurada sobre grandes volumenes con una sola instancia cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 464,9 GB, por lo que la inferencia requiere al menos ese orden de magnitud de memoria agregada; el reparto exacto por GPU no esta disponible.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200) por ser el hardware objetivo declarado de la cuantizacion NVFP4.
- GPU consumer: no cabe en GPU de consumo; el tamano de pesos y la topologia de 256 expertos exigen despliegue multi-GPU.
- Opciones de despliegue: SGLang con el kit DFLASH incluido (`DEPLOYMENT/LAUNCH.sh`); compatibilidad con transformers declarada. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible. La decodificacion especulativa DFlash2 esta pensada para reducirlos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Notas |
|---|---|---|---|---|---|
| GLM-5.3-DERISKED-NVFP4-V2 | ~391 mil millones (MoE top-8 de 256) | 1.048.576 | NVFP4 W4A4 | other | Cuantizacion para Blackwell, kit DFlash2 |
| zai-org/GLM-5.3-BF16 | ~391 mil millones (MoE top-8 de 256) | 1.048.576 | BF16 | no disponible | Modelo base sin cuantizar |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion NVFP4 puede introducir degradacion de calidad frente al BF16 original; el autor recomienda cualificar el modelo para cada carga de trabajo antes de produccion.
- Solo soporta ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion inherente a los modelos generativos; el autor indica explicitamente que toda salida debe tratarse como no confiable.
- La licencia es "other" y no estandar: es imprescindible revisar los terminos del repositorio y del modelo upstream antes de uso comercial.
- El companion DFlash2 (`incoai/GLM-5.3-DFlash2`) tiene licencia CC BY-NC-ND 4.0, que prohibe uso comercial y obras derivadas; su uso en produccion comercial queda restringido.
- El proceso de produccion de pesos de Blackfrost es propietario y no auditable a partir del repositorio.
- La responsabilidad sobre control de acceso, monitorizacion y cumplimiento legal recae en el operador.
- El modelo se distribuye "as is", sin garantia.
- No hay datos publicados de benchmarks que permitan validar la fidelidad de la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/GLM-5.3-DERISKED-NVFP4-V2
- Arbol de archivos: https://huggingface.co/Blackfrost-Research/GLM-5.3-DERISKED-NVFP4-V2/tree/main
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-BF16
- Companion de decodificacion especulativa: https://huggingface.co/incoai/GLM-5.3-DFlash2
- Guia de despliegue: DEPLOYMENT/README.md (dentro del repositorio)
- Script de lanzamiento: DEPLOYMENT/LAUNCH.sh (dentro del repositorio)
