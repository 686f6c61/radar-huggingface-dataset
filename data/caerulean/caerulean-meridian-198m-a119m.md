# Caerulean/Caerulean-Meridian-198M-A119M

## Resumen

Caerulean-Meridian-198M-A119M es un modelo de lenguaje de arquitectura mixta de expertos (MoE) dispersa desarrollado por Caerulean y publicado en Hugging Face bajo licencia Apache-2.0. Cuenta con 198,3 millones de parametros totales y 119 millones activos por token, y fue entrenado desde cero sobre 5,4B de tokens en dos fases (pretraining y SFT). El modelo esta disenado como un chat de respuestas cortas y directas en ingles, no como un modelo de razonamiento o conocimiento enciclopedico.

La arquitectura combina 20 capas transformer con atencion de consultas agrupadas (GQA) de 12 cabezas de consulta y 4 de clave/valor, normalizacion QK, activaciones SwiGLU, RMSNorm, embeddings atados y RoPE con escalado YaRN. Cada capa enruta tokens a traves de 8 expertos (top-2) mas un experto compartido siempre activo. El tokenizador es un BPE de 32.768 entradas con 32K de contexto nativo ampliable a 256K mediante YaRN.

Su relevancia radica en ser un ejemplo poco comun de MoE dispersa de escala muy pequena entrenada integramente desde cero con un paquete de inferencia propio que no depende de `transformers`: solo requiere `torch`, `tokenizers` y `safetensors`, y funciona en CPU, CUDA o Intel XPU en fp32 o bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa (20 capas, 8 expertos top-2 mas 1 experto compartido por capa) |
| Parametros totales | 198.337.792 (198,3M) |
| Parametros activos | 119M por token |
| Longitud de contexto | 32K nativo; 256K con YaRN (degradacion significativa antes del limite) |
| Tipos de cuantizacion | No disponible (solo fp32 y bf16; sin builds GGUF ni cuantizados) |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE dispersa de 20 capas transformer con tamano oculto 768, atencion de consultas agrupadas (12 cabezas de consulta, 4 de KV), RoPE con escalado YaRN, activaciones SwiGLU, QK-norm, RMSNorm y embeddings atados. En cada capa, los tokens se enrutan a 8 expertos con seleccion top-2, ademas de un experto compartido siempre activo. El tokenizador es un BPE de 32.768 entradas.

El pretraining consumio 5,0B de tokens compuestos por FineWeb-Edu (62%), SmolTalk2 (21%), FineMath (15%) y codigo (2%). El SFT anadio 420M de tokens con `smol_smoltalk` (87%), `smoltalk2_mid` (10%) y datos de cadena de pensamiento de GSM8K (3%). Ambas fases usaron semilla 42. No hubo destilacion desde un modelo mayor ni RLHF. La evaluacion de perplejidad sobre un holdout fijo de FineWeb-Edu (155 documentos, ~150K tokens, chunks de 1024, fp32) arrojo 20,90.

Una particularidad del modelo es que emite etiquetas think en problemas verbales de varios pasos como comportamiento aprendido durante el entrenamiento, pero la aritmetica dentro de esos bloques suele ser erronea y no mejora la exactitud. La model card indica que pedirle razonamiento explicito empeora la calidad de salida y que funciona mejor como chat de respuesta directa.

## Capacidades

- Generacion de texto conversacional en ingles para respuestas cortas y directas.
- Formato de chat mediante plantilla Jinja (`chat_template.jinja`) con prompt de sistema opcional (identidad "Meridian" por defecto).
- Generacion de bloques con etiquetas think en problemas de varios pasos, aunque la aritmetica interna falla con frecuencia.
- Paquete de inferencia propio (`inference/`) con deteccion automatica de dispositivo (CPU, CUDA, Intel XPU).
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso fiable.
- Capacidad multilingue limitada al ingles; otros idiomas no estan probados.
- Sin capacidades de vision ni audio.

## Casos de uso

- Chat conversacional ligero en dispositivos de baja capacidad: el modelo cabe en CPU y en GPUs consumer modestas al operar en bf16 con 198M de parametros totales y 119M activos, lo que permite despliegues locales de bajo coste para respuestas directas en ingles.
- Prototipado e investigacion sobre MoE dispersa de escala pequena: el repositorio incluye un paquete de inferencia autocontenido y una arquitectura custom que sirve de referencia reproducible para experimentos con enrutamiento top-2 y experto compartido.
- Generacion de respuestas breves en asistentes embebidos: con el prompt de sistema por defecto ("Meridian") y la configuracion de muestreo calibrada (temperatura 0,3, top_k 10, top_p 0,95, repetition_penalty 1,1) puede gestionar turnos cortos en aplicaciones de chat simples.
- Evaluacion comparativa de arquitecturas MoE vs. densas a escala de ~100-200M parametros: sirve para medir costes de enrutamiento y calidad de perplejidad frente a modelos densos equivalentes.
- Docencia y formacion en inferencia sin `transformers`: al requerir solo `torch`, `tokenizers` y `safetensors`, es adecuado para explicar el pipeline completo de tokenizacion, carga de pesos y generacion autoregresiva.
- Generacion de texto acotada por dominio en ingles dentro de pipelines internos, siempre con guardarrailes, dado que no tiene entrenamiento de seguridad ni de rechazo.

