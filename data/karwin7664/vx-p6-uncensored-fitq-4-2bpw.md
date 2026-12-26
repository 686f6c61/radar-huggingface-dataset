# karwin7664/VX-P6-Uncensored-FITQ-4.2bpw

## Resumen

VX-P6-Uncensored-FITQ-4.2bpw es una cuantización GGUF de tipo FITQ-128 (Hadamard-trellis, sin calibración ni imatrix) derivada de orcarouter/Qwen3.8-Flash-Next-Uncensored, una variante sin censura del modelo base Qwen/Qwen3.8-Flash-Next. La publica el usuario karwin7664 dentro de su ecosistema VoltaXceed, orientado a ejecutar modelos MoE cuantizados en GPUs Volta (V100) mediante tipos de tensor propios. El repo pesa 98,3 GB y el modelo completo cuenta con 176.943.899.520 parámetros según los metadatos del Hub.

La cuantización emplea una receta FITQ_T4 sobre las proyecciones gate/up/down del MoE, manteniendo las proyecciones densas en Q8_0 sin pérdida y el router en BF16, con un peso medio efectivo de 4,30 bits por peso en el núcleo GPU (67,63 GB) más 28,80 GB de PLE residente en RAM en formato IQ4_NL. El objetivo es aprovechar los Tensor Cores de Volta con decodificación especulativa mediante un drafter MTP incluido (mtp.vxd, 1,89 GB) y decodificación especulativa multi-token.

Su relevancia radica en ofrecer un tier intermedio de la escalera FITQ-128 del autor que, con KL media de 0,00731 frente a Q8_0, queda por debajo en error de la alternativa estándar T4-IQ4XS (0,00743) siendo 3 GB más pequeña, y con una tasa de coincidencia argmax del 97,7 % en la referencia de 307 posiciones. No obstante, depende de un motor propietario (VoltaXceed) y no es compatible con llama.cpp estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con router BF16; cuantización de tipo Hadamard-trellis FITQ-128 (tensores FITQ_T2..T5, ids 58..63) |
| Parámetros totales | 176.943.899.520 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FITQ_T4 (4,30 bpw) + Q8_0 denso + BF16 router + PLE IQ4_NL |
| Idiomas soportados | inglés (en), coreano (ko), chino (zh) |
| Licencia | qwen-community-1.0 (campo `license: other`) |
| Formato de pesos | GGUF nativo con tipos de tensor FITQ propietarios; drafter `mtp.vxd` |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3.8-Flash-Next, con arquitectura de mezcla de expertos (tag `moe`). La variante cuantizada conserva el router en BF16 (SQNR 22,24 dB), las proyecciones densas en Q8_0 sin pérdida y cuantiza las proyecciones gate/up/down de los expertos con la receta FITQ_T4 en un esquema Hadamard-trellis de 128 estados. Incluye un drafter MTP (multi-token prediction) en un fichero `mtp.vxd` de 1,89 GB para decodificación especulativa, y es compatible con drafters auxiliares adicionales del mismo autor.

No se dispone de datos sobre el dataset de entrenamiento, número de tokens, composición ni si el modelo base recibió RLHF u optimización por preferencias. Tampoco hay información sobre la manipulación aplicada para obtener la versión "uncensored", más allá de que procede de orcarouter/Qwen3.8-Flash-Next-Uncensored y de una cuantización intermedia de mradermacher. La innovación técnica destacable es el tipo de tensor FITQ-128 nativo en GGUF, decodificado por motores derivados de CUDAXceed, que permite volver a Tensor Cores en GPUs Volta y Ampere sin imatrix, reduciendo el coste del proceso de cuantización.

## Capacidades

- Generación de texto conversacional en inglés, coreano y chino.
- Razonamiento y composición de respuestas multi-turno (pipeline `text-generation`, tag `conversational`).
- Decodificación especulativa mediante el drafter MTP incluido (`mtp.vxd`) y drafters auxiliares (`vx-p6-ko-dmtp`, `vx-p6-ko-dflash2-gen3`).
- Ejecución 100 % en VRAM con particionado por pipeline en configuraciones de 80 GB (5× V100-16GB, 3× V100-32GB), o con offload parcial a RAM.
- Variante "uncensored": eliminación de filtros de contenido respecto al modelo base, según la nomenclatura del repo.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se declaran capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Despliegue de inferencia en flotas de V100 reutilizadas: la cuantización FITQ-128 está pensada para ejecutarse con Tensor Cores de Volta mediante VoltaXceed, lo que permite servir un MoE de ~177B parámetros en 5× V100-16GB con el total de pesos residentes en GPU (95,31 tok/s para lote concurrente R=8).
- Servicio de chat multiusuario con batched decoding: con decodificación especulativa MTP y un throughput medido de 95,31 tok/s en configuración PP-5, el modelo resulta adecuado para APIs internas con múltiples conexiones simultáneas.
- Generación creativa o asistencia conversacional sin restricciones de contenido, aprovechando la variante uncensored para flujos editoriales, roleplay o análisis de texto sensible donde los filtros del modelo base estorban.
- Entornos de investigación sobre cuantización: el tier 4,2 bpw sirve de referencia intermedia en la escalera FITQ-128 del autor para medir el compromiso entre tamaño y KL frente a Q8_0 (KL_mean = 0,00731 frente a 0,00743 de T4-IQ4XS).
- Evaluación comparativa en infraestructura Ampere o Turing mediante los forks AmpereXceed y TuringXceed, que comparten el formato de tensores y permiten migrar el mismo checkpoint.
- Aplicaciones multilingües en coreano y chino: el modelo está entrenado y cuantizado para esos idiomas, siendo útil como asistente o traductor técnico en pares en/ko/zh.
- Procesos con requisitos de memoria muy ajustados: si la GPU tiene menos de 80 GB, la distribución 67,63 GB GPU + 28,80 GB PLE en RAM permite operar con offload parcial.

