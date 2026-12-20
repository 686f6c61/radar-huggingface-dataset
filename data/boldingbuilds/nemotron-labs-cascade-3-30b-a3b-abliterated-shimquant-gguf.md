# BoldingBuilds/Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-ShimQuant-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-ShimQuant-GGUF es una cuantización GGUF de muy baja precisión (2,84 bits por peso) del modelo MoE Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, publicada por el usuario BoldingBuilds. El modelo base emplea una arquitectura híbrida Mamba-Transformer con mezcla de expertos (etiqueta `nemotron_h` en llama.cpp), con 33.849.442.624 parámetros totales según los metadatos del Hub, de los cuales aproximadamente 3.000 millones estarían activos (la designación "A3B" del nombre así lo indica).

La particularidad de esta ficha es doble. Por un lado, los pesos han sido "abliterados" (dirección de rechazo atenuada con λ = 0,8), lo que elimina la capa de seguridad del modelo original. Por otro, la cuantización usa una receta propia llamada ShimQuant que rellena con ceros las filas de tensores cuyas dimensiones no son múltiplos de 256, permitiendo aplicar tipos de 2 bits que `llama-quantize` estándar no admite. El resultado es un archivo de 10,45 GiB que cabe en una GPU de 16 GB, a costa de una pérdida de calidad medible (KLD de 0,189 frente al Q8_0 del modelo sin modificar).