## Benchmarks y rendimiento

Evaluacion con EleutherAI `lm-evaluation-harness` 0.4.13 (2026-12-27), decodificacion greedy, tope de 256 tokens, repetition penalty 1,0, bf16 en Intel XPU, batch size 8. GSM8K en 5-shot; MMLU y el resto en 0-shot.

| Tarea | Resultado |
|---|---|
| GSM8K (5-shot, exact match) | 2,35 |
| HellaSwag (accuracy_norm) | 32,60 |
| ARC-Easy (accuracy_norm) | 45,54 |
| ARC-Challenge (accuracy_norm) | 24,66 |
| WinoGrande (accuracy) | 51,70 |
| PIQA (accuracy_norm) | 63,06 |
| MMLU (0-shot, accuracy) | 25,79 |
| BoolQ (accuracy) | 61,25 |
| OpenBookQA (accuracy_norm) | 30,20 |
| CommonsenseQA (accuracy) | 20,31 |
| TruthfulQA MC1 (accuracy) | 24,72 |
| Perplejidad en holdout FineWeb-Edu | 20,90 |

La propia model card senala que MMLU (25,79), CommonsenseQA (20,31 frente a 20 de azar) y TruthfulQA MC1 (24,72 frente a 25 de azar) estan a nivel de azar, y que el 2,35 de GSM8K concuerda con los fallos aritmeticos descritos.

## Requisitos de hardware

- VRAM estimada: en bf16, 198,3M de parametros ocupan aproximadamente 0,4 GB de pesos; el footprint completo de inferencia es inferior a 1 GB. No hay builds cuantizados (GGUF, int8, int4), por lo que solo se puede ejecutar en fp32 o bf16.
- GPU recomendadas: cualquier GPU con >= 1 GB de VRAM es suficiente. Funciona en CUDA (RTX 4090, A100, H100, etc.) y en Intel XPU.
- Consumer GPU: si, cabe holgadamente en GPUs de entrada y tambien en CPU.
- Opciones de despliegue: no es compatible con vLLM, TGI, llama.cpp ni Ollama, ya que la arquitectura es custom y no la carga `transformers` `AutoModel`. El unico soporte es el paquete `inference/` incluido en el repositorio, con API `from_pretrained`, `load_tokenizer` y `generate_chat`, ademas de la CLI `python -m inference.generate`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni comparativas frente a otros modelos en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Caerulean-Meridian-198M-A119M | 198,3M totales / 119M activos | 32K (256K YaRN) | Apache-2.0 | Hugging Face, paquete `inference/` propio |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Conocimiento y razonamiento debiles: MMLU, ARC-Challenge y WinoGrande estan cerca del azar; GSM8K obtiene 2,35; la multiplicacion de dos digitos es poco fiable (12x12 funciona, 17x23 no) y el conteo falla.
- Los bloques con etiquetas think contienen aritmetica incorrecta con frecuencia y no mejoran la exactitud. Pedir razonamiento explicito degrada la calidad.
- Solo ingles: todos los datos de entrenamiento son en ingles, otros idiomas no estan probados y el tokenizador BPE de 32K orientado al ingles consume texto no ingles de forma ineficiente.
- Persona fija: la identidad proviene del prompt de sistema por defecto ("Meridian"); sin el, el modelo a veces inventa personas. Los chistes y la escritura creativa larga fallan.
- Contexto efectivo corto: aunque el limite nativo es de 32K (256K con YaRN), el rendimiento se degrada mucho antes.
- Sensibilidad al muestreo: la calidad depende de la configuracion de referencia (temperatura 0,3, top_k 10, top_p 0,95, repetition_penalty 1,1); la decodificacion greedy y temperatura 1,0 empeoran notablemente la salida.
- Sin ajuste de seguridad: no hay RLHF ni entrenamiento de rechazo, por lo que debe desplegarse con guardarrailes. No soporta uso de herramientas ni function calling; los marcadores /think y /no_think no se respetan de forma fiable.
- Arquitectura custom: solo se ejecuta mediante el paquete `inference/` incluido; no es cargable con `transformers` `AutoModel` y no existen builds GGUF ni cuantizados (solo fp32 y bf16).
- Licencia Apache-2.0 permisiva para uso comercial, pero el usuario asume la responsabilidad sobre los datos de entrenamiento derivados (FineWeb-Edu y FineMath ODC-By, CodeSearchNet, GSM8K MIT, smol-smoltalk Apache-2.0 y SmolTalk2, cuyo subconjunto mid-training deriva del dataset de post-entrenamiento de NVIDIA Llama-Nemotron en CC).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Caerulean/Caerulean-Meridian-198M-A119M
- Papers, blogs, repositorios y demos adicionales: no disponible en la informacion proporcionada.