## Benchmarks y rendimiento

| Métrica | VX-P6-Uncensored-FITQ-4.2bpw | VX-P6-Uncensored-FITQ-2.2bpw | Referencia T4-IQ4XS |
|---|---|---|---|
| Tamaño núcleo GPU | 67,63 GB | 37,43 GB | 70,6 GB |
| Bits por peso (bpw) | 4,30 | 2,38 | no disponible |
| KL_mean vs Q8_0 | 0,00731 | 0,03682 | 0,00743 |
| KL_med vs Q8_0 | 0,00011 | 0,00261 | no disponible |
| Coincidencia argmax (307 pos.) | 300/307 (97,7 %) | 293/307 (95,4 %) | no disponible |
| Throughput en 5× V100-16GB (R=8) | 95,31 tok/s | no disponible | no disponible |

No se han publicado resultados de benchmarks en la información disponible para tareas estándar (MMLU, HumanEval, GSM8K ni similares).

## Requisitos de hardware

- VRAM estimada: 80 GB para residencia completa del núcleo GPU (67,63 GB de pesos + drafter MTP de 1,89 GB + overhead de contexto y activaciones). Alternativamente, 64 GB de VRAM combinados con offload a RAM (el PLE de 28,80 GB reside en memoria del sistema).
- Configuraciones validadas: 5× V100-16GB (80 GB, PP-5, 0 misses, 100 % de residencia en VRAM), 3× V100-32GB.
- GPU recomendadas: V100 (nativo, tier *Primary* en VoltaXceed); compatible con Ampere (A100, RTX 30), Turing (T4, 2080 Ti, Quadro RTX), Ada (L40S, RTX 40) y Blackwell (B200, RTX 50) a través de los forks correspondientes.
- No cabe en una consumer GPU de 24 GB sin un offload agresivo no verificado.
- Opciones de despliegue: VoltaXceed / CUDAXceed (y sus forks AmpereXceed, TuringXceed, AdaXceed, BlackwellXceed). No es compatible con llama.cpp estándar ni con vLLM, Ollama o TGI según la model card; para un tier compatible con llama.cpp, el autor remite a VX-P6-Uncensored-T4-IQ4XS-IQ4NL.
- Latencia y throughput: 95,31 tok/s con lote concurrente R=8 en 5× V100-16GB.

## Comparativa con modelos similares

| Modelo | Parámetros | bpw | KL_mean vs Q8_0 | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| VX-P6-Uncensored-FITQ-4.2bpw | 176,9B | 4,30 | 0,00731 | qwen-community-1.0 | VoltaXceed y forks |
| VX-P6-Uncensored-FITQ-2.2bpw | no disponible | 2,38 | 0,03682 | qwen-community-1.0 | VoltaXceed y forks |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | no disponible | no disponible | 0,00743 | qwen-community-1.0 | llama.cpp estándar |
| Qwen3.8-Flash-Next-Uncensored (GGUF de mradermacher) | no disponible | no disponible | no disponible | qwen-community-1.0 | llama.cpp |

La principal ventaja del tier 4,2 bpw frente al 2,2 bpw es el error de cuantización 5× menor (0,00731 frente a 0,03682) a cambio de 30 GB más; frente al tier T4-IQ4XS, gana 3 GB con error algo inferior pero pierde compatibilidad con llama.cpp.

## Limitaciones y advertencias

- La variante "uncensored" elimina filtros de contenido respecto al modelo base; el plano de control de seguridad debe ponerse a nivel de aplicación.
- Riesgo de alucinación y sesgos no cuantificados: no hay datos de evaluaciones de seguridad, toxicidad ni sesgo en la información disponible.
- Longitud de contexto no disponible, lo que impide dimensionar si el modelo es apto para tareas de contexto largo; su uso en pipelines con ventanas amplias requiere validación propia.
- Idiomas: solo inglés, coreano y chino están declarados. El rendering en castellano no está garantizado y puede degradarse frente al base.
- Licencia qwen-community-1.0: es una licencia de la comunidad de Qwen con condiciones específicas; se recomienda revisar el fichero LICENSE antes de uso comercial.
- La dependencia de VoltaXceed y tipos de tensor FITQ-128 propietarios impide ejecutarlo en llama.cpp estándar, vLLM, Ollama o TGI, lo que limita su portabilidad.
- El modelo requiere configuración multiplaca (5× V100-16GB o 3× V100-32GB) o bien offload a RAM de 28,80 GB del PLE; el rendimiento con offload no se ha especificado.
- El repo tiene 98,3 GB y 0 likes y 865 descargas en el momento de la consulta: la validación pública es escasa.

## Enlaces

- Página del modelo: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-4.2bpw
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante uncensored: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF intermedio de mradermacher: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Cuantizador FITQ: https://github.com/wjsghk7664/fitq-Volta
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Tier alternativo compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Tier 2,2 bpw: https://huggingface.co/karwin7664/VX-P6-Uncensored-FITQ-2.2bpw
- Drafter auxiliar: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Drafter auxiliar alternativo: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
- X / Twitter del autor del motor: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
