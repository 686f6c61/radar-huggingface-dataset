# karwin7664/VX-NemoChonk-Nano-95B-VTQ-4.2bpw

## Resumen

VX-NemoChonk-Nano-95B-VTQ-4.2bpw es una cuantizacion GGUF v3 en formato VTQ 1.0 (Volta Tensor-Core Lattice Quantization) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario karwin7664. El modelo base es un Mixture-of-Experts de Mistral 5 Nano Preview con 95,2B parametros totales, 6,7B activos y 1M de contexto. Esta conversion, de 52,00 GB (4,37 bpw efectivos) repartidos en tres shards, esta disenada especificamente para GPU NVIDIA Volta (sm_70: Tesla V100 y Titan V) mediante el motor de inferencia VoltaXceed.

La relevancia de esta ficha radica en que demuestra una via de despliegue de un MoE de ~95B en hardware Volta de hace varias generaciones, algo que el formato MXFP4 original no permite de forma nativa. La cuantizacion se realiza sin dataset de calibracion, decodificando directamente los bloques MXFP4 del modelo original a bloques VTQ de 128 elementos, con una relacion senal-ruido de cuantizacion (SQNR) medida de 22,31 dB frente a la fuente. Incluye ademas sidecars para decodificacion especulativa (MTP) y un codificador de vision Pixtral en BF16 sin perdida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixto de Expertos (MoE) con atencion GDP/DSA, estado SSM y Wide Residual; arquitectura GGUF `mistral5` |
| Parametros totales | 95,2B en el modelo base; 1.669.615.616 parametros de pesos reportados en metadatos del Hub |
| Parametros activos | 6,7B (MoE, 512 expertos enrutados por capa en 28 capas) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | VTQ 1.0 (`VTQ_T4` up / `VTQ_T4` down, bloques de 128 elementos), `Q8_0` en proyecciones densas, `F32`/`BF16` sin cuantizar en tensores sensibles |
| Idiomas soportados | en, ko, fr, de, es, ja, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | GGUF v3 con tipos de tensor VTQ nativos (64..69), mas sidecars GGUF (MTP y vision) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE de Mistral 5 con 40 bloques decodificadores y 1.048 tensores en el nucleo. Cada una de las 28 capas MoE principales contiene 512 expertos enrutados (90,19B parametros en total), a los que se suma una capa MoE adicional para el cabezal MTP de 3,22B. La arquitectura combina atencion densa con mecanismos GDP y DSA, estado SSM (con `ssm_conv1d` y `ssm_a`), y tensores de Wide Residual de tres flujos. El tokenizador es Tekken v15, con 262.144 tokens de vocabulario y 532.391 fusiones BPE, acompanado de la plantilla de chat `Mistral-v15-Reasoning.jinja`.

La cuantizacion VTQ 1.0 se aplica sin calibracion: los bloques MXFP4 originales se decodifican en GPU Volta a bloques VTQ canonicos de 128 elementos. Las proyecciones densas (`token_embd`, `output`, `attn_q/k/v/o/gate`, FFN densa, `shared_experts`, `ffn_routed_down/up`) pasan a Q8_0 con un SQNR medio de 45,28 dB. Los tensores de control, enrutamiento, indexacion, estado SSM y Wide Residual se preservan sin cuantizar en F32 o BF16. Se incluyen dos sidecars: un cabezal MTP de 1,75 GB (27 tensores) para decodificacion especulativa y un codificador de vision Pixtral BF16 de 3,34 GB (276 tensores sin perdida).

## Capacidades

- Generacion de texto y razonamiento conversacional multilingue en siete idiomas (en, ko, fr, de, es, ja, zh).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante el codificador de vision Pixtral incluido como sidecar.
- Decodificacion especulativa con cabezal MTP de 3 tokens, orientada a reducir la latencia en inferencia autoregresiva.
- Razonamiento multi-paso mediante la plantilla de chat `Mistral-v15-Reasoning.jinja` (etiquetas think).
- Capacidades de MoE con 512 expertos enrutados por capa, lo que permite activar solo 6,7B parametros por token.
- No se documenta en la informacion disponible soporte explicito de tool calling o function calling.

## Casos de uso

