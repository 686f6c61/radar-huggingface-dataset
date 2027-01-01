# hanzoai/zen7-35b-a3b-mlx-6bit

## Resumen

Zen 7 Base 35B-A3B en formato MLX 6-bit es una distribucion de Hanzo AI (edicion empresarial y agentica) derivada del maestro canonico `zenlm/zen7-35b-a3b-mlx-6bit`. Se trata de un modelo de lenguaje de arquitectura MoE hibrida con 40 capas y enrutado de 8 expertos por token entre 256 disponibles, empaquetado especificamente para Apple Silicon mediante la libreria MLX.

La model card declara una ventana de 1.048.576 posiciones (`ple_layer_ids = [2]`), lo que situa al modelo en la categoria de contexto largo, aunque el propio autor advierte que el limite posicional no implica calidad de recuperacion a esa distancia. El paquete pesa 45.225.165.847 bytes distribuidos en 10 ficheros (9 shards de safetensors mas pesos de recurrencia en `extras/`), y se publica bajo licencia Apache-2.0.

Su relevancia practica es acotada: no acompana informe de benchmarks, la certificacion de formato emparejado con el paquete BF16 esta sin verificar y la model card no confirma que este export MLX provenga de la revision BF16 `v20261219-v2g-enso-v2-hardortho-a085`. Es, por tanto, un artefacto de despliegue local para macOS antes que un modelo con evidencia publica de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida, 40 capas, 8 expertos enrutados por token de 256, `ple_layer_ids = [2]` |
| Parametros totales | No disponible (la model card no publica el recuento; el nombre comercial indica 35B, dato no verificable con la informacion suministrada) |
| Parametros activos | No disponible (el sufijo comercial A3B sugiere ~3B activos, no confirmado en la documentacion) |
| Longitud de contexto | 1.048.576 posiciones (limite de configuracion; la calidad de recuperacion a esa longitud no esta establecida) |
| Tipos de cuantizacion | MLX 6-bit en 586 modulos indexados y 8-bit en 76 modulos, todos con grupos de 64 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 9 shards; pesos de recurrencia en `extras/zen7_loop_weights.safetensors` (24.549.787 bytes) |

Datos adicionales de empaquetado: 2.271 nombres de tensor mapeados en `model.safetensors.index.json`; 10 ficheros en total con 45.225.165.847 bytes; release de empaquetado `v20261215-nullspace-v2f-r3`; sumas SHA-256 en `SHA256SUMS`.

## Arquitectura y entrenamiento

La configuracion describe un transformer de tipo Mixture of Experts hibrido de 40 capas con 256 expertos, de los cuales se activan 8 por token. La presencia de pesos de recurrencia separados (`zen7_loop_weights.safetensors`) y de `ple_layer_ids = [2]` indica componentes adicionales de bucle/recurrencia y de embedding posicional en capa 2, aunque la model card no detalla su funcionamiento ni la proporcion de capas hibridas frente a las estandar.

No hay informacion sobre el volumen de tokens de entrenamiento, la composicion del corpus, ni sobre si se aplicaron etapas de RLHF, DPO o aprendizaje por refuerzo con verificadores. El paquete se etiqueta como finetune de `zenlm/zen7-35b-a3b-mlx-6bit` (edicion Hanzo), pero los registros disponibles no permiten establecer la correspondencia exacta con la revision BF16 del modelo base, y la certificacion de formato emparejado figura como no verificada.

## Capacidades

- Generacion de texto y conversacion multi-turno (`pipeline_tag: text-generation`).
- Razonamiento y codigo orientado a agentes: el modelo se etiqueta como `agentic-coding`.
- Soporte de MCP (Model Context Protocol) segun los tags del repositorio, orientado a integracion con herramientas y servidores externos.
- Etiqueta `freehand` en el repositorio, sin descripcion tecnica en la model card.
- Capacidades multilingues declaradas para ingles, chino y otros idiomas.
- Contexto nominal de hasta 1.048.576 posiciones.
- Inferencia en Apple Silicon mediante MLX.
- No disponible: soporte explicito de function calling, modo de razonamiento extenso (etiquetas think), vision, audio u otras modalidades.

## Casos de uso

