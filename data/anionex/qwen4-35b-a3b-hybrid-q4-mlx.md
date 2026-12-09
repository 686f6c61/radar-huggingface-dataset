# anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX

## Resumen

Qwen4-35B-A3B-Hybrid-Q4-MLX es una distribucion de pesos en formato MLX del modelo Qwen4-35B-A3B, publicada por el usuario anionex y orientada especificamente a la inferencia en Apple Silicon. El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, con 35 mil millones de parametros nominales y aproximadamente 3 mil millones activos por token (de ahi el sufijo A3B). Esta distribucion concreta fusiona en un unico checkpoint el modelo de lenguaje, la tabla Engram, el codificador visual y la cabeza MTP nativa, evitando al usuario tener que descargar y combinar dos repositorios upstream.

La relevancia de esta ficha radica en que ejemplifica el ecosistema de cuantizacion mixta para hardware de Apple: en lugar de aplicar una precision uniforme de 4 bits, el autor asigna 4 bits a las proyecciones gate y up de los expertos enrutados, 5 bits a las proyecciones down, 8 bits a las proyecciones de atencion y a la cabeza del modelo de lenguaje, y 4 bits con group size 32 a la tabla Engram. El resultado son 11 fragmentos safetensors con 3.260 tensores y 34,17 GiB en disco.

El modelo conserva la licencia Apache 2.0 del upstream y esta pensado para ejecutarse mediante recetas propias en macOS, con soporte opcional de decodificacion especulativa DFlash2 mediante un modelo borrador separado de RadixArk. La model card documenta ademas un parche de edicion de pesos independiente (OpenUncensored) que no forma parte de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con codificador visual y cabeza MTP nativa |
| Parametros totales | 56.823.261.843 (segun safetensors); nominal 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 4-bit affine (gate/up expertos), 5-bit affine (down expertos), 8-bit (atencion y LM head), 4-bit group size 32 (Engram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 fragmentos, 3.260 tensores, 34,17 GiB) |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Tamano del repo | 36,7 GB |
| Descargas / likes | 232 / 3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con enrutamiento disperso: de un total nominal de 35 mil millones de parametros, solo unos 3 mil millones se activan por token, lo que reduce el coste computacional por paso manteniendo una capacidad de representacion elevada. La distribucion incluye ademas un codificador visual (lo que habilita el pipeline image-text-to-text), una tabla Engram y una cabeza MTP (multi-token prediction) nativa, integrados todos en el mismo checkpoint.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de esta distribucion no los detalla. La innovacion tecnica destacable de esta publicacion es la cuantizacion mixta por tipo de tensor y la fusion de componentes previamente separados en dos repositorios upstream (Unsloth y mlx-community), con repaquetado y alineacion de fragmentos y conservacion de los ajustes de cuantizacion de cada origen. Se menciona soporte para decodificacion especulativa DFlash2 mediante un modelo borrador externo.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4.
- Prediccion multi-token nativa mediante la cabeza MTP incluida.
- Decodificacion especulativa opcional con el modelo borrador DFlash2 de RadixArk.
- Capacidades multilingues: no documentadas en esta distribucion.
- Soporte de tool calling y function calling: no documentado en esta model card.
- Soporte de agentes y razonamiento multi-paso: no documentado en esta model card.
- Modo thinking (etiquetas think): no documentado en esta model card.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantizacion mixta permiten ejecutar un modelo MoE de 35B nominales en equipos de memoria unificada alta, siguiendo las recetas del repositorio qwen4-mac-recipes.
- Asistente conversacional de escritorio: el pipeline conversacional y la ventana de contexto (no especificada) permiten mantener dialogos multi-turno en aplicaciones locales sin depender de la nube.
- Analisis de imagenes y documentos: al incluir codificador visual, puede describir o razonar sobre capturas, diagramas o fotografias combinadas con instrucciones textuales.
- Prototipado de agentes con prediccion multi-token: la cabeza MTP y el soporte DFlash2 aceleran la generacion en flujos iterativos donde la latencia importa.
- Evaluacion de tecnicas de cuantizacion mixta: util como referencia para investigadores que comparan precisiones por tipo de tensor en hardware Apple.
- Generacion asistida en pipelines de investigacion: la licencia Apache 2.0 permite integrar los pesos en entornos academicos y comerciales con las obligaciones de atribucion correspondientes.
- Experimentacion con edicion de pesos: el repositorio documenta un parche OpenUncensored independiente que sirve como caso de estudio de modificacion controlada de proyecciones y recuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint ocupa 34,17 GiB en disco; la inferencia requiere al menos esa cantidad de memoria unificada mas overhead del runtime MLX, por lo que se recomienda un Mac con 48 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon de gama alta (familias M2/M3/M4 Max y Ultra) por su memoria unificada; no esta pensado para GPUs NVIDIA/AMD en este formato.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPUs dedicadas convencionales por el formato MLX.
- Opciones de despliegue: runtime MLX siguiendo las recetas de Anionex/qwen4-mac-recipes; decodificacion especulativa opcional con el modelo borrador DFlash2 de RadixArk.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hybrid-Q4-MLX (este) | 56,8B reales / ~3B activos | no disponible | Apache 2.0 | safetensors MLX mixto | Hugging Face |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | no disponible | no disponible | Apache 2.0 (upstream) | MLX 4-bit | Hugging Face |
| unsloth/Qwen4-35B-A3B-MLX-4bit | no disponible | no disponible | Apache 2.0 (upstream) | MLX 4-bit | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B nominal | no disponible | Apache 2.0 | safetensors | Hugging Face |

La diferencia principal de esta distribucion frente a las dos intermedias es la cuantizacion mixta (4/5/8 bits segun tensor) y la fusion de lenguaje, vision, Engram y MTP en un unico checkpoint.

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la model card de esta distribucion; deben heredarse los del modelo base Qwen4-35B-A3B, no detallados aqui.
- Riesgo de alucinacion inherente a los modelos generativos; no se aportan evaluaciones especificas en esta publicacion.
- Longitud de contexto e idiomas soportados no estan documentados, lo que limita la planificacion de despliegues que dependan de estos parametros.
- La cuantizacion mixta introduce una degradacion no cuantificada frente a los pesos en alta precision; no se ofrecen comparativas de calidad.
- El formato MLX restringe el uso a Apple Silicon; no es portable directamente a CUDA ni a otros runtimes sin conversion.
- El parche OpenUncensored mencionado es un artefacto separado que no se incluye en el repositorio; su aplicacion modifica 78 proyecciones y genera nuevos checksums, con implicaciones eticas y de cumplimiento que el usuario debe evaluar.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los repositorios upstream para uso comercial.
- El soporte de tool calling, agentes y modo thinking no esta confirmado en esta distribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anionex/Qwen4-35B-A3B-Hybrid-Q4-MLX
- Recetas para Mac: https://github.com/Anionex/qwen4-mac-recipes
- Notas de conversion OpenUncensored: https://github.com/Anionex/qwen4-mac-recipes/blob/c6feddf4c0fafc48d477700145b4a437fd2dd9b5/README.md?plain=1#L128-L130
- Modelo borrador DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- Upstream Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-MLX-4bit/tree/5bd475d476564d08547250ef48373f5faf387e62
- Upstream mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp/tree/1818a053e7a73515b84be7661dd628c4db7e375f
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
