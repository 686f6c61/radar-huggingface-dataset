# fangzx/CoDeR

## Resumen

CoDeR Artist Weights es un conjunto de pesos de adaptacion (LoRA y rama ControlNet-Union) publicado por el usuario fangzx para el modelo base MiniMaxAI/MiniMax-H3. Forma parte del trabajo "CoDeR: Code Plans, Diffusion Renders — Open-Ended Generative World Modeling" (arXiv:2609.26458), orientado a generacion de video y modelado de mundo abierto. No es un modelo independiente: son pesos de inferencia que se cargan sobre el backbone MiniMax-H3 para anadir condicionamiento por profundidad y visibilidad.

El paquete ocupa 16,3 GB en safetensors fragmentados en cuatro shards e incluye una rama ControlNet-Union afinada (`control_proj_in` y `control_blocks`) junto con adaptadores LoRA afinados en los bloques del transformer (`transformer_blocks.*.lora_{A,B}`). Se distribuye bajo la MiniMax-H3 Community License Agreement, con la etiqueta `license: other`.

Su relevancia radica en que permite reproducir el pipeline de renderizado por difusion del articulo sin descargar un ControlNet-Union por separado, y en que expone un caso de uso poco comun: generacion de video condicionada por planes de codigo y mapas de profundidad para simulacion y world modeling. El numero de descargas (82) y de likes (0) indica que es un lanzamiento reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre transformer de difusion MiniMax-H3 + rama ControlNet-Union (profundidad/visibilidad) |
| Parametros totales | no disponible (pesos de adaptacion de 16,3 GB; el backbone MiniMax-H3 se descarga aparte) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision original) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (`license: other`) |
| Formato de pesos | safetensors fragmentados en 4 shards + `coder_artist.safetensors.index.json` |
| Modelo base | MiniMaxAI/MiniMax-H3 |
| Libreria | minimax-h3 |
| Tamano del repositorio | 16,3 GB |
| Fecha de creacion | 2026-12-19 |
| Ultima actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento

Los pesos corresponden a un ajuste fino (fine-tuning) sobre el modelo de difusion MiniMax-H3. La contribucion arquitectonica es doble: por un lado, una rama ControlNet-Union de condicionamiento por profundidad y visibilidad (`control_proj_in` mas `control_blocks`) que inyecta mapas geometricos en el proceso de denoising; por otro, adaptadores LoRA de bajo rango (`lora_A` y `lora_B`) insertados en los bloques del transformer del backbone. El paquete esta disenado para cargarse directamente sobre MiniMax-H3 sin necesidad de descargar un ControlNet-Union independiente.

El articulo asociado (arXiv:2609.26458) propone un esquema de "planes de codigo, renderizado por difusion": un plan expresado como codigo se traduce en condiciones geometricas que guian la generacion de video. No se dispone de informacion sobre el numero de tokens o frames de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de video condicionada por mapas de profundidad y visibilidad mediante la rama ControlNet-Union.
- Renderizado por difusion guiado por planes de codigo (code plans), segun el planteamiento del articulo.
- Modelado de mundo abierto (world modeling) para escenas generadas.
- Inferencia con 124 frames en el demo oficial (`campfire_night`).
- Carga directa sobre el backbone MiniMax-H3 mediante adaptadores LoRA.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni multilingues.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Prototipado de investigacion en world modeling: cargar los pesos sobre MiniMax-H3 para reproducir los experimentos del articulo y generar videos de 124 frames condicionados por profundidad, usando el script `run_demo.sh` con el demo `campfire_night`.
- Simulacion de escenas controladas: emplear la rama ControlNet-Union de profundidad/visibilidad para imponer la geometria de la escena y obtener video coherente con un layout definido, util en entornos de simulacion robotica o conduccion.
- Generacion de video a partir de planes de codigo: integrar el pipeline en un flujo donde un plan escrito como codigo se convierte en condiciones y luego en render por difusion, para previsualizar escenas antes de producirlas.
- Investigacion en adaptadores LoRA para difusion de video: usar los adaptadores afinados como referencia para estudiar el efecto de LoRA en bloques de transformer de un modelo de video.
- Evaluacion comparativa de condicionamiento geometrico: servir de baseline para medir la influencia de mapas de profundidad y visibilidad en la fidelidad del video generado.
- Demostraciones academicas y publicaciones: reproducir las figuras y resultados del articulo en un entorno con 4 GPU de 80 GB, dado que el demo oficial esta pensado para ese hardware.
- Fine-tuning posterior: partir de estos pesos como inicializacion para nuevos ajustes de ControlNet o LoRA en tareas de video especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FVD, FID, CLIP score, MMLU, HumanEval ni similares) ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- El demo oficial indica ejecucion en 4 GPU NVIDIA de 80 GB (por ejemplo A100 80 GB o H100 80 GB) para inferencia de 124 frames.
- VRAM estimada: no disponible de forma exacta; el paquete de pesos ocupa 16,3 GB y debe sumarse la memoria del backbone MiniMax-H3 y las activaciones de difusion, por lo que el requisito real supera ampliamente los 16,3 GB.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) segun el hardware indicado en el demo; no se documenta ninguna configuracion para consumer GPU.
- Opciones de despliegue: el repositorio usa la libreria `minimax-h3` y un script `run_demo.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fangzx/CoDeR | Adaptadores LoRA + ControlNet-Union sobre MiniMax-H3 | no disponible (16,3 GB de pesos) | no disponible | minimax-h3-community-license-agreement | Hugging Face, 82 descargas |
| MiniMaxAI/MiniMax-H3 | Modelo base de difusion de video | no disponible | no disponible | no disponible en la informacion | Hugging Face (modelo base referenciado) |
| ControlNet-Union (generico) | Rama de condicionamiento | no disponible | no disponible | no disponible | No referenciado en la informacion |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria. La comparativa se limita a la relacion entre CoDeR y su modelo base MiniMax-H3, del que CoDeR depende obligatoriamente.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar y cargar el backbone MiniMax-H3; sin el, los pesos no son utilizables.
- Licencia `minimax-h3-community-license-agreement` con etiqueta `license: other`: las condiciones de uso comercial no estan detalladas en la informacion disponible y deben consultarse antes de cualquier despliegue productivo.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de idioma.
- No se documentan limites de longitud de contexto ni de numero de frames mas alla del demo de 124 frames.
- El hardware de referencia (4 GPU de 80 GB) limita el acceso a laboratorios con recursos elevados; no hay ruta documentada para cuantizacion o ejecucion en GPU de consumo.
- El repositorio tiene muy poca traccion (82 descargas, 0 likes) y fue actualizado en diciembre de 2026, por lo que la madurez y el soporte de la comunidad son limitados.
- No se publican benchmarks, lo que impide validar el rendimiento frente a alternativas.
- El pipeline de Hugging Face figura como "no disponible", lo que sugiere que la integracion con herramientas estandar es manual.

## Enlaces

- Hugging Face: https://huggingface.co/fangzx/CoDeR
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Articulo: https://arxiv.org/abs/2609.26458
- Web del proyecto: https://becauseimbatman0.github.io/CoDeR
