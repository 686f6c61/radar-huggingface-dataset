# IteraCompute/Sico-GUI-4B-MXFP4

## Resumen

Sico-GUI-4B-MXFP4 es una cuantización en formato OCP MXFP4 de microsoft/Sico-GUI-4B, un agente GUI multimodal de 4B parámetros orientado a control de dispositivos Android. Lo publica IteraCompute, que parte del checkpoint original de Microsoft (licencia MIT) y lo comprime con `compressed-tensors` (`mxfp4-pack-quantized`, group_size 32, escalas E8M0) para reducir el peso en safetensors de 8,46 GiB en BF16 a 3,58 GiB, un 57,7 % menos.

El modelo base está construido sobre Qwen/Qwen3.5-4B, con un backbone de lenguaje híbrido que combina capas de atención con Gated DeltaNet (estado recurrente), un encoder de visión de 297 tensores y embeddings atados de 248.320 tokens. La cuantización busca hacer viable un agente GUI multimodal en GPUs de 8-12 GB, donde el BF16 queda muy justo al acumular capturas de pantalla en la caché KV.

Su relevancia ahora es doble: por un lado, demuestra que es posible cuantizar a 4 bits con escalas por bloque de 32 elementos manteniendo SQNR medio de 18,974 dB; por otro, exporta kernels nativos W4A4 FP4 en Blackwell y W4A16 Marlin en Ampere/Ada/Hopper, además de ROCm, lo que amplía el despliegue a hardware muy diverso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención + Gated DeltaNet) con encoder de visión, base Qwen3.5-4B |
| Parametros totales | 4B (según nombre del modelo y model card; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (OCP MXFP4, `mxfp4-pack-quantized`, group_size 32, escalas E8M0 uint8); capas protegidas en BF16 |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (`compressed-tensors`), librería vllm |

## Arquitectura y entrenamiento

El modelo base, microsoft/Sico-GUI-4B, es un agente GUI multimodal de 4B parámetros entrenado mediante Data-Model Co-Evolution sobre Qwen/Qwen3.5-4B. La arquitectura combina atención clásica con capas Gated DeltaNet, un mecanismo de estado recurrente que reduce el coste de memoria en secuencias largas, algo relevante para trayectorias multi-pantalla. Incluye un encoder de visión con 297 tensores (`model.visual.*`) y embeddings atados de 248.320 tokens.

La versión MXFP4 no reentrena el modelo: solo cuantiza 200 matrices del backbone de lenguaje a 4 bits con búsqueda de escala E8M0 entre tres candidatos por bloque de 32 elementos, minimizando el error cuadrático de reconstrucción (RMSE aproximado del 11,25 %). Se preservan íntegramente en BF16 el encoder de visión, las 24 compuertas de estado Gated DeltaNet (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`, `norm`), los embeddings atados y las RMSNorms. El resultado son 1,76 GiB de pesos cuantizados más 1,81 GiB de tensores BF16 protegidos.

## Capacidades

- Generación de texto y razonamiento multimodal con entrada de imagen y texto (pipeline `image-text-to-text`).
- Agente GUI para Android: interpretación de capturas de pantalla y generación de acciones sobre la interfaz.
- Computer-use y mobile-agent: planificación de trayectorias de varios pasos sobre pantallas.
- Soporte multilingüe limitado a inglés y chino.
- Integración con vLLM para servir el modelo con kernels Marlin y FP4 nativos.
- Capacidad conversacional multi-turno (etiqueta `conversational`).
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede leer capturas de pantalla y emitir acciones (toques, deslizamientos, escritura) para recorrer flujos de UI, aprovechando su condición de agente GUI entrenado específicamente para móvil.
- Asistentes de accesibilidad en dispositivos: con 3,58 GiB de pesos, cabe en GPUs de 8-12 GB y puede ejecutarse junto a otras tareas del sistema para guiar a usuarios con discapacidad visual mediante descripción de pantalla y sugerencia de acciones.
- RPA móvil en entornos controlados: sustituir scripts frágiles basados en coordenadas por un agente que interpreta la pantalla, reduciendo el mantenimiento cuando cambia la UI.
- Investigación en agentes computer-use: servir el modelo con vLLM en Blackwell o Ampere para evaluar trayectorias multi-pantalla con contexto largo, gracias a las capas DeltaNet que reducen el coste de estado.
- Despliegue en estaciones de trabajo con RTX 4090 o RTX 5090: la cuantización MXFP4 con kernels Marlin W4A16 o FP4 W4A4 permite inferencia local de un agente multimodal sin recurrir a la nube.
- Evaluación comparativa de cuantizaciones: al existir una versión hermana NVFP4 (3,68 GiB, SQNR 20,456 dB), este repo sirve para medir el compromiso entre cobertura de hardware (ROCm, Ampere, Ada, Hopper, Blackwell) y fidelidad numérica.
- Prototipado de agentes de atención al cliente sobre apps móviles: el modelo puede gestionar conversaciones multi-turno con imágenes de pantalla como entrada, aunque el contexto máximo no está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| SQNR medio (lineal) | 18,974 dB |
| SQNR mínimo | 18,64 dB |
| RMSE aproximado | 11,25 % |
| Peso en safetensors (MXFP4) | 3,58 GiB |
| Peso en safetensors (NVFP4, versión hermana) | 3,68 GiB (SQNR 20,456 dB) |
| Peso en safetensors (BF16, base) | 8,46 GiB |
| Reducción frente a BF16 | 57,7 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 3,58 GiB en pesos; con caché KV para trayectorias multi-pantalla, el rango práctico es de 8-12 GB según la model card.
- GPU recomendadas: Blackwell (RTX 50-series, B200) con kernels W4A4 FP4 nativos; Ampere/Ada/Hopper (RTX 3090, RTX 4090, A100, L40S, H100) con kernels Marlin W4A16; AMD Instinct con ROCm.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 5090 según los tags del repositorio; también en GPUs de 8 GB con margen limitado para la caché KV.
- Opciones de despliegue: vLLM es la librería declarada (`library_name: vllm`) y la única soportada explícitamente por el formato `compressed-tensors`; no se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso en disco | Licencia | Hardware soportado |
|---|---|---|---|---|---|
| microsoft/Sico-GUI-4B (BF16) | 4B | no disponible | 8,46 GiB | MIT | 12-16 GB, muy justo con caché KV multi-pantalla |
| IteraCompute/Sico-GUI-4B-NVFP4 | 4B | no disponible | 3,68 GiB | MIT | NVIDIA Blackwell (SQNR 20,456 dB) |
| IteraCompute/Sico-GUI-4B-MXFP4 (este) | 4B | no disponible | 3,58 GiB | MIT | Blackwell W4A4, Ampere/Ada/Hopper Marlin W4A16, AMD ROCm (SQNR 18,974 dB) |

No se dispone de datos de benchmarks de tareas para comparar con otros agentes GUI de 4B, por lo que la comparativa se limita a las tres variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad numérica: SQNR medio de 18,974 dB frente a 20,456 dB de la versión NVFP4, con un RMSE aproximado del 11,25 % en las matrices cuantizadas.
- El modelo solo cubre inglés y chino; no hay soporte documentado de español ni de otros idiomas.
- La longitud de contexto no está especificada en la información disponible, lo que impide planificar trayectorias largas con garantías.
- El despliegue está atado a vLLM y al formato `compressed-tensors`; no hay pesos GGUF ni soporte documentado para llama.cpp u Ollama.
- Al ser un agente GUI, los errores de interpretación de pantalla pueden traducirse en acciones incorrectas sobre el dispositivo; en producción conviene sandbox y confirmación humana en operaciones sensibles.
- Riesgo de alucinación no evaluado en la información disponible; no hay benchmarks de tareas que lo cuantifiquen.
- La licencia MIT permite uso comercial, pero el modelo base es de Microsoft y conviene revisar las condiciones del repositorio original.
- El recuento de parámetros no está verificado y no debe inferirse de él el tamaño de pesos ni la VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Sico-GUI-4B-MXFP4
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Versión hermana NVFP4: https://huggingface.co/IteraCompute/Sico-GUI-4B-NVFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
