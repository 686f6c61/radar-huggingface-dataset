# BH-Language-AI/bs-llm-375m-4b-sft

## Resumen

bs-llm-375m-4b-sft es un modelo de lenguaje de 442,5 millones de parámetros (375,4M sin contar embeddings) desarrollado por BH-Language-AI, entrenado desde cero para bosnio (bs) e inglés (en). Se trata de un transformer decoder-only denso de 24 capas con d_model 1024, 16 cabezas de atención, d_ff 2816 y una longitud de secuencia de 1024 tokens, que emplea RMSNorm, RoPE, SwiGLU y embeddings atados. El modelo parte de un preentrenamiento de 4.000 millones de tokens sobre fineweb-2 bos_Latn y fineweb-edu, seguido de un ajuste supervisado (SFT) sobre 29.300 ejemplos orientados a tool calling, clasificación y normalización a ijekavica.

El problema que aborda es la escasez de modelos nativos para bosnio: la mayoría de alternativas son modelos multilingües grandes adaptados, mientras que este se entrena desde cero con un tokenizador BPE byte-level de 65.536 entradas específico para bs+en (fertilidad 1,4533 en bosnio y 1,3610 en inglés). Es relevante porque publica métricas verificables (val_bpb de 0,8955 en semilla 2027 y 0,90345 en semilla 1337, con una diferencia entre semillas del 0,9 % que el autor declara como error de medición) y porque demuestra que cuadruplicar el presupuesto de tokens de 2B a 4B mejora el tool calling del 90 % al 100 % y el macro-F1 de clasificación de 0,41 a 0,6615.

