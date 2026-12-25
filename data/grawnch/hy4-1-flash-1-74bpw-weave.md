# Grawnch/Hy4.1-Flash-1.74bpw-Weave

## Resumen

Hy4.1-Flash-1.74bpw-Weave es una cuantización extrema a 1,74 bits por peso (formato WV-v8.1 / QTIP-V3) del modelo multimodal Tencent Hy4.1-flash, publicada por el usuario Grawnch. El checkpoint empaquetado ocupa 69,934 GiB y está pensado para ejecutarse con el runtime propietario `wv-serve` (binarios en `Grawnch/wv-runtime-binaries`), orientado a GPU con arquitectura SM120 (Blackwell consumer/prosumer).

La relevancia de esta ficha radica en que demuestra hasta dónde se puede comprimir un modelo multimodal grande manteniendo la arquitectura completa: ViT SigLIP2-SO400M, MRoPE 3D, 42 capas, atención Gated-MLA/DSA, Latent-MoE, Engram Q4_G32 y un drafter especulativo incluido (`isowreath_par/`). No obstante, al ser una cuantización agresiva de un modelo de terceros y con un runtime no estándar, su uso en producción está limitado a entornos que puedan adoptar dicho runtime.

No se dispone de información sobre parámetros totales, contexto máximo oficial, idiomas ni datos de entrenamiento del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal transformer con ViT SigLIP2-SO400M + 3D MRoPE + 42 capas + iHC + Gated-MLA/DSA + Latent-MoE + Engram Q4_G32 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura Latent-MoE, sin cifra publicada) |
| Longitud de contexto | no disponible (el ejemplo de quickstart usa `--max-seq 32768`) |
| Tipos de cuantizacion | 1,74 bpw WV-v8.1 (QTIP-V3), cuantización de 8 bits en tags |
| Idiomas soportados | no disponible |
| Licencia | other (licencia del modelo base no detallada) |
| Formato de pesos | safetensors (runtime `weave-runtime`) |

## Arquitectura y entrenamiento

El checkpoint conserva la arquitectura del modelo base Tencent Hy4.1-flash: un encoder visual SigLIP2-SO400M integrado con el transformer de lenguaje mediante MRoPE 3D (codificación posicional multimodal tridimensional), 42 capas con mecanismos iHC (inter-layer hidden connections), atención Gated-MLA/DSA (multi-head latent attention con atención dispersa), capas Latent-MoE y un módulo Engram cuantizado a Q4_G32. Incluye además un drafter especulativo empaquetado en `isowreath_par/` para decodificación especulativa.

La cuantización aplicada es WV-v8.1 (QTIP-V3) a 1,74 bits por peso, lo que reduce el checkpoint a 69,934 GiB. No se detallan en la información disponible los datos de entrenamiento del modelo base, el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto, salida de texto (pipeline `image-text-to-text`).
- Comprensión visual mediante el encoder SigLIP2-SO400M.
- Razonamiento multi-turno en modo conversacional (tag `conversational`).
- Decodificación especulativa mediante el drafter incluido (`isowreath_par/`).
- Soporte de contexto largo en el ejemplo de despliegue (hasta 32768 tokens con `--max-seq`).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Análisis de documentos con imágenes: el modelo puede recibir capturas, diagramas o páginas escaneadas junto con preguntas en texto y devolver descripciones o extracciones estructuradas, aprovechando el encoder SigLIP2-SO400M y el contexto de hasta 32768 tokens configurado en el quickstart.
- Asistentes conversacionales multimodales: al estar etiquetado como `conversational` e `image-text-to-text`, es adecuado para chats donde el usuario adjunta imágenes y mantiene una conversación multi-turno.
- Prototipado en GPU SM120: el checkpoint está optimizado para arquitecturas SM120 y el runtime `wv-serve`, por lo que sirve para experimentar con cuantización a 1,74 bpw en hardware Blackwell.
- Investigación sobre cuantización extrema: permite estudiar la degradación de calidad de un modelo multimodal grande al comprimirlo a 1,74 bpw con QTIP-V3, comparando frente al modelo base `tencent/Hy4.1-flash`.
- Evaluación de decodificación especulativa: el drafter incluido permite medir ganancias de throughput en `wv-serve` frente a decodificación autoregresiva estándar.
- Despliegue en entornos con VRAM limitada: con 69,934 GiB de checkpoint, es una opción para servir un modelo multimodal grande en configuraciones de GPU donde la versión en precisión completa no cabría.
- Generación de descripciones de imágenes para catalogación: útil para etiquetar automáticamente activos visuales en pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint empaquetado ocupa 69,934 GiB; se requiere al menos esa capacidad de VRAM más overhead del runtime y del contexto KV (no disponible la cifra exacta de overhead).
- GPU recomendadas: arquitecturas SM120 (Blackwell), según el tag `sm120` del repositorio.
- Cabe en consumer GPU: no disponible; el tamaño del checkpoint (69,934 GiB) excede la VRAM de GPUs consumer habituales, por lo que se requiere hardware profesional o multi-GPU.
- Opciones de despliegue: `wv-serve` del repositorio `Grawnch/wv-runtime-binaries` (runtime propietario `weave-runtime`). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; se menciona decodificación especulativa mediante el drafter `isowreath_par/`, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-Flash-1.74bpw-Weave | no disponible | no disponible (ejemplo 32768) | other | weave-runtime (`wv-serve`) | Hugging Face, 0 descargas |
| tencent/Hy4.1-flash (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas multimodales de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos alternativos.

## Limitaciones y advertencias

- La cuantización a 1,74 bpw implica una degradación de calidad potencialmente significativa frente al modelo base; no hay benchmarks publicados que la cuantifiquen.
- El modelo solo es ejecutable con el runtime `weave-runtime` (`wv-serve`), lo que limita la portabilidad y la integración con ecosistemas estándar (vLLM, llama.cpp, TGI).
- La licencia es `other` y no se detallan los términos; es necesario consultar la licencia del modelo base `tencent/Hy4.1-flash` antes de cualquier uso comercial.
- No se especifican idiomas soportados ni sesgos conocidos.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación comunitaria.
- El tag `8-bit` y la cuantización 1,74 bpw coexisten en la metadata; conviene verificar la configuración real de pesos antes de desplegar.
- Riesgo de alucinación: no cuantificado en la información disponible; aplica el riesgo habitual de modelos generativos multimodales.
- El tamaño del checkpoint (69,934 GiB) exige hardware de gama alta; no es desplegable en GPUs consumer convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Hy4.1-Flash-1.74bpw-Weave
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Binarios del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries
