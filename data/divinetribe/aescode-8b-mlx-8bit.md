# divinetribe/AesCode-8B-MLX-8bit

## Resumen

AesCode-8B-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo AesCode-8B de Microsoft, un modelo vision-lenguaje de 8.8B parametros construido sobre Qwen3-VL-8B-Instruct. El modelo original esta disenado para generar artefactos visuales ricos en informacion (presentaciones, posters, dashboards, informes) como HTML/CSS estructurado, editable y verificable. La conversacion a MLX 8 bits realizada por el usuario divinetribe mantiene intacta la torre de vision, de modo que el modelo puede leer disenos o capturas de pantalla y devolver el HTML/CSS correspondiente en hardware Apple Silicon.

La relevancia de esta variante concreta es su tamano reducido (9.9 GB en repo, dos shards, 8.993 bits por peso, group size 64) frente a la version bf16 completa, lo que permite ejecutarlo en maquinas con 16 GB de memoria unificada. El modelo base fue entrenado con SFT de arranque en frio seguido de GDPO (reinforcement learning) sobre siete canales de recompensa, combinando supervisio grafo-estructurada con recompensas multimodales desacopladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (torre de vision `qwen3_vl` + decodificador `qwen3_vl_text`) |
| Parametros totales | 8.8B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (8.993 bits por peso, group size 64); bf16 y 4-bit disponibles en repos separados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, dos shards, ~9.2 GB); repositorio ~9.9 GB |
| Libreria | mlx-vlm |
| Pipeline | image-text-to-text |
| Modelo base | microsoft/AesCode-8B |
| Descargas | 660 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-VL: una torre de vision `qwen3_vl` alimenta al decodificador `qwen3_vl_text`, lo que da un total de 8.8B parametros. El checkpoint fuente es `microsoft/AesCode-8B`, derivado a su vez de `Qwen/Qwen3-VL-8B-Instruct`. El entrenamiento original de AesCode consistio en SFT de arranque en frio seguido de GDPO (Group Relative Preference Optimization) sobre siete canales de recompensa, con supervisio grafo-estructurada que separa requisitos semanticos de senales visuales mediante recompensas multimodales desacopladas.

Esta version concreta es una cuantizacion directa a 8 bits en formato MLX, trabajo que corresponde integramente al publicador `divinetribe`; no se ha reentrenado. Se mantiene la torre de vision sin cuantizar(segun indica la model card: "vision tower kept intact"), lo que permite que el modelo conserve su capacidad de lectura de imagenes.

## Capacidades

