# hanzoai/zen7-35b-a3b-mlx-3bit

## Resumen

Zen 7 Base 35B-A3B · MLX 3-bit es una distribucion empresarial y orientada a agentes ("Hanzo AI Edition") del modelo maestro `zenlm/zen7-35b-a3b-mlx-3bit`, empaquetada en formato MLX cuantizado a 3 bits para Apple Silicon. Lo publica la organizacion `hanzoai` en Hugging Face y deriva del modelo canonico de Zen LM, con licencia Apache-2.0. Su nombre indica una arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros totales con unos 3.000 millones activos por token, aunque el recuento de parametros del repositorio aparece sin verificar y los pesos cuantizados no permiten inferir el tamano real.

El modelo resuelve el despliegue de un MoE grande en hardware de Apple mediante una exportacion de 3 bits: la configuracion MLX asigna 3 bits a 586 modulos indexados y 8 bits a 76, todos con grupos de 64. El paquete pesa 24.511.940.962 bytes repartidos en 6 ficheros, con 2.271 tensores mapeados a 5 shards de safetensors mas pesos de recurrencia adicionales. Esta disenado para generacion de texto conversacional, codigo agentico y flujos con MCP ("freehand"), en ingles y chino principalmente.

Su relevancia ahora es limitada pero concreta: permite ejecutar localmente en Mac un MoE de gran tamano con una ventana declarada de 1.048.576 posiciones, a costa de una cuantizacion agresiva y sin informe de benchmarks que acredite la calidad resultante. La model card advierte explicitamente de que no hay resultados de evaluacion para este paquete y de que la certificacion de formato emparejado con el BF16 "sigue sin verificarse".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (40 capas, 8 expertos enrutados por token de 256; `ple_layer_ids = [2]`) |
| Parametros totales | No disponible (nombre comercial "35B-A3B"; recuento sin verificar) |
| Parametros activos | No disponible (el nombre sugiere ~3B, no confirmado) |
| Longitud de contexto | 1.048.576 posiciones (limite de posicion; no acredita calidad de recuperacion a esa longitud) |
| Tipos de cuantizacion | MLX 3 bits (586 modulos) y 8 bits (76 modulos), grupos de 64 |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 5 shards + pesos de recurrencia en `extras/zen7_loop_weights.safetensors` |

Otros datos del paquete: release `v20261215-nullspace-v2f-r3` segun el manifiesto de empaquetado; 2.271 nombres de tensor en el indice; 24.511.940.962 bytes totales en 6 ficheros; 5 shards de safetensors que suman 24.487.391.175 bytes; pesos de recurrencia de 24.549.787 bytes; repositorio de 24,5 GB.

## Arquitectura y entrenamiento

La configuracion de Zen 7 describe un transformer MoE hibrido de 40 capas con 8 expertos enrutados por token sobre un total de 256, y un `ple_layer_ids = [2]` (capa de embedding posicional en la capa 2). El modelo incluye pesos de recurrencia separados (`zen7_loop_weights.safetensors`), lo que indica un mecanismo de bucle o recurrencia sobre capas, aunque la model card no detalla su funcionamiento. La ventana de posiciones declarada es de 1.048.576, y la propia documentacion advierte que ese limite por si solo no establece la calidad de recuperacion a esa longitud.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF, DPO u otro alineamiento. La model card tambien senala que los registros disponibles no permiten establecer que esta exportacion MLX proceda de la revision BF16 concreta (`v20261219-v2g-enso-v2-hardortho-a085`), por lo que la trazabilidad entre el modelo canonico y este paquete queda abierta. El empaquetado 3-bit sigue una estrategia mixta: 3 bits para la mayoria de modulos (586) y 8 bits para 76 modulos, con tamano de grupo 64, lo que sugiere que se preservan en mayor precision ciertas capas sensibles.

## Capacidades

