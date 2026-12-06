# karwin7664/VX-P6-Uncensored-FITQ-3.7bpw

## Resumen

VX-P6-Uncensored-FITQ-3.7bpw es una cuantización GGUF de tipo FITQ-128 (Hadamard-trellis) del modelo Qwen3.8-Flash-Next-Uncensored, una variante sin censura del Qwen3.8-Flash-Next de Qwen. La publica el usuario karwin7664 bajo licencia Apache-2.0 y está diseñada específicamente para el motor de inferencia VoltaXceed, desarrollado por el mismo autor, que decodifica de forma nativa los tipos de tensor FITQ_T2 a FITQ_T5. El objetivo es ofrecer un modelo de arquitectura MoE de gran tamaño (176.943.899.520 parámetros totales) que quepa en configuraciones de 64-80 GB de VRAM, como cuatro V100 de 16 GB o dos V100 de 32 GB.

La cuantización es "calibration-free" (sin imatrix), con un núcleo GPU de 60,08 GB a 3,82 bpw y un componente PLE de 28,80 GB en IQ4_NL residente en RAM. Incluye un drafter universal `mtp.vxd` de 1,89 GB para decodificación especulativa nativa, que según el autor alcanza 116,92 tok/s en modo estricto y 127,02 tok/s en modo relax sobre 4× V100-16GB NVLink. Es relevante porque demuestra una vía de cuantización de precisión mixta orientada a hardware Volta, con métricas de calidad (KL frente a Q8_0) publicadas y una escalera de siete niveles que permite elegir el compromiso entre tamaño y fidelidad.

