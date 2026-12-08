# 8bitniksis/flower-looped-moe-1.36b-sft-5000-shuffled

## Resumen

Flower Looped MoE 1.36B · SFT 5000 Shuffled es un checkpoint conversacional bilingue (ruso e ingles) desarrollado por el usuario 8bitniksis. Parte del modelo base Flower Looped MoE 1.36B Base 122000 y aplica 5.000 pasos de ajuste supervisado (SFT) sobre dialogos humanos en ruso e ingles, mezclados con semilla 1337 antes del empaquetado en secuencias. Se trata de un modelo experimental de arquitectura Mixture of Experts (MoE) con 1.359.258.624 parametros unicos y una ventana de contexto de solo 2.048 tokens.

La arquitectura combina 16 bloques distintos con 20 ejecuciones de bloque (esquema "looped"), y cada bloque contiene 16 expertos enrutados con top-2 routing mas un experto compartido. En una ruta de token individual solo se activan entre 302.294.016 y 340.042.752 pesos, incluida la proyeccion de salida, lo que reduce el coste computacional por token pese al tamano total. El vocabulario BPE es de 32.776 entradas.

Su relevancia es limitada y muy experimental: el runtime nativo `flower-lm` esta restringido por acceso, los pesos se distribuyen en un bundle FP16 propietario (no safetensors ni GGUF), el repositorio ocupa 2,7 GB y no cuenta con descargas ni likes. La propia model card advierte de que puede producir respuestas fluidas pero factualmente incorrectas. No es un modelo apto para produccion sin una evaluacion previa exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con bloques "looped" (16 bloques distintos, 20 ejecuciones de bloque) |
| Parametros totales | 1.359.258.624 (parametros unicos) |
| Parametros activos | 302.294.016–340.042.752 por token (ruta unica, incluida la proyeccion de salida) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (bundle nativo en FP16) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | Bundle nativo Flower FP16 con `manifest.json` y checksums SHA-256; requiere runtime `flower-lm` y CUDA |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con una estructura poco convencional: 16 bloques distintos que se ejecutan 20 veces en total (esquema de capas "looped" o recurrentes), lo que permite reutilizar parametros a lo largo de la profundidad efectiva de la red. Cada bloque contiene 16 expertos enrutados con enrutamiento top-2 y un experto compartido siempre activo. El vocabulario BPE tiene 32.776 entradas y el contexto maximo es de 2.048 tokens.

El entrenamiento parte del checkpoint base 122000 y aplica 5.000 pasos de SFT sobre una mezcla supervisada de dialogos y QA de autoria humana en ruso e ingles, que incluye Natural Questions Open y TyDi QA, entre otras fuentes. Los dialogos se mezclaron con semilla 1337 antes del empaquetado. No se documentan el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO posteriores al SFT.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, orientada a dialogos multi-turno breves.
- Respuesta a preguntas (QA) sobre conocimiento general, heredada de la mezcla de Natural Questions Open y TyDi QA.
- Capacidad bilingue limitada a ruso e ingles; no se documenta soporte de otros idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo de razonamiento (thinking), vision ni audio.
- No se documenta capacidad de generacion de codigo ni de matematicas de forma especifica.

## Casos de uso

- Prototipado de asistentes conversacionales bilingues ruso-ingles: el modelo puede mantener dialogos cortos de ida y vuelta dentro de su ventana de 2.048 tokens, adecuado para experimentos de laboratorio mas que para despliegue real.
- Investigacion sobre arquitecturas MoE con capas recurrentes: sirve como banco de pruebas para estudiar el efecto del esquema "looped" y del enrutamiento top-2 sobre la calidad de generacion.
- Evaluacion comparativa de tecnicas de SFT: al estar ajustado con 5.000 pasos sobre una mezcla conocida (NQ Open, TyDi QA), permite analizar el impacto del SFT en modelos base pequenos.
- Generacion de respuestas de QA de dominio abierto en entornos controlados: util para medir tasas de alucinacion frente a datasets de referencia como Natural Questions.
- Experimentos academicos de mezcla de datos: la semilla 1337 y el empaquetado documentado permiten reproducir el pipeline de shuffling y comparar variantes.
- Demostraciones internas de inferencia con runtime propio: unicamente si se dispone de acceso al runtime `flower-lm` y de una GPU CUDA, para validar el bundle FP16 y los checksums del `manifest.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el bundle FP16 pesa 2,7 GB, por lo que se necesita al menos ese espacio mas overhead de activaciones y cache KV; una estimacion conservadora situa el minimo en torno a 4-6 GB de VRAM, aunque no se documenta oficialmente.
- GPU recomendadas: cualquier GPU CUDA con suficiente VRAM; el runtime exige CUDA explicitamente. Para FP16, una RTX 3060 de 12 GB o superior deberia ser suficiente, aunque no hay datos confirmados.
- Cabe en GPU de consumo: probablemente si, dado el tamano del bundle (2,7 GB) y los parametros activos por token (302-340 M), pero no hay confirmacion oficial.
- Opciones de despliegue: exclusivamente el runtime `flower-lm` (acceso restringido); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ni pesos en GGUF o safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Flower Looped MoE 1.36B SFT 5000 | 1,36 B | 302-340 M | 2.048 | no disponible | Bundle Flower FP16 |
| Modelos MoE pequenos tipo Qwen1.5-MoE-A2.7B | 14,3 B | 2,7 B | 32.768 | Apache 2.0 | safetensors, GGUF |
| Modelos densos ~1B tipo Llama 3.2 1B | 1,24 B | 1,24 B | 128.000 | Llama 3.2 Community | safetensors, GGUF |

La comparativa es orientativa: no se dispone de benchmarks del modelo Flower que permitan una comparacion cuantitativa con alternativas. Frente a modelos MoE pequenos establecidos, el Flower destaca por su bajo numero de parametros activos, pero queda muy por detras en contexto (2.048 frente a decenas de miles de tokens), en disponibilidad de formatos y en licencia clara.

## Limitaciones y advertencias

- La model card advierte explicitamente de que el checkpoint puede dar respuestas breves y fluidas que contengan hechos incorrectos; el riesgo de alucinacion es alto.
- Ventana de contexto muy reducida (2.048 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo soporta ruso e ingles; no hay capacidades multilingues documentadas.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- El runtime `flower-lm` esta restringido por acceso, lo que impide la inferencia sin autorizacion del autor.
- No hay pesos en formatos estandar (safetensors, GGUF), lo que bloquea su uso con herramientas habituales como llama.cpp, vLLM u Ollama.
- Modelo experimental sin descargas ni validacion de la comunidad; no hay benchmarks publicados.
- No se documentan sesgos especificos, pero la mezcla de datos bilingue ruso-ingles puede introducir sesgos culturales y linguisticos propios de esas fuentes.
- No recomendado para produccion sin una evaluacion independiente de calidad y factualidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/8bitniksis/flower-looped-moe-1.36b-sft-5000-shuffled
- Modelo base: https://huggingface.co/8bitniksis/flower-looped-moe-1.36b-base-122000
- Natural Questions Open: https://github.com/google-research-datasets/natural-questions/tree/master/nq_open
- TyDi QA: https://github.com/google-research-datasets/tydiqa
