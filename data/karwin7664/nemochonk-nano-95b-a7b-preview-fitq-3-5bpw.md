# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.5bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ-3.5bpw es un checkpoint cuantizado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario karwin7664 dentro del ecosistema CUDAXceed y de la factoría FITQ. Se trata de una conversión a FITQ 1.0 (Fewest-Instruction Trellis Quantization), un formato de cuantización por trellis que el autor describe como neutral respecto al hardware, con un presupuesto efectivo de 3,50 bits por peso (bpw) y un tamaño en disco de 44,52 GB.

El objetivo declarado de esta conversión es ejecutar un modelo Mixture-of-Experts de 95 B de parámetros totales con 7 B activos (según el sufijo A7B del nombre) dentro de un presupuesto de 48 GiB de VRAM y con una longitud de contexto objetivo de 128k, manteniendo la caché KV en bf16. El tamaño reducido respecto al modelo original en precisión completa lo hace candidato para GPUs de una sola tarjeta de gama profesional o de consumo alta, algo que en el modelo base sin cuantizar sería inviable.

La relevancia práctica es acotada pero clara para desarrolladores: es una de las primeras conversiones FITQ de un modelo de la familia NemoChonk/Mistral, con verificación de integridad SHA-256 registrada, pero con soporte limitado al toolchain CUDAXceed (forks por arquitectura), 127 descargas, ningún like y una licencia heredada restrictiva (mistral-5-ecosystem-open-weight-license) que condiciona el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) según la nomenclatura del modelo base; detalles internos no disponibles |
| Parámetros totales | 95 B (según el identificador del modelo base) |
| Parámetros activos | 7 B (según el identificador del modelo base) |
| Longitud de contexto | 128k objetivo declarado en la conversión |
| Tipos de cuantización | FITQ 1.0 (trellis quantization), 3,50 bpw efectivos; cuantizador FITQ / FITQ-128 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | `.fitq` (formato propietario de FITQ 1.0); el repositorio ocupa 44,5 GB |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, un Mixture-of-Experts de la familia Mistral con 95 B de parámetros totales y 7 B activos por token. La información disponible no detalla la arquitectura interna (número de capas, número de expertos, top-k de enrutado, atención, etc.), ni los datos de entrenamiento, número de tokens, composición del dataset o si hubo fases de RLHF/DPO. Tampoco se documenta el entrenamiento o ajuste del checkpoint cuantizado: la conversión se realizó automáticamente en la "EPYC2 FITQ Model Factory" usando el fork `fitq-Volta` derivado de `Morrowmake/fitq` (Apache-2.0).

La innovación destacable está en la cuantización: FITQ 1.0 describe un esquema de cuantización por trellis "neutral respecto al hardware" y determinista, que produce un fichero `.fitq` ejecutable sin reconversión en runtimes CUDA (sm_80, sm_86, sm_89, sm_90, sm_100, sm_120) y Apple Metal. La asignación de cuantización depende únicamente del presupuesto de VRAM (48 GiB), el contexto (128k) y el tipo de caché KV (bf16); la verificación de integridad de la conversión consta como `fitq verify PASS` con hash SHA-256 registrado.

## Capacidades

- Generación de texto en modalidad text-generation (pipeline declarado).
- Razónamiento y conversación multi-turno con ventana de contexto de hasta 128k tokens, según la configuración de conversión.
- Capacidad MoE con 7 B de parámetros activos, lo que reduce el coste por token frente a un modelo denso de 95 B.
- Capacidades de código, matemáticas y tool calling: no documentadas de forma explícita en la información disponible; presumiblemente heredadas del modelo base, pero sin confirmación.
- Capacidades multimodales (visión, audio): no disponibles o no documentadas.
- Modo de razonamiento extendido o etiquetas think: no documentado.
- Idiomas: no disponibles en la metadata del repositorio.

## Casos de uso

