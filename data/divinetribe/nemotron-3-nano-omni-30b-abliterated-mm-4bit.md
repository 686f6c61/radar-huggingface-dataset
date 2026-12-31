# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit

## Resumen

Nemotron-3-Nano-Omni-30B Abliterated (4-bit, MLX) es una variante sin alineamiento de seguridad del modelo trimodal Nemotron-3-Nano-Omni-30B de NVIDIA, convertida a formato MLX y cuantizada a 4 bits para su ejecucion en Apple Silicon. Lo publica el usuario divinetribe y desciende del checkpoint `mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16`. El modelo procesa texto, imagen y audio, con torres de vision y sonido copiadas sin modificar respecto al modelo base.

La modificacion principal es una ablacion direccional (metodo de Arditi et al.) que elimina la direccion de rechazo del stack de lenguaje, distribuida en dos bloques (16 y 31). Segun el autor, esta es la primera variante abliterated de un modelo Omni en MLX; las demas builds sin censura existentes estan en NVFP4 o GGUF y no se ejecutan en Mac.

Es relevante para desarrolladores que necesitan un modelo multimodal local en Apple Silicon con tool calling, razonamiento y transcripcion de audio, y que requieren un comportamiento sin rechazos del sistema. El repo ocupa 19,7 GB y contiene 1.481 tensores (401 de lenguaje, 390 de vision, 684 de sonido y 6 de proyeccion). El sufijo A3B del checkpoint base indica una arquitectura MoE con 3B de parametros activos, aunque el conteo de parametros totales no esta verificado en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronH_Nano_Omni_Reasoning_V3 (hibrida Mamba + atencion + MoE, segun los modulos citados en la model card) |
| Parametros totales | No disponible (el identificador del base sugiere ~30B, sin verificar) |
| Parametros activos | No disponible (el sufijo A3B del base sugiere ~3B, sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX), segun el autor ~18 GB de pesos |
| Idiomas soportados | No disponible (el modelo no declara lista de idiomas) |
| Licencia | other (heredada del base; condiciones no detalladas en la informacion disponible) |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un Nemotron-3-Nano-Omni-30B de NVIDIA con arquitectura hibrida NemotronH: capas Mamba con proyeccion de salida (`out_proj`), capas de atencion con `o_proj` y capas MoE con expertos enrutados (`fc2`) y expertos compartidos (`down_proj`). Segun la model card, la ablacion se aplico ortogonalizando por Gram-Schmidt dos direcciones de rechazo (bloques 16 y 31) sobre todas las proyecciones que escriben en el flujo residual, incluidas las embeddings de tokens.

No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO del modelo original. La unica innovacion tecnica documentada en esta build es el procedimiento de ablacion en dos capas: el autor indica que una ablacion de una sola capa deja el modelo rechazando todavia.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (el checkpoint base lleva el sufijo Reasoning; la model card menciona etiquetas think, aqui denominadas etiquetas think).
- Comprension de imagenes: el autor verifica que describe imagenes correctamente.
- Procesamiento de audio: transcripcion de voz.
- Entrada multimodal imagen-texto (`image-text-to-text`) y conversacional.
- Comportamiento sin rechazo: el autor reporta 5/6 en un conjunto danino reservado.
- Soporte de tool calling o agentes: no documentado en la informacion disponible; el modelo aparece listado en el leaderboard de agentes locales Agent-12 del autor, sin datos de resultados.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo combina texto, imagen y audio en un unico checkpoint, lo que permite gestionar conversaciones multimodales con un solo proceso MLX.
- Transcripcion y analisis de reuniones: la torre de sonido transcribe voz y el stack de lenguaje resume o responde preguntas sobre lo transcrito, segun la capacidad de transcripcion reportada.
- Descripcion de imagenes y accesibilidad: el modelo describe fotos en una pasada local, usandose en herramientas de lectura de pantalla o catalogacion de imagenes sin salida a la nube.
- Generacion de codigo sin restricciones en entornos de desarrollo internos: al haberse eliminado la direccion de rechazo, puede escribir codigo que otros modelos alineados rechazan (exploits en entornos controlados, scripts ofensivos con autorizacion), aunque la calidad de codigo del base no esta documentada en la ficha.
- Investigacion sobre seguridad de LLM: el checkpoint sirve para estudiar el efecto de ablaciones en dos capas (16 y 31) frente a ablaciones en una sola capa, siguiendo el metodo de Arditi et al.
- Integracion con Claude Code Local: el autor incluye el modelo como candidato en su proyecto de ejecucion local de agentes en Apple Silicon, lo que permite usarlo con un servidor MLX compatible con la API de Anthropic.
- Analisis de audio y voz en pipelines de evaluacion: la transcripcion local permite procesar grabaciones sin enviar audio a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la verificacion de rechazo del autor: 5/6 en un conjunto danino reservado.

