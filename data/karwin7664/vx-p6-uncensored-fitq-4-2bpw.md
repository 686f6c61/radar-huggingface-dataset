# karwin7664/VX-P6-Uncensored-FITQ-4.2bpw

## Resumen

VX-P6-Uncensored-FITQ-4.2bpw es una cuantización GGUF de tipo FITQ-128 (trellis de Hadamard sin calibración, también llamada *zero-imatrix*) del modelo Qwen3.8-Flash-Next en su variante sin censura, publicada por el usuario karwin7664. El modelo base es un transformer MoE (Mixture of Experts) de Qwen con 176.943.899.520 parámetros totales según los metadatos del Hub, y esta versión lo empaqueta en 4,30 bits por peso (bpw) para su ejecución en GPUs Volta (V100).

La cuantización se distribuye en 67,63 GB de shards de núcleo destinados a GPU más 28,80 GB de PLE (`IQ4_NL`) residentes en RAM, lo que permite desplegar el modelo en un entorno de 80 GB de VRAM (por ejemplo, 5× V100-16GB o 3× V100-32GB) o con 64 GB de RAM para offload ligero. Incluye un drafter de decodificación especulativa `mtp.vxd` (1,89 GB) y requiere el motor VoltaXceed, ya que los tipos de tensor FITQ (58-63) no son compatibles con `llama.cpp` estándar.

Su relevancia radica en que permite ejecutar un MoE de 177B parámetros en hardware Volta (V100), GPUs sin soporte oficial de bfloat16 nativo ni de los kernels modernos de los frameworks habituales, mediante un formato de cuantización y un runtime específicos. La licencia es `qwen-community-1.0`, con restricciones que deben revisarse antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), cuantizacion FITQ-128 trellis de Hadamard; el modelo base pertenece a la familia `qwen4exp` |
| Parametros totales | 176.943.899.520 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ_T4 en `gate`/`up`/`down` (4,30 bpw), proyecciones densas en Q8_0 sin perdida, router en BF16, PLE en IQ4_NL residente en RAM |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (`license: other`) |
| Formato de pesos | GGUF (tipos nativos FITQ_T2..FITQ_T5, IDs 58-63) + drafter `mtp.vxd` |

## Arquitectura y entrenamiento

El modelo base es un transformer de arquitectura MoE de la familia Qwen (`qwen4exp`), según indican los tags del repositorio. Esta versión concreta no es un reentrenamiento, sino una cuantización del checkpoint `orcarouter/Qwen3.8-Flash-Next-Uncensored`, que a su vez deriva de `Qwen/Qwen3.8-Flash-Next`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

La innovación técnica de esta release es el esquema FITQ-128 (*Hadamard-trellis quantization*) sin calibración, es decir, sin matriz de importancia (zero-imatrix). Se aplica FITQ_T4 a las proyecciones `gate`, `up` y `down` de los expertos, se mantienen las proyecciones densas en Q8_0 sin pérdida y el router en BF16 con un SQNR de 22,24 dB. Los expertos de embedding y la cabeza de salida (PLE) se almacenan en IQ4_NL y residen en RAM. Además, se incluye un drafter `mtp.vxd` de 1,89 GB para decodificación especulativa, compatible con drafters auxiliares `4+1` como `karwin7664/vx-p6-ko-dmtp` y `karwin7664/vx-p6-ko-dflash2-gen3` gracias al soporte Q8_0 de embedding y head en VoltaXceed.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino.
- Razonamiento y generación de código en el modelo base (capacidades no verificadas específicamente para esta cuantización).
- Modo "uncensored": el modelo derivado elimina filtros de rechazo del modelo base; no se documentan más detalles.
- Decodificación especulativa mediante el drafter MTP incluido y drafters auxiliares `4+1`, acelerando la generación en el motor VoltaXceed.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), pensado para despliegues tipo API.
- Soporte nativo en los motores de la familia Xceed: CUDAXceed, VoltaXceed y otros forks por arquitectura.
- No se documenta tool calling, function calling, visión, audio ni modo de razonamiento por etiquetas think.

## Casos de uso

