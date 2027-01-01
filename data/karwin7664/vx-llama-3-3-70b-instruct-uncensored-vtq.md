# karwin7664/VX-Llama-3.3-70B-Instruct-Uncensored-VTQ

## Resumen

VX-Llama-3.3-70B-Instruct-Uncensored-VTQ es una conversión cuantizada en formato GGUF del modelo huihui-ai/Llama-3.3-70B-Instruct-abliterated, un Llama 3.3 70B Instruct con la alineación de seguridad suprimida mediante la técnica de abliteration. Lo publica el usuario karwin7664 bajo el identificador voltaxceed-dense, una librería propia del ecosistema CUDAXceed/VoltaXceed orientado a ejecución CUDA nativa en distintas generaciones de GPU NVIDIA.

El modelo resuelve el problema de desplegar un LLM denso de 70B parámetros con pesos cuantizados específicamente para el runtime VoltaXceed-Dense (orientado a tarjetas Volta como la V100) y con decodificación especulativa incluida, empaquetando un drafter companion basado en Llama-3.2-1B-Instruct. La variante VTQ_T3 cabe en 26,63 GiB (una V100 de 32 GB o una RTX 5090) y la VTQ_T4 en 33,89 GiB (A6000 de 48 GB o A100 de 80 GB). Es relevante para quienes necesitan un 70B sin filtros de contenido en hardware Volta o consumer de gama alta, con un stack de inferencia alternativo a llama.cpp o vLLM.

La información disponible no detalla la longitud de contexto, los idiomas soportados ni resultados de benchmarks del modelo; la model card se centra en el empaquetado de pesos, el ecosistema de motores y los requisitos de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.3 70B Instruct), inferida del modelo base; no detallada en la model card |
| Parametros totales | 70B (según el nombre del modelo y el modelo base); el recuento de parámetros no está verificado en la ficha de HF |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | VTQ_T3 (FFN VTQ_T3 + atención VTQ_T3P5 + cabeza VTQ_T4) y VTQ_T4 uniforme (~4,13 bpw, SQNR 22,3 dB) |
| Idiomas soportados | No disponibles (la verificación de integridad menciona generación coherente en inglés y coreano) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (v3, cuantización vectorial/lattice VTQ 1.0 sin calibración) |

## Arquitectura y entrenamiento

El modelo es una conversión de pesos, no un entrenamiento nuevo: parte de huihui-ai/Llama-3.3-70B-Instruct-abliterated, que a su vez deriva de Llama-3.3-70B-Instruct con abliteration aplicada para eliminar la dirección de rechazo en el espacio de activaciones. La arquitectura subyacente es la de Llama 3.3 70B, un transformer denso de 70B parámetros; la model card no aporta detalles sobre número de capas, cabezas, dimensión oculta ni datos de entrenamiento (tokens, composición del dataset, RLHF/DPO).

La innovación técnica está en el pipeline de cuantización: VTQ 1.0 es un cuantizador GGUF v3 vectorial/lattice sin calibración, con precisión mixta en la variante T3 (T3 en las capas FFN, T3P5 en atención y T4 en la cabeza) y uniforme en T4 (~4,13 bits por peso). Además, el paquete incluye un drafter companion de decodificación especulativa basado en unsloth/Llama-3.2-1B-Instruct, y todos los artefactos están verificados en GPU física con checksums en SHA256SUMS.txt, incluyendo verificación sin pérdida de la decodificación especulativa.

## Capacidades

- Generación de texto y conversación instructiva multiturno, heredadas del modelo base Llama-3.3-70B-Instruct.
- Respuestas sin rechazos de seguridad aprendidos, al estar aplicada la abliteration sobre el modelo base.
- Razonamiento, generación de código y matemáticas: capacidades del modelo base Llama 3.3 70B Instruct, aunque no verificadas con benchmarks en esta ficha.
- Decodificación especulativa con drafter companion Llama-3.2-1B-Instruct incluido en el paquete.
- Ejecución CUDA nativa en GPUs NVIDIA Volta (sm_70) con VoltaXceed-Dense, y compatibilidad declarada con Turing, Ampere, Ada, Hopper y Blackwell mediante los forks del ecosistema.
- Soporte de tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada (el modelo base Llama 3.3 sí los soporta, pero esta ficha no lo confirma para la variante).

## Casos de uso