- Asistente de codigo local en macOS: el empaquetado MLX 6-bit permite cargar el modelo en un Mac con memoria unificada amplia y ejecutar generacion de codigo sin salida a red, util en entornos con requisitos de confidencialidad.
- Automatizacion de agentes con MCP: los tags `agentic-coding` y `mcp` apuntan a su uso como cerebro de agentes que invocan servidores MCP para operaciones de fichero, consultas a bases de datos o control de herramientas internas.
- Procesamiento de documentos extensos: con 1.048.576 posiciones de contexto configuradas, puede ingerir repositorios o expedientes largos en una sola pasada, siempre que se valide empiricamente la recuperacion en la zona alta de la ventana.
- Desarrollo y depuracion en estaciones de trabajo Apple: al estar en formato MLX con cuantizacion mixta 6/8 bits, encaja en flujos de prototipado donde no hay GPU NVIDIA disponible.
- Evaluacion comparativa interna: sirve como punto de referencia local frente al paquete BF16 del mismo modelo, midiendo degradacion de calidad por cuantizacion (la model card no aporta esas metricas y habria que generarlas).
- Traduccion y generacion bilingue ingles-chino en pipelines documentales, aprovechando el soporte declarado de ambos idiomas.
- Backend de `hanzo-engine` / `api.hanzo.ai`: el repositorio se presenta como distribucion para Hanzo Cloud, por lo que su uso previsto incluye servir el modelo dentro de esa infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no acompana ningun informe de benchmarks a estos pesos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible en la documentacion. El repositorio ocupa 45.225.165.847 bytes (aproximadamente 42,1 GiB) en disco, cantidad que sirve como cota inferior orientativa del espacio necesario para cargar los pesos completos.
- Entorno objetivo: Apple Silicon con MLX; no se documentan requisitos de GPU CUDA.
- GPU recomendadas: no disponibles. Por el formato, el despliegue esperado es en Mac con memoria unificada amplia; no se confirma compatibilidad con A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible; el peso del repositorio (42,1 GiB) excede la memoria de tarjetas consumer habituales de 24 GB, pero no hay datos oficiales de consumo en inferencia.
- Opciones de despliegue: MLX (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors MLX no es directamente portable a esos motores sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hanzoai/zen7-35b-a3b-mlx-6bit | No disponible (nombre comercial 35B-A3B) | 1.048.576 | safetensors MLX, 6/8-bit | Apache-2.0 | Edicion Hanzo, sin benchmarks publicados |
| zenlm/zen7-35b-a3b-mlx-6bit | No disponible | 1.048.576 | safetensors MLX | Apache-2.0 | Maestro canonico del que deriva este paquete |
| zenlm/zen7-35b-a3b (BF16) | No disponible | No disponible | safetensors BF16 | Apache-2.0 | Revision `v20261219-v2g-enso-v2-hardortho-a085`; correspondencia con el export MLX sin verificar |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion suministrada.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni tareas agenticas.
- La ventana de 1.048.576 posiciones es un limite de configuracion; el autor advierte que no garantiza calidad de recuperacion a esa distancia.
- Origen de la revision sin establecer: los registros no confirman que este export MLX derive de la revision BF16 `v20261219-v2g-enso-v2-hardortho-a085`.
- Certificacion de formato emparejado marcada como no verificada.
- Recuento de parametros sin verificar; el tamano del repositorio (42,1 GiB) no debe usarse para inferir el numero de parametros ni el consumo de memoria.
- Cuantizacion mixta 6/8-bit: degradacion de calidad frente al BF16 no medida ni documentada.
- Sesgos conocidos: no disponibles; no hay informacion sobre datos de entrenamiento ni filtrado.
- Riesgo de alucinacion: no evaluado en la documentacion; al no haber benchmarks ni evaluaciones de fidelidad, debe asumirse riesgo no cuantificado.
- Idiomas: solo ingles y chino declarados de forma explicita; el resto se cubre bajo la etiqueta generica "multilingual", sin evaluacion.
- Licencia Apache-2.0: permisiva para uso comercial, con obligaciones de atribucion y aviso; revisar `NOTICE` del repositorio.
- Dependencia de ecosistema: formato MLX restringe el despliegue a Apple Silicon o a conversion previa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanzoai/zen7-35b-a3b-mlx-6bit
- Modelo base (maestro canonico): https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit
- Paquete BF16: https://huggingface.co/zenlm/zen7-35b-a3b
- Sumas SHA-256: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-6bit/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Hanzo Cloud: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
