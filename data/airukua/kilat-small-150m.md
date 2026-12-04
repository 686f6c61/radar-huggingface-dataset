# AiRukua/kilat-small-150M

## Resumen

Kilat SMALL 150M es un modelo de lenguaje base preentrenado desde cero por el desarrollador independiente AiRukua, publicado bajo licencia Apache 2.0. Se presenta como una implementación compacta de la arquitectura propietaria "Kilat v2.0 Macro-Synergy", que combina atención lineal recurrente con decaimiento exponencial global (sub-cuadrática), atención latente multi-cabeza (MLA, inspirada en DeepSeek-V2) y mezcla de expertos de grano fino (DeepSeekMoE) con 8 expertos enrutados (Top-2 activo) más un experto compartido.

El modelo cuenta con 170.765.124 parámetros totales según los pesos en safetensors (la model card indica 151,5M totales y 66,5M activos por token, cifras que no coinciden exactamente con el recuento real de safetensors). Ha sido entrenado sobre 10.000 millones de tokens de FineWeb-Edu, un corpus de texto educativo en inglés, y está orientado exclusivamente a la generación de texto por continuación, sin ajuste por instrucciones ni plantilla conversacional.

Su relevancia actual reside en dos factores: por un lado, explora técnicas de atención sub-cuadrática y MoE en un tamaño muy reducido, lo que permite experimentar con arquitecturas eficientes en hardware de consumo; por otro, sirve como punto de partida para fine-tuning supervisado, DPO o adaptación de dominio. No es un modelo apto para uso directo como asistente sin un ajuste posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kilat v2.0 Macro-Synergy: transformer híbrido con atención lineal recurrente de decaimiento exponencial global, MLA latente y DeepSeekMoE |
| Parametros totales | 170.765.124 (según safetensors); la model card declara 151,5M |
| Parametros activos | 66,5M por token (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código personalizado, `custom_code` y `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La arquitectura Kilat v2.0 Macro-Synergy integra tres componentes principales. Primero, una atención lineal recurrente con decaimiento exponencial global que procesa secuencias en tiempo lineal y mantiene memoria recurrente de tamaño constante, lo que reduce el coste computacional frente a la atención cuadrática estándar. Segundo, una variante de Multi-Head Latent Attention (MLA) que comprime las representaciones de clave-valor, siguiendo el enfoque popularizado por DeepSeek-V2. Tercero, una capa de mezcla de expertos de grano fino al estilo DeepSeekMoE, con 8 expertos enrutados de los cuales se activan los 2 mejores por token, más un experto compartido dedicado.

El entrenamiento se realizó desde cero sobre 10.000 millones de tokens del dataset FineWeb-Edu, un corpus filtrado de contenido educativo web en inglés. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones; se trata de un checkpoint base puro. Tampoco se especifican detalles sobre el tokenizador, la composición exacta del dataset más allá de FineWeb-Edu, ni innovaciones adicionales como decodificación especulativa.

## Capacidades

- Generación de texto por continuación: completa fragmentos de texto en inglés sobre temas educativos y científicos (biología, informática, genética, física).
- Modelo base sin ajuste por instrucciones: no sigue plantillas conversacionales ni formatos de tipo usuario/asistente.
- Procesamiento de secuencias en tiempo lineal gracias a la atención recurrente con decaimiento global.
- Memoria recurrente de tamaño constante, adecuada para contextos largos dentro de las limitaciones del modelo.
- Mezcla de expertos con activación dispersa (Top-2 de 8 más experto compartido), lo que reduce el cómputo por token.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Fine-tuning supervisado (SFT) para crear un asistente especializado: al ser un modelo base, se puede ajustar con pares instrucción-respuesta para dominios concretos como atención al cliente o soporte técnico, partiendo de una base ya preentrenada en texto educativo.
- Adaptación de dominio en textos científicos y educativos: el preentrenamiento sobre FineWeb-Edu lo hace adecuado como punto de partida para continuar el preentrenamiento con corpus especializados (medicina, derecho, documentación técnica) mediante ajuste de dominio.
- Experimentación con arquitecturas eficientes: investigadores pueden estudiar el comportamiento de la atención lineal con decaimiento global y del MoE de grano fino en un modelo de 170M parámetros que cabe en una GPU de consumo.
- Generación de texto educativo de continuación: completar explicaciones sobre conceptos de biología, física o informática en inglés con ajustes de muestreo adecuados (temperatura 0,70-0,75, top_p 0,90-0,92, top_k 50, repetition_penalty 1,15-1,20).
- Base para DPO o alineación: tras un SFT inicial, se puede aplicar optimización directa de preferencias para ajustar el estilo y la utilidad de las respuestas en una segunda fase.
- Prototipado rápido y pruebas de infraestructura: su tamaño reducido permite validar pipelines de entrenamiento, servir el modelo con transformers y probar integraciones antes de escalar a modelos mayores.
- Investigación sobre decodificación y muestreo: útil para estudiar bucles de repetición y estrategias de truncamiento en modelos pequeños, dado que la model card documenta explícitamente estos comportamientos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 170,8M de parámetros ocupan aproximadamente 0,34 GB; en float32, unos 0,68 GB. Con overhead de activaciones y caché, cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100; el modelo es trivial para todas ellas.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 2 GB de VRAM, e incluso en CPU para inferencia básica.
- Opciones de despliegue: transformers (requiere `trust_remote_code=True` y transformers >= 4.45.0) con accelerate; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y la ausencia de pesos GGUF limita el despliegue en llama.cpp/Ollama sin conversión previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera una latencia muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kilat SMALL 150M | 170,8M totales / 66,5M activos | no disponible | Apache 2.0 | Hugging Face, transformers con código personalizado | Híbrido con atención lineal, MLA y MoE |
| SmolLM-135M (HuggingFace) | 135M | 2.048 tokens | Apache 2.0 | Hugging Face, transformers, GGUF | Transformer denso convencional, ampliamente adoptado |
| Qwen2.5-0.5B (Alibaba) | 494M | 32.768 tokens | Apache 2.0 | Hugging Face, transformers, GGUF, vLLM | Transformer denso con contexto largo |
| TinyLlama-1.1B (TinyLlama) | 1.100M | 2.048 tokens | Apache 2.0 | Hugging Face, transformers, GGUF | Transformer denso, base para fine-tuning |

La comparación se basa en categoría y tamaño; no hay datos de benchmarks de Kilat SMALL 150M que permitan contrastar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no debe usarse como asistente conversacional sin un SFT previo; no responde a plantillas de tipo usuario/asistente.
- Riesgo elevado de bucles de repetición y generación incoherente con ajustes de muestreo inadecuados (greedy puro o temperatura alta sin truncamiento), tal como documenta el autor.
- Riesgo de alucinación inherente a un modelo de 170M parámetros preentrenado en texto web educativo; la precisión factual no está garantizada.
- Idiomas: solo inglés; no se documenta soporte de castellano ni de otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- Requiere `trust_remote_code=True` y código personalizado, lo que implica revisar el código remoto antes de ejecutarlo en producción por motivos de seguridad.
- Discrepancia entre el recuento de parámetros de safetensors (170,8M) y la cifra declarada en la model card (151,5M totales), que conviene verificar antes de dimensionar infraestructura.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo base sin alineación, el desarrollador asume la responsabilidad de los sesgos y del contenido generado tras el fine-tuning.
- No hay benchmarks publicados que permitan evaluar su calidad frente a alternativas; la adopción en producción debería ir precedida de una evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AiRukua/kilat-small-150M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