El modelo base es un MoE de la familia Qwen con soporte para inglés, coreano y chino, y la variante "Uncensored" elimina los filtros de rechazo del modelo original. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las únicas métricas son las de fidelidad de cuantización y velocidad de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4exp`), cuantización FITQ-128 Hadamard-trellis |
| Parámetros totales | 176.943.899.520 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona KV f16 a 128K en el tier 3.4bpw, sin confirmar para este tier) |
| Tipos de cuantización | FITQ_T3P5 (gate/up/down), Q8_0 sin pérdida en proyecciones densas, BF16 en router, IQ4_NL en PLE |
| Idiomas soportados | en, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (5 shards, tipos FITQ nativos 58-63) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen, etiquetado internamente como `qwen4exp`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La variante "Uncensored" procede de orcarouter/Qwen3.8-Flash-Next-Uncensored, que a su vez deriva de Qwen/Qwen3.8-Flash-Next.

La innovación principal de esta ficha es la cuantización: FITQ-128 con transformada de Hadamard y trellis, aplicada sin imatrix (calibración cero) a los tensores gate, up y down, manteniendo las proyecciones densas en Q8_0 sin pérdida y el router en BF16 con SQNR de 19,18 dB. Incluye soporte de decodificación especulativa mediante un drafter MTP universal (`mtp.vxd`) y es compatible con drafters auxiliares de tipo 4+1. Los tipos de tensor FITQ_T2 a FITQ_T5 (58-63) solo los decodifica VoltaXceed; llama.cpp estándar no los soporta.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, coreano y chino.
- Razonamiento y generación de código heredados del modelo base Qwen (sin benchmarks publicados que lo confirmen en esta cuantización).
- Decodificación especulativa nativa mediante MTP, con modos estricto (`--no-relax`) y relax (`--relax 0.30`).
- Compatibilidad con drafters auxiliares 4+1 (`vx-p6-ko-dmtp`, `vx-p6-ko-dflash2-gen3`).
- Servidor HTTP compatible con OpenAI y Ollama a través de VoltaXceed (`vx serve`).
- Modo sin censura: elimina los rechazos del modelo original, lo que permite respuestas a peticiones que el base rechazaría.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Despliegue en clústeres legacy de V100: el modelo está optimizado para 4× V100-16GB o 2× V100-32GB, lo que permite reutilizar hardware Volta que no soporta los formatos de cuantización modernos en otros motores, con 116,92 tok/s en modo estricto.
- Investigación sobre cuantización de precisión mixta: la escalera de siete niveles con métricas KL frente a Q8_0 permite estudiar el compromiso entre bpw y fidelidad en modelos MoE de gran tamaño sin necesidad de imatrix.
- Evaluación de decodificación especulativa: el drafter `mtp.vxd` incluido y los drafters auxiliares permiten medir el impacto de MTP en throughput (de 71,24 tok/s sin MTP a 158,37 tok/s con R=8) sobre hardware concreto.
- Generación de texto sin filtros para investigación en seguridad y alineamiento: la variante Uncensored sirve para estudiar comportamientos del modelo base sin la capa de rechazo, en entornos controlados.
- Servicio de chat multilingüe en inglés, coreano y chino: mediante `vx serve` con API compatible con OpenAI, se puede integrar en aplicaciones existentes sin cambiar el cliente.
- Reproducción de resultados: los checksums SHA256 y las instrucciones de quickstart permiten replicar las mediciones de KL y throughput publicadas por el autor.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| KL_mean vs Q8_0 (307 posiciones) | 0,01176 |
| KL_med vs Q8_0 | 0,00021 |
| Argmax coincidente | 297/307 (96,7%) |
| Throughput sin MTP (4× V100-16GB NVLink) | 71,24 tok/s |
| Throughput MTP estricto (`--no-relax`) | 116,92 tok/s |
| Throughput MTP relax (`--relax 0.30`) | 127,02 tok/s |
| Throughput con drafter auxiliar 4+1 estricto | 123,46 tok/s |
| Throughput con drafter auxiliar 4+1 relax | 137,21 tok/s |
| Throughput con R=8 | 158,37 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM recomendada: 64-80 GB (4× V100-16GB con carga completa, 2× V100-32GB o 5× V100-16GB).
- Núcleo GPU: 60,08 GB en 5 shards; PLE de 28,80 GB en RAM con IQ4_NL; drafter `mtp.vxd` de 1,89 GB.
- GPU compatibles: V100-16GB y V100-32GB (objetivo principal); no se documenta compatibilidad con A100, H100 ni RTX 4090.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB) por el tamaño del núcleo.
- Motor de despliegue: VoltaXceed >= v0.1.8 (rama `feat/qfn-fitq-2p5-4p5`); llama.cpp estándar no soporta los tipos FITQ. Para llama.cpp existe el tier alternativo VX-P6-Uncensored-T4-IQ4XS-IQ4NL.
- Servidor HTTP compatible con OpenAI y Ollama mediante `vx serve`.
- Throughput medido: 71,24 tok/s sin MTP hasta 158,37 tok/s con R=8 sobre 4× V100-16GB NVLink (GPU 2 a 877 MHz, GPUs 1/3/4/5 a 1.053 MHz).

## Comparativa con modelos similares

| Modelo | Tamaño núcleo | bpw | KL_mean vs Q8_0 | VRAM recomendada |
|---|---|---:|---:|---|
| VX-P6-Uncensored-FITQ-3.7bpw (este) | 60,08 GB | 3,82 | 0,01176 | 64-80 GB |
| VX-P6-Uncensored-FITQ-3.4bpw | 55,04 GB | 3,50 | 0,01124 | 64 GB |
| VX-P6-Uncensored-FITQ-4.2bpw | 67,63 GB | 4,30 | 0,00731 | 80 GB |
| VX-P6-Uncensored-FITQ-5.1bpw | 82,73 GB | 5,26 | 0,00623 | 96 GB |
| T4-IQ4XS (GGUF estándar) | 70,6 GB | 4,36 | 0,00743 | 80 GB |

El tier 3.4bpw ofrece mejor KL (0,01124 frente a 0,01176) con menor tamaño, por lo que el autor lo señala como opción preferente para 64 GB; el 3.7bpw se justifica por un SQNR uniforme de 19,18 dB en gate/up y down. Frente al GGUF estándar T4-IQ4XS, este modelo ocupa menos espacio (60,08 frente a 70,6 GB) pero exige un motor específico.

## Limitaciones y advertencias

- Dependencia total de VoltaXceed: los tipos FITQ no son compatibles con llama.cpp estándar, lo que limita la portabilidad y obliga a usar el motor del mismo autor.
- Sin benchmarks estándar publicados: no hay datos de MMLU, HumanEval ni GSM8G que permitan comparar la calidad real frente a otros modelos.
- La variante Uncensored elimina los filtros de rechazo, con el riesgo asociado de generar contenido dañino o inapropiado en producción.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- Idiomas limitados a inglés, coreano y chino; el castellano no está soportado oficialmente.
- Longitud de contexto no confirmada para este tier concreto (el 3.4bpw menciona 128K con KV f16; no se especifica aquí).
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria independiente de las métricas del autor.
- La licencia Apache-2.0 se aplica al artefacto, pero conviene verificar las condiciones del modelo base Qwen y de la variante Uncensored.
- El hardware objetivo es Volta (V100); no se documenta funcionamiento en arquitecturas más recientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.7bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante Uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedio: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Tier compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar dmtp: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar dflash2-gen3: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Tier 2.2bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.2bpw
- Tier 2.8bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.8bpw
- Tier 3.4bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-3.4bpw
- Tier 4.2bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.2bpw
- Tier 4.5bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.5bpw
- Tier 5.1bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-5.1bpw
