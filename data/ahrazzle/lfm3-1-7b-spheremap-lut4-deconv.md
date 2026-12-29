# ahrazzle/LFM3-1.7B-SphereMap-LUT4-Deconv

## Resumen

LFM3-1.7B-SphereMap-LUT4-Deconv es una cuantizacion de 4 bits del modelo LiquidAI/LFM3-1.7B, publicada por el usuario ahrazzle en Hugging Face. El modelo base es un transformer hibrido de Liquid AI que combina 13 capas de convolucion con compuerta (gated convolutions) y 6 capas de atencion completa junto con 5 capas de atencion deslizante. El checkpoint resultante ocupa 1.304.068.752 bytes e incluye 22.910.464 escalas en FP16.

La propuesta tecnica es un esquema de cuantizacion con tabla de consulta (lookup table, LUT) de 4 bits aplicado a 153 proyecciones lineales, con dos indices de 4 bits por byte y una escala FP16 por cada 64 pesos, lo que da 4,25 bits por peso proyectado. Sobre esa base, el autor reajusta las escalas mediante regresion ridge y refina la normalizacion final, de modo que las probabilidades del siguiente token se acercan al profesor BF16 sin anadir bytes ni operaciones de inferencia extra respecto al baseline de 4 bits.

Su relevancia actual reside en que ofrece una reduccion media del 15,7 % al 23,0 % en la divergencia KL frente al modelo BF16 en cuatro conjuntos de prueba (WikiText-2 y otros), manteniendo tensores BF16 para embeddings, kernel de convolucion y normalizacion, y un coste de inferencia similar al de la cuantizacion base. La carga requiere infraestructura custom (Triton y un loader propio), por lo que no funciona con carga densa estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 13 gated convolutions, 6 capas de atencion completa y 5 de atencion deslizante |
| Parametros totales | 1.018.577.152 (pesos completos segun metadatos del Hub) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (solo se evalua en ventanas cortas, 8x256 y 32x512 tokens) |
| Tipos de cuantizacion | 4 bits con LUT en 153 proyecciones lineales: dos indices de 4 bits por byte, una escala FP16 por cada 64 pesos, 4,25 bits por peso proyectado; tensores BF16 restantes |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`, con terminos de uso comercial) |
| Formato de pesos | safetensors (`model.safetensors`, 1.304.068.752 bytes), con loader propio `lut4.py` |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B (revision `f72dfe953f534820b0cbbbff63b003fd2d43ced5`), una arquitectura hibrida que alterna capas de convolucion con compuerta y capas de atencion (completa y deslizante). El autor no reporta entrenamiento de nuevos pesos, sino una conversion cuantizada y un proceso de calibracion: se mantienen en BF16 el embedding y la cabeza de salida enlazados (tied), los kernel de convolucion y los pesos de normalizacion, mientras que 153 proyecciones lineales se almacenan en formato LUT de 4 bits.

La cuantizacion aplica una transformada de Hadamard con signo por grupo y 16 niveles gaussianos. Las escalas se ajustan por regresion ridge para minimizar el error de proyeccion, compartiendo la eleccion de penalizacion entre proyecciones con la misma entrada. El refinamiento S+R ajusta ademas la normalizacion final. La calibracion emplea 48 ventanas de entrenamiento de WikiText-2 y 16 ventanas de codigo; 48 ventanas sirven para el ajuste, 8 seleccionan la readout y 8 seleccionan S+R por KL media. No se comparte ningun token 8-gram ni fragmento de 64 caracteres con los textos de prueba.

## Capacidades

- Generacion de texto autoregresiva con el pipeline `text-generation`.
- Conversacion multi-turno: el modelo aparece etiquetado como `conversational`.
- Razonamiento aritmetico de corto alcance (evaluado en GSM8K) y conocimiento general y cientifico (evaluado en ARC-Challenge).
- Generacion de codigo (incluye ventanas de codigo en la calibracion).
- Capacidad multilingue: no disponible.
- Tool calling y function calling: no disponible en la informacion.
- Modo thinking o etiquetas think: no disponible.
- Vision o audio: no disponible. Es un modelo exclusivamente de texto.
- Compatible con `endpoints_compatible` segun los tags del Hub, y clasificado como `8-bit` y `4-bit` en los metadatos.

## Casos de uso

- Generacion de texto en entornos con memoria limitada: el checkpoint de 1,3 GB permite desplegar un transformer hibrido de 1.700 millones de parametros en GPU consumer de 4-8 GB de VRAM, util para asistentes locales.
- Prototipado de inferencia conversacional: el modelo esta etiquetado como `conversational`, por lo que puede servir para validar flujos de chat multi-turno antes de migrar a la version BF16.
- Razonamiento aritmetico ligero en produccion: los resultados en GSM8K (PPL 5,89918 en S+R, acuerdo Top-1 del 88,04 %) lo hacen apto para tareas de respuesta corta y resolución de problemas sencillos.
- Respuesta a preguntas sobre conocimiento cientifico y general: el conjunto ARC-Challenge (PPL 12,28857, Top-1 del 87,01 %) indica utilidad en tareas de QA de ciencias.
- Generacion asistida de codigo en desarrollo local: al ser pequeno y cuantizado, puede ejecutarse en portatil con GPU como la RTX 3080 Laptop medida por el autor, integrandose en editores o scripts de autocompletado.
- Evaluacion y reproduccion de investigacion sobre cuantizacion: el repositorio incluye `measurements.json`, `SHA256SUMS`, `test_cpu.py` y `verify_gpu.py`, lo que permite verificar de forma reproducible la divergencia KL frente al profesor BF16.
- Despliegue edge o embebido: el formato LUT con 4,25 bits por peso y los tensores BF16 residuales reducen el footprint, adecuado para dispositivos con 8 GB de VRAM.
- Uso educativo y de evaluacion de licencias: permite comparar el efecto de la cuantizacion en un modelo real bajo la LFM Open License v1.0.

## Benchmarks y rendimiento

Datos reportados por el autor comparando el baseline de 4 bits (A), el ajuste de escalas (S) y el refinamiento completo (S+R) frente al profesor BF16. KL se mide en nats por objetivo; Top-1 es acuerdo con el profesor; Wins cuenta ventanas con KL inferior a A.

| Split | KL A | KL S | KL S+R | Reduccion KL | PPL A | PPL S+R | Top-1 S+R | Wins |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| WikiText-2 8 x 256 | 0.12937624 | 0.10322824 | 0.10118810 | 21,7877 % | 39,83999 | 37,93458 | 81,6406 % | 8/8 |
| WikiText-2 32 x 512 | 0.11288947 | 0.08817002 | 0.08689067 | 23,0303 % | 22,36216 | 21,34933 | 84,5154 % | 32/32 |
| GSM8K 8 x 256 | 0.07690874 | 0.06480508 | 0.06483138 | 15,7035 % | 6,06145 | 5,89918 | 88,0371 % | 7/8 |
| ARC-Challenge 8 x 256 | 0.08068512 | 0.06818389 | 0.06799809 | 15,7241 % | 12,68144 | 12,28857 | 87,0117 % | 8/8 |

Perfil de energia y velocidad (telemetria no controlada en RTX 3080 Laptop GPU, tres pares alternos, 128 pasos de decodificacion en cache tras warmup y 64 tokens de prefill):

| Brazo | tok/s | Potencia media NVML (W) | Energia (J/tok) | Energia (tok/J) | Energia (Wh/run) | Pico (C) |
|---|---:|---:|---:|---:|---:|---:|
| A | 59,737307 | 59,923117 | 1,012759 | 0,987402 | 0,036009 | 67 |
| S+R | 57,640900 | 58,881309 | 1,001981 | 0,998023 | 0,035626 | 66 |

El cambio de velocidad mediano emparejado fue de +0,931178 %. Ademas, las continuaciones greedy coincidieron con los 16 tokens del profesor en 0/8 prompts de GSM8K y 1/8 de ARC para ambos brazos (A y S+R); el autor advierte que estas muestras pequenas no estiman precision de QA, solo acuerdo de secuencia.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 1,3 GB; con tensores BF16 residuales y overhead de ejecucion cabe en 4-6 GB de VRAM en GPU consumer.
- GPU recomendadas: el autor valida en RTX 3080 Laptop GPU; GPU de datacenter como A100 o H100 no estan documentadas en la informacion disponible.
- Cabe en GPU consumer: si, en tarjetas con al menos 4-6 GB de VRAM; no requiere 8 GB completos salvo contexto largo.
- Opciones de despliegue: transformers con soporte nativo de LFM3, PyTorch, Triton y safetensors, junto con el loader `lut4.py` incluido. La carga densa estandar no puede interpretar las matrices empaquetadas. vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput: 57,64 tok/s en S+R y 59,74 tok/s en A en RTX 3080 Laptop GPU, con 128 pasos de decodificacion en cache tras warmup y 64 tokens de prefill.
- Entorno de referencia: Transformers 5.24.0, PyTorch 2.15.0+cu132 y convolucion causal de referencia en PyTorch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-SphereMap-LUT4-Deconv | 1.018.577.152 | No disponible | 4 bits LUT (4,25 bits/peso) | LFM Open License v1.0 | Hugging Face, 0 descargas y 0 likes |
| LiquidAI/LFM3-1.7B (BF16) | ~1.700 millones (segun nombre del modelo) | No disponible | BF16 | LFM Open License v1.0 | Hugging Face, modelo base oficial |
| A (baseline de cuantizacion 4 bits referenciado) | No disponible | No disponible | 4 bits | No disponible | No disponible como repositorio publico en la informacion |
| S (ajuste de escalas referenciado) | No disponible | No disponible | 4 bits | No disponible | No disponible como repositorio publico en la informacion |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion.
- Riesgo de alulacion: es un riesgo general de modelos de 1.700 millones de parametros; el autor no reporta metricas de alucinacion ni tasas de error en QA real (sus muestras de continuacion greedy son demasiado pequenas para estimarlo).
- Limitacion de contexto e idioma: la evaluacion se limita a ventanas cortas (8 x 256 y 32 x 512 tokens); la fidelidad en contexto largo y en otros idiomas permanece sin probar.
- Restricciones de licencia: la LFM Open License v1.0 incluye terminos de uso comercial; el repositorio contiene `LICENSE` y `NOTICE_UPSTREAM_LICENSE.txt` con el texto de la licencia original.
- Dependencia de infraestructura custom: la carga dense estandar no funciona; se requiere `lut4.py` con kernels Triton. Cambios en los kernels o en el hardware pueden afectar el acuerdo bit a bit y los tiempos.
- Verificacion: se recomienda ejecutar `sha256sum -c SHA256SUMS`, `python3 -I -B test_cpu.py` y `python3 -I -B verify_gpu.py` antes de usar en produccion.
- Telemetria de energia no controlada: las mediciones de potencia en portatil estan marcadas con `UNCONTROLLED_LAPTOP_NOT_CLAIMED`; no constituyen una afirmacion de eficiencia controlada y dependen de estado termico, temperatura ambiente, curva de ventilacion y limites dinamicos de potencia.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; el modelo se publico el 2026-12-28 y se actualizo el mismo dia, por lo que carece de validacion comunitaria.
- Precaucion de uso: no se ovidencia esto como un modelo listo para produccion sin evaluaciones adicionales; el autor reconoce que la fidelidad en contexto largo y la eficiencia energetica controlada estan sin probar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/LFM3-1.7B-SphereMap-LUT4-Deconv
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: https://huggingface.co/ahrazzle/LFM3-1.7B-SphereMap-LUT4-Deconv/blob/main/LICENSE
- Loader `lut4.py`: https://huggingface.co/ahrazzle/LFM3-1.7B-SphereMap-LUT4-Deconv/blob/main/lut4.py
- Mediciones `measurements.json`: https://huggingface.co/ahrazzle/LFM3-1.7B-SphereMap-LUT4-Deconv/blob/main/measurements.json
- Repositorio completo (descarga): https://huggingface.co/ahrazzle/LFM3-1.7B-SphereMap-LUT4-Deconv/tree/main
- Paper o blog adicional: no disponible en la informacion proporcionada.