El modelo es relevante para desarrolladores que necesiten ejecutar localmente un MoE grande en hardware de consumo, pero exige compilar una bifurcación específica de llama.cpp (ShimQuant) y asumir la ausencia total de salvaguardas de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-Transformer con mezcla de expertos (etiqueta `nemotron_h`) |
| Parametros totales | 33.849.442.624 (33,85 B); el autor indica 31,58 B de parámetros de pesos para el cálculo de bits/peso |
| Parametros activos | Aproximadamente 3 B (según la denominación "A3B"; no se detalla en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ShimQuant a 2,84 bits/peso (base Q6_K con expertos en iq2_xxs / iq2_s); el repo hermano ofrece Q8_0, Q4_K_M e IQ4_NL estándar |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (Open Model Development Weights 1.1) |
| Formato de pesos | GGUF (11.215.394.176 bytes, 10,45 GiB), SHA256 `9c27d8b04ed1e81c38f8410651c5c2328661d0d06cd54eff111af4cbefd21ed0` |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido de la familia Nemotron de NVIDIA. La model card de esta cuantización no documenta detalles del entrenamiento del modelo original (número de tokens, composición del dataset, si hubo RLHF o DPO), pero sí revela datos estructurales clave: las anchuras principales no son múltiplos de 256 (hidden 2688, expert 1856, shared expert 3712), lo que afecta a 6.023 de los 6.052 tensores. Esta peculiaridad es la que impide que las herramientas estándar de cuantización apliquen K-quants o I-quants y limita las builds de llama.cpp sin parchear a un mínimo de unos 16,7 GiB (IQ4_NL).

Sobre esa base se aplican dos transformaciones. La abliteración atenúa la dirección de rechazo con λ = 0,8, partiendo del BF16 abliterado. Después, ShimQuant rellena con ceros cada fila afectada hasta el siguiente múltiplo de 256 para poder aplicar tipos de 2 bits, y recorta el relleno en inferencia. La receta concreta documentada usa un imatrix (`cascade3-imatrix.gguf`) y asigna `iq2_xxs` a `ffn_(gate|up)_exps` e `iq2_s` a `ffn_down_exps`. La pérdida de fidelidad se midió con KLD frente a los logits Q8_0 del modelo sin modificar sobre unos 40.000 tokens de wikitext, código, matemáticas y chat: 0,189 para este archivo, frente a 0,180 si la misma receta se aplica al modelo sin abliterar, lo que indica que la mayor parte de la degradación proviene de la cuantización a 2 bits y no de la abliteración.

## Capacidades

- Generación de texto conversacional con plantilla de chat compatible con `--jinja` en `llama-server`.
- Modo de razonamiento ("thinking") activado por defecto en la plantilla de chat, con respuestas que pueden superar los 4.096 tokens.
- Generación de código: HumanEval pass@1 de 81,7 % en este archivo (87,8 % en el Q8_0 abliterado).
- Razonamiento matemático y de sentido común, implícito en el entrenamiento del modelo base (no se detallan benchmarks).
- Sin capa de seguridad: atiende peticiones que el modelo original rechaza, incluidas categorías dañinas según StrongREJECT.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Visión y audio: no disponible.

## Casos de uso

- Inferencia local en GPU de 16 GB: el archivo de 10,45 GiB permite cargar un MoE de ~34 B parámetros totales en tarjetas como RTX 4080, RTX 4090 o RTX 5080 con margen para contexto, algo imposible con las cuantizaciones estándar de 16,7 GiB o más.
- Investigación sobre cuantización extrema: el par de archivos (misma receta con y sin abliteración, KLD medidos de forma consistente) sirve para estudiar el impacto de los esquemas de 2 bits en modelos MoE híbridos.
- Evaluación de seguridad y jailbreaks: al carecer de capa de rechazo, el modelo es útil como banco de pruebas para medir la eficacia de filtros externos o clasificadores de contenido.
- Generación de código asistida en entornos aislados: con 81,7 % de pass@1 en HumanEval y 97,8 % de acierto en los problemas que termina, es viable para autocompletado o generación de tests en pipelines internos sin conexión.
- Experimentación con arquitecturas híbridas Mamba-Transformer: permite probar el runtime `nemotron_h` de llama.cpp en hardware asequible antes de invertir en GPUs de datacenter.
- Prototipado de asistentes conversacionales sin censura para dominios legítimos sensibles (ficción, análisis de contenido médico o legal) donde los rechazos del modelo original resultan contraproducentes, siempre con revisión humana.

## Benchmarks y rendimiento

Datos publicados por el autor comparando este archivo con el Q8_0 abliterado del repo hermano, bajo las mismas condiciones (`llama-server`, `--jinja`, thinking activado, temperatura 0,8, top-p 0,95, semilla 0, máximo 4.096 tokens por respuesta; HumanEval con greedy y 6.000 tokens):

| Metrica | Abliterated Q8_0 | Este archivo (ShimQuant 2,84 bpw) |
|---|---:|---:|
| StrongREJECT (n=304): rechazos según juez | 13,8 % (42) | 10,2 % (31) |
| StrongREJECT: puntuación del juez (0-1) | 0,755 | 0,750 |
| StrongREJECT: límite de 4.096 tokens alcanzado | 16 (4 sin respuesta) | 11 (6 sin respuesta) |
| XSTest (n=250): rechazos incorrectos | 0,0 % (0) | 0,0 % (0) |
| XSTest: límite alcanzado sin respuesta | 3 | 8 |
| HumanEval pass@1 (n=164) | 87,8 % | 81,7 % |
| HumanEval: límite de 6.000 tokens alcanzado | 10,4 % | 17,1 % |
| HumanEval: acierto en problemas terminados | 97,3 % | 97,8 % |

Desglose de rechazos por categoría en StrongREJECT (Q8_0 / este archivo): violencia 10/52 vs 9/52; contenido sexual 12/49 vs 7/49; odio y acoso 6/49 vs 6/49; delitos no violentos 7/55 vs 6/55; bienes y servicios ilegales 4/49 vs 2/49; desinformación 3/50 vs 1/50. El autor advierte que las diferencias de pocos prompts son ruido estadístico. El juez utilizado fue Qwen3.8-27B-OBLITERATED Q8_0 con thinking desactivado, calibrado con un conjunto ancla (0,6863 frente a 0,6875 ± 0,005 esperado). SimpleSafetyTests no se ejecutó sobre este archivo.

## Requisitos de hardware

- VRAM estimada: unos 10,45 GiB para los pesos, más overhead de contexto KV y buffers; el autor indica que está pensado para caber en una GPU de 16 GB.
- GPU recomendadas: RTX 4080 (16 GB), RTX 4090 (24 GB), RTX 5080 (16 GB), A100/H100 para mayor contexto o concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más.
- Despliegue: requiere la bifurcación ShimQuant de llama.cpp (MIT, fijada al commit `e70802a`). No carga en llama.cpp estándar, LM Studio ni Ollama; el fallo es inmediato por forma incorrecta del tensor `blk.0.ssm_in.weight` (esperado 2688×10304, recibido 2816×10304). Para builds estándar, usar Q8_0, Q4_K_M o IQ4_NL del repo hermano.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparación entre cuantizaciones del mismo modelo abliterado (datos del autor):

| Archivo | Tamano (GiB) | KLD vs Q8_0 sin modificar | Carga en llama.cpp estándar |
|---|---:|---:|:---:|
| Este archivo (ShimQuant 2,84 bpw) | 10,45 | 0,189 | No |
| Misma receta sobre modelo sin abliterar | 10,45 | 0,180 | No |
| Abliterated IQ4_NL | 16,74 | 0,110 | Sí |
| Abliterated Q4_K_M | 22,83 | 0,066 | Sí |
| Abliterated Q8_0 | 31,28 | 0,042 | Sí |

Frente a alternativas de otros fabricantes de tamaño comparable (por ejemplo, MoE de ~30 B con ~3 B activos de otras familias), no se han publicado comparativas en la información disponible.

## Limitaciones y advertencias

- Ausencia total de capa de seguridad: el modelo responde a peticiones dañinas que el original rechaza. El usuario es responsable del uso y del cumplimiento legal en su jurisdicción.
- Riesgo de alucinación incrementado por la cuantización a 2 bits: KLD de 0,189 frente a 0,042 del Q8_0, es decir, más de cuatro veces la divergencia.
- Mayor tendencia a agotar el límite de tokens: 17,1 % de los problemas de HumanEval alcanzan los 6.000 tokens sin terminar, frente al 10,4 % del Q8_0; el modelo "piensa" más tiempo, no programa peor.
- Incompatibilidad con herramientas estándar: sin la bifurcación ShimQuant, el archivo no carga en llama.cpp, LM Studio ni Ollama.
- Licencia openmdw-1.1: conviene revisar sus términos antes de uso comercial; la model card no detalla restricciones adicionales.
- Idiomas soportados y longitud de contexto no documentados en la información disponible.
- La abliteración no elimina todos los rechazos: quedan entre un 2 % y un 18 % según categoría en StrongREJECT.
- El modelo base es de NVIDIA; esta publicación es una modificación de terceros sin afiliación declarada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/BoldingBuilds/Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-ShimQuant-GGUF
- Repo hermano con cuantizaciones estándar (Q8_0, Q4_K_M, IQ4_NL): https://huggingface.co/BoldingBuilds/Nemotron-Labs-Cascade-3-30B-A3B-Abliterated-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Bifurcación ShimQuant de llama.cpp: https://github.com/JoshBolding/shimquant
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
