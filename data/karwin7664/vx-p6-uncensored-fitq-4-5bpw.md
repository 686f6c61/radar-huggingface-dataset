# karwin7664/VX-P6-Uncensored-FITQ-4.5bpw

## Resumen
VX-P6-Uncensored-FITQ-4.5bpw es una cuantización GGUF preparada por karwin7664 de orcarouter/Qwen3.8-Flash-Next-Uncensored, cuya base original es Qwen/Qwen3.8-Flash-Next. Se trata de un modelo MoE de ~176.900 millones de parámetros totales según los metadatos del Hub, derivado de la familia Qwen, con idiomas declarados inglés, coreano y chino y una variante «uncensored» respecto al modelo base original. El repositorio ocupa 103,4 GB e incluye shards cuantizados en formato FITQ-128 (aproximadamente 4,62 bpw de media en el núcleo GPU) junto con una componente adicional de proyecciones de embeddings residente en RAM.

La relevancia técnica del paquete es doble. Por un lado, aplica una cuantización Hadamard-trellis sin calibración (zero-imatrix) desarrollada específicamente para encajar un MoE grande en configuraciones de 80-96 GB de VRAM orientadas a tarjetas Volta (V100). Por otro lado, el objetivo deja de ser el ecosistema estándar ladma.cpp: los tensores usan tipos propietarios FITQ_T2..FITQ_T5 (códigos 58..63) que solo decodifica de forma nativa el motor VoltaXceed. Además, el paquete incluye un drafter universal mtp.vxd de 1,89 GB para decodificación especulativa, lo que sugiere mejora de latencia en una aplicación práctica como puede ser un asistente conversacional con contexto largo en inglés, coreano o chino, aunque la model card no documenta explícitamente la longitud de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen3.8-Flash-Next; router en BF16 |
| Parámetros totales | 176.943.899.520 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FITQ-128 Hadamard-trellis (FITQ_T4 para gate/up, FITQ_T5 para down), Q8_0 en proyecciones densas, IQ4_NL en la componente PLE (residente en RAM) |
| Idiomas soportados | en, ko, zh |
| Licencia | qwen-community-1.0 (indicada como «other» con nombre de licencia qwen-community-1.0) |
| Formato de pesos | GGUF (tipos propietarios FITQ-128 y drafter mtp.vxd) |

## Arquitectura y entrenamiento
El modelo es una variante cuantizada de Qwen3.8-Flash-Next de Qwen, en versión «uncensored» publicada por el usuario orcarouter y después cuantizada por karwin7664. La arquitectura subyacente es de tipo Mixture of Experts con router BF16 y capas densas en proyecciones específicas; la model card cita etiquetas del modelo como moe, qwen4exp y mtp, lo que coincide con un modelo pensado para soportar multi-token prediction. Los datos de entrenamiento, número de tokens y procedimientos de ajuste (SFT/DPO/RLHF) no vienen documentados en el repositorio; la única información explícita es que se parte de una checkpoints «uncensored» derivada, por lo que el pipeline exacto de entrenamiento del base original queda fuera de lo recogido aquí.

La innovación procedimental del repo está en el lado de la compresión: cuantización FITQ-128 de Hadamard-trellis sin calibración (zero-imatrix), que codifica gate/up en FITQ_T4 y down en FITQ_T5 manteniendo proyecciones densas en Q8_0. Se acompaña de un drafter universal mtp.vxd (1,89 GB) y se citan SNR-like SQNR reportados de 22,24 dB y 27,95 dB para las piezas cuantizadas, aunque la model card no detalla el método de medida. La cuantización está pensada para VoltaXceed, un fork de motor de inferencia de código abierto; no es compatible con ladma.cpp estándar.

## Capacidades
- Generación de texto conversacional en inglés, coreano y chino.
- Razonamiento y generación de código en el marco de las capacidades del modelo base Qwen3.8-Flash-Next, si bien no se enumeran benchmarks que lo verifiquen aquí.
- Arquitectura MoE con router BF16, apta para ejecución en GPUs de 80-96 GB con varios shards (por ejemplo, 5×V100-16 GB, 6×V100-16 GB o 3×V100-32 GB).
- Decodificación especulativa mediante el drafter incluido mtp.vxd (y, según la model card, otros drafters «4+1» compatibles como karwin7664/vx-p6-ko-dmtp y karwin7664/vx-p6-ko-dflash2-gen3).
- Soporte de contexto conversacional; la longitud de contexto no está indicada en la model card.
- Variante «uncensored» derivada de orcarouter/Qwen3.8-Flash-Next-Uncensored, lo que suele implicar una política de filtrado reducida respecto al modelo base.
- Soporte de tool calling / function calling: no se declara explícitamente en la model card.

