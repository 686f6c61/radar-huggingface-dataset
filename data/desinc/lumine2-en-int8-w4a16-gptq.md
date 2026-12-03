# DeSinc/Lumine2-EN-INT8-W4A16-GPTQ

## Resumen

Lumine2-EN-INT8-W4A16-GPTQ es una cuantización mixta del modelo multimodal Lumine2-EN desarrollado por LumineResearch, publicada por el usuario DeSinc. El modelo base es un sistema image-text-to-text orientado a agentes autónomos que juegan videojuegos de PC en tiempo real, construido sobre una arquitectura denominada qwen3_5 (etiquetada como qwen3.5 en los tags) con 7.276.269.920 parámetros totales. Esta versión cuantizada reduce el checkpoint a 7,32 GB combinando INT4 W4A16-GPTQ en las MLP del LLM con INT8 por canal en el resto de componentes.

El objetivo declarado de esta publicación es permitir la inferencia en tiempo real en GPUs de consumo con 12 GB o más de VRAM (Ampere SM80/SM86 como RTX 3080 Ti y 3090, Ada RTX 4070 en adelante y Blackwell RTX 50), sin necesidad de hardware de gama profesional como H100 o RTX 5090. El autor reporta un consumo en tiempo de ejecución de aproximadamente 10,2 GB de VRAM incluyendo Windows y el propio juego, con contexto completo de 32K y caché KV en BF16.

La relevancia de esta ficha radica en que documenta un caso poco habitual: una cuantización agresiva con puerta de calidad verificada (100 % de coincidencia Top-1 y Top-5 frente a la referencia BF16, divergencia KL de 0,04789) sobre un modelo de agente visual en tiempo real. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas Gated DeltaNet y atención (etiquetada qwen3_5 / qwen3.5), encoder de visión ViT de 27 bloques y capa MTP de decodificación especulativa |
| Parametros totales | 7.276.269.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (contexto completo soportado en tiempo de ejecución según la model card) |
| Tipos de cuantizacion | INT4 W4A16-GPTQ (group_size=128) en MLP del LLM; INT8 por canal simétrico en Gated DeltaNet y atención; INT8 en embed_tokens y lm_head; INT8 en encoder de visión; INT8 en capa MTP |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint GPTQ) |
| Tamano del checkpoint | 7,32 GB |
| VRAM en ejecucion | ~10,2 GB con contexto 32K, caché KV BF16 y offload de embed_tokens en host pinned |
| Calibracion | 96 secuencias, GPTQ con inversa de Hessiana por Cholesky y recorte de escala MSE (mean_mlp_sqnr_db = 17,48 dB) |
| Puerta de calidad vs BF16 | 100,0 % Top-1, 100,0 % Top-5, KL = 0,04789 |
| Hardware objetivo | GPUs NVIDIA de consumo con 12 GB+ (Ampere SM80/SM86, Ada, Blackwell) |

## Arquitectura y entrenamiento

El modelo base Lumine2-EN emplea una arquitectura híbrida que combina capas Gated DeltaNet con capas de atención clásicas a lo largo de sus 32 capas, un encoder de visión basado en ViT con 27 bloques más un módulo merger y pos_embed, y una capa MTP (Multi-Token Prediction) que actúa como borrador para decodificación especulativa. Esta combinación está diseñada para reducir el coste de atención en contextos largos y acelerar la generación, algo crítico en un agente que debe reaccionar en tiempo real a fotogramas de juego.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO sobre el modelo base. Lo que sí se documenta con precisión es el proceso de cuantización: las MLP de las 32 capas se cuantizan a INT4 con GPTQ group_size=128 usando 96 secuencias de calibración, inversa de Hessiana por Cholesky y recorte de escala por MSE; el resto de componentes (Gated DeltaNet, atención, embeddings, lm_head, encoder de visión y capa MTP) se mantienen en INT8 por canal. El autor reporta una SNR media de las MLP de 17,48 dB y una coincidencia del 100 % en Top-1 y Top-5 frente a la referencia BF16, lo que sugiere que la pérdida de calidad es despreciable en la práctica para la tarea objetivo.

## Capacidades

- Generación de texto conversacional en inglés con soporte de contexto largo (hasta 32K tokens).
- Comprensión de imágenes (image-text-to-text) mediante encoder ViT, orientada a la interpretación de fotogramas de videojuegos.
- Actuación como agente autónomo en tiempo real: el modelo observa la pantalla y emite acciones de control (teclado y ratón) a través del motor de servicio del repositorio del autor.
- Decodificación especulativa mediante capa MTP, pensada para reducir la latencia en bucles de agente.
- Integración con un panel de control web y un motor de servicio propios (repositorio GitHub de DeSinc) que gestiona la captura de ventana, el envío de entradas y las pausas de seguridad.
- Pausa automática ante movimiento físico del ratón, salida de la ventana del juego o Alt+Tab, y parada inmediata con Ctrl+F12.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso genérico más allá del bucle de agente de juego.

## Casos de uso