El modelo no es un chat model: no mantiene diálogo multi-turno ni memoria de contexto, y su formato operativo es el de plantilla "Korisnik: … Asistent:". Está pensado como base reproducible y como referencia de entrenamiento desde cero en una lengua de bajos recursos, no como asistente conversacional listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (RMSNorm, RoPE, SwiGLU, embeddings atados) |
| Parametros totales | 442.549.248 (375,4M sin embeddings; 308,3M no-embedding según model card) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens (seq_len de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | bosnio (bs) e inglés (en) |
| Licencia | Apache-2.0 (pesos); datos fineweb-2 y fineweb-edu bajo ODC-By 1.0 |
| Formato de pesos | safetensors (model.safetensors); tokenizador en bs-65k.json (BPE byte-level 65.536) |
| Capas | 24 |
| d_model | 1.024 |
| Cabezas de atencion | 16 |
| d_ff | 2.816 |
| Vocabulario | 65.536 |
| Fertilidad del tokenizador | bs 1,4533 · en 1,3610 |
| Preentrenamiento | 4.000.000.000 tokens (fineweb-2 bos_Latn 11,56B + fineweb-edu 2,04B disponibles) |
| SFT | 29.300 ejemplos · 8M tokens · lr 8e-5 constante · 122 pasos |
| Hardware de entrenamiento | LUMI-G, 8×MI250X (preentrenamiento) y 8 GCD (SFT) |
| Tamano del repo | 0,9 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar de estilo Llama, con 24 capas, d_model 1024, 16 cabezas de atención y d_ff 2816, normalización RMSNorm, codificación posicional rotatoria (RoPE) y activación SwiGLU. Los embeddings de entrada y salida están atados, lo que reduce el recuento de parámetros efectivos a 308,3M no-embedding sobre los 375,4M totales declarados por el autor (442,5M contando el vocabulario completo en safetensors). El tokenizador es un BPE byte-level de 65.536 entradas entrenado sobre bosnio e inglés, con fertilidad declarada de 1,4533 para bosnio y 1,3610 para inglés.

El preentrenamiento consumió 4.000 millones de tokens extraídos de fineweb-2 bos_Latn (11,56B disponibles) y fineweb-edu (2,04B disponibles), sobre clúster LUMI-G con 8 aceleradores MI250X. Posteriormente se aplicó un SFT de 122 pasos con tasa de aprendizaje constante de 8e-5 sobre 29.300 ejemplos (8M tokens) centrados en tool calling, clasificación y normalización a ijekavica. No se menciona RLHF ni DPO en la información disponible. El autor señala explícitamente que 4B tokens representa el 53 % del presupuesto Chinchilla para un modelo de 375M (7,5B tokens), por lo que el modelo no está entrenado hasta convergencia. La reproducibilidad es un eje declarado: código (train.py, clase Transformer), configuración y logs crudos están en el repositorio, con el mismo protocolo que BH-Language-AI/sspro-repro-baselines.

## Capacidades

- Generación de texto en bosnio e inglés con calidad de modelo base pequeño, no de asistente conversacional.
- Tool calling / function calling: 30/30 llamadas correctas y 100 % de esquemas válidos en el set de evaluación del autor.
- Clasificación de texto: macro-F1 de 0,6615 sobre 50 ejemplos.
- Normalización dialectal a ijekavica: 66,7 % de acierto en reescritura limpia sobre 30 frases.
- Razonamiento multi-paso y agentes: no disponible; el modelo no ha sido entrenado para planificación ni para cadenas de herramientas.
- Capacidades multilingües: limitadas a bs y en; no hay evidencia de transferencia a otras lenguas eslavas del entorno balcánico.
- Modo thinking, visión, audio: no disponibles.
- Diálogo multi-turno, memoria de contexto y filtros de seguridad: no disponibles; el autor lo declara explícitamente como no-chat.

## Casos de uso

- Extracción de entidades y clasificación de textos en bosnio: el modelo alcanza macro-F1 de 0,6615 en un set de 50 ejemplos, suficiente para prototipos de etiquetado de noticias o tickets en dominios acotados, siempre con validación humana.
- Enrutamiento de intenciones con tool calling: dado su 100 % de esquemas válidos en 30 tareas, puede usarse como primer eslabón de un pipeline que convierte lenguaje natural bosnio en llamadas JSON a APIs internas, con un modelo mayor como respaldo.
- Normalización dialectal bosnia (ijekavica): útil para homogeneizar corpus antes de indexación o búsqueda, aunque el 66,7 % medido exige revisión posterior y un set de SFT más amplio (solo 12 frases en entrenamiento).
- Generación aumentada en buscadores locales: con 1.024 tokens de contexto puede resumir fragmentos cortos recuperados y reformular consultas en bosnio, no para contextos largos.
- Experimentación académica reproducible: sirve como baseline de bajo coste para estudiar curvas de escalado en lenguas de bajos recursos, ya que publica val_bpb por semilla y logs crudos.
- Filtrado y deduplicación semántica de corpus bosnios: clasificación de pares o fragmentos para descartar contenido de baja calidad antes de entrenar modelos mayores.
- Pruebas de integración en pipelines de CI: su tamaño (0,9 GB de repo) permite ejecutarlo en runners modestos para validar contratos de tool calling sin depender de APIs externas.

## Benchmarks y rendimiento

| Metrica | Valor | Set / condiciones |
|---|---|---|
| val_bpb (semilla 2027) | 0,8955 | Validación del preentrenamiento |
| val_bpb (semilla 1337) | 0,90345 | Validación del preentrenamiento |
| Diferencia entre semillas | 0,9 % | Declarada como error de medición |
| Tool call, llamada exacta | 30/30 = 100 % | 30 tareas, tras SFT |
| Tool call, esquema válido | 100 % | 30 tareas, tras SFT |
| Clasificación, macro-F1 | 0,6615 | 50 ejemplos |
| Ijekavica, reescritura limpia | 66,7 % | 30 frases |

| Modelo | Tokens | val_bpb | Tool call (SFT) |
|---|---|---|---|
| bs-llm-375m-2b | 2B | 0,9505 | 90 % |
| bs-llm-375m-4b-sft | 4B | 0,8955 | 100 % |
| bs-llm-1.5b (en curso) | 30B | no disponible | no disponible |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el autor justifica la ausencia de benchmarks bosnios públicos y usa bpb y sets propios como única medida.

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 1,8 GB para los 442,5M parámetros; en fp16/bf16 unos 0,9 GB.
- Cuantización a 8 bits: alrededor de 0,45 GB; a 4 bits: alrededor de 0,25 GB, aunque no se publican pesos GGUF ni cuantizaciones oficiales y habría que generarlas con herramientas externas.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, así como en CPU con llama.cpp u Ollama tras conversión manual.
- GPU de datacenter (A100, H100) innecesarias para inferencia; el autor las usó (MI250X) solo para entrenamiento.
- Despliegue: no es compatible con AutoModel de Transformers; requiere cargar la clase Transformer de train.py con safetensors y el tokenizador de tokenizers. vLLM y TGI no soportan el formato sin adaptación; llama.cpp/Ollama requieren conversión previa a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; con 1.024 tokens de contexto y 442M de parámetros, la latencia esperada en GPU de consumo sería de decenas de milisegundos por token, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| bs-llm-375m-4b-sft | 442,5M (375,4M declarados) | 1.024 | bs, en | Apache-2.0 | Desde cero, tool calling 100 % en set propio de 30 tareas |
| bs-llm-375m-2b | 375,4M | 1.024 | bs, en | Apache-2.0 | Versión previa con 2B tokens; 90 % tool call, 0,41 F1 |
| bs-llm-1.5b | 1,5B | no disponible | bs, en | no disponible | En entrenamiento con 30B tokens; sin resultados publicados |

No se dispone en la información proporcionada de comparaciones con modelos multilingües de tamaño similar (por ejemplo, variantes pequeñas de familias tipo Qwen, Gemma o Llama adaptadas a bosnio); esos datos figuran como no disponibles.

## Limitaciones y advertencias

- Los sets de evaluación son minúsculos (30 tool call, 50 clasificación, 30 ijekavica); el 100 % en 30 tareas tiene un intervalo de confianza amplio, de ±0 pp a aproximadamente ±11 pp, y no garantiza el mismo rendimiento en producción.
- La capacidad de ijekavica retrocedió del 86,7 % en la versión de 2B tokens al 66,7 %: el set de SFT solo contenía 12 frases y el modelo se desplazó hacia el patrón de tool calling. La corrección requiere más datos, no más entrenamiento.
- Con 4B tokens el modelo ha consumido solo el 53 % del presupuesto Chinchilla (7,5B) para su tamaño; no está entrenado hasta convergencia y el techo de calidad es limitado.
- No existen benchmarks públicos en bosnio; la única métrica objetiva es bpb más los sets propios del autor.
- No es un chat model: no mantiene diálogo, no recuerda contexto entre turnos y no incorpora filtros de seguridad.
- Riesgo de alucinación alto por tamaño y presupuesto de entrenamiento; no debe usarse en dominios factuales sin verificación.
- Contexto máximo de 1.024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Sesgos: no se documentan análisis de sesgo; el corpus fineweb-2 bos_Latn y fineweb-edu hereda los sesgos de la web filtrada.
- Licencia Apache-2.0 permite uso comercial de los pesos, pero los datos de entrenamiento están bajo ODC-By 1.0, lo que exige atribución si se redistribuyen derivados del corpus.
- El formato no es estándar (no AutoModel); integrarlo en producción exige mantener código propio y adaptar el pipeline de tokenización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-llm-375m-4b-sft
- Repositorio de baselines de reproducibilidad del autor: https://huggingface.co/BH-Language-AI/sspro-repro-baselines
- Dataset fineweb-2 (ODC-By 1.0): https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset fineweb-edu (ODC-By 1.0): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper Chinchilla (referencia de presupuesto de entrenamiento): https://arxiv.org/abs/2203.15556
- LUMI-G (hardware de entrenamiento): https://www.lumi-supercomputer.eu/lumi-g/
