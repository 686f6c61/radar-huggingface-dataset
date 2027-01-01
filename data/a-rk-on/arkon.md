# a-rk-on/arkon

## Resumen

Arkon es una familia de pesos en formato GGUF derivada de BlinkDL/rwkv7-g1 (RWKV-7 "Goose"), una arquitectura recurrente con estado que evita la atención cuadrática clásica. El autor, a-rk-on, la publica como motor de inferencia local orientado a ejecución determinista en punto fijo (Q14.18) sin operaciones en coma flotante en x86_64 y ARM64, con kernels específicos para RISC-V Vector (RVV), NEON y AVX2, y con las etiquetas "zero-mul" y "fixed-point" como señas de identidad del proyecto.

El modelo base RWKV-7 tiene 7.200.194.560 parámetros explícitos en los metadatos del Hub, se distribuye bajo licencia Apache-2.0 y declara soporte para 17 idiomas. El repositorio ocupa 14,3 GB y acumula 16.791 descargas. La propuesta de valor no es tanto el rendimiento bruto del modelo como el ecosistema que lo acompaña: un binario `arkond` en Rust y C11, un conjunto de preprints auto-depositados en Zenodo (OMRI, OMRI-KV, Tri-Engine Architecture, Memory Ark, Streaming Sub-2GiB, Woodbury Plugins, ARKQL y Full-ELF) y utilidades de cuantización propias como ARKTPN01, ROSA y ARKEMB01.

Es relevante ahora porque RWKV-7 ofrece una alternativa recurrente a los transformers en despliegues con memoria restringida o hardware no convencional (RISC-V, ARM de bajo consumo), y este paquete añade capas de ingeniería orientadas a streaming por capas en menos de 2 GiB de VRAM y a cuantización extrema (1,60 bpw y 2,0 bpw) sin operaciones de coma flotante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (recurrente con estado; no transformer) |
| Parametros totales | 7.200.194.560 (7,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con variantes citadas: 2,0 bpw (RHT+Trellis), 1,60 bpw (paneles base-3 ARKTPN01, sin verificar) |
| Idiomas soportados | en, ru, zh, de, fr, es, pt, it, pl, uk, ja, ko, ar, tr, hi, vi, he (17) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria declarada: gguf; repo de 14,3 GB) |

## Arquitectura y entrenamiento

El modelo base es BlinkDL/rwkv7-g1, de la generación RWKV-7. RWKV sustituye la atención softmax completa por una recurrencia con estado lineal, de modo que la memoria de inferencia por token es fija en lugar de crecer de forma cuadrática con el contexto. La model card precisa la variante como "rwkv-7" y añade las etiquetas `zero-mul`, `fixed-point` y `rwkv-7`, lo que apunta a kernels diseñados para ejecutarse en aritmética entera Q14.18 en lugar de punto flotante. La derivación de pesos GGUF respecto al modelo base no viene acompañada en la documentación disponible de detalles sobre el método exacto de cuantización ni de la composición del dataset, por lo que se desconoce si se realizó destilación propia o tan solo conversión de formato.

La documentación del autor describe un segundo artefacto, denominado Arkon-Zero, como modelos entrenados desde cero, pero no aporta número de tokens ni receta de entrenamiento en la información proporcionada, así que esos datos deben considerarse "no disponibles". Sí aparecen tres artículos citados en los metadatos (arXiv:2503.14456, arXiv:2411.05239 y arXiv:2507.04453), además de ocho preprints auto-depositados en Zenodo; el propio autor aclara que estos últimos no han pasado revisión por pares académica y se sometieron a un "Consilium" de auditoría cruzada con 11 modelos LLM en cuatro rondas. Entre las innovaciones técnicas declaradas están la decodificación especulativa ROSA (con paridad de argmax reportada: 384/384 en una versión y 36/36 en otra), los paneles de cuantización base-3 ARKTPN01 con 1,60 bpw, el streaming por capas para operar un 7,2 B en menos de 2 GiB de VRAM y un mecanismo de memoria direccionable con borrado reversible (un-reader WKV-7, ROSA-256, ARKMEM02 con crypto-shredding).

## Capacidades

- Generación de texto conversacional, con el modelo marcado como `conversational` en los metadatos.
- Multilingüe: 17 idiomas declarados, que incluyen inglés, español, ruso, chino, alemán, francés, japonés y árabe.
- Inferencia local en punto fijo Q14.18 sin instrucciones de coma flotante en los binarios publicados, según la documentación del autor.
- Kernels especializados para RISC-V Vector (RVV), ARM NEON y AVX2, lo que habilita despliegue en procesadores sin GPU.
- Streaming por capas: el peso de 7,2 B puede ejecutarse en memoria de trabajo reducida según el preprint de "Sub-2GiB Streaming".
- Decodificación especulativa ROSA orientada a generar varios tokens por paso manteniendo exactitud de argmax respecto a la decodificación codiciosa.
- Mecanismo de memoria de cuatro niveles (L0-L3) con "un-reader" y borrado criptográfico en los artefactos ARKMEM02.
- API HTTP declarada (`/v1/arkql`) y compatibilidad con endpoints, entregada por los artefactos del proyecto, no verificada en esta ficha.
- Capacidades de visión, audio o tool calling: no se declaran en la información disponible.

## Casos de uso