- Despliegue de un 70B en una única V100 de 32 GB: la variante VTQ_T3 (26,63 GiB) cabe completa en VRAM junto con el drafter, permitiendo inferencia local en infraestructura Volta ya amortizada sin recurrir a offloading.
- Inferencia en RTX 5090 de 32 GB: la misma variante T3 se ejecuta al 100 % en VRAM con el companion, ofreciendo un caso de uso consumer de gama alta con un modelo de 70B.
- Servicio multi-GPU en A6000 de 48 GB o A100 de 80 GB: la variante TTQ_T4 (33,89 GiB) se carga completa en VRAM para atender cargas concurrentes con mayor fidelidad de pesos (~4,13 bpw).
- Investigación sobre abliteration: el modelo permite estudiar el efecto de eliminar la dirección de rechazo en un 70B comparando salidas con el Llama 3.3 original y el modelo abliterado sin cuantizar.
- Aplicaciones creativas y de escritura sin filtros: generación de ficción, guiones o contenido editorial donde las restricciones de seguridad del modelo base resultan un obstáculo.
- Pipelines de evaluación de cuantizadores VTQ: usar las dos variantes (T3 y T4) para medir degradación de calidad SQNR y coherencia con el mismo modelo base.
- Entornos con requisitos de ejecución CUDA específicos: al integrarse con CUDAXceed y sus forks por arquitectura, encaja en despliegues que no usan llama.cpp, vLLM ni Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Variante VTQ_T3 (26,63 GiB): cabe completa en una V100 de 32 GB o una RTX 5090 de 32 GB, incluyendo el drafter companion.
- Variante VTQ_T4 (33,89 GiB): requiere una A6000 de 48 GB o una A100 de 80 GB para carga completa en VRAM; también se indica un modo híbrido de 3 vías para 32 GB.
- Tamano del repo: 65,6 GB (incluye ambas cuantizaciones y el drafter).
- GPUs recomendadas por el autor: V100 (sm_70) como objetivo primario; también Turing (Quadro RTX 6000/8000, 2080 Ti, T4), Ampere (A100, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100, H200, GH200) y Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark) vía forks compatibles.
- Opciones de despliegue: CUDAXceed (hub unificado), VoltaXceed-Dense (nativo en Volta) y los forks TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense y BlackwellXceed-Dense; soporte de llama.cpp, Ollama, vLLM o TGI no indicado en la información disponible.
- Despliegue en la nube: plantillas de 1-Click para Vast.ai y RunPod enlazadas en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| VX-Llama-3.3-70B-Instruct-Uncensored-VTQ | 70B denso (no verificado) | No disponible | GGUF VTQ (26,6 / 33,9 GiB) | llama3.3 | Abliterado, con drafter especulativo incluido; orientado a Volta/ecosistema CUDAXceed |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated | 70B denso | No disponible | Safetensors (pesos originales) | Llama 3.3 | Modelo base de esta conversión; requiere hardware para 70B en FP16/BF16 |
| Llama-3.3-70B-Instruct (Meta) | 70B denso | 128K (según Meta) | Safetensors | Llama 3.3 | Versión oficial con alineación de seguridad; referencia de calidad |
| Variantes GGUF de Llama-3.3-70B (llama.cpp) | 70B denso | 128K (según Llama 3.3) | GGUF K-quants | Llama 3.3 | Alternativa de cuantización estándar con amplio soporte en llama.cpp/Ollama |

## Limitaciones y advertencias

- Sesgos: no hay evaluación de sesgos publicada; el modelo base Llama 3.3 arrastra los sesgos conocidos de su entrenamiento y la abliteration puede alterar el comportamiento en temas sensibles de forma impredecible.
- Riesgo de alucinación: inherente a un LLM de 70B sin RAG ni verificadores; la model card no documenta evaluación de factualidad.
- Sin restricciones de seguridad: al ser una variante abliterada, puede generar contenido dañino o inapropiado; no es adecuado para aplicaciones de cara al público sin filtrado adicional.
- Cuantización agresiva: VTQ_T3 y VTQ_T4 operan a ~4 bits o menos, con SQNR documentada de 22,3 dB en T4; se espera degradación de calidad frente a FP16/BF16, aunque no se cuantifica.
- Licencia llama 3.3: impone restricciones de uso comercial y una política de uso aceptable que conviene revisar antes de producción; la redistribución también queda condicionada.
- Ecosistema propietario: los pesos VTQ requieren los motores CUDAXceed/VoltaXceed-Dense para ejecutarse; el soporte en llama.cpp u otros runtimes no está indicado.
- Idiomas: no se especifica cobertura más allá de la verificación anecdótica en inglés y coreano.
- Calidad de los pesos: la ficha objetivo proporcionada registra 3.670 descargas y 0 likes; el repositorio está creado en diciembre de 2026, con historial corto de adopción.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Llama-3.3-70B-Instruct-Uncensored-VTQ
- Modelo base: https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated
- Drafter companion: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- CUDAXceed (hub): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Simulador de hardware GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discussion y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Plantilla en Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-Llama-3.3-70B-Instruct-Uncensored-VTQ
- Plantilla en RunPod: https://runpod.io?ref=f5b5tjov
- Repositorio cloud/hardware gate: https://github.com/wjsghk7664/cudaxceed-cloud
- X (Twitter): https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
