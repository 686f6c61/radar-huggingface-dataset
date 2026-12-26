# karwin7664/VX-P6-Uncensored-FITQ-2.2bpw

## Resumen

VX-P6-Uncensored-FITQ-2.2bpw es un checkpoint cuantizado en formato GGUF del modelo Qwen3.8-Flash-Next en su variante sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored), publicado por el usuario karwin7664. Se trata de una arquitectura MoE de 176.943.899.520 parámetros totales (según metadatos del Hub) sobre la que se aplica una cuantización propietaria FITQ-128 con transformada de Hadamard y trellis, diseñada para ejecutarse de forma nativa en el motor VoltaXceed (GPU Volta, como la V100).

Su relevancia radica en que logra un tamaño de núcleo GPU de 37,43 GB a 2,38 bpw efectivos, más 28,80 GB de PLE IQ4_NL residente en RAM, lo que permite servir un modelo MoE de gran tamaño en 48 GB de VRAM (por ejemplo, 3× V100-16GB) con decodificación especulativa nativa mediante MTP, alcanzando 126,30 tok/s en modo estricto. La cuantización es "calibration-free" (sin imatrix) y presenta, según el autor, un KL medio de 0,03682 frente a la referencia Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos, familia Qwen; etiqueta `qwen4exp` en la model card) |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ-128 (tipos GGUF `FITQ_T2..FITQ_T5`, ids 58..63), Q8_0 lossless en proyecciones densas, BF16 en router, IQ4_NL en PLE (28,80 GB) |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (etiquetada como `other`) |
| Formato de pesos | GGUF (nativo FITQ-128), con drafter incluido `mtp.vxd` (1,89 GB) |

## Arquitectura y entrenamiento

La model card describe el modelo base como `Qwen/Qwen3.8-Flash-Next`, arquitectura MoE de 176,9 mil millones de parámetros totales. El proceso de cuantización parte de la variante `orcarouter/Qwen3.8-Flash-Next-Uncensored` y aplica una receta FITQ_T2 en las matrices `gate`, `up` y `down`, mantiene proyecciones densas en Q8_0 sin pérdida y el router en BF16 (con un SQNR de 10,48 dB). La cuantización es "calibration-free", es decir, no requiere dataset de calibración ni imatrix.

Se incluye además un drafter universal `mtp.vxd` de 1,89 GB para decodificación especulativa, así como compatibilidad con drafters auxiliares `4+1` (`karwin7664/vx-p6-ko-dmtp` y `karwin7664/vx-p6-ko-dflash2-gen3`). No se detallan los datos de entrenamiento originales del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO), por lo que dichos datos figuran como no disponibles.

## Capacidades

- Generación de texto en inglés, coreano y chino.
- Conversación multi-turno (pipeline `conversational`).
- Modo "uncensored": el autor indica que se ha eliminado el filtrado de contenido del modelo base.
- Decodificación especulativa nativa mediante drafter MTP incluido (`mtp.vxd`).
- Compatibilidad con API de endpoints (`endpoints_compatible`).
- Soporte de cuantización FITQ-128 en motores VoltaXceed y forks (CUDAXceed, AmpereXceed, TuringXceed, AdaXceed, BlackwellXceed).
- No se documentan tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Inferencia en hardware Volta legado: el modelo está optimizado para V100-16GB en configuración 3× V100 (48 GB VRAM) con pipeline parallel PP-3, obteniendo 68,39 tok/s sin MTP y 126,30 tok/s con MTP estricto.
- Servicios de chat sin filtrado en entornos controlados: al ser una variante uncensored, puede usarse para investigación en generación de contenido libre en inglés, coreano y chino.
- Prototipado con cuantización extrema: 2,38 bpw permiten ejecutar un MoE de 176B en GPU de 48 GB, útil para experimentación de bajo coste.
- Sistemas de decodificación especulativa: el soporte de MTP y drafters auxiliares facilita pipelines con mayor throughput para aplicaciones interactivas.
- Despliegue con offload a RAM: el esquema PLE en IQ4_NL residente en RAM (28,80 GB) permite reducir la VRAM necesaria y ejecutar en configuraciones 16+32 GB.
- Evaluación comparativa de cuantizaciones: al ser calibration-free, sirve como referencia para comparar con tiers IQ/GGUF estándar (por ejemplo, `VX-P6-Uncensored-T4-IQ4XS-IQ4NL`).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL_mean vs Q8_0 (307 posiciones) | 0,03682 |
| KL_med vs Q8_0 | 0,00261 |
| argmax match (307 posiciones) | 293/307 (95,4%) |
| Throughput 3× V100-16GB sin MTP | 68,39 tok/s |
| Throughput 3× V100-16GB con MTP estricto | 126,30 tok/s |
| Throughput 3× V100-16GB con relax 0,30 | 139,71 tok/s |
| Comparativa KL vs NL3-XXS (300K imatrix, KL 0,05716) | 1,55× menor KL, 9 GB más pequeño |

## Requisitos de hardware

- VRAM recomendada: 48 GB (3× V100-16GB con >10 GB de margen de KV, o configuración 16+32 GB).
- Offload a RAM: opción disponible mediante PLE en IQ4_NL (28,80 GB) residente en memoria del sistema.
- GPU objetivo: Volta (V100, Titan V); el ecosistema Xceed también declara compatibilidad con Ampere, Turing, Ada y Blackwell.
- Motores de despliegue: VoltaXceed (principal) o forks CUDAXceed/AmpereXceed/TuringXceed/AdaXceed/BlackwellXceed. El autor advierte que `llama.cpp` estándar no soporta los tipos FITQ-128; existe el tier alternativo `VX-P6-Uncensored-T4-IQ4XS-IQ4NL` para compatibilidad con `llama.cpp`.
- Latencia/throughput: medido a 1.053 MHz en 3× V100-16GB, entre 68,39 y 139,71 tok/s según configuración de MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL vs Q8_0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-2.2bpw | 176,9 B (total) | no disponible | KL_mean 0,03682 | qwen-community-1.0 | HF (`karwin7664`) |
| NL3-XXS (300K imatrix) | no disponible | no disponible | KL_mean 0,05716 | no disponible | HF |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | no disponible | no disponible | no disponible | no disponible | HF (`karwin7664`), compatible `llama.cpp` |
| Qwen3.8-Flash-Next (base) | 176,9 B (total) | no disponible | referencia Q8_0 | qwen-community-1.0 | HF (`Qwen`) |

## Limitaciones y advertencias

- El modelo es una variante "uncensored", con eliminación del filtrado de seguridad; el uso en producción conlleva riesgos legales y de contenido.
- La cuantización FITQ-128 no es compatible con `llama.cpp` estándar ni con motores generalistas; requiere VoltaXceed o forks del ecosistema CUDAXceed.
- El modelo base es de licencia qwen-community-1.0 (etiquetada `other`); es necesario revisar las condiciones para uso comercial.
- Idiomas limitados a inglés, coreano y chino; no se documenta soporte de español.
- KL_mean de 0,03682 indica cierta deriva respecto a Q8_0, mayor en la cola que en mediana (0,00261); puede afectar la precisión en tareas sensibles.
- No se dispone de datos de entrenamiento, sesgos ni sobre la longitud de contexto máxima.
- Riesgo de alucinación no documentado específicamente, pero aplicable a cualquier modelo de generación de texto.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF estándar de la variante: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Simulador GPU interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X: https://x.com/CudaXceed
- Tier compatible `llama.cpp`: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Drafter auxiliar `vx-p6-ko-dmtp`: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar `vx-p6-ko-dflash2-gen3`: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
