# hanyuec8/violet-translate-model

## Resumen

Violet-translate-model es una colección de dos modelos GGUF publicados por el usuario hanyuec8 bajo el repositorio `hanyuec8/violet-translate-model`, orientados a la traducción de manga del japonés al coreano dentro de la aplicación `violet.ai` (módulo `translation_lab_v2`). No se trata de un modelo único, sino de dos variantes con arquitecturas base distintas: un Tier 1 derivado de `tencent/HY-MT1.5-1.8B` con 1.644.308.480 parámetros reales tras poda de vocabulario, y un Tier 2 derivado de `Qwen/Qwen3-0.6B` con 474.021.888 parámetros, este último afinado con datos SFT de manga ja2ko.

La propuesta técnica central es la poda de vocabulario (vocab pruning) combinada con cuantización Q4_0, pensada para inferencia en dispositivo (on-device) con llama.cpp. El Tier 1 reduce el vocabulario a 49.152 tokens y el Tier 2 a 32.768, lo que rebaja el tamaño de los ficheros a 909,1 MiB y 263,9 MiB respectivamente. Esto permite desplegar traducción ja-ko en hardware modesto, un caso de uso poco cubierto por los modelos generalistas.

El modelo es relevante por su enfoque de nicho: traducción especializada de manga con contexto de 32k en el Tier 2 y una licencia no declarada en el repositorio. La información pública disponible es muy limitada (0 descargas, 0 likes, sin pipeline declarado ni resultados de benchmarks), por lo que esta ficha se limita a lo que la model card y los metadatos del repositorio permiten verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Tier 1: base HY-MT1.5-1.8B; Tier 2: base Qwen3-0.6B) |
| Parametros totales | Tier 1: 1.644.308.480 (1,64B); Tier 2: 474.021.888 (0,47B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | Tier 1: no disponible; Tier 2: 32.768 tokens (según nombre del fichero `32k`) |
| Tipos de cuantizacion | Q4_0 (GGUF) |
| Idiomas soportados | ja, ko, en, zh |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Ambos modelos son transformers decoder-only heredados de sus bases respectivas. El Tier 1 parte de `tencent/HY-MT1.5-1.8B`, un modelo de traducción de la familia HY-MT, y se distribuye como base preentrenada con poda de vocabulario, sin SFT adicional según la model card. El Tier 2 parte de `Qwen/Qwen3-0.6B`, se poda el vocabulario a 32.768 tokens y se somete a un ajuste supervisado (SFT) específico para traducción de manga japonés-coreano (`ja2ko`), lo que lo convierte en la variante más especializada de las dos.

La innovación técnica declarada es doble: por un lado, la poda de vocabulario reduce el tamaño de la matriz de embeddings y de la cabeza de salida, lo que disminuye el peso total del modelo y acelera la inferencia en CPU; por otro, la cuantización Q4_0 en formato GGUF permite ejecución con llama.cpp en hardware de consumo. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset SFT, ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Traducción de texto japonés a coreano, con especialización declarada en diálogo y texto de manga.
- Traducción multilingüe limitada al conjunto ja, ko, en, zh declarado en los metadatos.
- Generación de texto conversacional (tag `conversational` en los metadatos del repositorio).
- Inferencia on-device mediante llama.cpp y formato GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Traducción de manga en producción editorial: el Tier 2, afinado con SFT ja2ko, puede integrarse en un pipeline de traducción por páginas o viñetas, aprovechando su contexto de 32k para mantener coherencia entre diálogos de una misma escena.
- Aplicación móvil o de escritorio de lectura de manga: el tamaño reducido del Tier 2 (263,9 MiB en Q4_0) permite empaquetarlo dentro de una app y traducir localmente sin conexión, preservando la privacidad del contenido.
- Preprocesado de catálogos de manga para localización: el Tier 1, con mayor número de parámetros y vocabulario más amplio (49.152), puede usarse como traductor base para generar borradores que después revise un traductor humano.
- Traducción de subtítulos y texto fuera de bocadillos: los idiomas declarados (ja, ko, en, zh) permiten cubrir rótulos, onomatopeyas y notas del autor en el flujo de localización.
- Prototipado de herramientas de traducción asistida: al ser GGUF compatible con llama.cpp, se puede integrar en scripts de línea de comandos o servidores ligeros para experimentar con prompts y comparar ambas variantes.
- Evaluación comparativa de estrategias de poda de vocabulario: investigadores pueden usar los dos tiers como caso de estudio de cómo la poda y el SFT afectan a la calidad de traducción ja-ko en dominios especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Tier 1 en Q4_0 ocupa 909,1 MiB de pesos; Tier 2 en Q4_0 ocupa 263,9 MiB. Con overhead de contexto y KV cache, el Tier 2 cabe holgadamente en GPUs con 2-4 GB y el Tier 1 en GPUs con 4-6 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB (GTX 1650, RTX 3050, RTX 4060) para el Tier 2; para el Tier 1 se recomienda 6 GB o más (RTX 3060, RTX 4060 Ti). En entornos profesionales, A100 o H100 no aportan ventaja significativa dado el tamaño del modelo.
- Cabe en GPU consumer: sí, ambas variantes, especialmente el Tier 2.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (previa conversión o importación del GGUF), servidores compatibles con endpoints según el tag `endpoints_compatible`. vLLM y TGI no soportan GGUF Q4_0 de forma nativa en el momento de redactar esta ficha.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Especialización |
|---|---|---|---|---|---|
| violet-translate-model Tier 1 | 1,64B | no disponible | no disponible | GGUF Q4_0 | Traducción ja-ko (base sin SFT) |
| violet-translate-model Tier 2 | 0,47B | 32.768 | no disponible | GGUF Q4_0 | Traducción ja-ko con SFT de manga |
| Qwen3-0.6B (base) | 0,6B | 32.768 (según base) | Apache 2.0 (según base) | safetensors, GGUF | Propósito general multilingüe |
| HY-MT1.5-1.8B (base) | 1,8B | no disponible | no disponible | safetensors | Traducción |

La comparativa se limita a las bases declaradas por el autor, ya que no se han publicado métricas de calidad que permitan contrastar el rendimiento de estas variantes podadas frente a sus originales o frente a otros traductores especializados.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio, lo que impide confirmar si se permite uso comercial; es un bloqueante para producción hasta aclararlo con el autor.
- El repositorio presenta 0 descargas y 0 likes, y fue creado y actualizado el mismo día (11 de diciembre de 2026), por lo que no hay evidencia de uso ni validación comunitaria.
- No se han publicado benchmarks, por lo que se desconoce la calidad real de la traducción ja-ko frente a alternativas.
- El Tier 1 se distribuye como base preentrenada sin SFT, por lo que su calidad en traducción de manga puede ser inferior a la del Tier 2.
- La poda de vocabulario puede degradar la cobertura de términos poco frecuentes, nombres propios y variantes dialectales del japonés.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en textos ambiguos o con jerga de manga.
- El contexto del Tier 1 no está documentado; no se debe asumir que soporta secuencias largas.
- Los idiomas declarados son ja, ko, en y zh; no hay soporte declarado para castellano ni otras lenguas.
- No se documentan sesgos conocidos ni procesos de alineación (RLHF/DPO) en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hanyuec8/violet-translate-model
- Fichero Tier 1: https://huggingface.co/hanyuec8/violet-translate-model/blob/main/tier1/hy-mt1.5-1.6b-cjk-en-base-q4_0.gguf
- Fichero Tier 2: https://huggingface.co/hanyuec8/violet-translate-model/blob/main/tier2/qwen3-0.47b-jako-32k-q4_0.gguf
- Manifiesto Tier 1: https://huggingface.co/hanyuec8/violet-translate-model/blob/main/tier1/model_manifest.json
- Manifiesto Tier 2: https://huggingface.co/hanyuec8/violet-translate-model/blob/main/tier2/model_manifest.json
- Modelo base Tier 1: https://huggingface.co/tencent/HY-MT1.5-1.8B
- Modelo base Tier 2: https://huggingface.co/Qwen/Qwen3-0.6B
