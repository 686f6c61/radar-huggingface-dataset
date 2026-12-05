# ahrazzle/SilInkling-2.0

## Resumen

SilInkling 2.0 es una release de inferencia bare-metal para el modelo base `thinkingmachines/Inkling-2-Mini`, publicada por ahrazzle (Moissanite Labs / Foundation-0). No es un modelo nuevo entrenado desde cero, sino una reempaquetación cuantizada y optimizada del modelo original: un transformer MoE con 26,39 mil millones de parámetros totales (26,07 B en la parte de texto) y 5,35 B activos en configuración K=3, con 24 capas físicas y un núcleo recurrente de 12 capas (L6..17), 128 expertos enrutados por capa con top-8, y `head_dim = 128`.

El problema que resuelve es el de la eficiencia en memoria y la estabilidad numérica durante la decodificación con caché KV cuantizada. La release introduce una rotación ortogonal exacta `H_8 x Had.16.3` sobre las claves y valores (con `R^T R = I_128`), cuantización Lloyd-Max simétrica calibrada sobre `wikitext-2-raw-v1/validation`, y una corrección del sesgo de paridad en la atención split-KV que reduce el error máximo de logits de `1,055e-3` a `3,529e-05` en B=2. Todo el stack está endurecido para CUDA `sm_86` y CPU Intel `AVX-512`/`AVX2`.

La relevancia actual está en que demuestra que un MoE de ~26 B puede servirse con caché KV de 32K tokens en 6,122 GiB de VRAM estática en una RTX 3080 Laptop de 8 GiB, con 0 B de asignación dinámica durante 1.000 pasos de decodificación y recuperación Passkey Needle del 100% (40/40). Es un caso de ingeniería de sistemas aplicada a inferencia de modelos abiertos, no un checkpoint con benchmarks de calidad publicados por el autor del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo recurrente de 12 capas (L6..17); 24 capas físicas |
| Parametros totales | 26,39 B (26,07 B en texto) |
| Parametros activos | 5,35 B (K=3); 128 expertos enrutados por capa, top-8 |
| Longitud de contexto | 32.768 tokens (T=32.768, K=3); soporta 128K en perfil KV compacto según la model card |
| Tipos de cuantizacion | Pesos en archivo `.slqi` (11,239 GiB / 12,07 GB); KV cuantizada `3bK/3bV` (3,0625 bpw) y `3bK/2bV` (2,5625 bpw); cuantización en lattice A16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (heredada de `thinkingmachines/Inkling-2-Mini`) |
| Formato de pesos | `.slqi` (archivo propietario de pesos cuantizados, 12.067.738.528 B); requiere librería `custom-cuda` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 24 capas físicas, de las cuales las capas L6 a L17 forman un núcleo recurrente de 12 capas que se ejecuta en bucle (`inkling2_loop`). Cada capa enruta hacia 128 expertos con top-8, lo que da 5,35 B parámetros activos sobre 26,39 B totales en K=3. El modelo usa `head_dim = 128` y `use_value_norm_no_gamma = true`, sin tensores `k_bias` en la parte de texto.

El trabajo de esta release no es de entrenamiento, sino de cuantización e inferencia. La innovación principal es la transformación ortogonal de entradas planas `R = (1/√128)(H_8 ⊗ I_16) diag(s) (I_8 ⊗ Had.16.3) diag(d)`, aplicada a cada vector de clave y valor de dimensión 128 antes de cuantizar. Los centroides Lloyd-Max simétricos se calibran estrictamente sobre `wikitext-2-raw-v1/validation`, sin mirar el conjunto de evaluación. Además, la proyección `W_o` del núcleo recurrente (168 tensores en BF16) se descompone en tres términos de mantisa (`a_hi + a_mid + a_lo`) para alcanzar precisión FP32 de 24 bits sin cargas de peso adicionales, y el merge de online-softmax entre tiles split-KV se hace en FP64. No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, ni si hubo RLHF/DPO).

## Capacidades

- Generación de texto en inglés, con modo de razonamiento recurrente a través del núcleo de 12 capas en bucle.
- Recuperación de información en contexto largo: 100% (40/40) en Passkey Needle con L=1024/2048 y 5 profundidades, en ambos perfiles de KV cuantizada.
- Ejecución de decodificación autoregresiva con caché KV cuantizada de 32K tokens en 6,122 GiB de VRAM estática.
- Verificación de integridad numérica mediante Freivalds sobre GF(2^61-1) (64/64 exactos) y trampas de seguridad SECDED/IRIS/AVX.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Despliegue de inferencia en GPU de consumo: el stack cabe en una RTX 3080 Laptop de 8 GiB con 6,122 GiB de VRAM estática para T=32.768, lo que permite servir un MoE de 26 B en hardware de portátil sin swap de memoria.
- Procesamiento de documentos largos en inglés: con 32K tokens de contexto y recuperación Passkey del 100%, es adecuado para resumen y extracción sobre contratos, informes o artículos que no caben en ventanas de 4K-8K.
- Evaluación de técnicas de cuantización KV: los perfiles `3bK/3bV` y `3bK/2bV` con métricas de paridad FP32 documentadas sirven como banco de pruebas reproducible para investigadores que comparan esquemas de cuantización de caché.
- Servicio de chat multi-turno con latencia controlada: a B=16 K=3 alcanza 134,07 tok/s en la GPU de referencia, suficiente para atender varias sesiones concurrentes en un solo dispositivo.
- Verificación de integridad en pipelines críticos: las trampas SECDED/IRIS/AVX y la verificación Freivalds permiten detectar corrupción numérica en producción antes de devolver una respuesta.
- Investigación en arquitecturas recurrentes: el núcleo L6..17 en bucle con split-KV y merge FP64 es un caso de estudio para quienes trabajan en modelos con capas recurrentes y atención de ventana deslizante.
- Prototipado en CPU con AVX-512: el pool de expertos fríos en CPU con transposición AVX2 16x16 y protección de saturación VPMADDUBSW permite ejecutar parte del modelo fuera de la GPU.