- Agente autónomo de juego en PC: el modelo interpreta fotogramas de la ventana del juego y emite entradas de teclado y ratón en un bucle de tiempo real; su contexto de 32K y la capa MTP permiten mantener memoria de la partida y baja latencia en GPUs de 12 GB.
- Automatización de pruebas de jugabilidad: un equipo de QA puede ejecutar sesiones repetidas con el agente para detectar bloqueos, colisiones o comportamientos anómalos sin intervención humana, aprovechando la pausa automática al mover el ratón.
- Investigación en agentes visuales: sirve como banco de pruebas reproducible para estudiar políticas de acción basadas en píxeles, con un checkpoint de 7,32 GB que cabe en una sola GPU de consumo.
- Generación de datos sintéticos de interacción: el agente puede registrar trayectorias (fotograma, acción, resultado) para entrenar o evaluar otros modelos de agente.
- Demostraciones y docencia: el panel de control de un clic en Windows/WSL2 facilita montar una demo funcional de un agente multimodal en un portátil con RTX 4070 o superior.
- Evaluación de cuantizaciones: al publicarse la puerta de calidad frente a BF16, el checkpoint es útil para comparar el impacto de INT4/INT8 en tareas de percepción visual y control en tiempo real.
- Prototipado de asistentes visuales de escritorio: la combinación de encoder ViT y contexto largo permite experimentar con asistentes que describen o comentan lo que ocurre en pantalla, aunque el modelo está optimizado para juego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). El autor únicamente reporta métricas de fidelidad de la cuantización frente a la referencia BF16:

| Metrica | Valor |
|---|---|
| Top-1 agreement vs BF16 | 100,0 % |
| Top-5 agreement vs BF16 | 100,0 % |
| Divergencia KL vs BF16 | 0,04789 |
| SNR media de MLP (mean_mlp_sqnr_db) | 17,48 dB |
| VRAM en ejecucion (32K contexto) | ~10,2 GB |

## Requisitos de hardware

- VRAM estimada: ~10,2 GB en ejecución con contexto de 32K, caché KV en BF16 y offload de embed_tokens a host pinned (ahorra ~1,02 GB sin pérdida de calidad reportada).
- GPUs recomendadas: NVIDIA Ampere SM80/SM86 (RTX 3080 Ti, RTX 3090), Ada (RTX 4070 y superiores) y Blackwell (RTX 50). El autor indica explícitamente que no se requiere RTX 5090 ni H100.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más de VRAM; los kernels Triton del repositorio están adaptados a Ampere y arquitecturas posteriores.
- Opciones de despliegue: motor de servicio propio del repositorio DeSinc/Lumine2 con kernels Triton y panel de control web; arranque mediante `Start-Lumine2.bat` en Windows 10/11 con WSL2 o mediante `server/start_ampere.sh` en Linux/WSL2. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras concretas de tokens por segundo ni de latencia por fotograma; el diseño apunta a inferencia en tiempo real con decodificación especulativa MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| DeSinc/Lumine2-EN-INT8-W4A16-GPTQ | 7,28 B | 32K | Apache 2.0 | safetensors GPTQ, motor propio | Cuantización mixta INT4/INT8 para 12 GB VRAM |
| LumineResearch/Lumine2-EN | no disponible | no disponible | Apache 2.0 | safetensors (BF16) | Modelo base sin cuantizar; requiere más VRAM |
| Alternativas de agente visual de tamaño similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información sobre otros modelos de agente visual en tiempo real con los que establecer una comparación cuantitativa fiable; los datos de benchmarks del modelo base tampoco se han publicado en la documentación consultada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Dominio restringido: está diseñado y optimizado para control de videojuegos de PC; su uso como asistente visual general no está validado.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual fuera del dominio de juego; en tareas abiertas puede generar descripciones o acciones incorrectas.
- Sesgos: no se publica información sobre sesgos del modelo base ni sobre la composición del dataset de entrenamiento.
- Dependencia de hardware: los kernels Triton del repositorio están adaptados a Ampere y posteriores; GPUs más antiguas (Turing o anteriores) no están soportadas según la model card.
- Dependencia de software: el flujo principal asume Windows 10/11 con WSL2 y Python 3.13; en Linux puro solo se documenta el arranque manual por CLI.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar la atribución a LumineResearch y revisar las condiciones del modelo base.
- Métricas de calidad limitadas: la puerta de calidad (100 % Top-1/Top-5) se mide frente a la referencia BF16 en el conjunto de calibración, no frente a benchmarks externos; no equivale a una evaluación de capacidad.
- Madurez: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/DeSinc/Lumine2-EN-INT8-W4A16-GPTQ
- Modelo base: https://huggingface.co/LumineResearch/Lumine2-EN
- Repositorio GitHub del motor y panel de control: https://github.com/DeSinc/Lumine2
- Perfil del autor en Hugging Face: https://huggingface.co/DeSinc
- Perfil de LumineResearch en Hugging Face: https://huggingface.co/LumineResearch
