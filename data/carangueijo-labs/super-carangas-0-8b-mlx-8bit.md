# Carangueijo-Labs/Super-Carangas-0.8B-MLX-8bit

## Resumen

Super-Carangas-0.8B-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (MLX) del modelo base Carangueijo-Labs/Super-Carangas-0.8B, publicado por el mismo autor bajo licencia Apache-2.0. El modelo esta disenado para ejecutarse en chips de la serie M de Apple (M1, M2, M3 y M4) mediante la libreria mlx-lm, lo que permite inferencia local en equipos de escritorio y portatiles Mac sin GPU dedicada. La etiqueta de arquitectura qwen3_5 indica que el modelo base se apoya en una familia de transformers tipo Qwen, aunque la model card no detalla la arquitectura concreta.

El interes practico radica en que ofrece una variante ya cuantizada y lista para usar en el ecosistema MLX, con soporte declarado de portugues (pt-BR) e ingles. El repositorio ocupa aproximadamente 0.8 GB, coherente con un modelo de 0.8B de parametros en 8 bits. No obstante, la informacion publicada es muy escasa: no hay pipeline declarado, no se documentan datos de entrenamiento, benchmarks ni requisitos de memoria detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (familia Qwen; detalles no disponibles) |
| Parametros totales | 0.8B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (formato MLX) |
| Idiomas soportados | pt (pt-BR), en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna mas alla de la etiqueta qwen3_5 y del nombre del modelo, que indica 0.8B de parametros. Se trata de una cuantizacion a 8 bits del modelo base Carangueijo-Labs/Super-Carangas-0.8B, realizada con el formato MLX para Apple Silicon. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

Tampoco se detallan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, mezcla de expertos, etc.). Cualquier afirmacion sobre el proceso de entrenamiento del modelo base queda fuera de la informacion proporcionada.

## Capacidades

- Generacion de texto en portugues (pt-BR) e ingles, segun los idiomas declarados.
- Inferencia local en Apple Silicon mediante mlx-lm.
- Ejecucion en cuantizacion 8-bit, con menor huella de memoria que el modelo base.
- No se documentan capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo de pensamiento.
- No se indica soporte de function calling ni de razonamiento multi-paso.

## Casos de uso

- Asistentes de texto en portugues de Brasil en Mac: el modelo puede ejecutarse localmente con mlx-lm en un equipo Apple Silicon, lo que resulta adecuado para prototipos de chat en pt-BR sin depender de servicios en la nube.
- Desarrollo de aplicaciones de escritorio para macOS: al estar empaquetado en formato MLX y ocupar unos 0.8 GB, puede integrarse en aplicaciones nativas que requieran generacion de texto sin conexion.
- Experimentacion e investigacion en modelos pequenos: sirve como punto de partida para evaluar el comportamiento de un modelo de 0.8B cuantizado a 8 bits en hardware de consumo.
- Educacion y demos locales: su ligereza facilita demostraciones de inferencia en portatiles Mac para ensenar conceptos de LLM sin infraestructura de servidor.
- Filtrado o clasificacion ligera de texto en portugues: por su tamano reducido, puede emplearse en tareas de etiquetado o resumen breve en pipelines locales, siempre que se valide su calidad.
- Pruebas de cuantizacion MLX: util como referencia para comparar el impacto de la cuantizacion 8-bit frente al modelo base en tareas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa aproximadamente 0.8 GB, lo que da una referencia del tamano de pesos en 8 bits.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4), segun la model card.
- Compatibilidad con GPU de consumo: disenado para chips Apple; no se indica compatibilidad con GPU NVIDIA o AMD.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.chat` documentado en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma |
|---|---|---|---|---|
| Super-Carangas-0.8B-MLX-8bit | 0.8B | no disponible | Apache-2.0 | MLX 8-bit (Apple Silicon) |
| Super-Carangas-0.8B (base) | 0.8B | no disponible | Apache-2.0 | safetensors (no MLX) |
| Alternativas de ~0.8B en MLX | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables concretos en la informacion proporcionada; la unica comparacion documentada es con su propio modelo base.

## Limitaciones y advertencias

- La informacion publicada es minima: no hay datos de entrenamiento, benchmarks ni evaluacion de calidad, lo que impide validar su rendimiento en produccion.
- Riesgo de alucinacion: no se documenta ninguna mitigacion ni evaluacion al respecto.
- Limitaciones de idioma: solo se declaran portugues (pt-BR) e ingles; no hay soporte declarado de castellano.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no aporta garantias ni documentacion sobre el origen de los datos de entrenamiento.
- Dependencia de plataforma: el formato MLX esta orientado a Apple Silicon; no es directamente portable a otros entornos sin conversion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se declara pipeline ni tarea especifica, por lo que el uso previsto debe validarse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/Carangueijo-Labs/Super-Carangas-0.8B-MLX-8bit
- Modelo base: https://huggingface.co/Carangueijo-Labs/Super-Carangas-0.8B
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