## Benchmarks y rendimiento

Los datos disponibles son métricas de sistemas y paridad numérica medidas en vivo sobre RTX 3080 Laptop (8 GiB, sm_86) + Intel Core i9-11900H, no benchmarks de calidad estándar del modelo base.

| Metrica | Resultado |
|---|---|
| Paridad FP32, B=1 | 1,371e-05 |
| Paridad FP32, B=2 (pos=0..259) | 3,529e-05 (mejora 29,9x desde 1,055e-3) |
| Paridad FP32, B=1 (pos=0..1030, dist>=1024) | 8,392e-05 (cos = 1,0000000) |
| Paridad FP32, B=16 (top-1) | 2,131e-04 (16/16) |
| Passkey Needle (L=1024/2048, 5 profundidades) | 100,00% (40/40) en ambos perfiles KV |
| WT2 (delta nats) | +0,0124 |
| Countdown (delta nats) | +0,0009 |
| GSM8K (delta nats, 3bK/3bV vs FP32 KV) | +0,0258 (0,0058 por encima del objetivo +0,02) |
| Throughput B=1 K=3, KV cuantizada | 36,47 tok/s (cold_stall = 0,3439) vs 39,34 tok/s con KV FP32 |
| Throughput B=16 K=3, KV cuantizada | 134,07 tok/s (+11,0% sobre 120,74 tok/s con KV FP32 en la misma ejecución) |
| VRAM estática, T=32.768 | 6,122 GiB (0 B de asignación dinámica en 1.000 pasos) |
| Caché KV 32K, perfil 3bK/3bV | 226,62 MiB (237.633.536 B); 5,2245x vs BF16 |
| Caché KV 32K, perfil 3bK/2bV | 189,62 MiB (198.836.224 B); 6,2439x vs BF16 |
| Caché KV 128K, perfil 3bK/2bV | 681,62 MiB |
| SASS sm_86 | 40 kernels principales / 141 bench / 141 shared, <=48 registros, 0 B spill, 0 LDL/STL |
| Verificación Freivalds GF(2^61-1) | 64/64 exactos |

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K absoluto) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6,122 GiB estáticos para T=32.768 con el archivo `.slqi` de 12,07 GB; el perfil KV compacto 3bK/2bV permite 128K en 681,62 MiB adicionales.
- GPU de referencia: NVIDIA GeForce RTX 3080 Laptop (8 GiB, sm_86). El stack está compilado y verificado para `sm_86`; no se documentan otros targets CUDA.
- Cabe en GPU de consumo: sí, en RTX 3080 Laptop de 8 GiB y previsiblemente en cualquier GPU Ampere o superior con al menos 8 GiB, aunque solo se ha validado en la configuración citada.
- CPU: requiere Intel con AVX-512 y AVX2 para el pool de expertos fríos (verificado en Core i9-11900H).
- Opciones de despliegue: el modelo usa la librería `custom-cuda` y el formato `.slqi`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 36,47 tok/s a B=1 K=3 con KV cuantizada y 134,07 tok/s a B=16 K=3; el objetivo de 155 tok/s en portátil no se alcanza.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SilInkling 2.0 | 26,39 B totales / 5,35 B activos | 32K (128K en KV compacto) | Apache 2.0 | Hugging Face, librería custom-cuda |
| thinkingmachines/Inkling-2-Mini | 26,39 B totales / 5,35 B activos | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| ahrazzle/SilInkling-1.0 | 26,39 B totales / 5,35 B activos | no disponible | Apache 2.0 | Hugging Face (release previa) |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento frente a alternativas de la misma categoría; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Solo se declara inglés como idioma soportado; no hay evidencia de capacidades multilingües.
- El GSM8K con KV cuantizada 3bK/3bV empeora +0,0258 nats frente a KV FP32, 0,0058 por encima del objetivo de +0,02 declarado por el autor; es una degradación medible en razonamiento matemático.
- El throughput a B=1 K=3 con KV cuantizada (36,47 tok/s) es inferior al de KV FP32 (39,34 tok/s), con un `cold_stall` de 0,3439; la cuantización KV no siempre compensa en latencia.
- El rendimiento a B=16 K=3 (134,07 tok/s) queda por debajo del objetivo de 155 tok/s fijado para la GPU de portátil de referencia.
- El stack está verificado únicamente en `sm_86` y AVX-512; no hay garantías en otras arquitecturas ni en GPUs sin AVX-512 en CPU.
- Depende de una librería `custom-cuda` y un formato de pesos propietario (`.slqi`), lo que limita la portabilidad frente a safetensors o GGUF.
- Riesgo de alucinación: no cuantificado en la información disponible; no hay benchmarks de veracidad publicados.
- Sesgos conocidos: no documentados en la información proporcionada.
- Uso comercial: permitido por Apache 2.0, pero conviene revisar la licencia del modelo base enlazada por el autor antes de desplegar.
- El autor reporta de forma transparente los tres puntos donde no alcanza los objetivos (GSM8K, throughput B=1 y B=16), lo que debe tenerse en cuenta al planificar producción.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SilInkling-2.0
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Release previa: https://huggingface.co/ahrazzle/SilInkling-1.0
- Colección Best in Class (Custom Stack): https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Repositorio GitHub (Moissanite Labs / silqing): https://github.com/Moissanite-Labs/silqing
- Licencia del modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/LICENSE
