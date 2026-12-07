# Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-MLX-4bit

## Resumen

K2-Horizon-4x0.9B-MoE-Cyber-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo K2-Horizon-4x0.9B-MoE-Cyber, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) especializado en ciberseguridad y desarrollado por el usuario Lucasgitguy-co. El modelo parte de una base "heretic" (sin rechazos) y se ha afinado con LoRA sobre datasets de seguridad, con el objetivo de responder con precision sobre conceptos como Kerberoasting, vectores CVSS, pass-the-hash o deteccion de amenazas.

La relevancia de esta version concreta es su orientacion a Apple silicon: usa la libreria mlx-lm y una cuantizacion affine de 4 bits con group size 64, manteniendo el router de 4 vias en bf16. El modelo completo tiene 3.060.266.496 parametros totales con aproximadamente 1B de parametros activos por token, lo que lo situa en la gama de modelos pequenos que pueden ejecutarse localmente en un Mac moderno.

Esta version cuantizada pierde algo de rendimiento respecto al bf16 original (CyberMetric-500 baja de 0,732 a 0,684), por lo que el autor recomienda usar la version de 8 bits en MLX o cuantizaciones GGUF Q5_K_M o superiores cuando la precision sea critica. Es un modelo de nicho, en ingles, con licencia Apache-2.0, pensado para aprendizaje, defensa y pruebas autorizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), 4 expertos, router top-1 en bf16; implementacion custom `k2_horizon_mlx.py` |
| Parametros totales | 3.060.266.496 (~3,06 B) |
| Parametros activos | ~0,9 B por experto (aprox. 1 B activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 4-bit, group size 64 (router en bf16); existen variantes MLX 8-bit y GGUF BF16/Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx-lm >= 0.32.2 con `--trust-remote-code` |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 4 expertos y enrutamiento top-1. Los 4 expertos parten de copias casi identicas en el modelo base; el fine-tune aplica LoRA por experto, lo que permite que diverjan, pero el router no se reentrena. La arquitectura `k2_horizon` no existe de forma nativa en mlx-lm, por lo que el repositorio incluye el codigo `k2_horizon_mlx.py` referenciado desde `config.json` mediante `model_file`, y requiere `trust_remote_code` para cargarse. El port MLX se valido contra el codigo transformers original con una concordancia top-1 de 1.000 en fp32.

El entrenamiento parte de K2-Horizon-4x0.9B-MoE-heretic (base sin rechazos, afinada con Heretic) y aplica un fine-tune LoRA con datos de los datasets Voidreaper2026/cybersec-master-dataset y Vyber07/cyber-security. La model card indica que se eliminaron de los datos de entrenamiento las preguntas que coincidian con CyberMetric o ARC. La cuantizacion MLX es affine de 4 bits con group size 64, manteniendo el router en bf16 para preservar la calidad del enrutamiento.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dominio de ciberseguridad.
- Razonamiento tecnico sobre conceptos de seguridad: Kerberoasting, pass-the-hash, vectores CVSS, deteccion de amenazas.
- Respuesta a preguntas de opcion multiple (evaluado en CyberMetric-500 y ARC-Easy).
- Modo de razonamiento configurable mediante `reasoning_effort` (`none`, `low`, `medium`, `high`), aunque el fine-tune solo entreno el modo `none` (no-think por defecto).
- Base sin censura (heretic): no incorpora rechazos, orientada a aprendizaje, defensa y pruebas autorizadas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes multi-paso ni vision/audio.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Formacion en ciberseguridad: el modelo puede explicar mecanismos de ataque y defensa (por ejemplo, como funciona pass-the-hash y como detectarlo) en un entorno local sin enviar datos a la nube, gracias a su ejecucion en Apple silicon con MLX.
- Analisis de vectores CVSS: interpretar cadenas como `AV:N/AC:L` y traducirlas a impacto y explotabilidad, util en triaje de vulnerabilidades, aunque conviene verificar los valores exactos por el riesgo de error en modelos pequenos.
- Asistente de laboratorio de pentesting autorizado: responder dudas tecnicas sobre tecnicas ofensivas en entornos controlados, aprovechando la base sin rechazos para no bloquear consultas legitimas de seguridad.
- Redaccion de notas de threat intelligence: generar borradores de resumenes sobre tacticas y tecnicas, que un analista revisa y corrige antes de publicar.
- Chat local de apoyo al estudio: desplegar un chat de ciberseguridad en un Mac mediante `mlx_lm.chat`, sin dependencia de servicios externos, adecuado para entornos con requisitos de privacidad.
- Pruebas de deteccion y respuesta: generar hipotesis sobre indicadores de compromiso o consultas de deteccion que luego se validan contra el SIEM, usando el modelo como apoyo y no como fuente de verdad.
- Evaluacion de modelos: servir como referencia de modelo MoE pequeno cuantizado para comparar calidad frente a variantes 8-bit y GGUF en pipelines de investigacion.

## Benchmarks y rendimiento

| Modelo | CyberMetric-500 | ARC-Easy (500) | Held-out answer loss |
|---|---|---|---|
| K2-Horizon-4x0.9B-MoE-heretic (base) | 0,714 | 0,782 | 1,686 |
| K2-Horizon-4x0.9B-MoE-Cyber (bf16) | 0,732 | 0,770 | 1,020 |
| MLX 8-bit | 0,732 | no disponible | 1,021 |
| MLX 4-bit (este modelo) | 0,684 | no disponible | 1,162 |

La evaluacion de opcion multiple se puntua por la log-probabilidad de cada letra de opcion tras `Answer:` en el turno del asistente, en modo no-think y con el mismo prompt para todos los modelos. CyberMetric-500 corresponde a tihanyin/CyberMetric (Apache-2.0); ARC-Easy son las primeras 500 preguntas del split de test de allenai/ai2_arc. La held-out loss es la perdida media de los tokens de respuesta sobre 200 filas de validacion no entrenadas. Con 500 preguntas, el error estandar aproximado es de ±0,02. La model card advierte que la mejora en opcion multiple esta dentro de un error estandar, por lo que no demuestra una mejora clara de conocimiento en ciberseguridad; la caida de la version 4-bit es notable.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 1,7 GB, por lo que la inferencia en 4 bits requiere aproximadamente 2 GB de memoria unificada, mas overhead de contexto.
- Plataforma objetivo: Apple silicon (MLX). No esta pensado para GPU NVIDIA directamente; para esas plataformas existe la version GGUF.
- Cabe en cualquier Mac con Apple silicon con al menos 8 GB de memoria unificada; con 16 GB se dispone de margen comodo para contexto.
- Despliegue: mlx-lm >= 0.32.2 con `--trust-remote-code` (`mlx_lm.generate`, `mlx_lm.chat`). Aplicaciones que no pasan esa opcion (por ejemplo, el motor MLX de LM Studio) no cargaran este repo; para esas usar la version GGUF con llama.cpp, LM Studio u Ollama (build de llama.cpp 12110+).
- Existe una demo en navegador (K2-Horizon Cyber Chat) que se ejecuta localmente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CyberMetric-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K2-Horizon-4x0.9B-MoE-Cyber-MLX-4bit | ~3,06 B totales / ~1 B activos | no disponible | 0,684 | Apache-2.0 | MLX (Apple silicon) |
| K2-Horizon-4x0.9B-MoE-Cyber (bf16) | ~3,06 B totales / ~1 B activos | no disponible | 0,732 | Apache-2.0 | transformers |
| K2-Horizon-4x0.9B-MoE-Cyber-MLX-8bit | ~3,06 B totales / ~1 B activos | no disponible | 0,732 | Apache-2.0 | MLX (Apple silicon) |
| K2-Horizon-4x0.9B-MoE-heretic (base) | ~3,06 B totales / ~1 B activos | no disponible | 0,714 | Apache-2.0 | transformers |

No se dispone de datos de benchmarks de modelos de otros autores en la informacion proporcionada; la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Modelo pequeno: aproximadamente 1 B de parametros activos por token. Comete errores, especialmente en numeros de CVE exactos, fechas, versiones y flags de herramientas. Verificar antes de actuar sobre una respuesta.
- Errores confiados observados en pruebas: en una comprobacion de 10 respuestas, el modelo describio mal el mecanismo de Kerberoasting (lo presento como una peticion HTTP en lugar de un crack offline de un service ticket) y malinterpreto un vector CVSS. Las respuestas suenan fluidas aunque sean incorrectas.
- Modo no-think por defecto: `reasoning_effort` es `none`; los modos `high`, `medium` y `low` existen en el modelo base pero el fine-tune no los entreno.
- Expertos casi identicos: los 4 expertos empezaron como copias casi iguales; el LoRA por experto permite que diverjan, pero el router no se reentreno.
- Base sin censura: los rechazos se eliminaron con Heretic en el modelo base y el fine-tune no los reintrodujo. Uso previsto para aprendizaje, defensa y pruebas autorizadas; la responsabilidad del uso recae en el usuario.
- Solo ingles: los datos de entrenamiento son en ingles.
- La cuantizacion 4-bit degrada la calidad de forma medible (held-out loss 1,162 frente a 1,020 en bf16); preferir 8-bit en MLX o Q5_K_M y superiores en GGUF cuando la precision importe.
- Requiere `trust_remote_code` en mlx-lm por la arquitectura custom; esto implica ejecutar codigo del repositorio y debe evaluarse en entornos de produccion.
- Licencia Apache-2.0 permite uso comercial, pero las limitaciones de calidad y la ausencia de filtros de seguridad hacen recomendable supervision humana en cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-MLX-4bit
- Modelo base (bf16): https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber
- Version MLX 8-bit: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-MLX-8bit
- Version GGUF: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-Cyber-GGUF
- Modelo base heretic: https://huggingface.co/Lucasgitguy-co/K2-Horizon-4x0.9B-MoE-heretic
- Demo en navegador (Space): https://huggingface.co/spaces/Lucasgitguy-co/K2-Horizon-Cyber-Chat
- Dataset CyberMetric: https://huggingface.co/datasets/tihanyin/CyberMetric
- Dataset ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