- Servicio de chat/atención al cliente de largo alcance: con 128k tokens de contexto, el modelo puede mantener conversaciones multi-turno con documentos largos adjuntos (manuales, contratos) mediante RAG de ventana amplia, ejecutándose en una sola GPU de 48 GiB.
- Despliegue on-premise en una GPU profesional: 44,5 GB de pesos más caché KV en bf16 caben en tarjetas con 48 GiB (p. ej. L40S, A6000 Ada o RTX PRO 6000), lo que permite procesar datos sensibles sin salir del perímetro.
- Prototipado y experimentación con el formato FITQ: sirve como caso de prueba para desarrolladores del ecosistema CUDAXceed o del cuantizador FITQ que quieran validar ejecución de MoE cuantizado sobre distintas arquitecturas (Ampere, Ada, Hopper, Blackwell, Volta, Metal).
- Generación de contenido técnico asistida: el emparejamiento MoE de gran dispersión permite redactar documentación, resúmenes y análisis largos con un coste computacional por token equivalente al de un modelo de 7 B denso.
- Evaluación comparativa de cuantización: útil en laboratorio para medir la degradación de calidad de 3,5 bpw trellis frente al modelo base bf16 en tareas de razonamiento y código.
- Investigación sobre eficiencia de inferencia de MoE cuantizados: análisis de throughput y consumo de VRAM con el runtime CUDAXceed y sus forks por arquitectura (AmpereXceed, AdaXceed, Hopper/BlackwellXceed).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta datos de conversión: 3,50 bpw efectivos, 44,52 GB, presupuesto de 48 GiB VRAM, contexto 128k, calidad `--quality fast` y verificación de integridad con SHA-256. No hay cifras de MMLU, HumanEval, GSM8K ni latencia/throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: 44,52 GB de pesos más caché KV en bf16; presupuesto objetivo de 48 GiB VRAM para contexto 128k.
- GPU recomendadas: tarjetas con 48 GiB o más, como L40S (48 GB), RTX 6000 Ada (48 GB), RTX PRO 6000 Blackwell (96 GB), A6000 Ada o H100/B200 (80–180 GB) con margen holgado.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni RTX 5090 (32 GB); requeriría tensor parallelism multi-GPU o una cuantización adicional (no ofrecida en el repositorio). En GPUs de 48 GB de consumo no existe equivalencia directa con la VRAM necesaria.
- Plataformas compatibles: CUDA sm_70 (Volta), sm_80/86 (Ampere), sm_89 (Ada), sm_90 (Hopper), sm_100/120/121a (Blackwell) y Apple Metal, según la model card.
- Opciones de despliegue: runtime CUDAXceed y sus forks por arquitectura (AmpereXceed, VoltaXceed, TuringXceed, AdaXceed, BlackwellXceed), además de los forks compatibles de ejecución portable CUDA. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Estado |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FITQ-3.5bpw (este) | 95 B totales / 7 B activos | 128k | FITQ 1.0, 3,50 bpw, 44,5 GB | mistral-5-ecosystem-open-weight-license | 127 descargas, 0 likes |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95 B totales / 7 B activos | No disponible | Precisión original (bf16 presumible) | mistral-5-ecosystem-open-weight-license | Modelo base oficial |
| Otras variantes FITQ del ecosistema CUDAXceed | Variable | Variable | FITQ 1.0 | Variable | Disponibles en el resto del hub |

Las alternativas Mixtral-8x7B o Mixtral-8x22B serían comparables en categoría MoE, pero no hay datos de este repositorio ni del modelo base que permitan contrastar rendimiento; por ello la comparativa numérica de benchmarks no está disponible.

## Limitaciones y advertencias

- Licencia restrictiva: mistral-5-ecosystem-open-weight-license (licencia "other", heredada del modelo base); el uso comercial está sujeto a los términos de Mistral 5 Ecosystem Open Weight, que no se detallan en la information proporcionada y deben revisarse antes de producción.
- Formato FITQ propietario: requiere el runtime CUDAXceed o sus forks; no hay soporte documentado en vLLM, llama.cpp, Ollama, TGI ni transformers estándar, lo que dificulta la integración en stacks convencionales.
- Calidad desconocida: la conversión está etiquetada con `--quality fast` y no publica benchmarks; es previsible cierta degradación respecto al modelo base bf16, aunque no cuantificada.
- Sesgos y alucinaciones: no documentados en el repositorio; deben evaluarse empíricamente, ya que el modelo base no publica datos al respecto en esta información.
- Idiomas: no disponibles en metadatos; imposible confirmar el soporte multilingüe.
- Metadatos pobres: el autor no detalla arquitectura interna (número de expertos, top-k), datos de entrenamiento, contexto real efectivo más allá del objetivo de 128k ni resultados de evaluación.
- Uso en producción: el modelo tiene 0 likes y solo 127 descargas, sin comunidad consolidada ni verificación independiente; es un checkpoint experimental en ecosistema pequeño.
- El tamaño en disco (44,5 GB) supera la VRAM disponible en GPUs de consumo actuales, de modo que en una sola RTX 4090 no se puede ejecutar sin tensor parallelism o cuantización adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.5bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- CUDAXceed (hub de inferencia): https://github.com/wjsghk7664/CUDAXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- fitq-Volta (cuantizador y verificador): https://github.com/wjsghk7664/fitq-Volta
- Proyecto FITQ original: https://github.com/Morrowmake/fitq
- Especificación FITQ 1.0 (FORMAT.md): https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Simulador GPU interactivo: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (@CudaXceed): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
