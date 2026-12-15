# divinetribe/gemma-4-31b-it-abliterated-4bit-mlx

## Resumen

`divinetribe/gemma-4-31b-it-abliterated-4bit-mlx` es una cuantizacion de 4 bits en formato MLX del modelo `null-space/gemma-4-31b-it-abliterated`, que a su vez deriva de Gemma 4 31B instruido (it) de Google. El autor, divinetribe (Matt Macosko), publica esta version para ejecucion local sobre Apple Silicon mediante la libreria `mlx-lm`, con un tamano en disco de aproximadamente 16-17 GB.

El modelo combina dos transformaciones: una "abliteracion" (proyeccion de la direccion de rechazo segun Arditi et al., 2024) que elimina los mecanismos de rechazo del modelo base, y una cuantizacion afin de 4 bits con tamano de grupo 64 para reducir la huella de memoria. El resultado es un modelo conversacional sin censura que cabe en un Mac de 32 GB de memoria unificada y que el autor reporta a unos 15 tokens por segundo en un M4 Max.

Su relevancia practica radica en que sirve como reemplazo directo del modelo por defecto del proyecto `claude-code-local`, un stack que ejecuta Claude Code completamente en local sobre Apple Silicon mediante un servidor compatible con la API de Anthropic. La model card menciona capacidad multimodal en las etiquetas, aunque el pipeline declarado es `text-generation` y los idiomas soportados se limitan a ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 31B), cuantizado a 4 bits con MLX |
| Parametros totales | 31B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (MLX) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | MLX safetensors |
| Tamano del repositorio | 17.3 GB |
| Modelo base | null-space/gemma-4-31b-it-abliterated (BF16, ~62 GB) |
| Biblioteca | mlx (mlx-lm 0.21+) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 31B en su variante instruida y multimodal, al que se le aplica una abliteracion: una proyeccion sobre la direccion de rechazo en el espacio de activaciones (metodo de Arditi et al., 2024) que suprime el comportamiento de negativa del modelo sin reentrenamiento completo. Sobre ese modelo abliterado se aplica una cuantizacion afin de 4 bits con tamano de grupo 64 mediante MLX, reduciendo el peso de ~62 GB en BF16 a unos 16-17 GB en disco.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO en el modelo base. Tampoco se detallan innovaciones tecnicas adicionales mas alla de la cuantizacion MLX y la abliteracion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y generacion de codigo (heredadas del modelo base Gemma 4 31B instruido).
- Capacidad multimodal mencionada en las etiquetas (`multimodal`), aunque el pipeline declarado es `text-generation` y no se documenta el soporte efectivo de vision.
- Ejecucion local en Apple Silicon sin conexion a la nube ni clave de API.
- Comportamiento sin rechazos (uncensored) gracias a la abliteracion.
- Integracion con el stack `claude-code-local` mediante un servidor MLX compatible con la API de Anthropic.
- Soporte de tool calling y agentes: no disponible explicitamente en la model card, aunque el proyecto asociado lo usa como modelo para tareas de agente.

## Casos de uso

- Asistente de programacion local en Mac: el modelo se integra en `claude-code-local` como backend de Claude Code, permitiendo autocompletado, refactorizacion y generacion de codigo sin salir del equipo ni enviar datos a la nube.
- Atencion al cliente y conversaciones multi-turno en entornos con requisitos de privacidad: al ejecutarse en local sobre un Mac de 32 GB o mas, evita el envio de datos sensibles a APIs externas.
- Flujos de trabajo en entornos aislados (air-gapped) para legal, sanidad o NDAs: el autor comercializa AirGap AI para estos escenarios, y el modelo puede desplegarse sin conexion.
- Generacion de texto creativo sin restricciones editoriales: la abliteracion elimina los rechazos del modelo base, util para escritura de ficcion o contenido que el modelo original declinaria.
- Prototipado de agentes locales: el modelo actua como cerebro de agentes que ejecutan tareas sobre el sistema de archivos, evaluado en el leaderboard Agent-12 del autor.
- Inferencia on-device en portatiles Apple: con ~15 tok/s en M4 Max, es viable para tareas interactivas de generacion de codigo y resumenes en un MacBook de gama alta.
- Experimentacion en investigacion sobre abliteracion y cuantizacion: sirve como punto de partida para estudiar el efecto de la supresion de la direccion de rechazo en modelos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card declara una entrada con la lista `results` vacia.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~16-17 GB en disco para los pesos en 4 bits; el autor indica que funciona comodamente en un Mac de 32 GB y "vuela" en 64 GB o mas.
- GPU recomendadas: Apple Silicon (M-series); el autor reporta ~15 tok/s en un M4 Max con `mlx-lm` 0.21+.
- Compatibilidad con GPU consumer: no aplica a GPUs NVIDIA/AMD, ya que el formato es MLX (exclusivo de Apple Silicon).
- Opciones de despliegue: `mlx-lm` (carga y generacion en Python) y el script `scripts/start-mlx-server.sh` del proyecto `claude-code-local`, que expone un servidor compatible con la API de Anthropic.
- Latencia y throughput: ~15 tokens por segundo medidos en M4 Max segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| divinetribe/gemma-4-31b-it-abliterated-4bit-mlx | 31B | no disponible | MLX safetensors (4-bit) | apache-2.0 | Hugging Face, ~5.6k descargas |
| null-space/gemma-4-31b-it-abliterated | 31B | no disponible | BF16 (~62 GB) | no disponible | Hugging Face (modelo base) |
| Gemma 4 31B instruct original | 31B | no disponible | safetensors | Gemma 4 License | Google / Hugging Face |

La diferencia principal frente al modelo base abliterado es el formato y la cuantizacion: el modelo de divinetribe reduce el peso de ~62 GB a ~16-17 GB y esta optimizado para MLX en Apple Silicon, mientras que el modelo original en BF16 no cabe en un Mac de 32 GB. Frente al Gemma 4 31B instruido original, la version abliterada elimina los rechazos y la cuantizada permite ejecucion local. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- La abliteracion suprime los mecanismos de rechazo del modelo: el autor advierte explicitamente "you are now the moderator", por lo que el contenido generado no pasa por filtros de seguridad y la responsabilidad recae en el operador.
- Riesgo de alucinacion: no se han publicado benchmarks que cuantifiquen la degradacion de calidad tras la abliteracion y la cuantizacion a 4 bits.
- Idioma: solo se declara soporte de ingles (`en`), lo que limita su uso en castellano u otros idiomas.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Cuantizacion: la precision de 4 bits puede degradar el rendimiento en tareas de razonamiento y codigo respecto al modelo en BF16.
- Restricciones de licencia: la model card declara `apache-2.0` pero enlaza a la licencia de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`), lo que introduce ambiguedad sobre los terminos aplicables al uso comercial; conviene revisar ambas antes de desplegar en produccion.
- Plataforma: el formato MLX solo es utilizable en Apple Silicon; no es portable a GPUs NVIDIA ni a servidores x86 sin conversion.
- Capacidad multimodal: las etiquetas mencionan multimodal, pero el pipeline es `text-generation` y no se documenta el soporte efectivo de imagenes o audio.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/gemma-4-31b-it-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/null-space/gemma-4-31b-it-abliterated
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio del proyecto: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Coleccion de modelos abliterados MLX: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- Portafolio del autor: https://nicedreamzwholesale.com/software/
- AirGap AI: https://nicedreamzwholesale.com/airgap/
