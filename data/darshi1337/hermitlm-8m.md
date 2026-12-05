# darshi1337/hermitlm-8M

## Resumen

HermitLM-8M es un transformer causal de aproximadamente 8,29 millones de parametros desarrollado por el usuario darshi1337 y publicado en Hugging Face bajo licencia MIT. Se trata de un modelo de juguete (tiny-llm) entrenado para mantener una persona concreta: hablar como un pequeno cangrejo en un mundo acuatico. No es un modelo de proposito general, sino un experimento de personificacion y ajuste fino supervisado a muy pequena escala, orientado a demostrar tecnicas de entrenamiento, LoRA/QLoRA y exportacion a ONNX para navegador.

El modelo emplea una arquitectura transformer clasica de 6 capas con atencion multi-cabeza (8 cabezas), dimension oculta de 320, FFN SwiGLU de 800 y embeddings posicionales rotatorios (RoPE), con un vocabulario BPE de 3.766 tokens y una longitud maxima de secuencia de 512. Se distribuye en diez variantes que cubren el checkpoint base, versiones con LoRA y QLoRA, y etapas opcionales de PPO y DPO, ademas de exportaciones ONNX cuantizadas en uint8 para ejecucion en el navegador.

Su relevancia es principalmente didactica y experimental: demuestra un flujo completo de entrenamiento, evaluacion con probes de intencion y enrutamiento de herramientas, ajuste con adaptadores de bajo rango y despliegue en entornos con recursos minimos. No esta pensado para tareas de produccion de proposito general, y su rendimiento en generalizacion fuera de distribucion es limitado, como reflejan sus propias metricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, 6 capas, hidden dim 320, 8 cabezas, FFN SwiGLU 800, RoPE, LayerNorm, LM head con pesos atados |
| Parametros totales | 8.286.726 (variante RoPE); 8.450.566 (variante legacy) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | uint8 (ONNX cuantizado, ~9,9 MB); base 4-bit estilo NF4 en QLoRA (~7,2 MB) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt: best_model.pt, adaptadores LoRA/QLoRA, checkpoints PPO/DPO), ONNX (model.onnx, model.quant.onnx, variantes quant) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con 6 capas, dimension oculta de 320, 8 cabezas de atencion y una FFN SwiGLU de dimension 800. Usa embeddings posicionales rotatorios (RoPE) sobre queries y claves en lugar de una tabla de posiciones aprendida, LayerNorm y una cabeza LM con pesos atados a los embeddings de entrada. El vocabulario es un BPE a nivel de byte de 3.766 tokens y la secuencia maxima es de 512. La variante legacy conserva posiciones aprendidas y cuenta con 8.450.566 parametros.

El entrenamiento consistio en un ajuste fino supervisado (SFT) de 27.200 pasos sobre un esquema de 32.000 (detenido tras estancarse la evaluacion), con 104.200 ejemplos compuestos por plantillas balanceadas, aproximadamente 4.200 parafrasis naturales escritas a mano y variantes con prefijo de persona "[mode crab]". El checkpoint distribuido es el modelo SFT; las etapas de PPO y DPO son opcionales. Se entrenaron tambien adaptadores LoRA (800 pasos) y QLoRA (400 pasos) con 253.440 parametros cada uno sobre la base congelada, en una Intel Arc XPU, con una mejora marginal de la perdida de evaluacion (0,6608 a 0,6594 en LoRA; 0,6610 a 0,6599 en QLoRA). El QLoRA mantiene la base congelada en formato 4-bit estilo NF4.

## Capacidades

- Generacion de texto conversacional con persona fija (cangrejo en un mundo acuatico).
- Roleplay y mantenimiento de personaje a traves de prefijos de modo ("[mode crab]").
- Clasificacion de intencion mediante probes: probe de 7 vias y cabeza de 21 vias sobre caracteristicas congeladas.
- Enrutamiento de herramientas (tool routing) de 4 vias: matematicas, web, FAQ y chat, mediante probe dedicado.
- Ajuste fino con LoRA y QLoRA (adaptadores de rango 8, alpha 16).
- Exportacion a ONNX con cuantizacion uint8 para inferencia en navegador.
- Capacidades multilingues: limitadas al ingles.
- No dispone de vision, audio, modo de razonamiento explicito ni soporte nativo de function calling mas alla del probe de enrutamiento.

