# master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-RP-Uncensored-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon del modelo Qwen4-35B-A3B-RP-Uncensored, publicada por el usuario master-is-six. Se trata de una variante afinada para role-play (RP) y sin censura (abliterated) sobre una base Qwen4 de arquitectura MoE (mezcla de expertos) con 35B de parametros nominales y 3B activos por token. La conversion emplea el formato MLX con cuantizacion afina de grupo 64 a 6,577 bits por peso, con proteccion de router y compuertas a 8 bits, y un tamano total de 42,92 GiB.

El modelo resuelve el problema de ejecutar un MoE de gran tamano en hardware Apple Silicon (Mac Studio, MacBook Pro con memoria unificada) sin recurrir a GPUs dedicadas, ofreciendo un backend compatible con LM Studio, mlx-vlm, mlx-lm y servidores OpenAI-compatibles como Open WebUI o SillyTavern. Su relevancia radica en que combina una arquitectura MoE eficiente en inferencia con un proceso de abliteracion de baja distorsion y post-entrenamiento multi-etapa orientado a role-play sin rechazos.

La informacion publica es escasa: el autor no detalla la licencia, los idiomas ni los datos de entrenamiento del modelo base, y el repositorio no registra descargas ni interacciones en el momento de la consulta. El numero real de parametros en safetensors es de 55.964.637.075, superior al nominal de 35B, lo que sugiere que el nombre comercial no refleja el total de pesos del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), tag `qwen4_moe` |
| Parametros totales | 55.964.637.075 (safetensors); nombre comercial 35B-A3B |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit, group_size=64, affine, 6.577 bpw; router/gate a 8 bits |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), repo de 46,1 GB; tamano del modelo 42,92 GiB |
| Libreria | mlx |
| Modelo base | master-is-six/Qwen4-35B-A3B-RP-Uncensored |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen4-35B-A3B-RP-Uncensored, que a su vez parte de una arquitectura Qwen4 MoE con aproximadamente 35B de parametros nominales y 3B activos por token. La conversion a MLX aplica cuantizacion afina de 6 bits con grupo de 64 y esquema affine, alcanzando 6,577 bits por peso, y mantiene el router y las compuertas en 8 bits para preservar la calidad de enrutamiento entre expertos. El autor indica que la conversion fue verificada mediante carga y decodificacion en vivo con `mlx` antes de la subida.

El modelo base fue sometido, segun la model card, a un proceso de abliteracion de baja distorsion y a un post-entrenamiento multi-etapa denominado v2.4-Perfection, con resultados declarados de 89,84% de media en cuatro evaluaciones, 98,12 en CharCard y 0,0% de rechazos. Las recetas de entrenamiento internas son propietarias y no se publican; el autor remite a los benchmarks y trazas del modelo padre como material auditable. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y role-play multi-turno, con enfasis en personajes y narrativa (CharCard 98,12 declarado).
- Modo sin censura: 0,0% de rechazos declarado por el autor, orientado a contenido sin filtros.
- Razonamiento y generacion de codigo heredados de la base Qwen4, aunque no se documentan metricas especificas.
- Soporte de vision segun la referencia a `mlx-vlm` en la model card, si bien no se detalla la modalidad.
- Integracion con servidores OpenAI-compatibles (LM Studio, Open WebUI, SillyTavern, Claude Code, OpenCode).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no documentado explicitamente.

## Casos de uso

- Role-play local en Apple Silicon: el modelo puede mantener conversaciones de personaje multi-turno en Mac Studio o MacBook Pro con memoria unificada suficiente, gracias a su formato MLX de 42,92 GiB y su backend nativo para `mlx-lm`.
- Atencion al cliente con personajes: integrado en Open WebUI mediante servidor OpenAI-compatible, permite desplegar agentes conversacionales con personalidad definida sin depender de la nube.
- Creacion narrativa y escritura asistida: la abliteracion y el ajuste RP lo hacen adecuado para generar ficcion sin restricciones tematicas, con control de estilo mediante prompts de sistema.
- Investigacion sobre alineacion y abliteracion: sirve como caso de estudio para comparar el comportamiento de un modelo abliterado frente a su base original en tareas de rechazo y seguridad.
- Prototipado de agentes conversacionales en local: el servidor `mlx_lm.server` expone una API compatible con OpenAI que facilita la integracion en pipelines de agentes existentes.
- Evaluacion de cuantizacion MLX: el checkpoint permite medir la perdida de calidad de una cuantizacion 6-bit con router a 8 bits frente al modelo en precision completa, util para equipos que calibran recetas de cuantizacion.
- Despliegue en entornos sin GPU dedicada: al ejecutarse sobre Apple Silicon, cubre escenarios de desarrollo y demostracion donde no hay acceso a A100 o H100.

## Benchmarks y rendimiento

La model card declara los siguientes resultados del modelo base (no del checkpoint cuantizado), sin detallar las evaluaciones concretas:

| Metrica | Valor declarado |
|---|---|
| Media en cuatro evaluaciones (avg4) | 89,84% |
| CharCard | 98,12 |
| Tasa de rechazos | 0,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni mediciones de latencia o throughput para la version MLX 6-bit.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 43 GiB para cargar los pesos en 6 bits, mas overhead de contexto y cache KV; se recomienda 64 GiB o mas de memoria unificada.
- Hardware objetivo: Apple Silicon (Mac Studio, MacBook Pro con M-series Max/Ultra); no esta pensado para GPUs NVIDIA.
- Cabe en GPU consumer: no aplica en el sentido habitual; requiere un Mac con memoria unificada suficiente.
- Opciones de despliegue: LM Studio con backend MLX, `mlx-lm`, `mlx-vlm`, servidor `mlx_lm.server` con API OpenAI-compatible, Open WebUI, SillyTavern.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RP-Uncensored-MLX-6bit | 55,96B totales / 3B activos | no disponible | MLX safetensors 6-bit | no disponible | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-RP-Uncensored (base) | 35B-A3B nominal | no disponible | safetensors | no disponible | Hugging Face |
| Alternativas MLX de la familia Qwen | no disponible | no disponible | MLX | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria; la informacion publica del repositorio es minima y no incluye modelos comparables documentados.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de desplegar en produccion.
- Modelo abliterado: la eliminacion de rechazos implica que puede generar contenido ofensivo, ilegal o danino sin filtros; requiere moderacion externa en cualquier aplicacion publica.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad; el ajuste RP puede priorizar coherencia narrativa sobre precision.
- Idiomas y contexto no documentados: no hay garantias sobre cobertura multilingue ni longitud de ventana.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- Recetas de entrenamiento propietarias: los resultados declarados (avg4, CharCard, 0% rechazos) no son reproducibles ni auditables de forma directa.
- Dependencia de Apple Silicon: no es portable a GPUs NVIDIA sin reconvertir los pesos a otro formato.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- LM Studio: https://lmstudio.ai
