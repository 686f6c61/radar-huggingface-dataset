# karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw

## Resumen
VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw es una cuantización en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B (desarrollado por meta-models), publicada por el usuario karwin7664. Emplea el esquema de cuantización vectorial VTQ (Vector/Texture Quantization) en perfil T4 a 4,125 bits por peso (bpw), diseñado específicamente para GPUs NVIDIA Volta (arquitectura sm_70, como la Tesla V100) y para ejecutarse con el motor VoltaXceed-Dense.

El paquete incluye el backbone de 30.000 millones de parámetros, un borrador especulativo DFlash-2 de 5 capas y dos variantes de la torre de visión (mmproj) de 50 capas. Con esta configuración, el autor reporta que el modelo completo, junto con una caché KV INT8 de 32K tokens, cabe al 100 % en los 16 GB de VRAM de una única Tesla V100 (14,87 de 15,21 GiB), alcanzando hasta 362,9 tok/s en decodificación y 1.462,8 tok/s en prefill. Resulta relevante porque permite ejecutar un modelo de lenguaje y visión de 30B en hardware Volta sin offload de pesos a memoria del sistema, algo crítico dado que estas GPUs carecen de soporte nativo para los formatos de cuantización modernos de llama.cpp (Q4_K o FITQ-128).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (backbone de texto de 30B + torre de visión de 50 capas + borrador especulativo DFlash-2 de 5 capas) |
| Parametros totales | 30B según el autor; metadatos del Hub indican 2.772.159.744 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K tokens (caché KV INT8) |
| Tipos de cuantizacion | VTQ_T4 (4,125 bpw, 22,33 dB SQNR) y VTQ_T5 (mmproj, 28,36 dB SQNR); Q8_0 en el borrador DFlash-2 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (VTQ) |

## Arquitectura y entrenamiento
El modelo es un VLM (pipeline `image-text-to-text`) de arquitectura transformer densa, derivado del modelo base Muse-Glimmer-1.5-30B. La cuantización VTQ_T4 se aplica a todos los pesos del backbone a 4,125 bpw, mapeando directamente a los Tensor Cores FP16 m8n8k4 de Volta. El autor indica que, frente a Q4_K o FITQ-128 en sm_70, VTQ aporta entre un 27 y un 55 % más de velocidad en prefill, entre un 25 y un 35 % más en decodificación y una mayor relación señal-ruido de cuantización (SQNR). Se incluye además un módulo de decodificación especulativa DFlash-2 (5 capas, cuantizado con VTQ_T4 y Q8_0, 1,39 GiB) que acelera la generación junto al backbone.

La torre de visión se distribuye por separado en dos variantes: mmproj VTQ_T5 (28,36 dB, recomendada) y VTQ_T4 (22,30 dB, compacta), ambas de 50 capas. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición, ni si hubo fases de RLHF o DPO. La cuantización VTQ es *calibration-free* según la documentación del repositorio VTQ del autor.

## Capacidades
- Generación de texto y razonamiento (modelo de 30B denso).
- Comprensión de imágenes (image-text-to-text): la torre de visión de 50 capas está incluida en ambos archivos mmproj.
- Decodificación especulativa nativa con el borrador DFlash-2 integrado.
- Contexto de hasta 32K tokens con caché KV en INT8.
- Cuantización optimizada para Tensor Cores FP16 de Volta (sm_70).
- Ejecución en hardware Volta (Tesla V100, Titan V) sin offload de pesos a CPU.
- Soporte de tool calling, agentes, capacidades multilingües y modo thinking: no disponible en la información.

