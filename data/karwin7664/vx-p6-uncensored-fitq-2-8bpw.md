# karwin7664/VX-P6-Uncensored-FITQ-2.8bpw

## Resumen

VX-P6-Uncensored-FITQ-2.8bpw es una cuantización GGUF de tipo FITQ-128 (Hadamard-trellis, sin calibración) publicada por el usuario karwin7664 sobre el modelo base orcarouter/Qwen3.8-Flash-Next-Uncensored, que a su vez deriva de Qwen/Qwen3.8-Flash-Next. El modelo cuenta con 176.943.899.520 parámetros totales en pesos completos según los metadatos del Hub y está orientado a arquitecturas de mezcla de expertos (MoE), con soporte nativo para decodificación especulativa mediante un drafter universal incluido (`mtp.vxd`).

La cuantización emplea la receta FITQ_T2P5 en las proyecciones gate/up, FITQ_T3 en las proyecciones down, proyecciones densas en Q8_0 sin pérdida y router en BF16, con un resultado global de 3,02 bpw y shards de núcleo GPU de 47,50 GB junto a 28,80 GB de PLE en RAM. Su relevancia principal es que permite ejecutar un modelo MoE de gran tamaño en hardware Volta (V100 16 GB y 32 GB) y otras GPU con menos de 64 GB de VRAM, algo fuera del alcance de las cuantizaciones GGUF estándar.

El modelo está dirigido a desarrolladores que necesitan un modelo de generación de texto y conversación en inglés, coreano y chino con menos restricciones de contenido, y que estén dispuestos a usar el motor de inferencia propietario VoltaXceed (no compatible con llama.cpp estándar).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) según tags; arquitectura exacta no disponible |
| Parámetros totales | 176.943.899.520 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FITQ-128 (FITQ_T2P5, FITQ_T3), Q8_0 en proyecciones densas, BF16 en router, IQ4_NL en PLE |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (etiqueta `other`) |
| Formato de pesos | GGUF (tipos de tensor FITQ_T2..FITQ_T5, IDs 58..63) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.8-Flash-Next, identificada en el model card como `qwen4exp` y etiquetada como MoE. Los detalles concretos de la arquitectura (número de expertos, dimensiones internas, mecanismo de atención) no se documentan en la información disponible. La cuantización FITQ-128 aplica una transformación Hadamard seguida de cuantización en trellis, con asignación de receta por tipo de proyección: FITQ_T2P5 para gate y up, FITQ_T3 para down, SQNR declarado de 13,05 y 15,87 dB, proyecciones densas en Q8_0 sin pérdida y router en BF16.

El proceso de cuantización se declara libre de calibración (zero-imatrix), lo que reduce el coste de generación de la cuantización. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. El pipeline incluye decodificación especulativa mediante MTP (multi-token prediction) con un drafter universal `mtp.vxd` de 1,89 GB, y es compatible con drafters auxiliares externos (`vx-p6-ko-dmtp` y `vx-p6-ko-dflash2-gen3`).

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y generación de código (capacidad heredada del modelo base, no cuantificada en el model card).
- Uso como modelo base para fine-tuning y cuantización.
- Modo conversacional con plantilla de chat (tag `conversational`).
- Multilingüe: inglés, coreano y chino.
- Decodificación especulativa acelerada mediante MTP y drafters auxiliares.
- Compatibilidad con endpoints estándar (`endpoints_compatible`).
- Contenido sin censura (variante "uncensored" heredada del modelo base).

## Casos de uso

- **Inferencia en hardware Volta**: despliegue de un modelo MoE de 176 mil millones de parámetros en 4× V100-16GB o 2× V100-32GB mediante VoltaXceed, gracias a los 47,50 GB de shards GPU y 28,80 GB de PLE en RAM.
- **Chat conversacional multilingüe**: atención en inglés, coreano y chino para asistentes internos donde no se requieren restricciones de contenido estrictas.
- **Investigación sobre cuantización fitq-128**: reproducción y estudio de esquemas Hadamard-trellis sin calibración frente a cuantizaciones GGUF clásicas K-quants o IQ.
- **Evaluación de decodificación especulativa**: uso del drafter universal `mtp.vxd` o drafters auxiliares para medir ganancias de throughput en entornos con MTP.
- **Generación creativa sin filtros editoriales**: redacción abierta para casos donde el filtrado corporativo de modelos comerciales resulta limitante.
- **Pipelines de serving en entornos controlados**: despliegue en endpoints privados (Vast.ai, RunPod) con la plantilla de despliegue 1-Click ofrecida por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es el SQNR declarado por la receta de cuantización (13,05 / 15,87 dB).

## Requisitos de hardware

- VRAM objetivo: 64 GB recomendada (4× V100-16GB con margen amplio de KV cache, 2× V100-32GB, o 48 GB con offload ligero).
- Shards de núcleo GPU: 47,50 GB; PLE residente en RAM: 28,80 GB.
- GPU primarias: Volta (V100, Titan V) mediante VoltaXceed; compatibles con Ampere (A100, RTX 30), Turing (2080 Ti, T4), Ada (RTX 40, L40S), Hopper (H100, H200) y Blackwell mediante sus respectivos forks.
- Consumer GPU: no cabe completo en tarjetas de 24 GB o menos; en RTX 3090/4090 sería necesario offload agresivo del PLE y de parte de los expertos no verificado en la información disponible.
- Motor obligatorio: VoltaXceed (o fork compatible); llama.cpp estándar no soporta los tipos de tensor FITQ (IDs 58..63). Existe una variante alternativa en IQ4_XS/IQ4_NL para llama.cpp (VX-P6-Uncensored-T4-IQ4XS-IQ4NL).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Motor |
|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-2.8bpw | 176,9 B (MoE) | no disponible | qwen-community-1.0 | VoltaXceed / forks |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | no disponible | no disponible | no disponible | llama.cpp |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | qwen-community-1.0 | VoltaXceed |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible | no disponible | qwen-community-1.0 | llama.cpp |

## Limitaciones y advertencias

- La cuantización FITQ-128 no es compatible con llama.cpp upstream; requiere VoltaXceed o un fork específico de arquitectura.
- El modelo está etiquetado como "uncensored", por lo que puede generar contenido sensible o inapropiado; requiere filtrado o moderación a nivel de aplicación.
- Sesgos conocidos: no documentados; hereda los del modelo Qwen base (no disponibles).
- Riesgo de alucinación: elevado en tareas factuales abiertas sin verificación; no hay benchmarks publicados que midan alucinación.
- Idiomas soportados: solo inglés, coreano y chino; no se documenta rendimiento en castellano.
- Licencia `qwen-community-1.0` (etiqueta `other`): restricciones comerciales específicas no detalladas en la información disponible; revisar el archivo LICENSE del repo antes de uso comercial.
- La cuantización de 3,02 bpw implica pérdida de precisión frente al modelo base BF16; evaluar degradación por tarea antes de producción.
- La dependencia de un motor propietario (VoltaXceed) y de drafters específicos introduce riesgo de mantenimiento y de reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.8bpw
- CUDAXceed (hub): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- fitq-Volta (herramienta de cuantización): https://github.com/wjsghk7664/fitq-Volta
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Repo de plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Cuantización GGUF intermedia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Drafter auxiliar 1: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar 2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Variante compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