- Generacion de HTML/CSS estructurado, editable y verificable a partir de prompts de diseno.
- Generacion de artefactos visuales ricos: presentaciones (slides), posters, dashboards e informes.
- Generacion de codigo condicionada a imagen: leera una captura o diseno y devolvera el HTML/CSS correspondiente.
- Comprension de imagen: el modelo ha sido verificado en tareas de lectura de pose humana en frames de videojuegos (reconociendo transparencia, numero de figuras, posicion de articulaciones y extremidades extr）。
- Generacion de alt-text descriptivo a partir de imagenes.
- Modo solo texto (sin imagen) soportado llamando con `num_images=0` y sin argumento `image`.
- Razonamiento multimodal en contexto de diseno y control de calidad visual (QC).

## Casos de uso

- Conversion de capturas o mockups a HTML/CSS: el modelo acepta un archivo `design.png` y devuelve un archivo HTML single-file; util para convertir rapidamente disenos de disenador a implementacion en frontend.
- Generacion de dashboards de informes: a partir de un prompt con datos y estructura visual, produce el HTML/CSS completo del dashboard, incluyendo graficas o tablas.
- Creacion de presentaciones y posters: genera el HTML/CSS de slides y posters con estructura semantica, util en flujos donde el artefacto debe ser editable y versionable.
- Control de calidad visual automatizado: dado un frame o imagen, el modelo evalua propiedades visuales (pose, composicion, estilo) y emite un veredicto textual; util en pipelines de QA de imagenes o video.
- Generacion de alt-text para accesibilidad: el modelo describe imagenes de diseno en lenguaje natural, integrable en CMS para cumplir requisitos de accesibilidad.
- Prototipado rapido en Apple Silicon: la version 8-bit cabe en equipos de 16 GB de memoria unificada, lo que permite ejecutarlo localmente en Macs sin GPU dedicada para iterar rapidamente en tareas de diseno-code.
- Reconstruccion de interfaces legacy: dado una captura de pantalla de una UI existente, el modelo puede proponer una replica HTML/CSS editable.

## Benchmarks y rendimiento

Los datos publicados corresponden a la evaluacion del modelo AesCode-8B original en el paper, no a esta cuantizacion 8-bit especifica (que puede presentar ligeras variaciones):

| Benchmark | Resultado |
|---|---|
| AesCode Overall (300 prompts de infografia, media de 3 generaciones) | 82.94 |
| AesCode Rule (Text, Bound, Chart) | 90.07 |
| Mejora de Visual sobre Qwen3-VL-8B-Instruct reference-conditioned | +31.1 puntos |
| Referencia GPT-5.5 (reference-conditioned) | 81.28 |
| Referencia Claude Opus 4.8 (reference-conditioned) | 80.39 |

No se han publicado resultados de benchmarks para esta cuantizacion MLX 8-bit en concreto; la model card indica que se espera que las cifras exactas se muevan ligeramente.

## Requisitos de hardware

- VRAM/memoria unificada: ~9.2 GB en MLX 8-bit (dos shards), cabe en maquinas Apple Silicon con 16 GB de memoria unificada segun la model card.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 o superiores) con >= 16 GB de memoria unificada. No esta disenado para CUDA; requiere MLX.
- Opciones de despliegue: `mlx-vlm` (libreria oficial), con generacion directa mediante `mlx_vlm.load` y `mlx_vlm.generate`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/Despliegue | Notas |
|---|---|---|---|---|---|
| divinetribe/AesCode-8B-MLX-8bit | 8.8B | no disponible | apache-2.0 | MLX safetensors 8-bit | Cuantizacion 8-bit, vision intacta, Apple Silicon |
| divinetribe/AesCode-8B-MLX-bf16 | 8.8B | no disponible | apache-2.0 | MLX safetensors bf16 | Calidad completa, mayor tamano |
| divinetribe/AesCode-8B-MLX-4bit | 8.8B | no disponible | apache-2.0 | MLX safetensors 4-bit | Menor tamano, menor calidad |
| microsoft/AesCode-8B | 8.8B | no disponible | apache-2.0 | safetensors (checkpoint original) | Modelo fuente sobre Qwen3-VL-8B-Instruct |

No disponible comparativa directa con otros modelos de generacion de codigo condicionada a imagen de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Esta version 8-bit introduce una perdida de precision respecto al bf16; las metricas exactas del paper pueden diferir ligeramente. La model card indica que el build 8-bit fue verificado con la misma prueba de lectura de pose que el bf16 con resultado equivalente.
- Solo disponible para MLX (Apple Silicon); no es compatible con CUDA ni con pipelines de despliegue tipo vLLM, TGI o llama.cpp en su forma actual.
- Idioma y longitudes de contexto: no disponibles en la model card; podrian heredar las del modelo base Qwen3-VL-8B-Instruct, pero no se confirma en la informacion.
- Riesgo de alucinacion en generacion de codigo y descripciones visuales: como todo modelo de lenguaje visual, puede introducir elementos inexistentes en la referencia.
- Licencia Apache-2.0 permite uso comercial y modificacion; el unico trabajo aportado por este repo es la cuantizacion, la calidad del modelo original pertenece a Microsoft y Qwen.
- Respecto a sesgos: no se documentan analisis especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Version bf16: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Version 4-bit: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Modelo fuente: https://huggingface.co/microsoft/AesCode-8B
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper AesCode: https://arxiv.org/abs/2610.18860
- Project page: https://microsoft.github.io/AesCode/
- Codigo oficial: https://github.com/microsoft/AesCode
- Repositorio del publicador: https://github.com/nicedreamzapp/claude-code-local
- GitHub del publicador: https://github.com/nicedreamzapp
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