## Casos de uso

- Demostracion educativa de entrenamiento de transformers: sirve para ilustrar el ciclo completo de SFT, evaluacion por perplejidad y probes sobre un modelo de menos de 10M de parametros.
- Chat de personaje en navegador: la exportacion ONNX cuantizada (~9,9 MB) permite ejecutar el modelo integramente en el cliente sin backend, adecuado para demos interactivas de roleplay.
- Experimentacion con LoRA y QLoRA: los adaptadores publicados y los scripts de carga permiten estudiar el efecto del ajuste de bajo rango sobre una base congelada de tamano minimo.
- Enrutamiento de intenciones en prototipos: el probe de 4 vias (math/web/faq/chat) puede emplearse como clasificador ligero en un pipeline de enrutamiento previo a un modelo mayor.
- Pruebas de pipelines de exportacion ONNX: util para validar flujos de conversion PyTorch a ONNX y cuantizacion uint8 en entornos con recursos escasos.
- Investigacion sobre generalizacion en modelos diminutos: la brecha entre evaluacion sobre datos generados (0,9988 en probe de 7 vias) y datos escritos a mano (0,5303) ofrece un caso de estudio sobre sobreajuste a plantillas.
- Educacion en despliegue en el borde (edge): permite probar inferencia en CPU o en el navegador con un consumo de memoria minimo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perplejidad | 1,931 |
| Persona reward (aproximado, con variacion por muestreo) | 0,46 |
| Probe 7 vias sobre filas de evaluacion generadas | 0,9988 |
| Cabeza 21 vias sobre filas de evaluacion generadas | 0,9945 |
| Probe 7 vias sobre 126 mensajes held-out escritos a mano | 0,5303 |
| Cabeza 21 vias sobre 126 mensajes held-out escritos a mano | 0,3939 |
| Probe de enrutamiento de herramientas (80 consultas) | 0,7500 |
| Perdida de evaluacion (base RoPE) | 0,6608 |
| Perdida de evaluacion (LoRA, paso 700) | 0,6594 |
| Perdida de evaluacion (QLoRA, paso 300) | 0,6599 |
| Perdida de evaluacion (legacy) | 0,6601 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint base en precision completa ocupa del orden de decenas de MB; la variante ONNX cuantizada uint8 ronda los 9,9 MB y la base 4-bit de QLoRA unos 7,2 MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; se entreno en una Intel Arc XPU. No requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo e incluso en CPU; tambien se ejecuta en navegador mediante ONNX.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (incluido Web), y exportaciones ONNX para interfaz web. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; dado el tamano, se espera una latencia muy baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| HermitLM-8M | 8,29M | 512 | MIT | Persona de roleplay, tiny-llm |
| Modelos tiny-llm genericos (p. ej. TinyStories) | 1M-30M | variable | variable | Generacion de texto simple |
| Modelos de personaje pequenos (p. ej. destilados de roleplay) | 100M-1B | variable | variable | Roleplay |

No se dispone de datos comparativos de rendimiento frente a alternativas concretas en la informacion proporcionada; la comparativa anterior es orientativa por categoria y tamano, no por resultados medidos.

## Limitaciones y advertencias

- Modelo de juguete: no apto para tareas de proposito general ni para produccion seria.
- Gran brecha de generalizacion: el probe de 7 vias cae de 0,9988 en datos generados a 0,5303 en mensajes escritos a mano, lo que indica sobreajuste a plantillas.
- Persona muy restringida: su comportamiento esta orientado a un personaje concreto y puede degradarse fuera de ese contexto.
- Solo ingles; sin capacidades multilingues.
- Contexto muy limitado (512 tokens), insuficiente para conversaciones largas o documentos.
- Riesgo de alucinacion alto por su tamano y su entrenamiento especifico.
- Sesgos: no documentados, pero inherentes a los datos de entrenamiento (plantillas y parafrasis escritas a mano).
- Licencia MIT: permite uso comercial, pero el modelo no ofrece garantias de calidad ni de seguridad.
- El soporte de tool calling se limita a un probe de enrutamiento de 4 vias, no a un mecanismo nativo de function calling.

## Enlaces

- Hugging Face: https://huggingface.co/darshi1337/hermitlm-8M
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