- Inferencia de un MoE de 95B en infraestructura Volta existente: permite ejecutar un modelo de gran escala en 4x V100-16GB o 2x V100-32GB, aprovechando los kernels Direct-HMMA de VoltaXceed, sin necesidad de migrar a Ampere o Hopper.
- Atencion al cliente multilingue: la ventana de 1M tokens permite mantener conversaciones multi-turno muy largas con historial extenso en siete idiomas, manteniendo un coste de activacion de solo 6,7B parametros por token.
- Analisis de documentos e imagenes: el codificador de vision Pixtral BF16 permite tareas de image-text-to-text, como extraccion de informacion de capturas o documentos escaneados combinada con razonamiento textual.
- Generacion de codigo y razonamiento tecnico: el modo de razonamiento de la plantilla Mistral-v15-Reasoning y el contexto de 1M tokens son adecuados para tareas de analisis de repositorios completos o generacion de codigo con contexto extenso.
- Despliegue en entornos con presupuesto de VRAM ajustado: la cuantizacion a 4,37 bpw reduce el peso a 52 GB, unos 11 GB menos que la version MXFP4, lo que facilita el alojamiento en nodos de 64 GB.
- Servicio de decodificacion especulativa de baja latencia: el sidecar MTP de 1,75 GB permite acelerar la generacion en escenarios interactivos donde la latencia por token es critica.
- Investigacion sobre cuantizacion sin calibracion: el formato VTQ 1.0 y su codec abierto sirven como referencia para estudiar conversiones directas MXFP4 a formatos de red tensorial en arquitecturas Volta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento reportados son las metricas de calidad de cuantizacion (SQNR) frente a la fuente MXFP4:

| Metrica | Valor |
|---|---|
| SQNR expertos enrutados (up / down) | 22,31 / 22,31 dB |
| SQNR proyecciones densas Q8_0 (media) | 45,28 dB |
| Tamano nucleo | 52,00 GB (48,43 GiB, 4,37 bpw) |
| Tamano sidecar MTP | 1,75 GB |
| Tamano codificador de vision | 3,34 GB |

## Requisitos de hardware

- VRAM estimada: 64 GB para el nucleo de 52 GB mas sidecars y overhead; configuracion recomendada de 4x V100-16GB o 2x V100-32GB.
- GPU recomendadas: Tesla V100 (16 GB o 32 GB) y Titan V, al ser las unicas con soporte nativo sm_70 para los kernels VTQ de VoltaXceed.
- No cabe en GPU consumer moderna con soporte CUDA estandar, ya que el motor VoltaXceed esta disenado para sm_70 y llama.cpp upstream no decodifica los tipos de tensor VTQ.
- Opciones de despliegue: exclusivamente VoltaXceed (motor de inferencia del autor); no compatible con vLLM, TGI, Ollama ni llama.cpp estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| VX-NemoChonk-Nano-95B-VTQ-4.2bpw | 95,2B totales / 6,7B activos | 1M | VTQ 1.0 (4,37 bpw) | mistral-5-ecosystem-open-weight-license | 64 GB Volta (4x V100-16GB) |
| VX-NemoChonk-Nano-95B-VTQ-3.4bpw | 95,2B / 6,7B | 1M | VTQ 1.0 (3,66 bpw) | misma licencia | 48 GB Volta (3x V100-16GB) |
| VX-NemoChonk-Nano-95B-VTQ-5.1bpw | 95,2B / 6,7B | 1M | VTQ 1.0 (5,32 bpw) | misma licencia | 80-96 GB Volta |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | 1M | MXFP4 nativo | misma licencia | GPU con soporte MXFP4 |

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona con el motor VoltaXceed; llama.cpp upstream y otros motores no decodifican los tipos de tensor VTQ (64..69).
- Hardware limitado a sm_70: no se puede ejecutar en Ampere, Hopper ni en GPU consumer modernas sin adaptacion del motor.
- La cuantizacion a 4,37 bpw introduce perdidas medibles (SQNR de 22,31 dB en expertos), por lo que la calidad puede degradarse frente al modelo base en tareas sensibles.
- Es un modelo "Preview" del modelo base, por lo que su estabilidad y calidad final no estan garantizadas.
- Licencia "other" (mistral-5-ecosystem-open-weight-license): es necesario revisar el archivo LICENSE.md para conocer las restricciones de uso comercial antes de desplegar en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala; no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- El soporte de tool calling y function calling no esta documentado, lo que limita su uso directo en pipelines de agentes sin adaptacion.
- Los datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) no estan disponibles, por lo que no se puede verificar el rendimiento real frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-4.2bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio VTQ: https://github.com/wjsghk7664/VTQ
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Licencia: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-4.2bpw/blob/main/LICENSE.md
- Escalon VTQ-2.2bpw: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-2.2bpw
- Escalon VTQ-3.4bpw: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-3.4bpw
- Escalon VTQ-5.1bpw: https://huggingface.co/karwin7664/VX-NemoChonk-Nano-95B-VTQ-5.1bpw