## Casos de uso
- Servicio de chat multiusuario en inglés, coreano o chino: desplegado con VoltaXceed en un nodo de 3×V100-32 GB y el drafter mtp.vxd, el modelo puede atender conversaciones multi-turno en los idiomas declarados. Es adecuado cuando se busca un MoE grande en GPUs Volta con presupuesto de memoria ajustado.
- Investigación sobre cuantización Hadamard-trellis: el repo sirve de referencia reproducible para validar el esquema FITQ-128 sin calibración, reutilizando el cuantizador fitq-Volta para generar nuevos checkpoints a 4,5-4,6 bpw.
- Asistente interno de código y análisis técnico: al ser un MoE con 176.900 millones de parámetros totales, es plausible para tareas de razonamiento y programación, aunque no hay benchmarks publicados que lo avalen en este paquete concreto; conviene medir antes de sustituir a un modelo en producción.
- Evaluación de decodificación especulativa: el paquete incluye mtp.vxd y es compatible con drafters «4+1», por lo que puede usarse para medir ganancias de throughput frente a generación autorregresiva estándar en V100 multi-GPU.
- Despliegue en clústeres heterogéneos Volta/Ampere/Hopper: los repositorios hermanos (AmpereXceed, HopperXceed, TuringXceed) documentan compatibilidad, lo que permite probar el mismo GGUF en distintas generaciones de GPU con el motor Xceed correspondiente.
- Prototipado de variantes «uncensored» para investigación de alineamiento: al estar construido sobre la capa uncensored de orcarouter, sirve para estudiar comportamiento conversacional menos filtrado; hay que valorar los límites legales y de licencia antes de llevarlo a usuario final.
- Integración en pipelines de agentes: aunque la model card no declara explícitamente tool calling, un MoE de ~177 B con router BF16 es candidato razonable para bucles de agente en entornos controlados; requiere test propio porque no hay evidencia documentada en el repo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta valores SQNR (22,24 dB y 27,95 dB) para piezas cuantizadas del modelo; no se ofrecen MMLU, HumanEval, GSM8K ni cifras comparativas con otros modelos.

## Requisitos de hardware
- VRAM objetivo: 80-96 GB (según la model card), con configuraciones recomendadas de 5×V100-16 GB, 6×V100-16 GB o 3×V100-32 GB.
- El repositorio de 103,4 GB combina shards en GPU (~72,66 GB a 4,62 bpw) y una componente PLE IQ4_NL de 28,80 GB residente en RAM del sistema.
- Compatible con GPUs Volta (V100, Titan V) mediante VoltaXceed; también hay forks compatibles para Ampere (A100, RTX 30), Turing (T4, 2080 Ti), Ada (RTX 40, L40S), Hopper (H100/H200) y Blackwell (B200, RTX 50).
- No cabe en GPUs de consumo individual con 16-24 GB de VRAM; requiere un nodo multi-GPU o GPUs profesionales de gran memoria.
- No es compatible con ladma.cpp estándar ni con tipos GGUF convencionales; el despliegue debe hacerse con VoltaXceed (o el fork Xceed correspondiente) y el cuantizador fitq-Volta.
- Latencia y throughput estimados: no disponibles. La decodificación especulativa vía mtp.vxd está soportada, pero no hay cifras publicadas.
- El repo declara compatibilidad con endpoints (tag endpoints_compatible) aunque el formato propietario FITQ-128 exige un backend específico.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Cuantización | Licencia | Motor compatible | Disponibilidad |
|---|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-4.5bpw | 176.943.899.520 | no disponible | FITQ-128 (4,62 bpw) + Q8_0 + IQ4_NL | qwen-community-1.0 | VoltaXceed y forks Xceed | Hugging Face, 1.737 descargas |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible en la información | no disponible | no disponible | no disponible | según repo base | Hugging Face (modelo base citado) |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | no disponible en la información | no disponible | GGUF convencional | no disponible | ladma.cpp estándar | Hugging Face (modelo base citado) |
| Qwen/Qwen3.8-Flash-Next | no disponible en la información | no disponible | pesos sin cuantizar | qwen-community-1.0 | Transformers, vLLM, etc. | Hugging Face (modelo base original) |

## Limitaciones y advertencias
- La cuantización FITQ-128 usa tipos de tensor propietarios (58..63) que ladma.cpp estándar no reconoce; es imprescindible usar VoltaXceed u otro fork Xceed compatible.
- El modelo pertenece a la comunidad y no procede de un entrenamiento publicado por un laboratorio: la licencia qwen-community-1.0 debe revisarse antes de uso comercial, ya que restringe determinados usos.
- Es una variante «uncensored»: la ausencia de filtros reduce las garantías de seguridad de contenido y puede afectar a cumplimiento normativo en aplicaciones de cara al público.
- No hay resultados de benchmarks en el repositorio: cualquier afirmación de rendimiento debe validarse con mediciones propias.
- La longitud de contexto, el número de parámetros activos y los datos de entrenamiento no están publicados en esta ficha; no deben asumirse valores de otras variantes.
- Los idiomas declarados son inglés, coreano y chino; no hay evidencia de calidad en castellano.
- La cuantización a ~4,62 bpw introduce pérdida respecto al modelo en BF16 original (los SQNR citados de 22,24/27,95 dB sugieren un impacto medible, aunque no cuantificado en tareas).
- El repositorio advierte de que la componente PLE IQ4_NL (28,80 GB) se mantiene en RAM del sistema, lo que exige nodos con memoria de host generosa y puede limitar despliegues pequeños.
- El modelo base declarado se ha movido de Qwen/Qwen3.8-Flash-Next a la versión «uncensored» y de nuevo a un GGUF de mradermacher; conviene fijar versión de pesos al desplegar para garantizar reproducibilidad.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.5bpw
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base «uncensored»: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Tier compatible con ladma.cpp (citado en la model card): https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Motor principal CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed (V100/Titan V): https://github.com/wjsghk7664/VoltaXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador FITQ-Volta: https://github.com/wjsghk7664/fitq-Volta
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (CudaXceed): https://x.com/CudaXceed
- Plantilla de despliegue en la nube: https://github.com/wjsghk7664/cudaxceed-cloud
