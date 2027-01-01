# mradermacher/Carissime-Flash-35B-A3B-E20B-i1-GGUF

## Resumen

Carissime-Flash-35B-A3B-E20B-i1-GGUF es una familia de cuantizaciones GGUF generadas por mradermacher a partir del modelo base Indexnusrefather/Carissime-Flash-35B-A3B-E20B, un modelo de arquitectura MoE (etiquetado como `qwen4_moe`) orientado a generación de texto conversacional, roleplay y escritura creativa. El autor publica versiones con cuantización ponderada mediante fichero imatrix (prefijo `i1-`), lo que reduce la pérdida de calidad frente a cuantizaciones estáticas del mismo tamaño. La model card también indica que el modelo base es multimodal (visión), aunque los ficheros `mmproj` se alojan en el repositorio de cuantizaciones estáticas.

El modelo base tiene 56.376.690.560 parámetros totales según los metadatos del Hub (denominación comercial 35B-A3B, con unos 3.000 millones de parámetros activos por token según el nombre), lo que permite un coste de inferencia propio de un modelo denso de ~3B pese al tamaño total del repositorio de pesos. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y está entrenado exclusivamente en inglés según la model card.

Su relevancia práctica radica en que combina un modelo MoE grande con cuantizaciones GGUF de 25,7 a 35,3 GB en los rangos Q2_K a Q4_K_S, lo que lo hace desplegable en GPUs de consumo de gama alta (24 GB) solo en las cuantizaciones más agresivas y con descarga de capas a CPU, o en GPUs de 48 GB o superiores de forma íntegra. No hay resultados de benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta de familia `qwen4_moe`); tipo exacto no disponible |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | ~3B (inferido de la denominación A3B; cifra exacta no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: i1-Q2_K, i1-IQ3_XXS, i1-IQ3_M, i1-Q4_K_S (repositorio i1); estáticas en el repo hermano (Q2_K, Q3_K_S/M/L, Q4_0, Q4_1, Q4_K_S/M, Q5_K_S/M, Q6_K, IQ1_S/M, IQ2_XXS/XS/S/M, IQ3_XXS/XS/S/M, IQ4_XS/NL) |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería declarada: transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE (mixture-of-experts) dentro de la familia etiquetada como `qwen4_moe`, con 56.376.690.560 parámetros totales y aproximadamente 3.000 millones activos por token según la convención de nombre 35B-A3B. No se dispone de más detalle técnico sobre el número de expertos, el top-k de enrutamiento, la atención, la longitud de contexto nativa ni si se emplea atención lineal o híbrida: esos datos no aparecen en la información disponible. Se indica en la model card que es un modelo de visión, con ficheros `mmproj` en el repositorio de cuantizaciones estáticas, lo que confirma soporte de entrada visual en el modelo base.

Los datos de entrenamiento del modelo base no están documentados en la información disponible salvo por el dataset asociado `Indexnusrefather/DSV-4.1-1017-RP-COT`, que sugiere un ajuste orientado a roleplay con cadenas de razonamiento (COT). No hay información sobre el volumen de tokens de preentrenamiento, la composición del corpus, si hubo RLHF, DPO u otras etapas de alineamiento, ni detalles de decodificación especulativa. La contribución técnica de este repositorio concreto es la cuantización GGUF: mradermacher aplica cuantización con imatrix (indicada por el sufijo `i1-` y el fichero `.imatrix.gguf` de 0,5 GB) sobre el modelo convertido a formato HF→GGUF, lo que en general preserva mejor la perplejidad que las cuantizaciones sin importancia ponderada del mismo tamaño.

## Capacidades

- Generación de texto conversacional y creativo, con foco declarado en roleplay (etiquetas RP, Roleplay, Creative).
- Razonamiento multi-paso orientado a conversación, coherente con el dataset de ajuste con COT (`DSV-4.1-1017-RP-COT`).
- Capacidad multimodal de visión en el modelo base: la model card del cuantizador indica que es un modelo de visión y que los ficheros `mmproj` están en el repositorio de cuantizaciones estáticas.
- Compatible con endpoints y librerías de inferencia estándar: transformers, text-generation-inference y llama.cpp (por el formato GGUF).
- Capacidades de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso en tareas no conversacionales: no disponible.
- Capacidades multilingües: limitadas al inglés según la declaración de idiomas (`en`).
- Modo de razonamiento explícito (etiquetas think): no consta en la model card.

## Casos de uso

- Roleplay y personajes conversacionales: el modelo está ajustado específicamente sobre un dataset de roleplay con cadena de razonamiento, por lo que puede mantener interacciones multi-turno con personalidad y continuidad narrativa en inglés, desplegado en llama.cpp con un GGUF i1-IQ3_M (28,2 GB) en una GPU de 48 GB.
- Escritura creativa asistida (ficción, guiones, narrativa interactiva): el prefijo Creative y el ajuste RP favorecen la generación estilizada y diálogos; el coste de inferencia de un MoE con ~3B activos permite generar respuestas largas a bajo coste por token.
- Prototipado de asistentes conversacionales en inglés en entorno local: con i1-Q2_K (25,7 GB) o i1-IQ3_XXS (26,4 GB) se puede ejecutar offloading parcial en una RTX 4090 de 24 GB, útil para demos y evaluación cualitativa.
- Evaluación de calidad de cuantizaciones: el repositorio incluye fichero imatrix (0,5 GB) y varias curvas de cuantización (de Q2_K a Q4_K_S), lo que permite a investigadores comparar perplejidad y deriva de estilo entre niveles de compresión antes de adoptar un modelo similar en producción.
- Generación de contenido narrativo con entrada de imagen (si se añade el mmproj del repo estático): descripción de escenas y diálogos a partir de imágenes en flujos de creación de historias ilustradas.
- Integración en pipelines de text-generation-inference para servicios internos: la compatibilidad declarada con TGI y endpoints permite servir el GGUF a través de llama.cpp backend en infraestructura propia, con licencia Apache 2.0 sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (incluye pesos + overhead de contexto): i1-Q2_K ≈ 25,7 GB; i1-IQ3_XXS ≈ 26,4 GB; i1-IQ3_M ≈ 28,2 GB; i1-Q4_K_S ≈ 35,3 GB. Hay que añadir el coste de la caché KV según la longitud de contexto (no disponible) y los ficheros `mmproj` si se usa visión.
- GPUs recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB o RTX 6000 Ada 48 GB para ejecutar i1-Q4_K_S sin offloading; A6000 48 GB o A100 40 GB para IQ3_M e IQ3_XXS con margen.
- En GPU de consumo: una RTX 4090/RTX 5090 de 24 GB no aloja los pesos completos ni siquiera en Q2_K (25,7 GB); requeriría descarga de capas a CPU en llama.cpp con penalización de latencia. GPUs de 32 GB o superiores son el mínimo práctico.
- Opciones de despliegue: llama.cpp y sus derivados (LM Studio, KoboldCpp, Ollama si se convierte el GGUF a su formato), text-generation-inference con backend llama.cpp, y transformers para validación.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~3B parámetros activos, el throughput esperado es considerablemente superior al de un denso de ~35B, pero no hay mediciones publicadas en la información proporcionada.

## Comparativa con modelos similares

No hay información de rendimiento ni de modelos comparables en la documentación disponible. A título estructural, las alternativas de la misma categoría (MoE de ~35B-56B con cuantizaciones GGUF para roleplay y creatividad) no están documentadas aquí, por lo que la comparación queda como no disponible.

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad | Benchmarks publicados |
|---|---|---|---|---|---|---|
| Carissime-Flash-35B-A3B-E20B-i1-GGUF | 56.376.690.560 | ~3B (según nombre) | No disponible | Apache 2.0 | GGUF en HF | No disponibles |
| Alternativas MoE 30B-60B de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentación de evaluación de sesgos en la información proporcionada.
- Riesgo de alucinación: presente como en cualquier modelo generativo; no hay datos de mitigación ni de evaluación en tareas de veracidad.
- Limitación de idioma: el modelo está declarado solo en inglés (`en`), por lo que el rendimiento en castellano no está garantizado y probablemente será inferior.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no obstante, el modelo base se distribuye por Indexnusrefather y conviene verificar la licencia del modelo original y de los datasets de ajuste (`DSV-4.1-1017-RP-COT`) antes de desplegarlo en producción.
- Cuantizaciones agresivas: i1-Q2_K e i1-IQ3_XXS pueden degradar de forma notable la coherencia narrativa y el ajuste de estilo RP; para producción se recomienda i1-Q4_K_S u otra cuantización superior del repo estático.
- Longitud de contexto no documentada: es imprescindible fijar el contexto en la configuración del runtime (llama.cpp/`n_ctx`) antes de desplegar; valores demasiado altos pueden provocar fallos de memoria o degradación.
- Visión: el repositorio i1 no incluye los ficheros `mmproj`; si se necesita entrada de imagen hay que descargarlos del repositorio estático (`mradermacher/Carissime-Flash-35B-A3B-E20B-GGUF`).
- Modelo de cuantización: el repositorio pesa 205,9 GB en total, con decenas de ficheros; conviene descargar solo la cuantización elegida.

## Enlaces

- Repositorio Hugging Face (i1-GGUF): https://huggingface.co/mradermacher/Carissime-Flash-35B-A3B-E20B-i1-GGUF
- Modelo base: https://huggingface.co/Indexnusrefather/Carissime-Flash-35B-A3B-E20B
- Cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/Carissime-Flash-35B-A3B-E20B-GGUF
- Dataset de ajuste: https://huggingface.co/datasets/Indexnusrefather/DSV-4.1-1017-RP-COT
- Resumen y lista de descargas del cuantizador: https://hf.tst.eu/model#Carissime-Flash-35B-A3B-E20B-i1-GGUF
- Peticiones de cuantización del autor: https://huggingface.co/mradermacher/model_requests
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
