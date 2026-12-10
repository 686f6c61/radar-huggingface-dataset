# IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF

## Resumen

Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF es una versión modificada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario IsValorum. Se trata de un artefacto en formato GGUF de precisión BF16 (111 GB) que aplica una ablación direccional sobre el modelo base para reducir el comportamiento de rechazo (refusal), manteniendo intactos los pesos de los expertos enrutados, los estados SSM DeltaNet y los routers. Es, por tanto, un modelo "abliterated" orientado a usos donde el modelo original rechazaría peticiones.

El modelo base Qwen4-35B-A3B es una arquitectura híbrida con mezcla de expertos (MoE) de 35B parámetros nominales, aunque el recuento real de parámetros en safetensors es de 55.518.065.792 (unos 55,5B), lo que sugiere que el nombre comercial "35B-A3B" hace referencia a parámetros activos o a una convención de nomenclatura del autor. El pipeline declarado es image-text-to-text, por lo que el modelo es multimodal (visión y texto).

La relevancia de esta ficha radica en que documenta una modificación quirúrgica concreta (motor Heretic, ablación en `attn.o_proj` / `linear_attn.out_proj`) con métricas declaradas de reducción de rechazo (~80%) y divergencia KL (0.1515), lo que permite evaluar el coste de fidelidad frente al modelo original antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE y componentes SSM (DeltaNet), hyperconnections (`hc_*`), embeddings `ple`/NGRAM; 40 bloques, 882 tensores; sin MTP |
| Parametros totales | 55.518.065.792 (dato real en safetensors); nombre comercial 35B-A3B |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (artefacto publicado); el autor distribuye tiers cuantizados MiniPlus V3, NanoPlus V3 y MicroPlus V3 en repos separados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (BF16, 111.092.612.416 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina atención clásica con atención lineal (`linear_attn.out_proj`), estados SSM DeltaNet, hyperconnections (`hc_*`) y una capa MoE con 256 expertos enrutados. El artefacto publicado contiene 40 bloques y 882 tensores en BF16, sin la cabeza MTP (multi-token prediction). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación de esta publicación es la ablación direccional aplicada en precisión BF16 nativa antes de la exportación a GGUF, mediante el motor Heretic (MPOA, modificador quirúrgico conservador del residual stream). El alcance es selectivo: se modifica `attn.o_proj` / `linear_attn.out_proj` con un pico de 2.07 (suelo 1.07), mientras que `mlp.down_proj` recibe una intervención mínima (0.01–0.06). Los 256 expertos enrutados, las hyperconnections, los embeddings `ple`/NGRAM, los estados SSM DeltaNet y los routers quedan sin tocar. Se aplica normalización de filas y ortogonalización completa (`full`, dirección ortogonalizada). Las métricas declaradas son ~80% de no-rechazo (20,0% de aciertos de palabra clave residual frente al 75,0% de línea base) y divergencia KL de 0.1515.

## Capacidades

- Generación de texto y conversación multi-turno (tag `conversational`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), es decir, entrada multimodal.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen4, sin métricas publicadas en esta ficha.
- Generación de código: presumible por el linaje Qwen, sin datos específicos en la información disponible.
- Tool calling / function calling: no confirmado explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información proporcionada.
- Multilingüismo: no disponible (los idiomas no están declarados).
- Modo de pensamiento (thinking): no confirmado; la model card no lo menciona.
- Comportamiento de rechazo reducido (~80% de no-rechazo) respecto al modelo base, con divergencia KL de 0.1515.

## Casos de uso

- Investigación sobre alineación y refusal: permite estudiar cómo varía el comportamiento del modelo al eliminar direcciones de rechazo, comparando el artefacto ablacionado con el modelo base y midiendo la divergencia KL (0.1515) en tareas controladas.
- Evaluación de fidelidad tras ablación: útil para medir la degradación en benchmarks de razonamiento y conocimiento respecto al Qwen4-35B-A3B original antes de adoptar una variante modificada.
- Despliegue local con llama.cpp: al ser GGUF BF16, se puede ejecutar con llama.cpp u otros runners compatibles con GGUF, aunque el tamaño (111 GB) exige hardware de gama alta.
- Generación de contenido creativo sin filtros: escenarios de escritura, guiones o narrativa donde el modelo base rechazaría peticiones por políticas de contenido; el artefacto reduce esos rechazos en ~80%.
- Prototipado multimodal: al declarar pipeline image-text-to-text, sirve para experimentar con entrada de imagen y texto en local, siempre que el runner GGUF soporte la torre de visión.
- Base para cuantización: el autor lo describe como artefacto de preparación para producir tiers cuantizados (MiniPlus, NanoPlus, MicroPlus), por lo que es el punto de partida para generar versiones más ligeras.
- Auditoría de seguridad de modelos: permite analizar qué salvaguardas del modelo base dependen de direcciones concretas del residual stream y cómo se comportan los expertos y routers tras la intervención.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas del proceso de ablación:

| Metrica | Valor |
|---|---|
| No-rechazo (compliance) | ~80% |
| Aciertos de palabra clave residual | 20,0% (frente a 75,0% de línea base) |
| Divergencia KL | 0.1515 |
| Pico de ablación en `attn.o_proj` / `linear_attn.out_proj` | 2.07 (suelo 1.07) |
| Ablación en `mlp.down_proj` | 0.01–0.06 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~111 GB solo para los pesos, más overhead de contexto y de la torre de visión; en la práctica requiere múltiples GPU o memoria unificada de gran capacidad.
- GPU recomendadas: configuraciones multi-GPU (varias A100 80 GB o H100 80 GB) para BF16; una sola GPU de 80 GB no es suficiente para el artefacto completo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 en BF16. Para consumer se deben usar los tiers cuantizados del autor (MicroPlus V3: 9,94 GiB sin NGRAM / 20,67 GiB en 2 shards; NanoPlus V3: 11,58 / 22,30 GiB; MiniPlus V3: 14,39 / 25,12 GiB).
- Opciones de despliegue: llama.cpp (formato nativo GGUF) y runners compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. No se confirma soporte de vLLM o TGI para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF (este) | 55,5B reales | no disponible | apache-2.0 | GGUF BF16 | Ablacionado, ~80% no-rechazo, KL 0.1515 |
| Qwen/Qwen4-35B-A3B (base) | 55,5B reales | no disponible | apache-2.0 | safetensors (BF16) | Modelo original sin ablación; referencia de fidelidad |
| Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF | no disponible | no disponible | apache-2.0 | GGUF cuantizado | Tier ligero (9,94 GiB sin NGRAM) para consumer |
| Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF | no disponible | no disponible | apache-2.0 | GGUF cuantizado | Tier mayor (14,39 GiB sin NGRAM) |

## Limitaciones y advertencias

- La ablación elimina direcciones de rechazo del modelo base; esto puede aumentar la probabilidad de generar contenido dañino, sesgado o no conforme a políticas de seguridad. No es apto para despliegues de producción con requisitos de moderación sin capas adicionales.
- La divergencia KL de 0.1515 indica una desviación no trivial respecto a la distribución del modelo original; puede haber degradación en tareas de razonamiento, conocimiento factual o seguimiento de instrucciones que no se ha medido con benchmarks públicos.
- Riesgo de alucinación: inherente al modelo base y potencialmente agravado por la modificación; no hay datos de evaluación en la información disponible.
- Idiomas soportados y longitud de contexto no declarados; no se puede garantizar cobertura multilingüe ni uso con contextos largos sin verificación empírica.
- El nombre "35B-A3B" no coincide con el recuento real de safetensors (55,5B); conviene validar el número de parámetros activos y el comportamiento MoE antes de dimensionar el hardware.
- El artefacto BF16 (111 GB) no cabe en GPU de consumo; para uso local hay que recurrir a los tiers cuantizados, con la pérdida de precisión asociada.
- Aunque la licencia es apache-2.0, el uso comercial debe verificar también los términos del modelo base Qwen4-35B-A3B y el cumplimiento normativo aplicable al contenido generado.
- La model card advierte que es un artefacto de preparación para cuantización y que los mapas de tensores solo se publican con los tiers cuantizados; no se adjunta mapa de tensores para este BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-Abliterated-BF16-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tier MiniPlus V3 base: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-GGUF
- Tier MiniPlus V3 abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MiniPlus-V3-Abliterated-GGUF
- Tier NanoPlus V3 base: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-GGUF
- Tier NanoPlus V3 abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-NanoPlus-V3-Abliterated-GGUF
- Tier MicroPlus V3 base: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-GGUF
- Tier MicroPlus V3 abliterated: https://huggingface.co/IsValorum/Qwen4-35B-A3B-VAL-APEX-MicroPlus-V3-Abliterated-GGUF