## Casos de uso
- Asistencia sobre hardware antiguo: instituciones con granjas de Tesla V100 de 16 GB pueden desplegar un modelo de 30B con visión sin sustituir el parque de GPU, gracias a la cuantización VTQ_T4 y la compatibilidad nativa con sm_70.
- Procesamiento de documentos con imágenes: la combinación de backbone de texto y torre de visión mmproj permite extraer información de capturas de pantalla, formularios o escaneos en un entorno de contexto de 32K tokens.
- Generación interactiva de alta velocidad: con hasta 362,9 tok/s en decodificación mediante DFlash-2, es adecuado para chatbots o asistentes con latencia muy reducida en V100.
- Procesado por lotes de descripciones de imágenes: el rendimiento de prefill de 1.462,8 tok/s permite clasificar o anotar grandes volúmenes de pares imagen-texto.
- Prototipado de agentes multimodales en entornos académicos: la licencia Apache 2.0 permite uso comercial y distribución sin restricciones propietarias, y el despliegue en una sola GPU de 16 GB reduce el coste de experimentación.
- Inferencia en servidores con restricciones de VRAM: al no requerir offload (0 % de texto offload), se evitan las caídas de rendimiento asociadas a la memoria del sistema.
- Exploración de técnicas de cuantización: el repositorio VTQ y los motores CUDAXceed / VoltaXceed-Dense permiten a investigadores evaluar decodificación especulativa y cuantización vectorial sobre Volta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos rendimientos reportados son de inferencia:

| Metrica | Valor reportado |
|---|---|
| Decodificacion (lossless) | Hasta 362,9 tok/s |
| Prefill puro | Hasta 1.462,8 tok/s |
| VRAM total (texto + DFlash-2 + KV INT8 32K) | 14,87 / 15,21 GiB |
| Texto con offload | 0 % |
| SQNR backbone VTQ_T4 | 22,33 dB |
| SQNR mmproj VTQ_T5 | 28,36 dB |
| SQNR mmproj VTQ_T4 | 22,30 dB |

## Requisitos de hardware
- VRAM estimada: aproximadamente 14,87 GiB para el backbone de texto, el borrador DFlash-2 y una caché KV INT8 de 32K tokens; con mmproj hay que sumar 1,15 GiB (VTQ_T5) o 954 MiB (VTQ_T4).
- Tamaño del repositorio completo: 18,1 GB.
- GPU objetivo principal: Tesla V100 de 16 GB (sm_70); también Titan V. El modelo cabe en una sola GPU de 16 GB sin offload.
- GPU compatibles con otros motores Xceed: Turing (RTX 2080 Ti, T4, Quadro RTX 6000/8000), Ampere (A100, RTX 30), Ada (RTX 40, L40S), Hopper (H100, H200), Blackwell (B200, RTX 50).
- Opciones de despliegue: VoltaXceed-Dense v0.1.1 (binarios Linux x86_64 sm_70) o el hub unificado CUDAXceed; el autor recomienda siempre VTQ nativo sobre Q4_K o FITQ-128 en Volta.
- Latencia y throughput: los valores reportados arriba corresponden a una única Tesla V100 de 16 GB.

## Comparativa con modelos similares
No disponible: la información proporcionada no incluye datos de modelos comparables de la misma categoría (VLMs de 30B cuantizados).

## Limitaciones y advertencias
- No hay datos de benchmarks de calidad (razonamiento, código, matemáticas, visión) que permitan estimar la degradación por cuantización más allá del SQNR reportado.
- Los parámetros totales declarados (30B) no coinciden con los metadatos del Hub (2.772.159.744), lo que conviene verificar antes de planificar el despliegue.
- El rendimiento reportado se ha medido con un motor concreto (VoltaXceed-Dense v0.1.1); otros motores GGUF estándar (llama.cpp, Ollama, vLLM) podrían no soportar VTQ o no aprovechar los Tensor Cores de Volta.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero se heredan los sesgos y riesgos de alucinación del modelo base Muse-Glimmer-1.5-30B, que no está documentado en la información disponible.
- Riesgo de alucinación en tareas de visión y texto sin evaluaciones publicadas: conviene validar en el dominio de aplicación.
- El repositorio contiene una advertencia explícita de no usar Q4_K ni FITQ-128 en Volta, ya que degradan el rendimiento entre un 25 y un 55 % frente a VTQ.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw
- README en coreano: https://huggingface.co/karwin7664/VX-Muse-Glimmer-1.5-30B-VTQ-4.1bpw/blob/main/README.ko.md
- Repositorio CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Repositorio VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Binarios VoltaXceed-Dense v0.1.1 (Linux x86_64 sm_70): https://github.com/wjsghk7664/VoltaXceed-Dense/releases/download/v0.1.1/voltaxceed-dense-v0.1.1-linux-x86_64-sm70.tar.gz
- Herramienta de cuantización VTQ: https://github.com/wjsghk7664/VTQ
- Simulador interactivo de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
