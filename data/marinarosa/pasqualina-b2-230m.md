# marinarosa/pasqualina-b2-230m

## Resumen

Pasqualina B2 230M es un modelo de corrección gramatical de errores (GEC) ajustado sobre `LiquidAI/LFM2.5-230M` por Marina Rosa (`marinarosa`), orientado a la edición mínima de inglés no nativo hacia inglés americano natural. Con 229.693.184 parámetros (unos 439 MB en BF16), su objetivo es corregir texto de escritores cuya lengua materna es el portugués brasileño aplicando el menor número posible de cambios y devolviendo la frase literal cuando ya es correcta.

El modelo emplea la arquitectura LFM2 del modelo base, con un pipeline de ajuste en dos fases: un SFT completo (Track A) y un DPO on-policy combinado con SFT (Track B2). Según la model card, es 17 veces más pequeño, 10,4 veces más rápido en latencia P50 y 6,8 veces más barato de servir en una NVIDIA L4 que la versión previa de 4B.

Es relevante porque demuestra que un modelo de 230M puede alcanzar rendimiento competitivo en GEC de edición mínima con costes de servicio muy bajos, aunque las condiciones de licencia restringen su uso a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (transformers, tag `lfm2`); detalles internos no disponibles |
| Parametros totales | 229.693.184 (~230M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos principales); GGUF F16, Q8_0, Q4_K_M; ONNX fp16, q8, q4, q4f32 |
| Idiomas soportados | en, pt |
| Licencia | other / research-only (pesos); modelo base bajo LFM Open License v1.0 |
| Formato de pesos | safetensors; exportes GGUF y ONNX |
| Tamano del repo | 0,5 GB |
| Modelo base | LiquidAI/LFM2.5-230M |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/LFM2.5-230M` (arquitectura LFM2) y se ajusta con el procedimiento descrito en la model card en tres pasos. Primero, Track A: SFT de ajuste completo sobre 32.000 pares, con un 25 % de ejemplos de identidad sobre texto limpio, learning rate 5e-5, 2 épocas, BF16 y pérdida solo en los tokens de completado. Después, minería on-policy de los falsos positivos, sobre-ediciones y ediciones incorrectas generados por el propio modelo `track_a_sft_230m_lr5e5` en modo greedy sobre conjuntos de entrenamiento, sin contaminación respecto a los conjuntos de evaluación. Por último, Track B2: ajuste completo con DPO combinado con SFT (`loss_type=[sigmoid, sft]`, `loss_weights=[1.0, 0.5]`, `beta=0.2`, `lr=2e-6`, 1 época, `precompute_ref_log_probs=True`).

No se detallan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni innovaciones arquitectónicas propias del ajuste. La model card exige decodificación determinista con `do_sample=False` y `repetition_penalty=1.0`, ya que penalizaciones mayores (como el 1.05 por defecto de LFM2.5) penalizan la copia de tokens de entrada y aumentan las ediciones no deseadas en texto limpio.

## Capacidades

- Generación de texto y edición conversacional con plantilla de chat (rol de sistema con instrucciones de edición y rol de usuario con el texto).
- Corrección gramatical y de idiomatismo en inglés americano con edición mínima.
- Detección implícita de texto ya correcto: devuelve la frase literal si no requiere cambios.
- Corrección específica de calcos del portugués al inglés (métrica PT-EN calque).
- Generación determinista con decodificación greedy recomendada.
- Idiomas de trabajo: inglés y portugués.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente de escritura para lusohablantes: corrección de textos de estudiantes o profesionales brasileños que escriben en inglés, aplicando cambios mínimos que preservan el estilo del autor y reducen ediciones innecesarias.
- Preprocesado de ensayos en investigación lingüística: normalización de textos de aprendices antes de análisis o anotación, con la ventaja de que el modelo evita marcar como error lo que ya es inglés correcto (FPR bajo en texto limpio).
- Generación de datos de entrenamiento para modelos de GEC mayores: el modelo sirve como generador de pares referencia a bajo coste por token (más de 30.000 tok/s en modo batched sobre L4).
- Filtro de revisión en pipelines editoriales: primera pasada sobre correos, informes internos o documentación no crítica antes de la revisión humana.
- Despliegue en entornos con recursos limitados: servicio de corrección en una única GPU consumer o incluso en CPU mediante exportes GGUF Q4_K_M u ONNX q4.
- Corrección asistida en plataformas educativas: integración como sugerencia de edición que el usuario acepta o rechaza, con instrucciones de sistema fijas y decodificación greedy.

## Benchmarks y rendimiento

| Modelo | Params | CoNLL-14 F0.5 (P / R) | W&I F0.5 | FCE PT-L1 F0.5 | PT-EN calque F0.5 | Clean FPR | LOCNESS 0-edit FPR | P50 / P95 (L4) | Tok/s batched |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Zero-shot LFM2.5-230M | 230M | 29,54 (43,9 / 12,8) | 20,15 | 20,31 | 36,59 | 6,67 % | 19,58 % | 79,1 / 132,4 ms | 40.801 |
| Track A: SFT 230M (`lr=5e-5`) | 230M | 51,17 (59,2 / 33,2) | 42,30 | 48,46 | 86,03 | 6,50 % | 16,84 % | 83,5 / 136,6 ms | 31.601 |
| Track B2: DPO+SFT 230M | 230M | 52,36 (64,1 / 30,2) | 42,48 | 48,71 | 89,34 | 4,83 % | 13,26 % | 83,3 / 136,7 ms | 30.568 |
| Track B2: 4B referencia | 4B | 57,83 (63,6 / 42,5) | 51,71 | 57,24 | 91,78 | 3,58 % | 14,11 % | 869,5 / 1.502,9 ms | 4.520 |

Datos adicionales de la model card: intervalo de confianza al 95 % en PT-EN calque de [85,53; 93,21] y distancia de edición media de 1,42 frente a 1,36 de la referencia; CoNLL-14 con IC 95 % de [49,19; 55,42] y contradicción NLI >0,5 del 0,53 %; Clean FPR de 58/1.200 frases (4,83 %, Wilson IC [3,76 %, 6,20 %]) con contradicción NLI >0,5 del 0,08 %. Puntuaciones sin filtrado: CoNLL-14 52,14; W&I 42,38; FCE PT-L1 48,27. Mediciones realizadas sobre cortes compatibles con AmE en NVIDIA L4 con vLLM 0.35.0.

## Requisitos de hardware

- Inferencia en BF16: unos 439 MB de pesos, con VRAM total estimada por debajo de 2 GB incluyendo activaciones y caché.
- Inferencia cuantizada (GGUF Q4_K_M u ONNX q4): por debajo de 1 GB de memoria, viable en CPU.
- GPU recomendadas: cabe con holgura en cualquier GPU consumer moderna (RTX 4090, RTX 3060, etc.) y en GPUs de servidor como L4, A100 o H100.
- Opciones de despliegue: transformers ≥ 5.0 (requisito), vLLM (usado en las mediciones), llama.cpp u Ollama mediante los exportes GGUF, y onnxruntime-genai mediante los exportes ONNX.
- Rendimiento medido en NVIDIA L4: latencia P50 de 83,3 ms y P95 de 136,7 ms; 30.568 tokens/s en modo batched.

## Comparativa con modelos similares

| Modelo | Params | CoNLL-14 F0.5 | PT-EN calque F0.5 | Licencia | Rol |
|---|---:|---:|---:|---|---|
| Pasqualina B2 230M | 230M | 52,36 | 89,34 | research-only | Versión principal de bajo coste |
| Pasqualina B2 4B | 4B | 57,83 | 91,78 | research-only | Referencia de mayor capacidad |
| LFM2.5-230M zero-shot | 230M | 29,54 | 36,59 | LFM Open License v1.0 | Base sin ajustar |
| Pasqualina 1.2 | no disponible | no disponible | no disponible | no disponible | Versión más reciente con RL pedagógico, SFT con compuerta de sorpresa y off-policy weight grafting |

La comparativa más directa es con el 4B de la misma familia y con el modelo base sin ajustar: el ajuste de 230M multiplica por 2,4 la F0.5 en calcos PT-EN respecto al zero-shot y se queda a unos 5,5 puntos de CoNLL-14 del 4B con un coste de servicio mucho menor.

## Limitaciones y advertencias

- Licencia de los pesos: solo investigación. El entrenamiento incluyó W&I+LOCNESS y FCE, con licencias no comerciales.
- El modelo base `LiquidAI/LFM2.5-230M` usa LFM Open License v1.0 (gratuita para investigación y para entidades comerciales con ingresos anuales inferiores a 10 millones de USD).
- No aplicar ediciones automáticamente a texto legal, médico, financiero, de cumplimiento, código, URLs o escritura creativa deliberada sin revisión humana.
- Riesgo de alucinación en el sentido de ediciones incorrectas o no solicitadas; el propio pipeline de entrenamiento se diseñó para mitigar falsos positivos, pero persiste una tasa de falsos positivos del 4,83 % en texto limpio.
- No usar penalizaciones de repetición altas: con `repetition_penalty` distinto de 1.0 aumentan las ediciones no deseadas.
- Ventana de contexto no documentada; hay que validar que textos largos caben en el contexto del modelo base antes de usarlo.
- Idiomas limitados a inglés y portugués; el objetivo de corrección es únicamente inglés americano.
- Existe una versión más reciente, `marinarosa/pasqualina-1.2`, que la propia model card recomienda.

## Enlaces

- Hugging Face: https://huggingface.co/marinarosa/pasqualina-b2-230m
- Exportes GGUF: https://huggingface.co/marinarosa/pasqualina-b2-230m-GGUF
- Exportes ONNX: https://huggingface.co/marinarosa/pasqualina-b2-230m-ONNX
- Versión 4B: https://huggingface.co/marinarosa/pasqualina-b2-4b
- Versión 1.2: https://huggingface.co/marinarosa/pasqualina-1.2 (GGUF: https://huggingface.co/marinarosa/pasqualina-1.2-GGUF)
- Código, informes y métricas: https://github.com/amphetamarina/pasqualina-b2
- Repositorio de la serie 1.x: https://github.com/amphetamarina/pasqualina-1
