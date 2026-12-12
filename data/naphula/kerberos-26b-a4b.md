# Naphula/Kerberos-26B-A4B

## Resumen

Kerberos-26B-A4B es un modelo de lenguaje de tipo mezcla de expertos (MoE) obtenido mediante fusión de pesos (model merging) y publicado por Naphula bajo licencia Apache 2.0. Se construye a partir de cuatro modelos derivados de la familia Gemma 4 de 26B con 4B de parámetros activos, todos ellos orientados a escritura creativa, narrativa de ficción y roleplay sin censura. La arquitectura declarada es `Gemma4ForConditionalGeneration`, lo que implica un transformer MoE multimodal con capacidad de entrada imagen-texto.

El modelo no se entrena desde cero: se genera con la herramienta mergekit-exp aplicando el método `moe_karcher`, una variante de fusión de expertos que promedia los pesos correspondientes de cada modelo fuente mediante una estrategia de router basada en el algoritmo de Karcher. Los cuatro modelos de origen (Gemory, Literotica-Writer, G4-MeroMero-heretic y Dark-Scarlett) aportan perfiles complementarios de escritura: desde prosa vívida y romance hasta terror, suspense y contenido explícito.

Su relevancia es acotada pero clara: cubre el nicho de generación narrativa larga, roleplay multi-turno y continuación de escenas con un modelo de 26B totales que activa solo 4B por token, lo que reduce el coste de inferencia frente a un denso equivalente. La información publicada es escasa (sin benchmarks ni detalles de entrenamiento), por lo que esta ficha se limita a lo verificable en la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`Gemma4ForConditionalGeneration`) |
| Parametros totales | 26B (según nomenclatura del modelo) |
| Parametros activos | 4B (según nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Método de creación | mergekit-exp, `moe_karcher` |
| Tamaño del repo | 4.6 GB |

## Arquitectura y entrenamiento

El modelo es una fusión de pesos, no un entrenamiento. Se combinan cuatro checkpoints con peso 1.0 cada uno mediante el método `moe_karcher` de mergekit-exp, con `blend_experts: true` (se promedian los expertos correspondientes entre modelos), `router_strategy: karcher`, `max_iter: 12` y `tol: 1.0e-9`. El dtype de trabajo es float32 y la salida en bfloat16. El tokenizador se construye por unión de los vocabularios de los modelos fuente y la plantilla de chat se toma automáticamente.

La arquitectura subyacente es Gemma 4 en configuración MoE con capacidades multimodales de entrada (imagen y texto). No se documentan datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO en la información disponible; todo el conocimiento procede de los modelos base. La innovación técnica destacable es el propio método de fusión: en lugar de promediar routers de forma naive, `moe_karcher` resuelve la combinación de expertos en el espacio de Fréchet mediante iteraciones, lo que según el paper referenciado (arXiv:2603.04972) produce mezclas más estables que el promedio directo.

## Capacidades

- Generación de texto narrativo largo: ficción, ciencia ficción, terror, romance, suspense y tramas secundarias.
- Roleplay conversacional multi-turno con mantenimiento de personaje y escena.
- Continuación de escenas ("scene continue") a partir de contexto previo.
- Escritura creativa con prosa vívida ("vivid prosing") y registro explícito o soez ("swearing", "uncensored").
- Entrada multimodal imagen-texto según el pipeline declarado (image-text-to-text).
- Modo sin censura parcial: la model card advierte de que sigue habiendo rechazos residuales y recomienda SRP (Supervised Reward Preferencing) para eliminarlos.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- Capacidades multilingües limitadas al inglés según el campo `language`.

## Casos de uso

- Generación de novelas por entregas: el modelo puede producir capítulos coherentes de ficción con arcos de trama y subtramas, apoyándose en su entrenamiento específico sobre narrativa y su ventana de contexto (no publicada, pero heredada de Gemma 4).
- Roleplay de personajes en aplicaciones de entretenimiento: mantiene personalidad y continuidad entre turnos, adecuado para productos de chat con personajes donde el contenido adulto o violento está permitido por política.
- Continuación de escenas para herramientas de escritura asistida: dado un fragmento, genera la siguiente escena respetando tono y estilo, útil en editores colaborativos.
- Generación de tramas y subtramas para guionistas: produce sinopsis, giros argumentales y arcos secundarios en géneros como terror, suspense o ciencia ficción.
- Creación de contenido para comunidades de ficción interactiva: foros y plataformas de rol por texto que requieren respuestas largas y sin filtros excesivos.
- Prototipado de asistentes creativos especializados: al ser MoE con 4B activos, permite servir varias instancias en una GPU de 80 GB con cuantización, reduciendo coste frente a un denso de 26B.
- Investigación sobre merging de modelos: sirve como caso de estudio reproducible del método `moe_karcher` y de la fusión de vocabularios por unión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 52 GB solo para pesos (26B × 2 bytes), más overhead de activaciones y KV cache; requiere GPU de 80 GB (A100, H100) para inferencia cómoda sin cuantizar.
- El repositorio ocupa 4.6 GB, lo que sugiere que los pesos publicados podrían estar en un formato comprimido o parcial; verificar los archivos antes de planificar el despliegue.
- En cuantización de 4 bits, la huella teórica baja a unos 13-15 GB, lo que permitiría ejecución en RTX 4090 (24 GB) o RTX 3090, siempre que existan GGUF compatibles (no confirmados).
- Opciones de despliegue: transformers con `trust_remote_code: true` (según la model card), y potencialmente vLLM o TGI si soportan la arquitectura Gemma 4 MoE; llama.cpp y Ollama dependen de conversiones GGUF no publicadas.
- Latencia y throughput: no disponibles. Al activar solo 4B de parámetros por token, el coste por token debería aproximarse al de un denso de 4B, pero no hay mediciones publicadas.
- Para SRP (recomendado por el autor) se necesita además capacidad de entrenamiento ligero, no solo inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Kerberos-26B-A4B | 26B | 4B | no disponible | Apache 2.0 | Ficción y roleplay sin censura |
| 26B-Suite/Gemory-26B-A4B-SOMPOA | 26B | 4B | no disponible | no disponible | Base de escritura creativa |
| llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic | 26B | 4B | no disponible | no disponible | Gemma 4 uncensored |
| rakshazi/Dark-Scarlett-v1.0-26B-A4B-Uncensored | 26B | 4B | no disponible | no disponible | Ficción oscura sin censura |

Los tres modelos de la comparativa son componentes directos de la fusión, por lo que comparten arquitectura y tamaño; las diferencias están en el ajuste fino de cada uno. No se dispone de benchmarks comparativos publicados para ninguno de ellos en la información proporcionada.

## Limitaciones y advertencias

- Contenido sensible: el modelo puede generar narrativa violenta y erótica gráfica; requiere filtrado o system prompt adecuado en producción.
- Rechazos residuales: la model card reconoce que no es completamente incensurable y recomienda SRP para eliminarlos, lo que implica un paso adicional de ajuste.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado ni evaluado.
- Sin benchmarks: no hay métricas objetivas de calidad, coherencia o seguridad, lo que dificulta comparar con alternativas.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal sobre el contenido generado recae en el desplegador.
- Requiere `trust_remote_code: true` y la plantilla de chat de Gemma 4; usar otra plantilla degrada la calidad.
- Al ser una fusión, hereda sesgos de los cuatro modelos base, no documentados.
- Riesgo de alucinación no cuantificado; en ficción es tolerable, pero no debe usarse como fuente factual.
- El tamaño del repo (4.6 GB) no cuadra con 26B en bfloat16; conviene inspeccionar los archivos antes de asumir que los pesos completos están disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Naphula/Kerberos-26B-A4B
- Paper del método de fusión: https://arxiv.org/abs/2603.04972
- Repositorio mergekit-exp: https://github.com/EldritchLabs/mergekit-exp
- Modelo base: https://huggingface.co/26B-Suite/Gemory-26B-A4B-SOMPOA
- Modelo base: https://huggingface.co/26B-Suite/Literotica-Writer-26B-A4B-SOMPOA
- Modelo base: https://huggingface.co/llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic
- Modelo base: https://huggingface.co/rakshazi/Dark-Scarlett-v1.0-26B-A4B-Uncensored
- Discusión sobre SRP: https://huggingface.co/MuXodious/gpt-oss-20b-RichardErkhov-heresy/discussions/23
- Discusión sobre grado de censura: https://huggingface.co/MuXodious/gemma-4-26B-A4B-it-SOMPOA-heresy/discussions/2
