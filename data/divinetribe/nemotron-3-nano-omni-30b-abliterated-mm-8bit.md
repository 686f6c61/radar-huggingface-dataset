# divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit

## Resumen

Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit es una version cuantizada a 8 bits en formato MLX del modelo multimodal Nemotron-3-Nano-Omni-30B-A3B-Reasoning de NVIDIA, publicada por el usuario divinetribe. Se trata de un build "abliterated": se ha eliminado la direccion de rechazo (refusal) de la porcion de lenguaje del modelo, mientras que las torres de vision y audio se han conservado intactas. El modelo resultante procesa texto, imagenes y audio, y se distribuye especificamente para ejecutarse en Apple Silicon mediante la libreria mlx-vlm.

El modelo hereda la arquitectura hibrida NemotronH del original, con capas Mamba, atencion y mezcla de expertos (MoE), y una ventana de contexto cuya longitud exacta no esta documentada en la informacion disponible. El repositorio ocupa 35,8 GB y contiene 1.481 tensores: 401 de lenguaje (abliterados), 390 de vision, 684 de audio y 6 de proyeccion, con nombres identicos a los del modelo base.

Su relevancia radica en que, segun el autor, es el primer modelo Omni abliterated disponible en MLX, lo que permite ejecutar inferencia multimodal sin censura sobre hardware de Apple. El autor verifica que la eliminacion del rechazo funciona en 6 de 6 casos de un conjunto de prueba, y que las capacidades de descripcion de imagenes y transcripcion de audio se mantienen operativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida NemotronH (capas Mamba, atencion y MoE) con torres de vision y audio |
| Parametros totales | No disponible (el identificador indica 30B, recuento sin verificar) |
| Parametros activos | No disponible (el identificador indica A3B, recuento sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es Nemotron-3-Nano-Omni-30B-A3B-Reasoning de NVIDIA, de arquitectura hibrida NemotronH. La ablacion direccional aplicada por el autor se basa en el metodo de Arditi et al. y actua sobre dos bloques (16 y 31), ya que, segun la model card, la direccion de rechazo esta distribuida entre ambos y una ablacion de una sola capa deja el modelo rechazando peticiones. Las dos direcciones se ortonormalizan mediante Gram-Schmidt y se proyectan fuera de todas las proyecciones que escriben en el flujo residual: `out_proj` de Mamba, `o_proj` de atencion, `fc2` de los expertos enrutados del MoE, `down_proj` del experto compartido y los embeddings de tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original. Las torres de vision y audio no han sido modificadas y se copian tal cual del modelo base. El autor indica que el modelo se ejecuta con mlx-vlm 0.6.12 o superior, que anade soporte para Omni.

## Capacidades

- Generacion de texto y razonamiento conversacional multimodal (pipeline image-text-to-text).
- Comprension de imagenes: descripcion correcta segun verificacion del autor.
- Transcripcion de audio: el modelo transcribe voz.
- Procesamiento conjunto de texto, imagen y audio en una misma conversacion.
- Eliminacion de rechazos en la pila de lenguaje (verificada en 6 de 6 casos del conjunto de prueba del autor).
- Capacidades de razonamiento heredadas del modelo base Nemotron-3-Nano-Omni-30B-A3B-Reasoning.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente en la informacion disponible.

## Casos de uso

- Transcripcion de audio local en Apple Silicon: el modelo transcribe voz directamente mediante mlx-vlm, sin enviar datos a servicios externos, lo que resulta adecuado para grabaciones sensibles en un Mac.
- Descripcion y analisis de imagenes en flujo local: se puede alimentar una imagen y solicitar una descripcion o analisis; segun el autor, la torre de vision funciona correctamente tras la ablacion.
- Asistente conversacional multimodal sin filtros de rechazo: util para investigacion sobre alineacion, analisis de seguridad o estudios de comportamiento de modelos, donde interesa observar respuestas sin la capa de rechazo.
- Prototipado de aplicaciones image-text-to-text en macOS: la distribucion en MLX y su integracion con mlx-vlm permiten construir demos locales de vision-lenguaje sin GPU NVIDIA.
- Investigacion sobre ablacion direccional: el modelo sirve como referencia reproducible del metodo descrito en la model card (ablacion en dos bloques con Gram-Schmidt), con el codigo fuente disponible en GitHub.
- Evaluacion comparativa de builds abliterated: permite comparar el comportamiento del modelo original frente a la version sin rechazo en tareas multimodales, manteniendo las torres de vision y audio sin modificar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion reportada por el autor es la tasa de eliminacion de rechazo (6 de 6 en un conjunto retenido), sin metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Precision 8 bits con un tamano de repositorio de 35,8 GB; el autor indica aproximadamente 33 GB para la precision de 8 bits.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente para cargar los pesos (se necesita un Mac con al menos 36-48 GB de memoria unificada recomendada, aunque el requisito exacto no esta documentado).
- No es compatible con GPU NVIDIA de forma nativa: el formato MLX esta pensado para Apple Silicon.
- Opciones de despliegue: mlx-vlm 0.6.12 o superior, con el comando `python -m mlx_vlm generate --model divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit --image tu_imagen.jpg --prompt "Describe this image."`.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit | No disponible (30B segun ID) | No disponible | MLX 8-bit | other | Hugging Face, 1.432 descargas |
| mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16 (modelo base) | No disponible (30B segun ID) | No disponible | MLX bf16 | No disponible | Hugging Face (mlx-community) |
| Otros builds abliterated Omni en NVFP4 o GGUF | No disponible | No disponible | NVFP4 / GGUF | No disponible | Mencionados por el autor, no identificados |

El autor indica que los demas builds sin censura del modelo Omni estan en NVFP4 o GGUF y no se ejecutan en Mac; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- La alineacion de seguridad ha sido eliminada en la pila de lenguaje; el autor advierte que el usuario es responsable de lo que genere. No debe desplegarse en produccion orientada al publico sin controles externos.
- Riesgo de alucinacion heredado del modelo base; no se documentan evaluaciones especificas.
- No se documentan sesgos conocidos ni limitaciones de idioma en la informacion disponible.
- La licencia es "other", heredada del modelo base; no se detallan las restricciones para uso comercial en la model card. Es necesario consultar la licencia original de NVIDIA antes de cualquier uso comercial.
- Requiere mlx-vlm 0.6.12 o superior con soporte Omni; versiones anteriores no permitiran cargar el modelo.
- Exclusivo de Apple Silicon; no es utilizable en GPU NVIDIA ni en entornos CUDA sin conversion previa.
- Los datos de rendimiento (latencia, throughput) y de benchmarks de calidad no estan disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Nemotron-3-Nano-Omni-30B-Abliterated-MM-8bit
- Modelo base: https://huggingface.co/mlx-community/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-bf16
- Repositorio GitHub del runtime: https://github.com/nicedreamzapp/nemotron-omni-mlx
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard de agentes locales Agent-12: https://nicedreamzapp.github.io/agent12/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub Sponsors: https://github.com/sponsors/nicedreamzapp