- Despliegue en hardware RISC-V sin GPU: los kernels RVV y el uso exclusivo de aritmética Q14.18 permiten ejecutar un modelo de 7,2 B en placas con vector extension, algo inviable con un transformer que requiera FP16.
- Dispositivos ARM de bajo consumo: la combinación de NEON y memoria recurrente fija lo hace apto para estaciones de trabajo ARM64 o placas tipo Raspberry Pi en modos de generación de texto con contexto acotado.
- Chatbot privado con contexto largo: la arquitectura RWKV mantiene el estado constante por token, así que no consume VRAM extra a medida que avanza la conversación, lo que reduce costes en sesiones largas de atención al cliente.
- Generación de código en entornos aislados y reproducibles: un binario GGUF ejecutado por un motor determinista facilitaría pipelines de CI con salidas controladas, siempre que exista soporte de tool calling (no declarado).
- Traducción y análisis multilingüe de documentos: los 17 idiomas declarados permiten un mismo checkpoint para tareas de traducción entre lenguas europeas y asiáticas.
- Prototipado de cuantización e investigación: los artefactos ARKTPN01 (1,60 bpw) y RHT+Trellis (2,0 bpw) sirven como base para estudiar el efecto de la cuantización extrema en modelos recurrentes.
- Inferencia en servidores con VRAM limitada: el streaming por capas permite dar servicio a un modelo 7,2 B en GPUs de 2 GiB o menos, reduciendo el coste por instancia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño de pesos sin cuantizar: 7,2 B de parámetros, con un repositorio de 14,3 GB (lo que sugiere varios archivos GGUF a distintas precisiones).
- VRAM estimada para inferencia en formato de baja precisión: entre 2 y 4 GB, según la variante (1,60 a 2,0 bpw citadas en los preprints, valores no verificados);
- Modo de streaming por capas: el autor declara 2,00 GiB de VRAM para un 7,2 B con streaming y 3,50 GiB con "1-Pass Null-Space Woodbury".
- GPU recomendadas: no disponible; la documentación citada no enumera GPUs concretas.
- Cabida en GPU de consumo: presumiblemente sí en modelos de 4-8 GB con cuantizaciones bajas, aunque no se aportan mediciones.
- Opciones de despliegue: llama.cpp u otros runtimes GGUF compatibles, los parseos declaran `gguf` y `text-generation`; el propio autor distribuye el motor `arkond`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Arkon (a-rk-on/arkon) | 7,2 B | No disponible | Apache-2.0 | GGUF | Derivado de RWKV-7; foco en punto fijo y RISC-V |
| BlinkDL/rwkv7-g1 (base) | No disponible | No disponible | No disponible en la ficha | Original de RWKV | Fuente del modelo; referencia de calidad |
| Alternativas transformer densas de ~7 B (por ejemplo, Llama/Mistral/Qwen) | ~7-8 B | 8k-32k en versiones recientes | Según familia | Safetensors/GGUF | Atención cuadrática, memoria de KV crece con el contexto |

No disponible: números de benchmark para una comparación directa de rendimiento.

## Limitaciones y advertencias

- La documentación del autor es extensa en ingeniería (ocho preprints en Zenodo) pero no contiene evaluación cuantitativa en la información proporcionada, por lo que el rendimiento real es desconocido.
- Los preprints son auto-depositados y no están revisados por pares; la auditoría descrita es automática mediante modelos LLM, no revisión humana.
- Posible sesgo del corpus de entrenamiento del modelo base RWKV-7, del que no se aporta composición ni número de tokens.
- Riesgo de alucinación habitual en modelos causales de 7,2 B; no se documentan mecanismos de mitigación.
- Longitud de contexto máxima no declarada: no debe asumirse una ventana superior a la del modelo base.
- Se reclaman 17 idiomas, pero se carece de evaluación por idioma, especialmente en hebreo, vietnamita o hindi.
- Licencia Apache-2.0 del paquete, aunque el modelo base BlinkDL/rwkv7-g1 declara su propia licencia (no disponible aquí); conviene verificar compatibilidad antes de uso comercial.
- Cuantizaciones muy agresivas (1,60 bpw) pueden degradar la calidad de forma no medida en la documentación.
- El formato GGUF limita el soporte de motores: los preprints describen rasgos propios (ARKQL, ROSA, ARKMEM02) que solo funcionan en el motor `arkond`, no en runtimes GGUF genéricos.
- La ficha no ha podido verificar las afirmaciones del autor sobre ausencia de coma flotante en los binarios ni sobre la paridad exacta de la decodificación especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/a-rk-on/arkon
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Sitio web del proyecto: https://a-rk-on.github.io
- Espejo del sitio: https://a-rk-0n.github.io
- Sección OMRI: https://a-rk-on.github.io/#omri
- Artículos citados: arXiv:2503.14456, arXiv:2411.05239, arXiv:2507.04453
- DOI conceptos Arkon: https://doi.org/10.5281/zenodo.25245857
- DOI versión Arkon v1.0.30: https://doi.org/10.5281/zenodo.25852845
- DOI conceptos OMRI: https://doi.org/10.5281/zenodo.25320884
- DOI versión OMRI v1.0.7: https://doi.org/10.5281/zenodo.25330409
- Preprint OMRI (nivel 1-5): https://doi.org/10.5281/zenodo.25321036
- Preprint OMRI-KV: https://doi.org/10.5281/zenodo.25321394
- Preprint Tri-Engine Architecture: https://doi.org/10.5281/zenodo.25367892
- Preprint Memory Ark and Epistemic Gate: https://doi.org/10.5281/zenodo.25373011
- Preprint Sub-2GiB Streaming and Zero-RAM Quantization: https://doi.org/10.5281/zenodo.25380821
- Preprint Woodbury Plugins and Alphabet-ROSA: https://doi.org/10.5281/zenodo.25392895
- Preprint ARKQL y Origin Gate: https://doi.org/10.5281/zenodo.25401816