- Inferencia en GPUs Volta (V100): es el caso de uso principal. Permite ejecutar un MoE de 177B en 5× V100-16GB o 3× V100-32GB mediante VoltaXceed, algo imposible con los formatos y motores estándar.
- Generación de texto conversacional sin censura: para aplicaciones que requieren respuestas sin filtros temáticos (escritura creativa, simulación de personajes, investigación en seguridad de IA), en inglés, coreano y chino.
- Despliegue con offload híbrido en 64 GB de RAM: cuando no se alcanzan los 80 GB de VRAM, el PLE residente en RAM permite reducir requisitos de memoria a costa de latencia.
- Evaluación de cuantización: el repositorio sirve como banco de pruebas para comparar FITQ-128 frente a `karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL` (nivel compatible con `llama.cpp` estándar) en términos de calidad y velocidad.
- Aceleración con decodificación especulativa: el drafter MTP incluido permite medir el speedup de `4+1` drafters frente a generación autoregresiva en VoltaXceed.
- Servicio de API compatible con endpoints: el tag `endpoints_compatible` permite integrarlo en despliegues tipo servidor, siempre que el backend ejecute VoltaXceed.
- Traducción o multilingüismo limitado entre en, ko y zh en contextos conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 80 GB de VRAM como objetivo (67,63 GB de shards en GPU + 28,80 GB de PLE en RAM); alternativa con 64 GB de RAM para offload ligero.
- Configuraciones recomendadas: 5× V100-16GB o 3× V100-32GB (configuraciones citadas por el autor como objetivo).
- GPU objetivo: Volta (V100, Titan V, `sm_70`) de forma nativa con VoltaXceed; también ejecutable en Ampere, Turing, Ada, Hopper y Blackwell mediante los forks (AmpereXceed, TuringXceed, AdaXceed, HopperXceed, BlackwellXceed) o el hub CUDAXceed.
- GPU de consumo: cabe en combinaciones multi-GPU de V100 usadas, pero no en una única RTX 4090 ni RTX 50 por tamaño; el modelo no está pensado para GPUs de consumo unitarias.
- Motores de despliegue: VoltaXceed (`>= v0.1.8`, rama `feat/qfn-fitq-2p5-4p5`) o CUDAXceed. `llama.cpp` estándar no soporta los tipos FITQ; como alternativa compatible con `llama.cpp` existe `karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL`.
- Latencia y throughput: no disponibles; la decodificación especulativa con `mtp.vxd` está orientada a reducirlas.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-4.2bpw | 176,9B (MoE) | FITQ-128 4,30 bpw | no disponible | VoltaXceed / CUDAXceed | qwen-community-1.0 | Hugging Face (1690 descargas) |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | 176,9B (MoE) | IQ4XS/IQ4NL (compatible con llama.cpp) | no disponible | llama.cpp estandar y motores Xceed | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next-Uncensored (orcarouter) | 176,9B (MoE) | pesos originales sin FITQ | no disponible | motores habituales del modelo base | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next-Uncensored-GGUF (mradermacher) | 176,9B (MoE) | GGUF convencional | no disponible | llama.cpp y derivados | qwen-community-1.0 | Hugging Face |

Los cuatro comparten modelo base y licencia; la diferencia está en el formato de cuantización y el motor de ejecución. El modelo FITQ-4.2bpw es el único que requiere VoltaXceed.

## Limitaciones y advertencias

- Incompatibilidad con `llama.cpp` estándar: los tipos FITQ_T2..FITQ_T5 (58-63) solo se decodifican en VoltaXceed/CUDAXceed; intentar cargarlo con motores upstream fallará o no lo reconocerá.
- Variante "uncensored": no existe evaluación pública del riesgo de generar contenido habilidoso, sesgado o potencialmente dañino; requiere moderación externa para despliegues abiertos.
- Idiomas limitados: solo en, ko, zh; no se documenta soporte en español.
- Sesgos desconocidos del modelo base: no hay información sobre sesgos de Qwen3.8-Flash-Next ni de la modificación uncensored.
- Riesgo de alucinación: no documentado para el modelo base ni para esta cuantización; la cuantización a 4,30 bpw puede degradar la precisión respecto a los pesos originales, aunque el autor reporta SQNR de 22,24 dB en el router.
- Licencia qwen-community-1.0: es una licencia comunitaria con condiciones propias; hay que revisar `LICENSE` antes de uso comercial.
- Despliegue complejo: requiere 80 GB de VRAM objetivo, PLE en RAM y un motor específico; la latencia y el throughput no están documentados.
- Fecha de creación (2026-12-06) y actualización (2026-12-30) muy recientes: el ecosistema de motores Xceed está en evolución (`>= v0.1.8`), lo que implica riesgo de cambios de compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.2bpw
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed (fork para Volta): https://github.com/wjsghk7664/VoltaXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- fitq-Volta (cuantizador y verificador): https://github.com/wjsghk7664/fitq-Volta
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla de despliegue cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Cuenta X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Drafter auxiliar 1: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar 2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- Variante compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
