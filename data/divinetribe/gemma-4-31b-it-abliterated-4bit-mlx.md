# divinetribe/gemma-4-31b-it-abliterated-4bit-mlx

## Resumen

`divinetribe/gemma-4-31b-it-abliterated-4bit-mlx` es una cuantizacion de 4 bits en formato MLX del modelo `null-space/gemma-4-31b-it-abliterated`, que a su vez es una version "abliterated" (con la direccion de rechazo proyectada fuera de los pesos) de Gemma 4 31B en su variante instruct. Lo publica el desarrollador independiente divinetribe (Matt Macosko) para ejecutar inferencia local en Apple Silicon sin depender de la nube.

El modelo resuelve un problema muy concreto: el stack `claude-code-local` apuntaba a un repositorio `mlx-community/...` que no existia, y este repositorio actua como sustituto funcional. Con un peso en disco de aproximadamente 17,3 GB (unos 16 GB segun la model card), esta pensado para correr comodamente en un Mac de 32 GB de memoria unificada y con mayor holgura en equipos de 64 GB o mas.

Es relevante ahora porque combina tres tendencias: modelos abiertos de 31B con capacidad multimodal declarada en las etiquetas, cuantizacion de 4 bits especifica para el framework MLX de Apple, y eliminacion del comportamiento de rechazo mediante tecnicas de abliteracion, un enfoque que interesa a desarrolladores que quieren agentes locales sin fricciones de moderacion. La licencia declarada en el repositorio es Apache 2.0, aunque la model card enlaza tambien a la licencia de Gemma 4 de Google, lo que supone una contradiccion que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4; detalles especificos no disponibles) |
| Parametros totales | No disponible con verificacion (el ID del repositorio indica 31B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afina con group size 64 (MLX) |
| Idiomas soportados | Ingles (`en`); no se declaran otros |
| Licencia | Apache 2.0 (el campo `license` del repo); la model card enlaza ademas a la licencia de Gemma 4 |
| Formato de pesos | Safetensors MLX (`mlx`, libreria `mlx-lm`) |
| Tamano del repositorio | 17,3 GB |
| Modelo base | `null-space/gemma-4-31b-it-abliterated` (BF16, aproximadamente 62 GB) |
| Modelo origen | Gemma 4 31B Instruct (variante "it") |
| Pipeline | `text-generation` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: se sabe que es Gemma 4 en su variante instruct de 31B y que las etiquetas del repositorio indican caracter multimodal, pero no se publican datos sobre atencion, capas, ventana de contexto ni composicion del entrenamiento. Tampoco hay informacion sobre el volumen de tokens de entrenamiento ni sobre el uso de RLHF o DPO en el modelo base.

Lo que si esta documentado es el postprocesado aplicado en dos fases. Primero, `null-space/gemma-4-31b-it-abliterated` elimina la direccion de rechazo de los pesos mediante proyeccion de la direccion de rechazo, siguiendo el metodo de Arditi et al. (2024). Segundo, divinetribe aplica una cuantizacion de 4 bits afina con group size 64 en formato MLX sobre ese modelo en BF16, reduciendo el peso de aproximadamente 62 GB a unos 17,3 GB en disco para hacer viable la inferencia en Apple Silicon.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y generacion de codigo (heredados del modelo instruct base; no hay evaluaciones publicadas en este repositorio).
- Capacidad multimodal declarada en las etiquetas del repositorio (`multimodal`), aunque el pipeline publico es `text-generation` y no se detallan las modalidades concretas.
- Comportamiento sin rechazos (uncensored) por la abliteracion aplicada: el modelo no declina peticiones que el modelo instruct original rechazaria.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.
- No se documenta soporte explicito de tool calling, function calling, modo thinking ni capacidades de agente en la model card.

## Casos de uso

- Agente de codigo local en Mac: integrado en el stack `claude-code-local`, el modelo sirve como backend de un servidor compatible con la API de Anthropic para ejecutar tareas de programacion sin salida a la nube. Su tamano de 31B y la cuantizacion de 4 bits permiten mantenerlo cargado en una Mac de 64 GB.
- Desarrollo con requisitos de confidencialidad: al ser totalmente local y no requerir clave de API, encaja en flujos con codigo propietario o datos sujetos a NDA, un escenario que el propio autor menciona en su seccion de AirGap AI.
- Asistencia conversacional sin moderacion: usos creativos, generacion de ficcion o analisis de contenido sensible donde los filtros del modelo instruct base interfieren, con la cautela de que la responsabilidad de moderacion recae en el operador.
- Prototipado rapido en portatiles Apple: permite probar modelos de 31B en un MacBook de 32 GB sin infraestructura de GPU, gracias a los aproximadamente 17,3 GB de peso en disco.
- Evaluacion de tecnicas de abliteracion: util para investigadores que comparan el comportamiento del modelo abliterated frente al instruct original en tareas de seguridad y alineacion.
- Sustitucion directa de checkpoints MLX inexistentes: por diseno reemplaza al repositorio `mlx-community/...` al que apuntaba el launcher de `claude-code-local`, con la misma API de `mlx-lm`.

## Benchmarks y rendimiento

El `model-index` del repositorio declara una entrada con la lista de resultados vacia (`results: []`). No se han publicado resultados de benchmarks en la informacion disponible.

Como dato de rendimiento operativo, la model card indica aproximadamente 15 tok/s en un M4 Max medidos con `mlx-lm` 0.21 o superior.

## Requisitos de hardware

- Memoria unificada: el autor indica que funciona comodamente en un Mac de 32 GB y con mayor holgura en equipos de 64 GB o mas.
- Peso en disco: aproximadamente 17,3 GB (la model card menciona unos 16 GB de huella).
- GPU: orientado a Apple Silicon (M-series con 32 GB o mas de memoria unificada); no se documenta soporte para GPUs NVIDIA, A100, H100 ni RTX 4090.
- Formato incompatible con GPUs CUDA sin conversion previa: los pesos son MLX safetensors, no GGUF.
- Despliegue: `mlx-lm` (carga y generacion); el repositorio incluye una invocacion de ejemplo mediante `scripts/start-mlx-server.sh` en `claude-code-local`.
- Throughput estimado: aproximadamente 15 tok/s en M4 Max.
- Opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este repositorio en la informacion disponible.

## Comparativa con modelos similares

No hay datos de benchmarks publicados para establecer comparativas de rendimiento. La comparativa se limita a caracteristicas declaradas:

| Modelo | Parametros | Cuantizacion / formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `divinetribe/gemma-4-31b-it-abliterated-4bit-mlx` | 31B (indicado en el ID, no verificado) | 4-bit MLX safetensors, group size 64, ~17,3 GB | No disponible | Apache 2.0 (repo) / licencia Gemma 4 enlazada | Hugging Face, 5.612 descargas, 2 likes |
| `null-space/gemma-4-31b-it-abliterated` | 31B (indicado en el ID, no verificado) | BF16, ~62 GB | No disponible | No disponible | Hugging Face |
| Gemma 4 31B Instruct (origen) | 31B (indicado en el ID, no verificado) | BF16 y cuantizaciones de la comunidad | No disponible | Licencia de Gemma 4 | Hugging Face / Google |

## Limitaciones y advertencias

- Sesgos: el modelo hereda los sesgos del Gemma 4 base y no se han publicado analisis de sesgo tras la abliteracion.
- Alucinacion: no hay evaluaciones publicadas de fidelidad o tasa de alucinacion para este checkpoint.
- Abliteracion: eliminar la direccion de rechazo reduce la seguridad del modelo; el autor advierte explicitamente de que "la moderacion recae en el operador". Puede generar contenido danino o inapropiado en produccion.
- Licencia ambigua: el campo `license` declara Apache 2.0, pero la model card enlaza a la licencia de Gemma 4 de Google (`ai.google.dev/gemma/docs/gemma_4_license`). Antes de un uso comercial conviene verificar que licencia prevalece, ya que las licencias de la familia Gemma imponen condiciones especificas de uso.
- Idioma: solo se declara ingles (`en`); el rendimiento en castellano no esta documentado.
- Contexto: la longitud de contexto no se especifica; no debe asumirse sin verificar con el modelo base.
- Formato: los pesos MLX solo se ejecutan en Apple Silicon; no hay conversion GGUF documentada para GPUs CUDA.
- Capacidad multimodal: aparece en las etiquetas, pero el pipeline declarado es `text-generation` y no se describe el uso de entradas de imagen.
- Parametros no verificados: el autor indica que el recuento de parametros no esta verificado; el tamano de 31B procede del nombre del modelo.
- Uso en produccion: la model card advierte de que no hay benchmarks del autor y el modelo se ofrece como sustituto de emergencia, sin garantias de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/gemma-4-31b-it-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/null-space/gemma-4-31b-it-abliterated
- Coleccion "Abliterated MLX for Apple Silicon": https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Repositorio `claude-code-local`: https://github.com/nicedreamzapp/claude-code-local
- GitHub del autor: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Portfolio del autor: https://nicedreamzwholesale.com/software/
- Modelos del autor: https://nicedreamzwholesale.com/software/huggingface/
- AirGap AI: https://nicedreamzwholesale.com/airgap/
- GitHub Sponsors: https://github.com/sponsors/nicedreamzapp