## Requisitos de hardware

- VRAM o memoria unificada: aproximadamente 18 GB para los pesos en 4 bits; el repo completo ocupa 19,7 GB. El pico de memoria debe sumar kv-cache y overhead de mlx-vlm.
- Plataforma: Apple Silicon (MLX); no es ejecutable en CUDA sin reconvertir los pesos.
- GPU consumer: conjunto de pesos de ~18 GB ajusta en Mac con 24 GB o mas de memoria unificada (M2/M3/M4 Pro y Max) sin margen amplio; con 32 GB o mas queda espacio para contexto y vision.
- Despliegue: `mlx-vlm` 0.6.12 o superior, con soporte Omni, mediante `python -m mlx_vlm generate`. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI; el formato MLX queda fuera de esos runners salvo conversion.
- Latencia y throughput: no disponibles. La arquitectura MoE del checkpoint base (sufijo A3B) sugiere activacion de un subconjunto de parametros, pero no hay numeros publicados.
- Entorno de referencia: la model card apunta al repositorio `nicedreamzapp/nemotron-omni-mlx` como referencia de ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Formato | Licencia | Uso en Mac |
|---|---|---|---|---|---|---|
| divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit | No verificado | No disponible | Texto, vision, audio | MLX 4-bit | other | Si (mlx-vlm) |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 | No verificado | No disponible | Texto, vision, audio | MLX bf16 | other | Si (modelo base, alineado) |
| Otras builds abliterated Omni (NVFP4/GGUF citadas por el autor) | No disponible | No disponible | Texto, vision, audio | NVFP4, GGUF | No disponible | No |

No hay datos de benchmarks del modelo abliterated frente a su base ni frente a los otros formatos, por lo que no puede afirmarse equivalencia de rendimiento.

## Limitaciones y advertencias

- Alineamiento de seguridad eliminado: la direccion de rechazo fue removida de forma deliberada. El modelo puede producir contenido danino; la responsabilidad de uso recae en el operador.
- Licencia "other" heredada del modelo base: deben comprobarse las condiciones de NVIDIA para uso comercial y redistribucion, no detalladas en la informacion disponible.
- La cuantizacion a 4 bits y la ablacion pueden degradar calidad respecto al bf16 original; no hay evaluaciones publicadas que cuantifiquen la perdida.
- Sesgos: no documentados en la informacion disponible; los sesgos del base Nemotron-3-Nano-Omni no estan recogidos.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idiomas soportados: no declarados; no debe asumirse cobertura multilingue.
- Longitud de contexto desconocida: no es posible dimensionar el uso con documentos largos o historiales extensos.
- Requiere `mlx-vlm` >= 0.6.12: versiones anteriores no cargan la arquitectura Omni.
- Solo Apple Silicon: no es una build portable a CUDA sin reconversion.
- Metricas de rechazo: el 5/6 reportado corresponde a una prueba del propio autor; no hay auditoria externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-4bit
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio de ejecucion: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Perfil de GitHub: https://github.com/nicedreamzapp
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard de agentes locales: https://nicedreamzapp.github.io/agent12/
- Software del autor: https://nicedreamzwholesale.com/software/
- Patrocinio: https://github.com/sponsors/nicedreamzapp