- Generacion de texto conversacional y continuacion de contexto largo (hasta 1.048.576 posiciones declaradas).
- Enfoque declarado en "agentic coding": codigo asistido por agentes, segun las etiquetas del repositorio.
- Soporte de MCP (Model Context Protocol) y "freehand", citados como etiquetas del autor; la model card no documenta la implementacion concreta.
- Multilingue, con ingles y chino como idiomas explicitos.
- Uso como modelo base o afinado: el repositorio se declara a la vez `base_model` y `finetune` respecto a `zenlm/zen7-35b-a3b-mlx-3bit`.
- No se documentan capacidades de vision, audio, tool calling estandar ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente de codigo local en Mac: el paquete MLX 3-bit permite ejecutar un MoE de gran tamano en Apple Silicon sin GPU dedicada, integrándolo en editores o terminales para autocompletado y refactorizacion con contexto largo.
- Agentes con MCP en estaciones de trabajo Apple: las etiquetas `mcp` y `agentic-coding` apuntan a flujos donde el modelo actua como planificador de llamadas a herramientas locales; conviene validar empiricamente el soporte, ya que la model card no lo documenta.
- Procesamiento de documentos extensos en local: la ventana declarada de 1.048.576 posiciones permite cargar contratos, expedientes o codebases completos, aunque la propia card advierte de que la calidad de recuperacion a esa longitud no esta acreditada.
- Resumen y analisis bilingue ingles-chino: util en equipos con documentacion en ambos idiomas, aprovechando el soporte multilingue declarado sin enviar datos a la nube.
- Prototipado e investigacion de arquitecturas MoE recurrentes: los pesos de recurrencia separados y la configuracion `ple_layer_ids` facilitan experimentos sobre mecanismos de bucle en capas, con licencia Apache-2.0.
- Distribucion empresarial en Hanzo Cloud: la edicion esta pensada para `api.hanzo.ai` y `hanzo-engine`, por lo que encaja como backend de inferencia gestionado dentro de ese ecosistema.
- Base para afinado ligero: al ser un paquete MLX con licencia permisiva, sirve como punto de partida para ajustes con LoRA en Apple Silicon, siempre que se acepte la perdida de precision de la cuantizacion 3-bit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card lo indica de forma explicita: "No benchmark report for this package accompanies the weights".

## Requisitos de hardware

- VRAM/unified memory estimada: no se puede inferir del recuento de parametros (sin verificar); el repositorio ocupa 24,5 GB, por lo que se necesita al menos ese espacio en disco y memoria unificada suficiente para cargar los 5 shards y los pesos de recurrencia.
- Hardware objetivo: Apple Silicon con MLX (la libreria declarada es `mlx`); no hay soporte documentado para CUDA en este paquete.
- GPU consumer: no aplica directamente; el formato MLX esta pensado para Mac con memoria unificada. No hay datos de que quepa en GPUs NVIDIA consumer con este formato.
- Opciones de despliegue: MLX (libreria declarada), descarga con `hf download` y verificacion con `SHA256SUMS`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponible.
- Verificacion recomendada: descargar en un directorio limpio y comprobar los digests con `shasum -a 256 -c SHA256SUMS`, fijando `--revision` con el commit completo para reproducir un snapshot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| hanzoai/zen7-35b-a3b-mlx-3bit | No disponible (nombre "35B-A3B") | 1.048.576 | MLX 3-bit/8-bit, safetensors | Apache-2.0 | Sin benchmarks; foco Apple Silicon y agentes |
| zenlm/zen7-35b-a3b-mlx-3bit | No disponible | No disponible | MLX, safetensors | Apache-2.0 | Modelo canonico del que deriva este paquete |
| zenlm/zen7-35b-a3b (BF16) | No disponible | No disponible | BF16, safetensors | No disponible | Revision `v20261219-v2g-enso-v2-hardortho-a085`; relacion con este MLX sin verificar |

No hay datos suficientes para comparar rendimiento con alternativas de la misma categoria; no disponible.

## Limitaciones y advertencias

- Cuantizacion agresiva a 3 bits en 586 modulos: cabe esperar degradacion de calidad frente al BF16, aunque no se aportan mediciones.
- Sin benchmarks publicados para este paquete: no se puede avalar su rendimiento en codigo, matematicas o razonamiento.
- Trazabilidad incompleta: la model card indica que los registros disponibles no establecen que esta exportacion provenga de la revision BF16 concreta.
- Certificacion de formato emparejado "sigue sin verificarse".
- Recuento de parametros sin verificar; el nombre "35B-A3B" no debe tomarse como dato confirmado.
- La ventana de 1.048.576 posiciones es un limite de posicion y no garantiza calidad de recuperacion a esa longitud.
- Capacidades de MCP y agentic coding solo aparecen como etiquetas, sin documentacion tecnica en la model card.
- Riesgo de alucinacion y sesgos: no disponible; no hay evaluaciones ni cartas de sesgo publicadas.
- Soporte linguistico documentado limitado a ingles y chino, con etiqueta "multilingual" sin detalle de idiomas cubiertos.
- Uso comercial: permitido por Apache-2.0, pero conviene revisar el fichero NOTICE y las atribuciones incluidas.
- Repositorio recien creado (0 descargas, 0 likes en el momento de la consulta): sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hanzoai/zen7-35b-a3b-mlx-3bit
- Modelo maestro: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Paquete BF16: https://huggingface.co/zenlm/zen7-35b-a3b
- Checksums: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
